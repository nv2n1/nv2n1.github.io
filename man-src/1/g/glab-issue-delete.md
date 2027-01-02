---
title: "glab-issue-delete(1)"
name: "glab-issue-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-delete/"
description: "glab-issue-delete – Delete an issue."
---

<p>glab-issue-delete – Delete an issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete an issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue delete 123
glab issue del 123
glab issue delete https://gitlab.com/profclems/glab/-/issues/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>
