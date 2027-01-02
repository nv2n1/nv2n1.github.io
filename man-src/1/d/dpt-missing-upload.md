---
title: "dpt-missing-upload(1)"
name: "dpt-missing-upload"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-missing-upload/"
description: "dpt-missing-upload – incorporate package uploads not done from Git"
---

<p>dpt-missing-upload – incorporate package uploads not done from Git</p> <h2>SYNOPSIS</h2>
<pre><code>dpt missing-upload [-i] BASETAG NEWVERSION</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt missing-upload</b> incorporates uploads of a package which are not yet in the Git repo, e.g. NMUs.</p>
<p>To be run in the root directory of the source package's Git repo, and with the target branch checked out.</p> <h2>OPTIONS</h2>
<p>Options must come before parameters.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Run interactively, e.g. call &quot;git merge&quot; with <i>--no-commit</i>, so the commit can be amended. Useful if the imported upload adds/removes files. <p>Interactive mode is also enabled if a <i>.gitignore</i> file is found.</p> </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>BASETAG</dt> 
<dd>The Git tag representing the package version before the one to be imported. Required.</dd> 
<dt>NEWVERSION</dt> 
<dd>The package version to be downloaded and imported. Required.</dd>
</dl> <h2>NOTES</h2>
<ul> <li>To make merging Debian tags as painless as possible, <b><a href="/docs/linux/man/1-dpkg-mergechangelogs/">dpkg-mergechangelogs</a></b>(1) is helpful.</li> <li>For downloading the source package, &quot;deb-src&quot; entries are required in the <i>sources.list</i>.</li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright: 2020-2024, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>License: Artistic | GPL-1+</p>
