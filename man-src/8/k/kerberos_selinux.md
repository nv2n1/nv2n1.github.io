---
title: "kerberos_selinux(8)"
name: "kerberos_selinux"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kerberos_selinux/"
description: "kerberos_selinux – Security Enhanced Linux Policy for Kerberos."
---

<p>kerberos_selinux – Security Enhanced Linux Policy for Kerberos.</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the system via flexible mandatory access control. SELinux policy can be configured to deny Kerberos access to confined applications, since it requires daemons to be allowed greater access to certain secure files and additional access to the network.</p> <h2>BOOLEANS</h2>
<p>You must set the allow_kerberos boolean to allow your system to work properly in a Kerberos environment.</p>
<pre>setsebool -P allow_kerberos 1
</pre>
<p>system-config-selinux is a GUI tool available to customize SELinux policy settings.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/1-kerberos/">kerberos</a>(1), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
