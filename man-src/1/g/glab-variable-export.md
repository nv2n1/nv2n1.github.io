---
title: "glab-variable-export(1)"
name: "glab-variable-export"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-variable-export/"
description: "glab-variable-export – Export variables from a project or group."
---

<p>glab-variable-export – Export variables from a project or group.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab variable export [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Export variables from a project or group.</p>

 <h2>OPTIONS</h2>
<p><b>-F</b>, <b>--format</b>=&quot;json&quot; 	Format of output: json, export, env.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Select a group or subgroup. Ignored if a repository argument is set.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=100 	Number of items to list per page.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-s</b>, <b>--scope</b>=&quot;<i>&quot;</i> <i>	The environment_scope of the variables. Values: '</i>' (default), or specific environments.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab variable export
glab variable export --per-page 1000 --page 1
glab variable export --group gitlab-org
glab variable export --group gitlab-org --per-page 1000 --page 1
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-variable(1)</b></p>
