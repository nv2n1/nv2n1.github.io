---
title: "pam_authenticate(3)"
name: "pam_authenticate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_authenticate/"
description: "pam_authenticate – account authentication"
---

<p>pam_authenticate – account authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int
    pam_authenticate(pam_handle_t *pamh,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_authenticate</b> function is used to authenticate the user. The user is required to provide an authentication token depending upon the authentication service, usually this is a password, but could also be a finger print.</p>
<p>The PAM service module may request that the user enter their username via the conversation mechanism (see <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3) and <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3)). The name of the authenticated user will be present in the PAM item PAM_USER. This item may be recovered with a call to <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3).</p>
<p>The <i>pamh</i> argument is an authentication handle obtained by a prior call to pam_start(). The flags argument is the binary or of zero or more of the following values:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_DISALLOW_NULL_AUTHTOK</p>
<p>The PAM module service should return PAM_AUTH_ERR if the user does not have a registered authentication token.</p> <h2>RETURN VALUES</h2>
<p>PAM_ABORT</p>
<p>The application should exit immediately after calling <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3) first.</p>
<p>PAM_AUTH_ERR</p>
<p>The user was not authenticated.</p>
<p>PAM_CRED_INSUFFICIENT</p>
<p>For some reason the application does not have sufficient credentials to authenticate the user.</p>
<p>PAM_AUTHINFO_UNAVAIL</p>
<p>The modules were not able to access the authentication information. This might be due to a network or hardware failure etc.</p>
<p>PAM_MAXTRIES</p>
<p>One or more of the authentication modules has reached its limit of tries authenticating the user. Do not try again.</p>
<p>PAM_SUCCESS</p>
<p>The user was successfully authenticated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User unknown to authentication service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3), <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
