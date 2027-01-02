---
title: "glab-ci-list(1)"
name: "glab-ci-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-ci-list/"
description: "glab-ci-list – Get the list of CI/CD pipelines."
---

<p>glab-ci-list – Get the list of CI/CD pipelines.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab ci list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get the list of CI/CD pipelines.</p>

 <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--name</b>=&quot;&quot; 	Return only pipelines with the given name.</p>

<p><b>-o</b>, <b>--orderBy</b>=&quot;id&quot; 	Order pipelines by this field. Options: id, status, ref, updated_at, user_id.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output. Options: text, json.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-r</b>, <b>--ref</b>=&quot;&quot; 	Return only pipelines for given ref.</p>

<p><b>--scope</b>=&quot;&quot; 	Return only pipelines with the given scope: {running|pending|finished|branches|tags}</p>

<p><b>--sha</b>=&quot;&quot; 	Return only pipelines with the given SHA.</p>

<p><b>--sort</b>=&quot;desc&quot; 	Sort pipelines. Options: asc, desc.</p>

<p><b>--source</b>=&quot;&quot; 	Return only pipelines triggered via the given source. See https://docs.gitlab.com/ee/ci/jobs/job_rules.html#ci_pipeline_source-predefined-variable for full list. Commonly used options: {merge_request_event|parent_pipeline|pipeline|push|trigger}</p>

<p><b>-s</b>, <b>--status</b>=&quot;&quot; 	Get pipeline with this status. Options: running, pending, success, failed, canceled, skipped, created, manual, waiting_for_resource, preparing, scheduled}</p>

<p><b>-a</b>, <b>--updated-after</b>=&quot;&quot; 	Return only pipelines updated after the specified date. Expected in ISO 8601 format (2019-03-15T08:00:00Z).</p>

<p><b>-b</b>, <b>--updated-before</b>=&quot;&quot; 	Return only pipelines updated before the specified date. Expected in ISO 8601 format (2019-03-15T08:00:00Z).</p>

<p><b>-u</b>, <b>--username</b>=&quot;&quot; 	Return only pipelines triggered by the given username.</p>

<p><b>-y</b>, <b>--yaml-errors</b>[=false] 	Return only pipelines with invalid configurations.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab ci list
glab ci list --status=failed
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-ci(1)</b></p>
