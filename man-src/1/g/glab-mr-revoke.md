---
title: "glab-mr-revoke(1)"
name: "glab-mr-revoke"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-revoke/"
description: "glab-mr-revoke – Revoke approval on a merge request."
---

<p>glab-mr-revoke – Revoke approval on a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr revoke [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Revoke approval on a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr revoke 123
$ glab mr unapprove 123
$ glab mr revoke branch
# Uses the checked-out branch
$ glab mr revoke
$ glab mr revoke 123 branch 456
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
