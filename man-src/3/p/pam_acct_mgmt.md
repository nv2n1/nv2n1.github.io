---
title: "pam_acct_mgmt(3)"
name: "pam_acct_mgmt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_acct_mgmt/"
description: "pam_acct_mgmt – PAM account validation management"
---

<p>pam_acct_mgmt – PAM account validation management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int pam_acct_mgmt(pam_handle_t *pamh,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_acct_mgmt</b> function is used to determine if the user's account is valid. It checks for authentication token and account expiration and verifies access restrictions. It is typically called after the user has been authenticated.</p>
<p>The <i>pamh</i> argument is an authentication handle obtained by a prior call to pam_start(). The flags argument is the binary or of zero or more of the following values:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_DISALLOW_NULL_AUTHTOK</p>
<p>The PAM module service should return PAM_NEW_AUTHTOK_REQD if the user has a null authentication token.</p> <h2>RETURN VALUES</h2>
<p>PAM_ACCT_EXPIRED</p>
<p>User account has expired.</p>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure.</p>
<p>PAM_NEW_AUTHTOK_REQD</p>
<p>The user account is valid but their authentication token is <i>expired</i>. The correct response to this return-value is to require that the user satisfies the <b>pam_chauthtok()</b> function before obtaining service. It may not be possible for some applications to do this. In such cases, the user should be denied access until such time as they can update their password.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied.</p>
<p>PAM_SUCCESS</p>
<p>The authentication token was successfully updated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User unknown to password service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
