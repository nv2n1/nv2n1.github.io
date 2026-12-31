---
title: "sepolicy-transition(8)"
name: "sepolicy-transition"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-transition/"
description: "sepolicy-transition – Examine the SELinux Policy and generate a process transition report"
---

<p>sepolicy-transition – Examine the SELinux Policy and generate a process transition report</p>
 <h2>SYNOPSIS</h2>
<p>sepolicy transition [-h] -s SOURCE</p><p>sepolicy transition [-h] -s SOURCE -t TARGET</p><h2>DESCRIPTION</h2>
<p><b>sepolicy transition</b> will show all domains that a given SELinux source domain can transition to, including the entrypoint.</p>
<p>If a target domain is given, sepolicy transition will examine policy for all transition paths from the source domain to the target domain, and will list the paths.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-s, --source</i></dt> 
<dd>Specify the source SELinux domain type</dd> 
<dt><i>-t, --target</i></dt> 
<dd>Specify the target SELinux domain type  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List all domain transition paths from init_t to httpd_t
# sepolicy transition -s init_t -t httpd_t
List all transitions available from samba domain, including entry points and booleans controlling each transition
# sepolicy transition -s smbd_t
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8)</p>
