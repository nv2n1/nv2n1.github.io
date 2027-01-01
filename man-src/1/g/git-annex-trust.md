---
title: "git-annex-trust(1)"
name: "git-annex-trust"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-trust/"
description: "git-annex-trust – trust a repository"
---

<p>git-annex-trust – trust a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex trust [repository ...]</code></pre><h2>DESCRIPTION</h2>
<p>Records that a repository is trusted to not unexpectedly lose content. Use with care.</p>
<p>Repositories can be specified using their remote name, their description, or their UUID. To trust the current repository, use &quot;here&quot;.</p>
<p>Before trusting a repository, consider this scenario. Repository A is trusted and B is not; both contain the same content. <b>git-annex drop</b> is run on repository A, which checks that B still contains the content, and so the drop proceeds. Then <b>git-annex drop</b> is run on repository B, which trusts A to still contain the content, so the drop succeeds. Now the content has been lost.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-semitrust(1)</p>
<p>git-annex-untrust(1)</p>
<p>git-annex-dead(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
