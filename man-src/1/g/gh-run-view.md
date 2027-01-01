---
title: "gh-run-view(1)"
name: "gh-run-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-run-view/"
description: "gh-run-view – View a summary of a workflow run"
---

<p>gh-run-view – View a summary of a workflow run</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh run view [&lt;run-id&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View a summary of a workflow run.</p>

<p>This command does not support authenticating via fine grained PATs as it is not currently possible to create a PAT with the <b>checks:read</b> permission.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--attempt</b> <b>&lt;uint&gt; (default 0)</b></dt> 
<dd>The attempt number of the workflow run  </dd> 
<dt><b>--exit-status</b></dt> 
<dd>Exit with non-zero status if run failed  </dd> 
<dt><b>-j</b>, <b>--job</b> <b>&lt;string&gt;</b></dt> 
<dd>View a specific job ID from a run  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>--log</b></dt> 
<dd>View full log for either a run or specific job  </dd> 
<dt><b>--log-failed</b></dt> 
<dd>View the log for any failed steps in a run or specific job  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show job steps  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open run in the browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Interactively select a run to view, optionally selecting a single job
$ gh run view
# View a specific run
$ gh run view 12345
# View a specific run with specific attempt number
$ gh run view 12345 --attempt 3
# View a specific job within a run
$ gh run view --job 456789
# View the full log for a specific job
$ gh run view --log --job 456789
# Exit non-zero if a run failed
$ gh run view 0451 --exit-status &amp;&amp; echo &quot;run pending or passed&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-run(1)</b></p>
