---
title: "git-annex-numcopies(1)"
name: "git-annex-numcopies"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-numcopies/"
description: "git-annex-numcopies – configure desired number of copies"
---

<p>git-annex-numcopies – configure desired number of copies</p> <h2>SYNOPSIS</h2>
<pre><code>git annex numcopies N</code></pre><h2>DESCRIPTION</h2>
<p>Tells git-annex how many copies it should preserve of files, over all repositories. The default is 1.</p>
<p>Run without a number to get the current value.</p>
<p>This configuration is stored in the git-annex branch, so it will be seen by all clones of the repository. It can be overridden on a per-file basis by the annex.numcopies setting in .gitattributes files, or can be overridden temporarily with the --numcopies option.</p>
<p>When git-annex is asked to drop a file, it first verifies that the number of copies can be satisfied among all the other repositories that have a copy of the file.</p>
<p>In unusual situations, involving special remotes that do not support locking, and concurrent drops of the same content from multiple repositories, git-annex may violate the numcopies setting. It still guarantees at least 1 copy is preserved. This can be configured by using git-annex-mincopies(1)</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) git-annex-mincopies(1) git-annex-config(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
