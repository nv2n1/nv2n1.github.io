---
title: "git-annex-extendcluster(1)"
name: "git-annex-extendcluster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-extendcluster/"
description: "git-annex-extendcluster – add an additional gateway to a cluster"
---

<p>git-annex-extendcluster – add an additional gateway to a cluster</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex extendcluster gateway clustername</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to configure a repository to serve as an additional gateway to a cluster. It is run in that repository.</p>
<p>The repository this command is run in should have a remote that is a gateway to the cluster. The <b>gateway</b> parameter is the name of that remote. The <b>clustername</b> parameter is the name of the cluster.</p>
<p>The next step after running this command is to configure any additional cluster nodes that this gateway serves to the cluster, then run git-annex-updatecluster. See the documentation of that command for details about configuring nodes.</p>
<p>After running this command in the new gateway repository, it typically also needs to be run in the other gateway repositories as well, after adding the new gateway repository as a remote.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</dt> 
 
<dt>git-annex-initcluster(1)</dt> 
 
<dt>git-annex-updatecluster(1)</dt> 
 
<dt>git-annex-updateproxy(1)</dt> 
 
<dt>&lt;https://git-annex.branchable.com/tips/clusters/&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
