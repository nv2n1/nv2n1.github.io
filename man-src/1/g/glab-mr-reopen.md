---
title: "glab-mr-reopen(1)"
name: "glab-mr-reopen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-reopen/"
description: "glab-mr-reopen – Reopen a merge request."
---

<p>glab-mr-reopen – Reopen a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr reopen [... | ...] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Reopen a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr reopen 123
$ glab mr reopen 123 456 789
$ glab mr reopen branch-1 branch-2
# Uses the checked-out branch
$ glab mr reopen
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
