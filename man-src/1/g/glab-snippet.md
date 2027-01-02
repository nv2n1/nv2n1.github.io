---
title: "glab-snippet(1)"
name: "glab-snippet"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-snippet/"
description: "glab-snippet – Create, view and manage snippets."
---

<p>glab-snippet – Create, view and manage snippets.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab snippet [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create, view and manage snippets.</p>

 <h2>OPTIONS</h2>
<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab snippet create --title &quot;Title of the snippet&quot; --filename &quot;main.go&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b>, <b>glab-snippet-create(1)</b></p>
