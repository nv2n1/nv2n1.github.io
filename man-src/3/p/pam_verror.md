---
title: "pam_verror(3)"
name: "pam_verror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_verror/"
description: "pam_error, pam_verror – display error messages to the user"
---

<p>pam_error, pam_verror – display error messages to the user</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_ext.h&gt;
int pam_error(pam_handle_t *pamh,
    const char *fmt, ...);
int pam_verror(pam_handle_t *pamh,
    const char *fmt,
    va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_error</b> function prints error messages through the conversation function to the user.</p>
<p>The <b>pam_verror</b> function performs the same task as <b>pam_error()</b> with the difference that it takes a set of arguments which have been obtained using the <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) variable argument list macros.</p> <h2>RETURN VALUES</h2>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_CONV_ERR</p>
<p>Conversation failure.</p>
<p>PAM_SUCCESS</p>
<p>Error message was displayed.</p>
<p>PAM_SYSTEM_ERR</p>
<p>System error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_info/">pam_info</a></b>(3), <b><a href="/docs/linux/man/3-pam_vinfo/">pam_vinfo</a></b>(3), <b><a href="/docs/linux/man/3-pam_prompt/">pam_prompt</a></b>(3), <b><a href="/docs/linux/man/3-pam_vprompt/">pam_vprompt</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_error</b> and <b>pam_verror</b> functions are Linux-PAM extensions.</p>
