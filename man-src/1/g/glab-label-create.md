---
title: "glab-label-create(1)"
name: "glab-label-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-label-create/"
description: "glab-label-create – Create labels for a repository or project."
---

<p>glab-label-create – Create labels for a repository or project.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab label create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create labels for a repository or project.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--color</b>=&quot;#428BCA&quot; 	Color of the label, in plain or HEX code.</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Label description.</p>

<p><b>-n</b>, <b>--name</b>=&quot;&quot; 	Name of the label.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab label create
glab label new
glab label create -R owner/repo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-label(1)</b></p>
