---
title: "glab-label-delete(1)"
name: "glab-label-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-label-delete/"
description: "glab-label-delete – Delete labels for a repository or project."
---

<p>glab-label-delete – Delete labels for a repository or project.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab label delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete labels for a repository or project.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab label delete foo
glab label delete -R owner/repo foo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-label(1)</b></p>
