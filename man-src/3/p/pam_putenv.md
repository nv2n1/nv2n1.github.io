---
title: "pam_putenv(3)"
name: "pam_putenv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_putenv/"
description: "pam_putenv – set or change PAM environment variable"
---

<p>pam_putenv – set or change PAM environment variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int pam_putenv(pam_handle_t *pamh,
    const char *name_value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_putenv</b> function is used to add or change the value of PAM environment variables as associated with the <i>pamh</i> handle.</p>
<p>The <i>pamh</i> argument is an authentication handle obtained by a prior call to pam_start(). The <i>name_value</i> argument is a single NUL terminated string of one of the following forms:</p>
<p>NAME=value of variable</p>
<p>In this case the environment variable of the given NAME is set to the indicated value: <i>value of variable</i>. If this variable is already known, it is overwritten. Otherwise it is added to the PAM environment.</p>
<p>NAME=</p>
<p>This function sets the variable to an empty value. It is listed separately to indicate that this is the correct way to achieve such a setting.</p>
<p>NAME</p>
<p>Without an '=' the <b>pam_putenv</b>() function will delete the corresponding variable from the PAM environment.</p>
<p><b>pam_putenv</b>() operates on a copy of <i>name_value</i>, which means in contrast to <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), the application is responsible for freeing the data.</p> <h2>RETURN VALUES</h2>
<p>PAM_PERM_DENIED</p>
<p>Argument <i>name_value</i> given is a NULL pointer.</p>
<p>PAM_BAD_ITEM</p>
<p>Variable requested (for deletion) is not currently set.</p>
<p>PAM_ABORT</p>
<p>The <i>pamh</i> handle is corrupt.</p>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_SUCCESS</p>
<p>The environment variable was successfully updated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenv/">pam_getenv</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
