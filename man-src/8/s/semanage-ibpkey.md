---
title: "semanage-ibpkey(8)"
name: "semanage-ibpkey"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-ibpkey/"
description: "semanage-ibpkey – SELinux Policy Management ibpkey mapping tool"
---

<p><b>semanage-ibpkey - SELinux Policy Management ibpkey mapping tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage ibpkey [-h] [-n] [-N] [-S STORE] [ --add -t TYPE -x SUBNET_PREFIX -r RANGE ibpkey_name | ibpkey_range | --delete -x SUBNET_PREFIX ibpkey_name | ibpkey_range | --deleteall | --extract | --list [-C] | --modify -t TYPE -x SUBNET_PREFIX -r RANGE ibpkey_name | ibpkey_range ]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage ibpkey</b> controls the ibpkey number to ibpkey type definitions.</p>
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
<dt><i>-t TYPE, --type TYPE</i></dt> 
<dd>SELinux type for the object</dd> 
<dt><i>-r RANGE, --range RANGE</i></dt> 
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0.</dd> 
<dt><i>-x SUBNET_PREFIX, --subnet_prefix SUBNET_PREFIX</i></dt> 
<dd>Subnet prefix for the specified pkey or range of pkeys.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List all ibpkey definitions
# semanage ibpkey -l
Label pkey 0x8FFF (limited membership default pkey) as a default pkey type
# semanage ibpkey -a -t default_ibpkey_t -x fe80:: 0x8FFF
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Jurgens &lt;danielj@mellanox.com&gt;</p>
