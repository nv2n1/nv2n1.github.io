---
title: "selinux_restorecon_get_skipped_errors(3)"
name: "selinux_restorecon_get_skipped_errors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_get_skipped_errors/"
description: "selinux_restorecon_get_skipped_errors – get the number of errors ignored by selinux_restorecon(3) or selinux_restorecon_parallel(3) during the file tree walk"
---

<p>selinux_restorecon_get_skipped_errors – get the number of errors ignored by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) or <b>selinux_restorecon_parallel</b>(3) during the file tree walk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
long unsigned selinux_restorecon_get_skipped_errors(void);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>SELINUX_RESTORECON_COUNT_ERRORS</b> was passed to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) or <b>selinux_restorecon_parallel</b>(3) and that function returned successfully (i.e., with a zero return value), then <b>selinux_restorecon_get_skipped_errors</b>() returns the number of errors ignored during the file tree walk.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3)</p>
