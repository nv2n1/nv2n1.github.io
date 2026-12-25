---
title: "pam_getenv(3)"
name: "pam_getenv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_getenv/"
description: "pam_getenv – get a PAM environment variable"
---

<p>pam_getenv – get a PAM environment variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
const char
    *pam_getenv(pam_handle_t *pamh,
    const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_getenv</b> function searches the PAM environment list as associated with the handle <i>pamh</i> for an item that matches the string pointed to by <i>name</i> and returns a pointer to the value of the environment variable. The application is not allowed to free the data.</p> <h2>RETURN VALUES</h2>
<p>The <b>pam_getenv</b> function returns NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3), <b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
