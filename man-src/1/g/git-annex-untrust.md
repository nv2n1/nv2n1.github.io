---
title: "git-annex-untrust(1)"
name: "git-annex-untrust"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-untrust/"
description: "git-annex-untrust – do not trust a repository"
---

<p>git-annex-untrust – do not trust a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex untrust [repository ...]</code></pre><h2>DESCRIPTION</h2>
<p>Records that a repository is not trusted and could lose content at any time.</p>
<p>Repositories can be specified using their remote name, their description, or their UUID. To untrust the current repository, use &quot;here&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-trust(1)</p>
<p>git-annex-semitrust(1)</p>
<p>git-annex-dead(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
