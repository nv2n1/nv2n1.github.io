---
title: "git-annex-contentlocation(1)"
name: "git-annex-contentlocation"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-contentlocation/"
description: "git-annex-contentlocation – looks up content for a key"
---

<p>git-annex-contentlocation – looks up content for a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex contentlocation [key ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command looks up filename used to store the content of a key. The filename is output to stdout. If the key's content is not present in the local repository, nothing is output, and it exits nonzero.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
 
 
<dd>Enable batch mode, in which a line containing the key is read from stdin, the filename to its content is output to stdout (with a trailing newline), and repeat.</dd> 
 
<dd>Note that if a key's content is not present, an empty line is output to stdout instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
