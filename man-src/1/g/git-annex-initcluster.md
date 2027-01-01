---
title: "git-annex-initcluster(1)"
name: "git-annex-initcluster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-initcluster/"
description: "git-annex-initcluster – initialize a new cluster"
---

<p>git-annex-initcluster – initialize a new cluster</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex initcluster name [description]</code></pre><h2>DESCRIPTION</h2>
<p>This command initializes a new cluster with the specified name. If no description is provided, one will be set automatically.</p>
<p>This command should be run in the repository that will serve as the gateway to the cluster.</p>
<p>The next step after running this command is to configure the cluster nodes, then run git-annex-updatecluster. See the documentation of that command for details about configuring nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</dt> 
 
<dt>git-annex-updatecluster(1)</dt> 
 
<dt>git-annex-extendcluster(1)</dt> 
 
<dt>git-annex-preferred-content(1)</dt> 
 
<dt>git-annex-updateproxy(1)</dt> 
 
<dt>&lt;https://git-annex.branchable.com/tips/clusters/&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
