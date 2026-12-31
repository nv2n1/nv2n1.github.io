---
title: "semanage-login(8)"
name: "semanage-login"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-login/"
description: "semanage-login – SELinux Policy Management linux user to SELinux User mapping tool"
---

<p><b>semanage-login - SELinux Policy Management linux user to SELinux User mapping tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage login [-h] [-n] [-N] [-S STORE] [ --add -s SEUSER -r RANGE LOGIN | --delete LOGIN | --deleteall | --extract | --list [-C] | --modify -s SEUSER -r RANGE LOGIN ]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage login</b> controls the mapping between a Linux User and the SELinux User. It can be used to turn on confined users. For example you could define that a particular user or group of users will login to a system as the user_u user. Prefix the group name with a '%' sign to indicate a group name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-n, --noheading</i></dt> 
<dd>Do not print heading when listing the specified object type</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload policy after commit</dd> 
<dt><i>-C, --locallist</i></dt> 
<dd>List local customizations</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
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
<dt><i>-s SEUSER, --seuser SEUSER</i></dt> 
<dd>SELinux user name</dd> 
<dt><i>-r RANGE, --range RANGE</i></dt> 
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Set the default SELinux user on the system to guest_u
# semanage login -m -s guest_u __default__
Map user gijoe to SELinux user staff_u and assign MLS range SystemLow-Secret
# semanage login -a -s staff_u -rSystemLow-Secret gijoe
Map all users in the engineering group to SELinux user staff_u
# semanage login -a -s staff_u %engineering
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-semanage-user/">semanage-user</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
