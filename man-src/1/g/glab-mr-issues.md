---
title: "glab-mr-issues(1)"
name: "glab-mr-issues"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-issues/"
description: "glab-mr-issues – Get issues related to a particular merge request."
---

<p>glab-mr-issues – Get issues related to a particular merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr issues [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get issues related to a particular merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr issues 46
$ glab mr issues branch
# Use the checked-out branch
$ glab mr issues
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
