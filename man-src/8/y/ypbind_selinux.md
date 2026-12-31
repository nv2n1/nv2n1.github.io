---
title: "ypbind_selinux(8)"
name: "ypbind_selinux"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypbind_selinux/"
description: "ypbind_selinux – Security Enhanced Linux Policy for NIS."
---

<p>ypbind_selinux – Security Enhanced Linux Policy for NIS.</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the system via flexible mandatory access control. SELinux can be setup deny NIS from working, since it requires daemons to be allowed greater access to the network.</p> <h2>BOOLEANS</h2>
<dl> 
<dt>You must set the allow_ypbind boolean to allow your system to work properly in a NIS environment.</dt> 
 
<dt>setsebool -P allow_ypbind 1</dt> 
 
<dt>system-config-selinux is a GUI tool available to customize SELinux policy settings.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-ypbind/">ypbind</a>(8), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
