---
title: "gh-run-delete(1)"
name: "gh-run-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-run-delete/"
description: "gh-run-delete – Delete a workflow run"
---

<p>gh-run-delete – Delete a workflow run</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh run delete [&lt;run-id&gt;] [flags]</code></pre><h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Interactively select a run to delete
$ gh run delete
# Delete a specific run
$ gh run delete 12345
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-run(1)</b></p>
