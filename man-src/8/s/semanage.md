---
title: "semanage(8)"
name: "semanage"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage/"
description: "semanage – SELinux Policy Management tool"
---

<p>semanage – SELinux Policy Management tool</p>
 <h2>SYNOPSIS</h2>
<p>semanage {import,export,login,user,port,interface,module,node,fcontext,boolean,permissive,dontaudit,ibpkey,ibendport} ... positional arguments:</p><p>import Import local customizations</p><p>export Output local customizations</p><p>login Manage login mappings between linux users and SELinux confined users</p><pre><code>user Manage SELinux confined users (Roles and levels for an SELinux user)</code></pre><p>port Manage network port type definitions</p><p>interface Manage network interface type definitions</p><p>module Manage SELinux policy modules</p><p>node Manage network node type definitions</p><p>fcontext Manage file context mapping definitions</p><p>boolean Manage booleans to selectively enable functionality</p><p>permissive Manage process type enforcement mode</p><p>dontaudit Disable/Enable dontaudit rules in policy</p><p>ibpkey Manage infiniband pkey type definitions</p><p>ibendport Manage infiniband end port type definitions</p><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. This includes the mapping from Linux usernames to SELinux user identities (which controls the initial security context assigned to Linux users when they login and bounds their authorized role set) as well as security context mappings for various kinds of objects, such as network ports, interfaces, infiniband pkeys and endports, and nodes (hosts) as well as the file context mapping. Note that the semanage login command deals with the mapping from Linux usernames (logins) to SELinux user identities, while the semanage user command deals with the mapping from SELinux user identities to authorized role sets. In most cases, only the former mapping needs to be adjusted by the administrator; the latter is principally defined by the base policy and usually does not require modification.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>List help information  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage-boolean/">semanage-boolean</a></b>(8), <b><a href="/docs/linux/man/8-semanage-dontaudit/">semanage-dontaudit</a></b>(8), <b><a href="/docs/linux/man/8-semanage-export/">semanage-export</a></b>(8), <b><a href="/docs/linux/man/8-semanage-fcontext/">semanage-fcontext</a></b>(8), <b><a href="/docs/linux/man/8-semanage-import/">semanage-import</a></b>(8), <b><a href="/docs/linux/man/8-semanage-interface/">semanage-interface</a></b>(8), <b><a href="/docs/linux/man/8-semanage-login/">semanage-login</a></b>(8), <b><a href="/docs/linux/man/8-semanage-module/">semanage-module</a></b>(8), <b><a href="/docs/linux/man/8-semanage-node/">semanage-node</a></b>(8), <b><a href="/docs/linux/man/8-semanage-permissive/">semanage-permissive</a></b>(8), <b><a href="/docs/linux/man/8-semanage-port/">semanage-port</a></b>(8), <b><a href="/docs/linux/man/8-semanage-user/">semanage-user</a></b>(8) <b>semanage-ibkey</b>(8), <b>semanage-ibendport</b>(8),</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt; <br/> and Russell Coker &lt;rcoker@redhat.com&gt;. <br/> Examples by Thomas Bleher &lt;ThomasBleher@gmx.de&gt;. usage: semanage [-h]</p>
