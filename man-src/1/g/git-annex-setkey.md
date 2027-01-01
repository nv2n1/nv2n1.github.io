---
title: "git-annex-setkey(1)"
name: "git-annex-setkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-setkey/"
description: "git-annex-setkey – sets annexed content for a key"
---

<p>git-annex-setkey – sets annexed content for a key</p> <h2>SYNOPSIS</h2>
<pre><code>git annex setkey key file</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command makes the content of the specified key be set to the specified file. The file is moved into the annex.</p>
<p>It's generally a better idea to use git-annex-reinject(1) instead of this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-reinject(1)</p>
<p>git-annex-dropkey(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
