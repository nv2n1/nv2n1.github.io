---
title: "glab-repo-fork(1)"
name: "glab-repo-fork"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-fork/"
description: "glab-repo-fork – Fork a GitLab repository."
---

<p>glab-repo-fork – Fork a GitLab repository.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo fork [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Fork a GitLab repository.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--clone</b>[=false] 	Clone the fork. Options: true, false.</p>

<p><b>-n</b>, <b>--name</b>=&quot;&quot; 	The name assigned to the new project after forking.</p>

<p><b>-p</b>, <b>--path</b>=&quot;&quot; 	The path assigned to the new project after forking.</p>

<p><b>--remote</b>[=false] 	Add a remote for the fork. Options: true, false.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab repo fork
glab repo fork namespace/repo
glab repo fork namespace/repo --clone
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
