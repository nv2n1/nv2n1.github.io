---
title: "glab-issue-unsubscribe(1)"
name: "glab-issue-unsubscribe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-unsubscribe/"
description: "glab-issue-unsubscribe – Unsubscribe from an issue."
---

<p>glab-issue-unsubscribe – Unsubscribe from an issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue unsubscribe [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Unsubscribe from an issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue unsubscribe 123
glab issue unsub 123
glab issue unsubscribe https://gitlab.com/OWNER/REPO/-/issues/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>
