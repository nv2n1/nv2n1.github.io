---
title: "semanage-user(8)"
name: "semanage-user"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-user/"
description: "semanage-user – SELinux Policy Management SELinux User mapping tool"
---

<p><b>semanage-user - SELinux Policy Management SELinux User mapping tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage user [-h] [-n] [-N] [-S STORE] [ --add ( -L LEVEL -R ROLES -r RANGE SEUSER -P PREFIX ) | --delete SEUSER | --deleteall | --extract | --list [-C] | --modify ( -L LEVEL -R ROLES -r RANGE SEUSER ) ]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage user</b> controls the mapping between an SELinux User and the roles and MLS/MCS levels.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-n, --noheading</i></dt> 
<dd>Do not print heading when listing the specified object type</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload policy after commit</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
<dt><i>-C, --locallist</i></dt> 
<dd>List local customizations</dd> 
<dt><i>-a, --add</i></dt> 
<dd>Add a record of the specified object type</dd> 
<dt><i>-d, --delete</i></dt> 
<dd>Delete a record of the specified object type</dd> 
<dt><i>-m, --modify</i></dt> 
<dd>Modify a record of the specified object type</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List records of the specified object type</dd> 
<dt><i>-E, --extract</i></dt> 
<dd>Extract customizable commands, for use within a transaction</dd> 
<dt><i>-D, --deleteall</i></dt> 
<dd>Remove all local customizations</dd> 
<dt><i>-L LEVEL, --level LEVEL</i></dt> 
<dd>Default SELinux Level for SELinux user, s0 Default. (MLS/MCS Systems only)</dd> 
<dt><i>-P PREFIX, --prefix PREFIX</i></dt> 
<dd>Prefix for a user to be added.</dd> 
<dt><i>-r RANGE, --range RANGE</i></dt> 
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0.</dd> 
<dt><i>-R [ROLES], --roles [ROLES]</i></dt> 
<dd>SELinux Roles. You must enclose multiple roles within quotes, separate by spaces. Or specify -R multiple times.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List SELinux users
# semanage user -l
Modify groups for staff_u user
# semanage user -m -R &quot;system_r unconfined_r staff_r&quot; staff_u
Assign user topsecret_u role staff_r and range s0-TopSecret
# semanage user -a -R &quot;staff_r&quot; -rs0-TopSecret topsecret_u
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-semanage-login/">semanage-login</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
