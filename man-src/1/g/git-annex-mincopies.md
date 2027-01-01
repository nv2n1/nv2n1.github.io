---
title: "git-annex-mincopies(1)"
name: "git-annex-mincopies"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-mincopies/"
description: "git-annex-mincopies – configure minimum number of copies"
---

<p>git-annex-mincopies – configure minimum number of copies</p> <h2>SYNOPSIS</h2>
<pre><code>git annex mincopies N</code></pre><h2>DESCRIPTION</h2>
<p>Tells git-annex how many copies it is required to preserve of files, over all repositories. The default is 1.</p>
<p>Run without a number to get the current value.</p>
<p>This configuration is stored in the git-annex branch, so it will be seen by all clones of the repository. It can be overridden on a per-file basis by the annex.mincopies setting in .gitattributes files, or can be overridden temporarily with the --mincopies option.</p>
<p>This supplements the git-annex-numcopies(1) setting. In unusual situations, involving special remotes that do not support locking, and concurrent drops of the same content from multiple repositories, git-annex may violate the numcopies setting. In these unusual situations, git-annex ensures that the number of copies never goes below mincopies.</p>
<p>It is a good idea to not only rely on only setting mincopies. Set numcopies as well, to a larger number, and keep mincopies at the bare minimum you're comfortable with. Setting mincopies to a large number, rather than setting numcopies will in some cases prevent droping content in entirely safe situations.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) git-annex-numcopies(1) git-annex-config(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
