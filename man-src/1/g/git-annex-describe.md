---
title: "git-annex-describe(1)"
name: "git-annex-describe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-describe/"
description: "git-annex-describe – change description of a repository"
---

<p>git-annex-describe – change description of a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex describe repository description</code></pre><h2>DESCRIPTION</h2>
<p>Changes the description of a repository.</p>
<p>The repository to describe can be specified by git remote name or by uuid. To change the description of the current repository, use &quot;here&quot;.</p>
<p>Repository descriptions are displayed by git-annex in various places. They are most useful when git-annex knows about a repository, but there is no git remote corresponding to it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--json</b></dt> 
 
 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-init(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
