---
title: "git-annex-lookupkey(1)"
name: "git-annex-lookupkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-lookupkey/"
description: "git-annex-lookupkey – looks up key used for file"
---

<p>git-annex-lookupkey – looks up key used for file</p> <h2>SYNOPSIS</h2>
<pre><code>git annex lookupkey [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command looks up the key used for a file in the index. The key is output to stdout. If there is no key (because the file is not present in the index, or is not a git-annex managed file), nothing is output, and it exits nonzero.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ref</b></dt> 
 
 
<dd>Rather than looking for the specified files in the index, interpet them as git refs. For example to find the key used for somefile in tag v1.0:</dd> 
 
<dd>git-annex lookupkey v1.0:somefile</dd> 
<dt><b>--batch</b></dt> 
<dd>Enable batch mode, in which a line containing the filename is read from stdin, the key is output to stdout (with a trailing newline), and repeat.</dd> 
 
<dd>Note that if there is no key corresponding to the file, an empty line is output to stdout instead.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
