---
title: "glab-stack-save(1)"
name: "glab-stack-save"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-stack-save/"
description: "glab-stack-save – Save your progress within a stacked diff. (EXPERIMENTAL.)"
---

<p>glab-stack-save – Save your progress within a stacked diff. (EXPERIMENTAL.)</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab stack save [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Save your current progress with a diff on the stack.</p>

<p>This feature is experimental. It might be broken or removed without any prior notice. Read more about what experimental features mean at</p>
<p>⟨https://docs.gitlab.com/ee/policy/experiment-beta-support.html⟩</p>

<p>Use experimental features at your own risk.</p>

 <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Description of the change.</p>

<p><b>-m</b>, <b>--message</b>=&quot;&quot; 	Alias for the description flag.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab stack save added_file
glab stack save . -m &quot;added a function&quot;
glab stack save -m &quot;added a function&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-stack(1)</b></p>
