---
title: "sepolicy-communicate(8)"
name: "sepolicy-communicate"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-communicate/"
description: "sepolicy-communicate – Generate a report showing if two SELinux Policy Domains can communicate"
---

<p>sepolicy-communicate – Generate a report showing if two SELinux Policy Domains can communicate</p>
 <h2>SYNOPSIS</h2>
<pre><code>sepolicy communicate [-h] -s SOURCE -t TARGET [-c TCLASS] [-S SOURCEACCESS] [-T TARGETACCESS]</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>sepolicy communicate</b> to examine SELinux Policy and determine if a source SELinux Domain can communicate with a target SELinux Domain. The default command looks to see if there are any file types that the source domain can write, which the target domain can read.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-c, --class</i></dt> 
<dd>Specify the SELinux class which the source domain will attempt to communicate with the target domain. (Default file)</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-s, --source</i></dt> 
<dd>Specify the source SELinux domain type.</dd> 
<dt><i>-S, --sourceaccess</i></dt> 
<dd>Specify the list of accesses used by the source SELinux domain type to communicate with the target domain. Default Open, Write.</dd> 
<dt><i>-t, --target</i></dt> 
<dd>Specify the target SELinux domain type.</dd> 
<dt><i>-T, --targetaccess</i></dt> 
<dd>Specify the list of accesses used by the target SELinux domain type to receive communications from the source domain. Default Open, Read.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List types that can be used to communicate between samba daemon and apache server
# sepolicy communicate -s httpd_t -t smbd_t
Consider a type to be accessible by the source domain when it can be opened and appended to (as opposed to opened and written to)
# sepolicy communicate -s httpd_t -t smbd_t -S open,append
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8)</p>
