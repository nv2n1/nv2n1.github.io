---
title: "glab-mr-unsubscribe(1)"
name: "glab-mr-unsubscribe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-unsubscribe/"
description: "glab-mr-unsubscribe – Unsubscribe from a merge request."
---

<p>glab-mr-unsubscribe – Unsubscribe from a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr unsubscribe [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Unsubscribe from a merge request.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab mr unsubscribe 123
$ glab mr unsub 123
$ glab mr unsubscribe branch
# Unsubscribe from multiple merge requests
$ glab mr unsubscribe 123 branch
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
