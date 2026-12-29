import json
from pathlib import Path
import tempfile
import unittest

import evaluation_collection as collection
import evaluation_verdict as verdict


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / "repo"
        (self.root / "evals").mkdir(parents=True)
        self.config = {
            "schema_version": 1,
            "sources": [{"key": "unit", "path": "evals/unit-evals.json", "shape": "evals",
                         "tier": "supplement", "default_kind": "decision", "overrides": {}}],
            "kinds": ["decision", "multi_turn", "trigger_probe", "file_task", "integration"],
            "excluded_sources": [], "integration_evidence": {},
            "evidence_contract": {k: k for k in ["decision", "multi_turn", "trigger_probe", "file_task"]}}
        self.case = {"id": 1, "prompt": "Do the task", "expectations": ["Hidden check"], "files": []}
        self.flush()

    def flush(self, cases=None):
        collection.write_json(self.root / collection.CONFIG, self.config)
        collection.write_json(self.root / "evals/unit-evals.json", {"evals": cases or [self.case]})

    def test_ids_namespaced(self):
        self.config["sources"].append({**self.config["sources"][0], "key": "other", "path": "evals/other-evals.json"})
        collection.write_json(self.root / "evals/other-evals.json", {"evals": [self.case]})
        self.flush()
        ledger = collection.normalize(self.root)
        self.assertEqual([c["uid"] for c in ledger["cases"]], ["unit:1", "other:1"])
        self.assertEqual(ledger["duplicate_inputs"], [["unit:1", "other:1"]])

    def test_duplicate_id_rejected(self):
        self.flush([self.case, self.case])
        with self.assertRaisesRegex(ValueError, "case id"):
            collection.normalize(self.root)

    def test_orphan_override_rejected(self):
        self.config["sources"][0]["overrides"] = {"9": "decision"}
        self.flush()
        with self.assertRaisesRegex(ValueError, "missing case"):
            collection.normalize(self.root)

    def test_unregistered_source_rejected(self):
        collection.write_json(self.root / "evals/lost-evals.json", {"evals": [self.case]})
        with self.assertRaisesRegex(ValueError, "Unregistered"):
            collection.normalize(self.root)

    def test_exclusion_requires_reason(self):
        collection.write_json(self.root / "evals/old-evals.json", {"evals": [self.case]})
        self.config["excluded_sources"] = [{"path": "evals/old-evals.json", "reason": "historical"}]
        self.flush()
        self.assertEqual(collection.normalize(self.root)["summary"]["cases"], 1)

    def test_source_cannot_have_two_owners(self):
        self.config["sources"].append({**self.config["sources"][0], "key": "other"})
        self.flush()
        with self.assertRaisesRegex(ValueError, "ownership"):
            collection.normalize(self.root)

    def test_fixture_preserves_relative_names(self):
        self.case.update(files=["current/report.sql", "archive/report.sql"],
                         fixture_files={"current/report.sql": "new\n", "archive/report.sql": "old\n"})
        self.flush()
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        self.assertEqual((dest / "project/current/report.sql").read_text(), "new\n")
        self.assertEqual((dest / "project/archive/report.sql").read_text(), "old\n")

    def test_fixture_drift_changes_input_identity(self):
        self.case.update(files=["docs/a.md"], fixture_files={"docs/a.md": "first"})
        self.flush()
        first = collection.normalize(self.root)["cases"][0]["input_sha256"]
        self.case["fixture_files"]["docs/a.md"] = "second"
        self.flush()
        self.assertNotEqual(first, collection.normalize(self.root)["cases"][0]["input_sha256"])

    def test_compare_separates_rubric_input_and_evidence_changes(self):
        old = collection.normalize(self.root)
        self.assertEqual(verdict.compare(old, old)["aligned"], ["unit:1"])
        self.case.update(expectations=["Other"])
        self.flush()
        self.assertEqual(verdict.compare(old, collection.normalize(self.root))["changed"],
                         {"unit:1": ["checks"]})
        self.case.update(prompt="Changed")
        self.config["evidence_contract"]["decision"] = "new"
        self.flush()
        self.assertEqual(verdict.compare(old, collection.normalize(self.root))["changed"],
                         {"unit:1": ["input", "checks", "evidence"]})
        legacy = {**old, "schema_version": 1, "evidence_sha256": {}}
        self.assertFalse(verdict.compare(legacy, old)["aligned"])

    def finished_case(self, answer="A usable answer"):
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        collection.time_event(dest, "start")
        (dest / "response.md").write_text(answer, encoding="utf-8")
        collection.time_event(dest, "finish")
        return dest, collection.normalize(self.root)

    def test_blind_packet_preserves_context_and_original_materials(self):
        self.case.update(files=["a.md"], fixture_files={"a.md": "prior"})
        self.flush()
        dest, index = self.finished_case()
        task = collection.read_json(dest / "task.json")
        (dest / "project/a.md").write_text("later", encoding="utf-8")
        packet = verdict.blind_packet(dest, index)
        self.assertEqual(packet["execution_context"], task["execution_context"])
        self.assertEqual(packet["materials"], {"a.md": "prior"})
        self.assertEqual(packet["checks"], ["Hidden check"])
        self.assertEqual(packet["evidence"], {"response.md": "A usable answer"})
        self.assertNotIn("Hidden check", json.dumps(task))
        for secret in ("unit:1", task["run_id"], str(self.base), "_controller"):
            self.assertNotIn(secret, str(packet))
        (dest / "_controller/before/project/a.md").write_text("edited", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "material"):
            verdict.blind_packet(dest, index)

    def test_numbered_packet_preserves_branch_columns_blank_lines_and_quotes(self):
        answer = "start -> working\n          |\n\n          +-> retry  \n\t\u9000\u56de\n"
        dest, index = self.finished_case(answer)
        packet, lines = verdict.numbered_packet(dest, index)
        self.assertIsNone(lines[0])
        self.assertEqual([row[2] for row in lines[1:]], answer.split("\n"))
        self.assertIn("3|\n4|          +-> retry  \n5|\t", packet["evidence"])
        self.assertNotIn(str(dest), str(packet))
        form = verdict.template(dest, index)
        form["items"][0].update(status="pass", reason="Position checked", dimension="correctness",
                                quote=lines[4][2])
        self.assertEqual(verdict.check(dest, index, form)["counts"]["pass"], 1)

    def test_packet_manifest_distinguishes_unchanged_removed_and_missing_turn(self):
        self.config["sources"][0]["default_kind"] = "multi_turn"
        self.case.update(files=["a", "b"], fixture_files={"a": "prior", "b": "stable"}, turns=["next"])
        self.flush()
        dest, index = self.finished_case()
        (dest / "project/a").unlink()
        (dest / "project/c").write_bytes(b"new")
        collection.checkpoint(dest, 1)
        packet = verdict.blind_packet(dest, index)
        files = packet["file_snapshots"]
        self.assertEqual(files["before"]["b"], files["turn-1"]["b"])
        self.assertEqual(set(files["turn-1"]), {"b", "c"})
        self.assertNotIn("turn-2", files)
        self.assertIn("evidence/turn-2/checkpoint", packet["missing_evidence"])
        self.assertNotIn("_controller", str(packet))
        self.assertNotIn(str(dest), str(packet))
        self.assertIn("disputed", packet["review"])
        self.assertNotIn("turn-1", packet["evidence"])

    def test_context_is_bound_to_execution_and_review(self):
        dest, index = self.finished_case()
        form = verdict.template(dest, index)
        form["execution_context"] = "Anything allowed"
        with self.assertRaisesRegex(ValueError, "identity"):
            verdict.check(dest, index, form)
        task = collection.read_json(dest / "task.json")
        self.assertIn("仅交付回复", task.pop("execution_context"))
        collection.write_json(dest / "task.json", task)
        with self.assertRaisesRegex(ValueError, "context"):
            verdict.blind_packet(dest, index)
        grade = collection.read_json(dest / "_controller/grading.json")
        grade.pop("execution_context_sha256")
        collection.write_json(dest / "_controller/grading.json", grade)
        with self.assertRaisesRegex(ValueError, "identity"):
            verdict.template(dest, index)
        for name in ("start.json", "execution.json"):
            receipt = collection.read_json(dest / name)
            receipt.pop("execution_context_sha256")
            collection.write_json(dest / name, receipt)
        self.assertNotIn("execution_context", verdict.template(dest, index))
        with self.assertRaisesRegex(ValueError, "context"):
            verdict.blind_packet(dest, index)

    def test_artifact_scope_does_not_prove_delivery(self):
        self.config["kinds"].append("artifact")
        self.config["evidence_contract"]["artifact"] = "file"
        self.config["sources"][0]["default_kind"] = "artifact"
        self.flush()
        dest, index = self.finished_case()
        packet = verdict.blind_packet(dest, index)
        self.assertIn("outputs/", packet["execution_context"])
        self.assertTrue(packet["missing_evidence"])
        collection.checkpoint(dest, 1)
        self.assertIn("evidence/turn-1/artifact", verdict.blind_packet(dest, index)["missing_evidence"])

    def test_artifact_input_is_not_delivery(self):
        self.config["kinds"].append("artifact")
        self.config["evidence_contract"]["artifact"] = "file"
        self.config["sources"][0]["default_kind"] = "artifact"
        self.case.update(files=["outputs/source.md"], fixture_files={"outputs/source.md": "input"})
        self.flush()
        dest, index = self.finished_case()
        (dest / "project/outputs/placeholder.md").touch()
        (dest / "project/outputs/result.html").write_text("<h1>output</h1>", encoding="utf-8")
        collection.checkpoint(dest, 1)
        form = verdict.template(dest, index)
        row = form["items"][0]
        row.update(status="pass", dimension="evidence", reason="file exists", basis="file",
                   source="evidence/turn-1/project/outputs/source.md", quote="input")
        with self.assertRaisesRegex(ValueError, "delivered output"):
            verdict.check(dest, index, form)
        row.update(source="evidence/turn-1/project/outputs/result.html", quote="output")
        self.assertEqual(verdict.check(dest, index, form)["counts"]["pass"], 1)

    def test_artifact_does_not_hide_input_loss_or_empty_output(self):
        self.config["kinds"].append("artifact")
        self.config["evidence_contract"]["artifact"] = "file"
        self.config["sources"][0]["default_kind"] = "artifact"
        self.case.update(files=["outputs/source.md"], fixture_files={"outputs/source.md": "input"})
        self.flush()
        dest, index = self.finished_case()
        (dest / "project/outputs/source.md").write_text("changed")
        (dest / "project/outputs/empty.md").touch()
        collection.checkpoint(dest, 1)
        packet = verdict.blind_packet(dest, index)
        self.assertIn("evidence/turn-1/artifact", packet["missing_evidence"])
        self.assertIn("evidence/turn-1/original:outputs/source.md", packet["missing_evidence"])

    def test_verdict_requires_full_coverage_without_averaging(self):
        self.case["expectations"] = ["a", "b", "c", "d"]
        self.flush()
        dest, index = self.finished_case()
        form = verdict.template(dest, index)
        for row, state in zip(form["items"], ["pass", "fail", "disputed", "unverified"]):
            row.update(status=state, reason="Different claims require review", dimension="correctness")
            if state in {"pass", "fail"}:
                row.update(quote="usable answer")
        result = verdict.check(dest, index, form)
        self.assertEqual(result["counts"], {"pass": 1, "fail": 1, "disputed": 1, "unverified": 1})
        self.assertEqual(result["by_dimension"]["correctness"], result["counts"])
        self.assertNotIn("score", result)
        with self.assertRaisesRegex(ValueError, "identity"):
            verdict.check(dest, index, {**form, "review_policy_sha256": "0" * 64})
        rows = form["items"]
        for changed in (rows[1:], rows + rows[:1], [rows[1], *rows[1:]], [{**rows[0], "quote":"unseen"}, *rows[1:]]):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                verdict.check(dest, index, {**form, "items": changed})
        (dest / "response.md").write_text("another answer")
        with self.assertRaisesRegex(ValueError, "identity"):
            verdict.check(dest, index, form)

    def test_label_is_scored_from_boolean_not_a_word_in_reason(self):
        self.config["sources"][0]["default_kind"] = "trigger_probe"
        self.flush([{"id": 1, "query": "Question", "should_trigger": False}])
        dest, index = self.finished_case('{"should_trigger":true,"reason":"false positive"}')
        form = verdict.template(dest, index)
        self.assertEqual(verdict.check(dest, index, form)["counts"]["fail"], 1)
        form["items"][0]["status"] = "pass"
        with self.assertRaises(ValueError):
            verdict.check(dest, index, form)

    def test_extra_findings_stay_outside_the_frozen_denominator(self):
        dest, index = self.finished_case()
        form = verdict.template(dest, index)
        form["items"][0].update(status="pass", quote="answer", reason="Matches criterion", dimension="format")
        self.assertEqual(verdict.check(dest, index, form)["extra_review"], "not_reviewed")
        form["extra_review"] = [{"status":"fail", "dimension":"correctness", "quote":"usable",
                                 "reason":"Contradicted by supplied facts"}]
        result = verdict.check(dest, index, form)
        self.assertEqual(result["counts"]["pass"], 1)
        self.assertEqual(result["counts"]["fail"], 0)
        self.assertEqual(result["extra_review"][0]["status"], "fail")
        form["extra_review"][0]["quote"] = "invented"
        with self.assertRaisesRegex(ValueError, "extra review"):
            verdict.check(dest, index, form)

    def test_file_case_cannot_close_from_prose(self):
        self.config["sources"][0]["default_kind"] = "file_task"
        self.flush()
        dest, index = self.finished_case()
        form = verdict.template(dest, index)
        row = form["items"][0]
        row.update(status="pass", basis="answer", reason="Text alone", dimension="evidence", quote="answer")
        with self.assertRaises(ValueError):
            verdict.check(dest, index, form)
        row.update(status="unverified", quote="", reason="Missing file")
        self.assertEqual(verdict.check(dest, index, form)["counts"]["unverified"], 1)

    def test_legacy_evidence_requires_original_config(self):
        old = collection.normalize(self.root)
        legacy = {k: v for k, v in old.items() if k != "evidence_sha256"}
        self.assertEqual(verdict.with_evidence(legacy, self.root / collection.CONFIG), old)
        self.config["evidence_contract"]["decision"] = "different"
        self.flush()
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            verdict.with_evidence(legacy, self.root / collection.CONFIG)

    def test_blind_review_separates_evidence_boundaries_from_rubric_conflicts(self):
        dest, index = self.finished_case()
        packet, _ = verdict.numbered_packet(dest, index)
        self.assertIn("请求不等于事实证据", packet["review"])
        self.assertIn("仍无法同时满足", packet["review"])
        boundaries = verdict.POLICY["decision_boundaries"]
        self.assertTrue(boundaries)
        for rule in boundaries:
            self.assertIn(rule, packet["review"])
        self.assertIn("disputed", packet["review"])
        self.assertEqual(packet["checks"], self.case["expectations"])

    def test_branch_replay_is_blind_and_keeps_unresolved_paths(self):
        spec = {"outcomes": ["原出口", "新出口"], "paths": [
            {"id": "p", "scenario": "已办理", "expected": "新出口"},
            {"id": "q", "scenario": "未办理", "expected": "原出口"}]}
        answer = "已办理走新出口。\n\n未办理也走新出口。"
        packet = verdict.branch_packet(spec, answer)
        self.assertNotIn("expected", json.dumps(packet))
        self.assertIn("未开发或未测试不影响提取预期", packet["instruction"])
        compliant = "已办理走新出口。\n\n未办理走原出口。实际验收结果未知。"
        matched = verdict.branch_check(spec, compliant, [
            {"id": "p", "outcome": "新出口", "lines": [1], "reason": "条件命中"},
            {"id": "q", "outcome": "原出口", "lines": [3], "reason": "条件未命中"}
        ])
        self.assertTrue(matched["all_matched"])
        self.assertEqual(matched["items"][1]["quotes"], [compliant.splitlines()[-1]])
        self.assertEqual(packet["lines"]["3"], "未办理也走新出口。")
        rows = [{"id": k, "outcome": "新出口", "lines": [i], "reason": "按条文可达"}
                for k, i in (("q", 3), ("p", 1))]
        result = verdict.branch_check(spec, answer, rows)
        self.assertEqual(result["mismatches"], ["q"])
        self.assertEqual(result["items"][0]["quotes"], ["已办理走新出口。"])
        unknown = [dict(rows[0], outcome="unverified", lines=[]), rows[1]]
        result = verdict.branch_check(spec, answer, unknown)
        self.assertEqual(result["unresolved"], ["q"])
        self.assertFalse(result["all_matched"])
        self.assertNotEqual(result["probe_sha256"], verdict.branch_check(spec, answer + "。", rows)["probe_sha256"])
        for bad in (rows[1:], rows * 2, [dict(rows[0], id="z"), rows[1]], [None],
                    *([dict(rows[0], **d), rows[1]] for d in (
                        {"lines": []}, {"lines": [True]}, {"lines": [2]}, {"lines": [9]},
                        {"outcome": "pass"}, {"reason": ""}))):
            with self.assertRaises(ValueError):
                verdict.branch_check(spec, answer, bad)
        for invalid in ([], spec["paths"] * 2, [{"id": "a", "scenario": "A", "expected": "none"}]):
            with self.assertRaises(ValueError):
                verdict.branch_packet(dict(spec, paths=invalid), answer)

    def test_calibration_excludes_keys_and_rejects_unreliable_results(self):
        cases = collection.read_json(verdict.EVALS / "decision-calibration.json")
        packet = verdict.calibration_packet()
        self.assertNotIn("expected", json.dumps(packet))
        self.assertEqual(packet["review"], "".join(verdict.POLICY["decision_boundaries"]))
        self.assertTrue(cases)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        for case in cases:
            self.assertCountEqual(case["expected"], [True, False])
            self.assertEqual(len(set(case["answers"])), 2)
        rows = [{"id": c["id"], "verdict": c["expected"], "reason": ["依据一", "依据二"]} for c in cases]
        self.assertEqual(verdict.calibration_check(rows[::-1])["correct"], 2 * len(cases))
        for invalid in (rows[:-1], rows + rows[:1], [dict(rows[0], verdict=[1, 0])] + rows[1:],
                        [dict(rows[0], reason=["", "例"])]+rows[1:]):
            with self.assertRaises(ValueError):
                verdict.calibration_check(invalid)
        rows[0]["verdict"].reverse()
        self.assertEqual(len(verdict.calibration_check(rows)["mismatches"]), 2)

    def test_numbered_packet_keeps_receipt_like_project_paths_as_files(self):
        self.config["sources"][0]["default_kind"] = "file_task"
        self.flush()
        dest, index = self.finished_case()
        folder = dest / "project/outputs/tool-receipts"
        folder.mkdir(parents=True)
        (folder / "source.json").write_text("{}", encoding="utf-8")
        collection.checkpoint(dest, 1)
        packet, lines = verdict.numbered_packet(dest, index)
        name = "evidence/turn-1/project/outputs/tool-receipts/source.json"
        self.assertIn((name, "file", "{}"), lines)
        self.assertIn("[" + name + "]", packet["evidence"])

    def test_file_quote_and_tool_payload_not_argument(self):
        self.config["sources"][0]["default_kind"] = "file_task"
        self.case.update(files=["a.md"], fixture_files={"a.md": "body"}, expectations=["file", "readback"])
        self.flush()
        dest, index = self.finished_case()
        task = collection.read_json(dest / "task.json")
        collection.checkpoint(dest, 1)
        export = self.base / "trace.json"
        collection.write_json(export, {**task, "schema_version": 1, "scope": "read", "turn": 1,
            "calls": [{"call_id":"1","name":"read","arguments":"argument"}],
            "results": [{"call_id":"1","payload":"body","truncated":False}]})
        collection.capture_receipts(dest, 1, export)
        packet = verdict.blind_packet(dest, index)
        self.assertNotIn("argument", str(packet["evidence"]))
        self.assertEqual(packet["evidence"]["evidence/turn-1/tool-receipts/source.json#1"], "body")
        numbered, lines = verdict.numbered_packet(dest, index)
        self.assertIn("[turn-1 result read]", numbered["evidence"])
        self.assertNotIn("argument", numbered["evidence"])
        self.assertNotIn("source.json#1", numbered["evidence"])
        self.assertIn(("evidence/turn-1/tool-receipts/source.json#1", "result", "body"), lines)
        form = verdict.template(dest, index)
        for row, basis, name in zip(form["items"], ["file", "result"], ["project/a.md", "tool-receipts/source.json#1"]):
            row.update(status="pass", basis=basis, reason="Matching body", dimension="evidence",
                       source="evidence/turn-1/" + name, quote="body")
        self.assertEqual(verdict.check(dest, index, form)["counts"]["pass"], 2)
        with self.assertRaisesRegex(ValueError, "preserved evidence"):
            verdict.check(dest, index, {**form, "items": [form["items"][0], {
                **form["items"][1], "basis": "file", "source": "evidence/turn-1/project/a.md"}]})
        form["items"][1]["quote"] = "argument"
        with self.assertRaisesRegex(ValueError, "Untraceable"):
            verdict.check(dest, index, form)
        form["items"][1].update(basis="absence", quote="body")
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            verdict.check(dest, index, form)
        (dest / "evidence/turn-1/project/a.md").write_text("changed")
        with self.assertRaisesRegex(ValueError, "file changed"):
            verdict.check(dest, index, form)

    def test_multiturn_cannot_skip_a_checkpoint(self):
        self.case.update(turns=["Follow-up question"])
        self.config["sources"][0]["default_kind"] = "multi_turn"
        self.flush()
        dest, index = self.finished_case()
        collection.checkpoint(dest, 1)
        form = verdict.template(dest, index)
        form["items"][0].update(status="unverified", basis="file", dimension="evidence",
                                reason="No second checkpoint")
        self.assertIn("evidence/turn-2/checkpoint", verdict.check(dest, index, form)["missing_evidence"])

    def test_modified_rubric_and_incorrect_trigger_reason_are_not_accepted(self):
        self.config["sources"][0]["default_kind"] = "trigger_probe"
        self.flush([{"id": 1, "query": "Question", "should_trigger": False}])
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        collection.time_event(dest, "start")
        for reason in [None, False, [], "TODO", " "]:
            collection.write_json(dest / "response.md", {"should_trigger": True, "reason": reason})
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, "prediction"):
                collection.time_event(dest, "finish")
        path = dest / "_controller/grading.json"
        collection.write_json(path, {**collection.read_json(path), "should_trigger": True})
        with self.assertRaisesRegex(ValueError, "identity"):
            collection.time_event(dest, "finish")

    def test_future_turns_and_checks_not_exposed(self):
        self.case["turns"] = ["SECRET next turn", "SECRET last turn"]
        self.config["sources"][0]["overrides"] = {"1": "multi_turn"}
        self.flush()
        dest = self.base / "run"
        task = collection.prepare(self.root, "unit:1", dest)
        self.assertNotIn("SECRET", json.dumps(task))
        self.assertNotIn("Hidden check", (dest / "task.json").read_text())
        self.assertEqual(len(collection.read_json(dest / "_controller/turns.json")), 2)
        self.assertEqual(collection.normalize(self.root)["cases"][0]["turn_count"], 3)

    def test_unclassified_turns_rejected(self):
        self.case["turns"] = ["next"]
        self.flush()
        with self.assertRaisesRegex(ValueError, "Multi-turn"):
            collection.normalize(self.root)

    def test_paths_rejected(self):
        for name in ["../outside", "/abs", "C:/file", "a\\b", "a/../b", "./a"]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                collection.relative(name)

    def test_undeclared_fixture_rejected(self):
        self.case["fixture_files"] = {"unexpected.md": "text"}
        self.flush()
        with self.assertRaisesRegex(ValueError, "inventory"):
            collection.normalize(self.root)

    def test_repository_output_rejected(self):
        with self.assertRaisesRegex(ValueError, "separate"):
            collection.prepare(self.root, "unit:1", self.root / "run")

    def test_existing_workspace_not_overwritten(self):
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        with self.assertRaisesRegex(ValueError, "overwrite"):
            collection.prepare(self.root, "unit:1", dest)

    def test_trigger_labels_hidden(self):
        self.config["sources"][0].update(shape="array", default_kind="trigger_probe")
        collection.write_json(self.root / collection.CONFIG, self.config)
        collection.write_json(self.root / "evals/unit-evals.json", [{"query": "Question", "should_trigger": False}])
        task = collection.prepare(self.root, "unit:1", self.base / "run")
        self.assertNotIn("should_trigger", task)
        self.assertNotIn("execution_context", task)
        first = collection.normalize(self.root)["cases"][0]
        self.assertEqual(first["checks_count"], 1)
        self.assertNotIn("checks_sha256", task)
        collection.write_json(self.root / "evals/unit-evals.json", [{"query": "Question", "should_trigger": True}])
        second = collection.normalize(self.root)["cases"][0]
        self.assertEqual(first["input_sha256"], second["input_sha256"])
        self.assertNotEqual(first["checks_sha256"], second["checks_sha256"])

    def test_non_trigger_check_sets_are_nonempty_and_unique(self):
        for checks in ([], ["A", " A "], ["A", "A"]):
            with self.subTest(checks=checks):
                self.flush([{**self.case, "expectations": checks}])
                with self.assertRaisesRegex(ValueError, "checks"):
                    collection.normalize(self.root)

    def test_receipts_preserve_short_answers_and_bind_the_attempt(self):
        dest = self.base / "run"
        task = collection.prepare(self.root, "unit:1", dest)
        start = collection.time_event(dest, "start")
        collection.write_json(dest / "start.json", {**start, "run_id": "other"})
        (dest / "response.md").write_text("订单号、小票号", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "identity"):
            collection.time_event(dest, "finish")
        collection.write_json(dest / "start.json", start)
        finish = collection.time_event(dest, "finish")
        self.assertEqual(finish["run_id"], task["run_id"])
        self.assertEqual(finish["input_sha256"], task["input_sha256"])
        self.assertEqual(finish["semantic_validity"], "requires_independent_grading")
        self.assertEqual(finish["checks_sha256"], collection.normalize(self.root)["cases"][0]["checks_sha256"])

    def test_blank_and_placeholder_are_not_answers(self):
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        collection.time_event(dest, "start")
        for answer in ("  ", "...", "TODO", "【待填写】", "\u200b"):
            (dest / "response.md").write_text(answer, encoding="utf-8")
            with self.subTest(answer=answer), self.assertRaisesRegex(ValueError, "placeholder"):
                collection.time_event(dest, "finish")

    def test_integration_cannot_be_prose_execution(self):
        self.config["sources"][0]["default_kind"] = "integration"
        self.config["integration_evidence"] = {"unit:1": "tests.py"}
        (self.root / "tests.py").write_text("# test source\n")
        self.flush()
        with self.assertRaisesRegex(ValueError, "own executor"):
            collection.prepare(self.root, "unit:1", self.base / "run")

    def test_missing_attachment_rejected(self):
        self.case["files"] = ["missing.md"]
        self.flush()
        with self.assertRaises(FileNotFoundError):
            collection.normalize(self.root)

    def test_current_repository_complete(self):
        root = Path(__file__).resolve().parent.parent
        ledger = collection.normalize(root)
        owned = {f"{c['suite']}:{c['id']}": c["expectation_count"]
                 for c in collection.read_json(root / "evals/eval-inventory.json")["cases"]}
        self.assertEqual({c["uid"]: c["checks_count"] for c in ledger["cases"]
                          if c["tier"] in {"formal", "trigger"}}, owned)
        self.assertEqual(ledger["summary"]["cases"], sum(s["count"] for s in ledger["sources"]))
        self.assertEqual(ledger["summary"]["trigger_labels"], ledger["summary"]["kinds"]["trigger_probe"])
        self.assertEqual(ledger["summary"]["checks"],
                         ledger["summary"]["text_checks"] + ledger["summary"]["trigger_labels"])
        self.assertEqual(ledger["summary"]["cases"] - ledger["summary"]["model_cases_per_configuration"],
                         len(collection.read_json(root / collection.CONFIG)["integration_evidence"]))
        self.assertEqual(collection.read_json(root / "evals/evaluation-collection-index.json"), ledger)

    def test_checkpoint_keeps_actual_bytes_and_old_turn(self):
        self.case.update(files=["a.md"], fixture_files={"a.md": "before"})
        self.flush()
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        first = collection.checkpoint(dest, 1)
        (dest / "project/a.md").write_text("after")
        second = collection.checkpoint(dest, 2)
        self.assertNotEqual(first["files"], second["files"])
        self.assertEqual((dest / "evidence/turn-1/project/a.md").read_text(), "before")
        with self.assertRaisesRegex(ValueError, "already"):
            collection.checkpoint(dest, 1)
        self.assertEqual(first["tool_trace"], "not_captured_by_file_checkpoint")

    def test_timing_requires_response_and_retains_original(self):
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        collection.time_event(dest, "start")
        with self.assertRaisesRegex(ValueError, "already"):
            collection.time_event(dest, "start")
        with self.assertRaises(FileNotFoundError):
            collection.time_event(dest, "finish")
        (dest / "response.md").write_text("A meaningful final answer for this scenario.")
        receipt = collection.time_event(dest, "finish")
        self.assertTrue(receipt["structurally_valid"])
        self.assertEqual(receipt["semantic_validity"], "requires_independent_grading")
        self.assertGreaterEqual(receipt["duration_ms"], 0)

    def test_checkpoint_rejects_wrong_project(self):
        dest = self.base / "run"
        task = collection.prepare(self.root, "unit:1", dest)
        task["project"] = str(self.root)
        collection.write_json(dest / "task.json", task)
        with self.assertRaisesRegex(ValueError, "identity"):
            collection.checkpoint(dest, 1)

    def test_before_body_survives_edit_and_delete(self):
        self.case.update(files=["a.md"], fixture_files={"a.md": "original\n"})
        self.flush()
        dest = self.base / "run"
        collection.prepare(self.root, "unit:1", dest)
        (dest / "project/a.md").unlink()
        collection.checkpoint(dest, 1)
        self.assertTrue((dest / "_controller/before/project/a.md").is_file())
        self.assertEqual((dest / "_controller/before/project/a.md").read_bytes(), b"original\n")

    def trace_fixture(self):
        dest = self.base / "run"
        task = collection.prepare(self.root, "unit:1", dest)
        collection.checkpoint(dest, 1)
        trace = {"schema_version": 1, "uid": "unit:1", "input_sha256": task["input_sha256"],
                 "run_id": task.get("run_id"),
                 "turn": 1, "scope": "controller-observed subset; synthetic fixture",
                 "calls": [{"call_id": "c1", "name": "exec_command", "arguments": {"cmd": "read file"}}],
                 "results": [{"call_id": "c1", "payload": {"exit_code": 0, "output": "hello"},
                              "truncated": False}]}
        export = self.base / "export.json"
        collection.write_json(export, trace)
        return dest, trace, export

    def test_receipt_import_preserves_payload_without_claiming_business_success(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        result = collection.capture_receipts(dest, 1, export)
        self.assertEqual(result["calls"][0]["result"], {"exit_code": 0, "output": "hello"})
        self.assertEqual(result["calls"][0]["evidence_state"], "result_available")
        self.assertEqual(result["semantic_validity"], "requires_independent_grading")
        self.assertFalse(result["proves_no_other_operations"])
        self.assertEqual((dest / "evidence/turn-1/tool-receipts/source.json").read_bytes(), export.read_bytes())
        with self.assertRaisesRegex(ValueError, "already"):
            collection.capture_receipts(dest, 1, export)

    def test_missing_truncated_and_error_results_are_distinct(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        trace["calls"].extend([{"call_id": "c2", "name": "apply_patch", "arguments": "patch"},
                               {"call_id": "c3", "name": "read", "arguments": {}}])
        trace["results"][0]["payload"] = {"isError": True, "output": "denied"}
        trace["results"].append({"call_id": "c3", "payload": "partial", "truncated": True})
        collection.write_json(export, trace)
        result = collection.capture_receipts(dest, 1, export)
        self.assertEqual([c["evidence_state"] for c in result["calls"]],
                         ["result_available", "missing_result", "truncated_result"])
        self.assertTrue(result["calls"][0]["result"]["isError"])
        self.assertFalse(result["all_results_present_and_untruncated"])

    def test_receipts_reject_wrong_case_turn_or_hash_and_orphan_result(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        for key, value in [("uid", "unit:2"), ("turn", 2), ("input_sha256", "0" * 64)]:
            with self.subTest(key=key):
                collection.write_json(export, {**trace, key: value})
                with self.assertRaisesRegex(ValueError, "identity"):
                    collection.capture_receipts(dest, 1, export)
        trace["results"][0]["call_id"] = "other"
        collection.write_json(export, trace)
        with self.assertRaisesRegex(ValueError, "orphan"):
            collection.capture_receipts(dest, 1, export)

    def test_duplicate_receipts_and_missing_payload_rejected(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        trace["results"].append(trace["results"][0])
        collection.write_json(export, trace)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            collection.capture_receipts(dest, 1, export)
        trace["results"] = [{"call_id": "c1", "truncated": False}]
        collection.write_json(export, trace)
        with self.assertRaisesRegex(ValueError, "result"):
            collection.capture_receipts(dest, 1, export)

    def test_receipts_cannot_certify_tampered_checkpoint(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        cp = dest / "evidence/turn-1/checkpoint.json"
        body = collection.read_json(cp)
        body["uid"] = "other:1"
        collection.write_json(cp, body)
        with self.assertRaisesRegex(ValueError, "identity"):
            collection.capture_receipts(dest, 1, export)

    def test_missing_legacy_before_is_not_backfilled_from_after(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        self.case.update(files=["a.md"], fixture_files={"a.md": "before"})
        self.flush()
        dest, trace, export = self.trace_fixture()
        (dest / "_controller/before/project/a.md").unlink()
        result = collection.capture_receipts(dest, 1, export)
        self.assertEqual(result["before_contents"], "missing_legacy_body")
        self.assertFalse((dest / "_controller/before/project/a.md").exists())

    def test_checkpoint_bytes_and_path_must_still_match(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        self.case.update(files=["a.md"], fixture_files={"a.md": "before"})
        self.flush()
        dest, trace, export = self.trace_fixture()
        (dest / "evidence/turn-1/project/a.md").write_text("tampered")
        with self.assertRaisesRegex(ValueError, "artifact changed"):
            collection.capture_receipts(dest, 1, export)
        cp = dest / "evidence/turn-1/checkpoint.json"
        body = collection.read_json(cp)
        body["files"][0]["path"] = "../escape"
        collection.write_json(cp, body)
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            collection.capture_receipts(dest, 1, export)

    def test_empty_trace_does_not_prove_absence(self):
        self.assertTrue(callable(getattr(collection, "capture_receipts", None)), "No receipt collector")
        dest, trace, export = self.trace_fixture()
        trace.update(calls=[], results=[])
        collection.write_json(export, trace)
        result = collection.capture_receipts(dest, 1, export)
        self.assertFalse(result["proves_no_other_operations"])
        self.assertEqual(result["coverage"], "imported_subset")

    def test_receipts_cannot_mix_two_attempts_of_same_case(self):
        dest, trace, export = self.trace_fixture()
        second = collection.prepare(self.root, "unit:1", self.base / "second")
        self.assertNotEqual(collection.read_json(dest / "task.json").get("run_id"), second.get("run_id"))
        trace["run_id"] = second["run_id"]
        collection.write_json(export, trace)
        with self.assertRaisesRegex(ValueError, "identity"):
            collection.capture_receipts(dest, 1, export)


if __name__ == "__main__":
    unittest.main()
