---
title: "git-annex-whereused(1)"
name: "git-annex-whereused"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-whereused/"
description: "git-annex-whereused – find what files use or used a key"
---

<p>git-annex-whereused – find what files use or used a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex whereused --key=keyname|--unused</code></pre><h2>DESCRIPTION</h2>
<p>Finds what files use or used a key.</p>
<p>For each file in the working tree that uses a key, this outputs one line, starting with the key, then a space, and then the name of the file. When multiple files use the same key, they will all be listed. When nothing is found that uses the key, there will be no output.</p>
<p>The default is to find only files in the current working tree that use a key. The <b>--historical</b> option makes it also find past versions of files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--key=keyname</b></dt> 
 
 
<dd>Operate on this key.</dd> 
<dt><b>--unused</b></dt> 
<dd>Operate on keys found by last run of git-annex unused.</dd> 
 
<dd>Usually these keys won't be used by any files in the current working tree, or any tags or branches. Combining this option with <b>--historical</b> will find past uses of the keys.</dd> 
<dt><b>--historical</b></dt> 
<dd>When no files in the current working tree use a key, this causes more work to be done, looking at past versions of the current branch, other branches, tags, and the reflog, to find somewhere that the key was used. It stops after finding one use of the key, and outputs a git rev that refers to where it was used, eg &quot;HEAD@{40}:somefile&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unused(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
