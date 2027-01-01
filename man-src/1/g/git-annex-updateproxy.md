---
title: "git-annex-updateproxy(1)"
name: "git-annex-updateproxy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-updateproxy/"
description: "git-annex-updateproxy – update records with proxy configuration"
---

<p>git-annex-updateproxy – update records with proxy configuration</p> <h2>SYNOPSIS</h2>
<pre><code>git annex updateproxy</code></pre><h2>DESCRIPTION</h2>
<p>A git-annex repository can act as a proxy for its remotes. That allows annexed content to be stored and removed from the proxy's remotes, by repositories that do not have a direct connection to the remotes.</p>
<p>By default, no proxying is done. To configure the local repository to act as a proxy for its remote named &quot;foo&quot;, run <b>git config remote.foo.annex-proxy</b> true.</p>
<p>After setting or unsetting <b>remote.&lt;name&gt;.annex-proxy</b> git configurations, run <b>git-annex updateproxy</b> to record the proxy configuration in the git-annex branch. That tells other repositories about the proxy configuration.</p>
<p>Suppose, for example, that remote &quot;work&quot; has had this command run in it. Then after pulling from &quot;work&quot;, git-annex will know about an additional remote, &quot;work-foo&quot;. That remote will be accessed using &quot;work&quot; as a proxy.</p>
<p>Proxies can only be accessed via ssh or by an annex+http url.</p>
<p>To set up proxying to a special remote that is configured with exporttree=yes, its necessary for it to also be configured with annexobjects=yes. And, &quot;remote.&lt;name&gt;.annex-tracking-branch&quot; needs to be configured to the branch that will be exported to the special remote. When that branch is pushed to the proxy, it will update the tree exported to the special remote. When files are copied to the remote via the proxy, it will also update the exported tree.</p>
<p>Note that proxying for a special remote can temporarily use disk space in the repository, to temporarily hold the content of annexed files.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</dt> 
 
<dt>git-annex-updatecluster(1)</dt> 
 
<dt>git-annex-export(1)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
