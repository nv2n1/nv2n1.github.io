---
title: "sepolicy-interface(8)"
name: "sepolicy-interface"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-interface/"
description: "sepolicy-interface – Print interface information based on the installed SELinux Policy"
---

<p>sepolicy-interface – Print interface information based on the installed SELinux Policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>sepolicy interface [-h] [-c] [-v] [-f FILE] [-a | -u | -l | -i INTERFACE [INTERFACE ... ]]</code></pre><h2>DESCRIPTION</h2>
<p>Use sepolicy interface to print information of interface macros between domains in SELinux policy modules, as used in Reference Policy. The information is based on installed on-disk representation of the SELinux Policy and it may be different from the policy which is currently loaded.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-a, --list_admin</i></dt> 
<dd>List all domains with admin interface</dd> 
<dt><i>-c, --compile</i></dt> 
<dd>Test compile of interfaces</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-i, --interface</i></dt> 
<dd>Interface(s) to be displayed</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List all interfaces</dd> 
<dt><i>-u, --list_user</i></dt> 
<dd>List all domains with SELinux user role interface</dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Display extended information about the interface including parameters and description if available.</dd> 
<dt><i>-f, --file</i></dt> 
<dd>Interface file to be explored  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show description of given interface
# sepolicy interface -vi samba_rw_config
List interfaces in given interface file and show their description
# sepolicy interface -f my_policy.if -lv
Run compile test for all interfaces in given file
# sepolicy interface -f my_policy.if -lc
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8)</p>
