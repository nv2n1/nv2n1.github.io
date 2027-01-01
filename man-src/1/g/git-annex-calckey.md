---
title: "git-annex-calckey(1)"
name: "git-annex-calckey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-calckey/"
description: "git-annex-calckey – calculate key for a file"
---

<p>git-annex-calckey – calculate key for a file</p> <h2>SYNOPSIS</h2>
<pre><code>git annex calckey [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command calculates the key that would be used to refer to a file. The file is not added to the annex by this command. The key is output to stdout.</p>
<p>The backend used is the one from the annex.backend configuration setting, which can be overridden by the --backend option. For example, to force use of the SHA1 backend:</p>
<p> <br/> git annex calckey --backend=SHA1 file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--backend=name</b></dt> 
 
 
<dd>Specifies which key-value backend to use.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enable batch mode, in which a line containing the filename is read from stdin, the key is output to stdout (with a trailing newline), and repeat.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
