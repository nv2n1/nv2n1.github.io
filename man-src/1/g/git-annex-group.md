---
title: "git-annex-group(1)"
name: "git-annex-group"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-group/"
description: "git-annex-group – add a repository to a group"
---

<p>git-annex-group – add a repository to a group</p> <h2>SYNOPSIS</h2>
<pre><code>git annex group repository [groupname]</code></pre><h2>DESCRIPTION</h2>
<p>Adds a repository to a group, such as &quot;archive&quot; or &quot;transfer&quot;. The groupname must be a single word.</p>
<p>Omit the groupname to show the current groups that a repository is in.</p>
<p>There are some standard groups that have different default preferred content settings. See &lt;https://git-annex.branchable.com/preferred_content/standard_groups/&gt;</p>
<p>A repository can be in multiple groups at the same time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
 
 
<dd>Outputs a list of all groups that are used by at least one repository.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-ungroup(1)</p>
<p>git-annex-preferred-content(1)</p>
<p>git-annex-wanted(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
