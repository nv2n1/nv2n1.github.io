---
title: "glab-variable-set(1)"
name: "glab-variable-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-variable-set/"
description: "glab-variable-set – Create a new variable for a project or group."
---

<p>glab-variable-set – Create a new variable for a project or group.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab variable set [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new variable for a project or group.</p>

 <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Set description of a variable.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Set variable for a group.</p>

<p><b>-m</b>, <b>--masked</b>[=false] 	Whether the variable is masked.</p>

<p><b>-p</b>, <b>--protected</b>[=false] 	Whether the variable is protected.</p>

<p><b>-r</b>, <b>--raw</b>[=false] 	Whether the variable is treated as a raw string.</p>

<p><b>-s</b>, <b>--scope</b>=&quot;<i>&quot;</i> <i>	The environment_scope of the variable. Values: all (</i>), or specific environments.</p>

<p><b>-t</b>, <b>--type</b>=&quot;env_var&quot; 	The type of a variable: env_var, file.</p>

<p><b>-v</b>, <b>--value</b>=&quot;&quot; 	The value of a variable.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab variable set WITH_ARG &quot;some value&quot;
glab variable set WITH_DESC &quot;some value&quot; --description &quot;some description&quot;
glab variable set FROM_FLAG -v &quot;some value&quot;
glab variable set FROM_ENV_WITH_ARG &quot;${ENV_VAR}&quot;
glab variable set FROM_ENV_WITH_FLAG -v&quot;${ENV_VAR}&quot;
glab variable set FROM_FILE &lt; secret.txt
cat file.txt | glab variable set SERVER_TOKEN
cat token.txt | glab variable set GROUP_TOKEN -g mygroup --scope=prod
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-variable(1)</b></p>
