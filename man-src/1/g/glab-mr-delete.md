---
title: "glab-mr-delete(1)"
name: "glab-mr-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-delete/"
description: "glab-mr-delete – Delete a merge request."
---

<p>glab-mr-delete – Delete a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr delete [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr delete 123
# Delete multiple merge requests by ID and branch name
$ glab mr delete 123 branch-name 789
# Delete merge requests !1, !2, !3, !4, !5
$ glab mr delete 1,2,branch-related-to-mr-3,4,5
$ glab mr del 123
$ glab mr delete branch
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
