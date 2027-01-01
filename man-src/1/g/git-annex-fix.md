---
title: "git-annex-fix(1)"
name: "git-annex-fix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-fix/"
description: "git-annex-fix – fix up links to annexed content"
---

<p>git-annex-fix – fix up links to annexed content</p> <h2>SYNOPSIS</h2>
<pre><code>git annex fix [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Fixes up symlinks that have become broken to again point to annexed content.</p>
<p>This is useful to run manually when you have been moving the symlinks around, but is done automatically when committing a change with git too.</p>
<p>Also, adjusts unlocked files to be copies or hard links as configured by annex.thin.</p> <h2>OPTIONS</h2>
<dl> 
<dt>file matching options</dt> 
 
 
<dd>The git-annex-matching-options(1) can be used to specify files to fix.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-fsck(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
