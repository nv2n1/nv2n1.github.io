---
title: "glab-variable-list(1)"
name: "glab-variable-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-variable-list/"
description: "glab-variable-list – List variables for a project or group."
---

<p>glab-variable-list – List variables for a project or group.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab variable list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List variables for a project or group.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Select a group or subgroup. Ignored if a repository argument is set.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab variable list
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-variable(1)</b></p>
