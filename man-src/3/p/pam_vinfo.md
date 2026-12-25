---
title: "pam_vinfo(3)"
name: "pam_vinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_vinfo/"
description: "pam_info, pam_vinfo – display messages to the user"
---

<p>pam_info, pam_vinfo – display messages to the user</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_ext.h&gt;
int pam_info(pam_handle_t *pamh,
    const char *fmt, ...);
int pam_vinfo(pam_handle_t *pamh,
    const char *fmt,
    va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_info</b> function prints messages through the conversation function to the user.</p>
<p>The <b>pam_vinfo</b> function performs the same task as <b>pam_info()</b> with the difference that it takes a set of arguments which have been obtained using the <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) variable argument list macros.</p> <h2>RETURN VALUES</h2>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_CONV_ERR</p>
<p>Conversation failure.</p>
<p>PAM_SUCCESS</p>
<p>Transaction was successful created.</p>
<p>PAM_SYSTEM_ERR</p>
<p>System error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_info</b> and <b>pam_vinfo</b> functions are Linux-PAM extensions.</p>
