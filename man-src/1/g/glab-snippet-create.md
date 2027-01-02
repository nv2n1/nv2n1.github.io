---
title: "glab-snippet-create(1)"
name: "glab-snippet-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-snippet-create/"
description: "glab-snippet-create – Create a new snippet."
---

<p>glab-snippet-create – Create a new snippet.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab snippet create [flags] -t glab snippet create [flags] -t -f # reads from stdin</code></pre><h2>DESCRIPTION</h2>
<p>Create a new snippet.</p>

 <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Description of the snippet.</p>

<p><b>-f</b>, <b>--filename</b>=&quot;&quot; 	Filename of the snippet in GitLab.</p>

<p><b>-p</b>, <b>--personal</b>[=false] 	Create a personal snippet.</p>

<p><b>-t</b>, <b>--title</b>=&quot;&quot; 	(required) Title of the snippet.</p>

<p><b>-v</b>, <b>--visibility</b>=&quot;private&quot; 	Limit by visibility: 'public', 'internal', or 'private'</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab snippet create script.py --title &quot;Title of the snippet&quot;
echo &quot;package main&quot; | glab snippet new --title &quot;Title of the snippet&quot; --filename &quot;main.go&quot;
glab snippet create -t Title -f &quot;different.go&quot; -d Description main.go
glab snippet create -t Title -f &quot;different.go&quot; -d Description --filename different.go main.go
glab snippet create --personal --title &quot;Personal snippet&quot; script.py
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-snippet(1)</b></p>
