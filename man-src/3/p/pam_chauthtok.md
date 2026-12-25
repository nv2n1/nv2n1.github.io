---
title: "pam_chauthtok(3)"
name: "pam_chauthtok"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_chauthtok/"
description: "pam_chauthtok – updating authentication tokens"
---

<p>pam_chauthtok – updating authentication tokens</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int pam_chauthtok(pam_handle_t *pamh,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_chauthtok</b> function is used to change the authentication token for a given user (as indicated by the state associated with the handle <i>pamh</i>).</p>
<p>The <i>pamh</i> argument is an authentication handle obtained by a prior call to pam_start(). The flags argument is the binary or of zero or more of the following values:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_CHANGE_EXPIRED_AUTHTOK</p>
<p>This argument indicates to the modules that the user's authentication token (password) should only be changed if it has expired. If this argument is not passed, the application requires that all authentication tokens are to be changed.</p> <h2>RETURN VALUES</h2>
<p>PAM_AUTHTOK_ERR</p>
<p>A module was unable to obtain the new authentication token.</p>
<p>PAM_AUTHTOK_RECOVERY_ERR</p>
<p>A module was unable to obtain the old authentication token.</p>
<p>PAM_AUTHTOK_LOCK_BUSY</p>
<p>One or more of the modules was unable to change the authentication token since it is currently locked.</p>
<p>PAM_AUTHTOK_DISABLE_AGING</p>
<p>Authentication token aging has been disabled for at least one of the modules.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied.</p>
<p>PAM_SUCCESS</p>
<p>The authentication token was successfully updated.</p>
<p>PAM_TRY_AGAIN</p>
<p>Not all of the modules were in a position to update the authentication token(s). In such a case none of the user's authentication tokens are updated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User unknown to password service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
