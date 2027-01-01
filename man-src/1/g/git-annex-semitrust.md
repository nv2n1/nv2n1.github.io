---
title: "git-annex-semitrust(1)"
name: "git-annex-semitrust"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-semitrust/"
description: "git-annex-semitrust – return repository to default trust level"
---

<p>git-annex-semitrust – return repository to default trust level</p> <h2>SYNOPSIS</h2>
<pre><code>git annex semitrust [repository ...]</code></pre><h2>DESCRIPTION</h2>
<p>Returns a repository to the default semi trusted state.</p>
<p>Repositories can be specified using their remote name, their description, or their UUID. For the current repository, use &quot;here&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-trust(1)</p>
<p>git-annex-untrust(1)</p>
<p>git-annex-dead(1)</p>
<p>git-annex-expire(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
