---
title: "glab-incident-reopen(1)"
name: "glab-incident-reopen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-incident-reopen/"
description: "glab-incident-reopen – Reopen a resolved incident."
---

<p>glab-incident-reopen – Reopen a resolved incident.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab incident reopen [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Reopen a resolved incident.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab incident reopen 123
glab incident open 123
glab incident reopen https://gitlab.com/NAMESPACE/REPO/-/issues/incident/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-incident(1)</b></p>
