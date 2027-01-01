---
title: "git-annex-readpresentkey(1)"
name: "git-annex-readpresentkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-readpresentkey/"
description: "git-annex-readpresentkey – read records of where key is present"
---

<p>git-annex-readpresentkey – read records of where key is present</p> <h2>SYNOPSIS</h2>
<pre><code>git annex readpresentkey key uuid</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command reads git-annex's records about whether the specified key's content is present in the remote with the specified uuid.</p>
<p>It exits 0 if the key is recorded to be present and 1 if not.</p>
<p>Note that this does not do an active check to verify if the key is present. To do such a check, use git-annex-checkpresentkey(1)</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
