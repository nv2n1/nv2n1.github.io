---
title: "git-annex-groupwanted(1)"
name: "git-annex-groupwanted"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-groupwanted/"
description: "git-annex-groupwanted – get or set groupwanted expression"
---

<p>git-annex-groupwanted – get or set groupwanted expression</p> <h2>SYNOPSIS</h2>
<pre><code>git annex groupwanted groupname [expression]</code></pre><h2>DESCRIPTION</h2>
<p>Sets or displays the groupwanted expression. This will be used by repositories that are in the group, and that have their preferred content expression set to &quot;groupwanted&quot;.</p>
<p>For example, to configure a group named redundantarchive, and make repositories in the group want to contain 3 copies of every file:</p>
<p> <br/> git annex groupwanted redundantarchive &quot;not (copies=redundantarchive:3)&quot; <br/> for repo in foo bar baz; do <br/> git annex group $repo redundantarchive <br/> git annex wanted $repo groupwanted <br/> done</p>
<p>Note that there must be exactly one groupwanted expression configured amoung all the groups that a repository is in; if there's more than one, none of them will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-group(1)</p>
<p>git-annex-wanted(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
