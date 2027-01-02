---
title: "stg-cvs(1)"
name: "stg-cvs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-cvs/"
description: "stg-cvs – manage a mixed CVS/StGit working copy"
---

<p>stg-cvs – manage a mixed CVS/StGit working copy</p> <h2>SYNOPSIS</h2>
<pre><code>stg-cvs command</code></pre><h2>DESCRIPTION</h2>
<p><b>stg-cvs</b> is a helper script to synchronize a CVS mirror branch with an StGit stack and to commit StGit patches back to CVS. It does not try to reconstruct patchsets; CVS changes are imported as a single &quot;jumbo&quot; commit onto the mirror branch.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>fetch</b></dt> 
<dd>Record changes from CVS into the git index.</dd> 
<dt><b>pull</b></dt> 
<dd>Fetch CVS changes and rebase the StGit stack on top of the updated mirror.</dd> 
<dt><b>commit</b></dt> 
<dd>Commit the topmost StGit patch to CVS.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stg/">stg</a></b>(1), <b><a href="/docs/linux/man/1-cvs/">cvs</a></b>(1)</p>
