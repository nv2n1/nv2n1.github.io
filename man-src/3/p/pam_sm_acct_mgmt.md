---
title: "pam_sm_acct_mgmt(3)"
name: "pam_sm_acct_mgmt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_sm_acct_mgmt/"
description: "pam_sm_acct_mgmt – PAM service function for account management"
---

<p>pam_sm_acct_mgmt – PAM service function for account management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_sm_acct_mgmt(pam_handle_t *pamh,
    int flags, int argc,
    const char **argv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_sm_acct_mgmt</b> function is the service module's implementation of the <b><a href="/docs/linux/man/3-pam_acct_mgmt/">pam_acct_mgmt</a></b>(3) interface.</p>
<p>This function performs the task of establishing whether the user is permitted to gain access at this time. It should be understood that the user has previously been validated by an authentication module. This function checks for other things. Such things might be: the time of day or the date, the terminal line, remote hostname, etc. This function may also determine things like the expiration on passwords, and respond that the user change it before continuing.</p>
<p>Valid flags, which may be logically OR'd with <i>PAM_SILENT</i>, are:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_DISALLOW_NULL_AUTHTOK</p>
<p>Return <b>PAM_AUTH_ERR</b> if the database of authentication tokens for this authentication mechanism has a <i>NULL</i> entry for the user.</p> <h2>RETURN VALUES</h2>
<p>PAM_ACCT_EXPIRED</p>
<p>User account has expired.</p>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure.</p>
<p>PAM_NEW_AUTHTOK_REQD</p>
<p>The user's authentication token has expired. Before calling this function again the application will arrange for a new one to be given. This will likely result in a call to <b>pam_sm_chauthtok()</b>.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied.</p>
<p>PAM_SUCCESS</p>
<p>The authentication token was successfully updated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User unknown to password service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/3-pam_acct_mgmt/">pam_acct_mgmt</a></b>(3), <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p>
