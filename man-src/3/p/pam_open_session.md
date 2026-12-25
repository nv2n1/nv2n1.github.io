---
title: "pam_open_session(3)"
name: "pam_open_session"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_open_session/"
description: "pam_open_session – start PAM session management"
---

<p>pam_open_session – start PAM session management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int
    pam_open_session(pam_handle_t *pamh,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_open_session</b> function sets up a user session for a previously successful authenticated user. The session should later be terminated with a call to <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3).</p>
<p>It should be noted that the effective uid, <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2), of the application should be of sufficient privilege to perform such tasks as creating or mounting the user's home directory for example.</p>
<p>The flags argument is the binary or of zero or more of the following values:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p> <h2>RETURN VALUES</h2>
<p>PAM_ABORT</p>
<p>General failure.</p>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_SESSION_ERR</p>
<p>Session failure.</p>
<p>PAM_SUCCESS</p>
<p>Session was successful created.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
