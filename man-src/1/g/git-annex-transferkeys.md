---
title: "git-annex-transferkeys(1)"
name: "git-annex-transferkeys"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-transferkeys/"
description: "git-annex-transferkeys – transfers keys (deprecated)"
---

<p>git-annex-transferkeys – transfers keys (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>git annex transferkeys</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command is used to transfer data, by the assistant in git-annex version 8.20201127 and older. It is still included only to prevent breakage during upgrades.</p>
<p>It is a long-running process, which is fed instructions about the keys to transfer using an internal stdio protocol, which is intentionally not documented (as it may change at any time).</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
