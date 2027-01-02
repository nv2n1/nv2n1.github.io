---
title: "glab-incident-view(1)"
name: "glab-incident-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-incident-view/"
description: "glab-incident-view – Display the title, body, and other information about an incident."
---

<p>glab-incident-view – Display the title, body, and other information about an incident.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab incident view [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display the title, body, and other information about an incident.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--comments</b>[=false] 	Show incident comments and activities.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=20 	Number of items to list per page.</p>

<p><b>-s</b>, <b>--system-logs</b>[=false] 	Show system activities and logs.</p>

<p><b>-w</b>, <b>--web</b>[=false] 	Open incident in a browser. Uses the default browser, or the browser specified in the $BROWSER variable.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab incident view 123
glab incident show 123
glab incident view --web 123
glab incident view --comments 123
glab incident view https://gitlab.com/NAMESPACE/REPO/-/issues/incident/123
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-incident(1)</b></p>
