---
title: "pam_sm_close_session(3)"
name: "pam_sm_close_session"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_sm_close_session/"
description: "pam_sm_close_session – PAM service function to terminate session management"
---

<p>pam_sm_close_session – PAM service function to terminate session management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_sm_close_session(pam_handle_t *pamh,
    int flags, int argc,
    const char **argv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_sm_close_session</b> function is the service module's implementation of the <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3) interface.</p>
<p>This function is called to terminate a session. The only valid value for <i>flags</i> is zero or:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p> <h2>RETURN VALUES</h2>
<p>PAM_SESSION_ERR</p>
<p>Cannot make/remove an entry for the specified session.</p>
<p>PAM_SUCCESS</p>
<p>The session was successfully terminated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_sm_close_session/">pam_sm_close_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p>
