---
title: "semanage-permissive(8)"
name: "semanage-permissive"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-permissive/"
description: "semanage-permissive – SELinux Policy Management permissive mapping tool"
---

<p><b>semanage-permissive - SELinux Policy Management permissive mapping tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage permissive [-h] [-n] [-N] [-S STORE] (--add TYPE | --delete TYPE | --deleteall | --extract | --list)</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage permissive</b> adds or removes a SELinux Policy permissive module. Please note that this command can make any domain permissive, but can only remove the permissive property from domains where it was added by semanage permissive (&quot;semanage permissive -d&quot; can only be used on types listed as &quot;Customized Permissive Types&quot; by &quot;semanage permissive -l&quot;).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-a, --add</i></dt> 
<dd>Add a record of the specified object type</dd> 
<dt><i>-d, --delete</i></dt> 
<dd>Delete a record of the specified object type</dd> 
<dt><i>-D, --deleteall</i></dt> 
<dd>Remove all local customizations of permissive domains</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List records of the specified object type</dd> 
<dt><i>-E, --extract</i></dt> 
<dd>Extract customizable commands, for use within a transaction</dd> 
<dt><i>-n, --noheading</i></dt> 
<dd>Do not print heading when listing the specified object type</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload the policy after commit</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List all permissive domains (&quot;Builtin Permissive Types&quot; where set by the system policy, or a custom policy module)
# semanage permissive -l
Make httpd_t (Web Server) a permissive domain
# semanage permissive -a httpd_t
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
