---
title: "glab-issue-close(1)"
name: "glab-issue-close"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-issue-close/"
description: "glab-issue-close – Close an issue."
---

<p>glab-issue-close – Close an issue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab issue close [ | ] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Close an issue.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab issue close 123
glab issue close https://gitlab.com/NAMESPACE/REPO/-/issues/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-issue(1)</b></p>
