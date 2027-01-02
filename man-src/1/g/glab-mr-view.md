---
title: "glab-mr-view(1)"
name: "glab-mr-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-mr-view/"
description: "glab-mr-view – Display the title, body, and other information about a merge request."
---

<p>glab-mr-view – Display the title, body, and other information about a merge request.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab mr view { | } [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display the title, body, and other information about a merge request.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--comments</b>[=false] 	Show merge request comments and activities.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-p</b>, <b>--page</b>=0 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=20 	Number of items to list per page.</p>

<p><b>-s</b>, <b>--system-logs</b>[=false] 	Show system activities and logs.</p>

<p><b>-w</b>, <b>--web</b>[=false] 	Open merge request in a browser. Uses default browser or browser specified in BROWSER variable.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-mr(1)</b></p>
