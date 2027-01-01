---
title: "git-annex-reinit(1)"
name: "git-annex-reinit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-reinit/"
description: "git-annex-reinit – initialize repository, reusing old UUID"
---

<p>git-annex-reinit – initialize repository, reusing old UUID</p> <h2>SYNOPSIS</h2>
<pre><code>git annex reinit uuid|description</code></pre><h2>DESCRIPTION</h2>
<p>Normally, initializing a repository generates a new, unique identifier (UUID) for that repository. Occasionally it may be useful to reuse a UUID -- for example, if a repository got deleted, and you're setting it back up.</p>
<p>Use this with caution; it can be confusing to have two existing repositories with the same UUID.</p>
<p>Make sure you run <b>git annex fsck</b> after changing the UUID of a repository to make sure location tracking information is recorded correctly.</p>
<p>Like <b>git annex init</b>, this attempts to enable any special remotes that are configured with autoenable=true.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-init(1)</p>
<p>git-annex-fsck(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
