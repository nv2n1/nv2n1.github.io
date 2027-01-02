---
title: "glab-variable-delete(1)"
name: "glab-variable-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-variable-delete/"
description: "glab-variable-delete – Delete a variable for a project or group."
---

<p>glab-variable-delete – Delete a variable for a project or group.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab variable delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete a variable for a project or group.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Delete variable from a group.</p>

<p><b>-s</b>, <b>--scope</b>=&quot;<i>&quot;</i> <i>	The 'environment_scope' of the variable. Options: all (</i>), or specific environments.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab variable delete VAR_NAME
glab variable delete VAR_NAME --scope=prod
glab variable delete VARNAME -g mygroup
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-variable(1)</b></p>
