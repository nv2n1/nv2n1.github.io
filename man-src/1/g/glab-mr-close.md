---
title: "glab-mr-close(1)"
name: "glab-mr-close"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-close/"
description: "glab-mr-close – Close a merge request."
---

<p>glab-mr-close – Close a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr close [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Close a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr close 1
# Close multiple merge requests at once
$ glab mr close 1 2 3 4
# Use the checked-out branch
$ glab mr close
$ glab mr close branch
$ glab mr close username:branch
$ glab mr close branch -R another/repo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
