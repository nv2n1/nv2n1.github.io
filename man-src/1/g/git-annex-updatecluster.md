---
title: "git-annex-updatecluster(1)"
name: "git-annex-updatecluster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-updatecluster/"
description: "git-annex-updatecluster – update records of cluster nodes"
---

<p>git-annex-updatecluster – update records of cluster nodes</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex updatecluster</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to record the nodes of a cluster in the git-annex branch, and set up proxying to the nodes. It should be run in the repository that will serve as a gateway to the cluster.</p>
<p>It looks at the git config <b>remote.name.annex-cluster-node</b> of each remote. When that is set to the name of a cluster that has been initialized with <b>git-annex initcluster</b>, the node will be recorded in the git-annex branch.</p>
<p>To remove a node from a cluster, unset <b>remote.name.annex-cluster-node</b> and run this command.</p>
<p>To add additional gateways to a cluster, after running this command, use git-annex-extendcluster.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</dt> 
 
<dt>git-annex-initcluster(1)</dt> 
 
<dt>git-annex-extendcluster(1)</dt> 
 
<dt>git-annex-updateproxy(1)</dt> 
 
<dt>&lt;https://git-annex.branchable.com/tips/clusters/&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
