---
title: "glab-repo-transfer(1)"
name: "glab-repo-transfer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-transfer/"
description: "glab-repo-transfer – Transfer a repository to a new namespace."
---

<p>glab-repo-transfer – Transfer a repository to a new namespace.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo transfer [repo] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Transfer a repository to a new namespace.</p>

 <h2>OPTIONS</h2>
<p><b>-t</b>, <b>--target-namespace</b>=&quot;&quot; 	The namespace where your project should be transferred to.</p>

<p><b>-y</b>, <b>--yes</b>[=false] 	Warning: Skip confirmation prompt and force transfer operation. Transfer cannot be undone.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab repo transfer profclems/glab --target-namespace notprofclems
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
