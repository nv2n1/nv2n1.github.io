---
title: "glab-schedule-delete(1)"
name: "glab-schedule-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-schedule-delete/"
description: "glab-schedule-delete – Delete the schedule with the specified ID."
---

<p>glab-schedule-delete – Delete the schedule with the specified ID.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab schedule delete [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete the schedule with the specified ID.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab schedule delete 10
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-schedule(1)</b></p>
