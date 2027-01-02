---
title: "glab-issue-subscribe(1)"
name: "glab-issue-subscribe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-subscribe/"
description: "glab-issue-subscribe – Subscribe to an issue."
---

<p>glab-issue-subscribe – Subscribe to an issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue subscribe [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Subscribe to an issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue subscribe 123
glab issue sub 123
glab issue subscribe https://gitlab.com/OWNER/REPO/-/issues/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>
