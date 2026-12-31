---
title: "selinuxexeccon(8)"
name: "selinuxexeccon"
section: "8"
letter: "s"
url: "/docs/linux/man/8-selinuxexeccon/"
description: "selinuxexeccon – report SELinux context used for this executable"
---

<p>selinuxexeccon – report SELinux context used for this executable</p> <h2>SYNOPSIS</h2>
<pre><code>selinuxexeccon command [fromcon]</code></pre><h2>DESCRIPTION</h2>
<p><b>selinuxexeccon</b> reports the SELinux process context for the specified command from the specified context or the current context.</p> <h2>EXAMPLE</h2>
<pre># selinuxexeccon /usr/bin/passwd 
staff_u:staff_r:passwd_t:s0-s0:c0.c1023
# selinuxexeccon /usr/sbin/sendmail system_u:system_r:httpd_t:s0
system_u:system_r:system_mail_t:s0</pre> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>secon</b>(8)</p>
