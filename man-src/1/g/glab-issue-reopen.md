---
title: "glab-issue-reopen(1)"
name: "glab-issue-reopen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-reopen/"
description: "glab-issue-reopen – Reopen a closed issue."
---

<p>glab-issue-reopen – Reopen a closed issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue reopen [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Reopen a closed issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue reopen 123
glab issue open 123
glab issue reopen https://gitlab.com/NAMESPACE/REPO/-/issues/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>
