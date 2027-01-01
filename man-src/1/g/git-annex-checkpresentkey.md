---
title: "git-annex-checkpresentkey(1)"
name: "git-annex-checkpresentkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-checkpresentkey/"
description: "git-annex-checkpresentkey – check if key is present in remote"
---

<p>git-annex-checkpresentkey – check if key is present in remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex checkpresentkey key [remote]</code></pre><h2>DESCRIPTION</h2>
<p>This plumbing-level command verifies if the specified key's content is present in the specified remote.</p>
<p>When no remote is specified, it verifies if the key's content is present in any accessible remotes.</p>
<p>Exits 0 if the content is verified present in the remote, or 1 if it is verified to not be present in the remote. If there is a problem, the special exit code 100 is used, and an error message is output to stderr.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--batch</b></dt> 
 
 
<dd>Enables batch mode. In this mode, the <b>key</b> is not specified at the command line, but the <b>remote</b> may still be. Lines containing keys are read from stdin, and a line is output with &quot;1&quot; if the key is verified to be present, and &quot;0&quot; otherwise.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
