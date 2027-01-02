---
title: "glab-repo-mirror(1)"
name: "glab-repo-mirror"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-mirror/"
description: "glab-repo-mirror – Mirror a project or repository to the specified location, using pull or push methods."
---

<p>glab-repo-mirror – Mirror a project or repository to the specified location, using pull or push methods.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo mirror [ID | URL | PATH] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Mirror a project or repository to the specified location, using pull or push methods.</p>

 <h2>OPTIONS</h2>
<p><b>--allow-divergence</b>[=false] 	Determines if divergent refs are skipped.</p>

<p><b>--direction</b>=&quot;pull&quot; 	Mirror direction. Options: pull, push.</p>

<p><b>--enabled</b>[=true] 	Determines if the mirror is enabled.</p>

<p><b>--protected-branches-only</b>[=false] 	Determines if only protected branches are mirrored.</p>

<p><b>--url</b>=&quot;&quot; 	The target URL to which the repository is mirrored.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
