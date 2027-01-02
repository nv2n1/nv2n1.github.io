---
title: "glab-repo-search(1)"
name: "glab-repo-search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-search/"
description: "glab-repo-search – Search for GitLab repositories and projects by name."
---

<p>glab-repo-search – Search for GitLab repositories and projects by name.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo search [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search for GitLab repositories and projects by name.</p>

 <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=20 	Number of items to list per page.</p>

<p><b>-s</b>, <b>--search</b>=&quot;&quot; 	A string contained in the project name.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab project search -s &quot;title&quot;
glab repo search -s &quot;title&quot;
glab project find -s &quot;title&quot;
glab project lookup -s &quot;title&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
