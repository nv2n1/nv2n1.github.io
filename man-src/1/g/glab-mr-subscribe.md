---
title: "glab-mr-subscribe(1)"
name: "glab-mr-subscribe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-subscribe/"
description: "glab-mr-subscribe – Subscribe to a merge request."
---

<p>glab-mr-subscribe – Subscribe to a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr subscribe [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Subscribe to a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr subscribe 123
$ glab mr sub 123
$ glab mr subscribe branch
# Subscribe to multiple merge requests
$ glab mr subscribe 123 branch
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
