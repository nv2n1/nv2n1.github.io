---
title: "gh-run-rerun(1)"
name: "gh-run-rerun"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-run-rerun/"
description: "gh-run-rerun – Rerun a run"
---

<p>gh-run-rerun – Rerun a run</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh run rerun [&lt;run-id&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Rerun an entire run, only failed jobs, or a specific job from a run.</p>

<p>Note that due to historical reasons, the <b>--job</b> flag may not take what you expect. Specifically, when navigating to a job in the browser, the URL looks like this: <b>https://github.com/&lt;owner&gt;/&lt;repo&gt;/actions/runs/&lt;run-id&gt;/jobs/&lt;number&gt;</b>.</p>

<p>However, this <b>&lt;number&gt;</b> should not be used with the <b>--job</b> flag and will result in the API returning <b>404 NOT FOUND</b>. Instead, you can get the correct job IDs using the following command:</p>

<pre>gh run view &lt;run-id&gt; --json jobs --jq '.jobs[] | {name, databaseId}'
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Rerun with debug logging  </dd> 
<dt><b>--failed</b></dt> 
<dd>Rerun only failed jobs, including dependencies  </dd> 
<dt><b>-j</b>, <b>--job</b> <b>&lt;string&gt;</b></dt> 
<dd>Rerun a specific job from a run, including dependencies   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-run(1)</b></p>
