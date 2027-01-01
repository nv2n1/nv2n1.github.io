---
title: "gh-run-list(1)"
name: "gh-run-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-run-list/"
description: "gh-run-list – List recent workflow runs"
---

<p>gh-run-list – List recent workflow runs</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh run list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter runs by branch  </dd> 
<dt><b>-c</b>, <b>--commit</b> <b>&lt;SHA&gt;</b></dt> 
<dd>Filter runs by the SHA of the commit  </dd> 
<dt><b>--created</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter runs by the date it was created  </dd> 
<dt><b>-e</b>, <b>--event</b> <b>&lt;event&gt;</b></dt> 
<dd>Filter runs by which event triggered the run  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 20)</b></dt> 
<dd>Maximum number of runs to fetch  </dd> 
<dt><b>-s</b>, <b>--status</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter runs by status: {queued|completed|in_progress|requested|waiting|action_required|cancelled|failure|neutral|skipped|stale|startup_failure|success|timed_out}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter runs by user who triggered the run  </dd> 
<dt><b>-w</b>, <b>--workflow</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter runs by workflow   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-run(1)</b></p>
