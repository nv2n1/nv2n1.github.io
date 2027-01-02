---
title: "glab-label-list(1)"
name: "glab-label-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-label-list/"
description: "glab-label-list – List labels in the repository."
---

<p>glab-label-list – List labels in the repository.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab label list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List labels in the repository.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	List labels for a group.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre>glab label list
glab label ls
glab label list -R owner/repository
glab label list -g mygroup
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-label(1)</b></p>
