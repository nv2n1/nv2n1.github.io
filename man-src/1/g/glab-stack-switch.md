---
title: "glab-stack-switch(1)"
name: "glab-stack-switch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-stack-switch/"
description: "glab-stack-switch – Switch between stacks. (EXPERIMENTAL.)"
---

<p>glab-stack-switch – Switch between stacks. (EXPERIMENTAL.)</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab stack switch [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Switch between stacks to work on another stack created with &quot;glab stack create&quot;. To see the list of all stacks, check the <b>.git/stacked/</b> directory.</p>

<p>This feature is experimental. It might be broken or removed without any prior notice. Read more about what experimental features mean at</p>
<p>⟨https://docs.gitlab.com/ee/policy/experiment-beta-support.html⟩</p>

<p>Use experimental features at your own risk.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab stack switch &lt;stack-name&gt;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-stack(1)</b></p>
