---
title: "glab-mr-approve(1)"
name: "glab-mr-approve"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-approve/"
description: "glab-mr-approve – Approve merge requests."
---

<p>glab-mr-approve – Approve merge requests.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr approve { | } [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Approve merge requests.</p>

 <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--sha</b>=&quot;&quot; 	SHA, which must match the SHA of the HEAD commit of the merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr approve 235
$ glab mr approve 123 345
$ glab mr approve branch-1
$ glab mr approve branch-2 branch-3
# Finds open merge request from current branch and approves it
$ glab mr approve
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
