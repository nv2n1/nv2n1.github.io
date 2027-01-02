---
title: "glab-ci-delete(1)"
name: "glab-ci-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-delete/"
description: "glab-ci-delete – Delete CI/CD pipelines."
---

<p>glab-ci-delete – Delete CI/CD pipelines.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete CI/CD pipelines.</p>

 <h2>OPTIONS</h2>
<p><b>--dry-run</b>[=false] 	Simulate process, but do not delete anything.</p>

<p><b>--older-than</b>=0s 	Filter pipelines older than the given duration. Valid units: h, m, s, ms, us, ns.</p>

<p><b>--page</b>=0 	Page number.</p>

<p><b>--paginate</b>[=false] 	Make additional HTTP requests to fetch all pages of projects before cloning. Respects '--per-page'.</p>

<p><b>--per-page</b>=0 	Number of items to list per page.</p>

<p><b>--source</b>=&quot;&quot; 	Filter pipelines by source: api, chat, external, external_pull_request_event, merge_request_event, ondemand_dast_scan, ondemand_dast_validation, parent_pipeline, pipeline, push, schedule, security_orchestration_policy, trigger, web, webide.</p>

<p><b>-s</b>, <b>--status</b>=&quot;&quot; 	Delete pipelines by status: running, pending, success, failed, canceled, skipped, created, manual.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci delete 34
glab ci delete 12,34,2
glab ci delete --source=api
glab ci delete --status=failed
glab ci delete --older-than 24h
glab ci delete --older-than 24h --status=failed
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
