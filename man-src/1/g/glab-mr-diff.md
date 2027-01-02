---
title: "glab-mr-diff(1)"
name: "glab-mr-diff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-diff/"
description: "glab-mr-diff – View changes in a merge request."
---

<p>glab-mr-diff – View changes in a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr diff [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View changes in a merge request.</p>

 <h2>OPTIONS</h2>
<p><b>--color</b>=&quot;auto&quot; 	Use color in diff output: always, never, auto.</p>

<p><b>--raw</b>[=false] 	Use raw diff format that can be piped to commands</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr diff 123
$ glab mr diff branch
# Get merge request from current branch
$ glab mr diff
$ glab mr diff 123 --color=never
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
