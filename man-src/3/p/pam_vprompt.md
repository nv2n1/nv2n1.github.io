---
title: "pam_vprompt(3)"
name: "pam_vprompt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_vprompt/"
description: "pam_prompt, pam_vprompt – interface to conversation function"
---

<p>pam_prompt, pam_vprompt – interface to conversation function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_ext.h&gt;
int pam_prompt(pam_handle_t *pamh,
    int style, char **response,
    const char *fmt, ...);
int pam_vprompt(pam_handle_t *pamh,
    int style, char **response,
    const char *fmt,
    va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_prompt</b> function constructs a message from the specified format string and arguments and passes it to the conversation function as set by the service. Upon successful return, <i>response</i> is set to point to a string returned from the conversation function. This string is allocated on heap and should be freed.</p> <h2>RETURN VALUES</h2>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_CONV_ERR</p>
<p>Conversation failure.</p>
<p>PAM_SUCCESS</p>
<p>Conversation succeeded, response is set.</p>
<p>PAM_SYSTEM_ERR</p>
<p>System error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">pam</a></b>(7), <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3)</p> <h2>STANDARDS</h2>
<p>The <b>pam_prompt</b> and <b>pam_vprompt</b> functions are Linux-PAM extensions.</p>
