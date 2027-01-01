---
title: "git-annex-vicfg(1)"
name: "git-annex-vicfg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-vicfg/"
description: "git-annex-vicfg – edit configuration in git-annex branch"
---

<p>git-annex-vicfg – edit configuration in git-annex branch</p> <h2>SYNOPSIS</h2>
<pre><code>git annex vicfg</code></pre><h2>DESCRIPTION</h2>
<p>Opens EDITOR on a temp file containing all of git-annex's configuration settings that are stored in the git-annex branch, and when it exits, stores any changes made back to the git-annex branch.</p>
<p>Unlike git config settings, these configuration settings can be seen by all clones of the repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p><a href="/docs/linux/man/1-git-config/">git-config</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
