---
title: "pam_sm_chauthtok(3)"
name: "pam_sm_chauthtok"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_sm_chauthtok/"
description: "pam_sm_chauthtok – PAM service function for authentication token management"
---

<p>pam_sm_chauthtok – PAM service function for authentication token management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_sm_chauthtok(pam_handle_t *pamh,
    int flags, int argc,
    const char **argv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_sm_chauthtok</b> function is the service module's implementation of the <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3) interface.</p>
<p>This function is used to (re-)set the authentication token of the user.</p>
<p>Valid flags, which may be logically OR'd with <i>PAM_SILENT</i>, are:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_CHANGE_EXPIRED_AUTHTOK</p>
<p>This argument indicates to the module that the user's authentication token (password) should only be changed if it has expired. This flag is optional and <i>must</i> be combined with one of the following two flags. Note, however, the following two options are <i>mutually exclusive</i>.</p>
<p>PAM_PRELIM_CHECK</p>
<p>This indicates that the modules are being probed as to their ready status for altering the user's authentication token. If the module requires access to another system over some network it should attempt to verify it can connect to this system on receiving this flag. If a module cannot establish it is ready to update the user's authentication token it should return <b>PAM_TRY_AGAIN</b>, this information will be passed back to the application.</p><p>If the control value <i>sufficient</i> is used in the password stack, the <i>PAM_PRELIM_CHECK</i> section of the modules following that control value is not always executed.</p> <p>PAM_UPDATE_AUTHTOK</p>
<p>This informs the module that this is the call it should change the authorization tokens. If the flag is logically OR'd with <b>PAM_CHANGE_EXPIRED_AUTHTOK</b>, the token is only changed if it has actually expired.</p>
<p>The PAM library calls this function twice in succession. The first time with <b>PAM_PRELIM_CHECK</b> and then, if the module does not return <b>PAM_TRY_AGAIN</b>, subsequently with <b>PAM_UPDATE_AUTHTOK</b>. It is only on the second call that the authorization token is (possibly) changed.</p> <h2>RETURN VALUES</h2>
<p>PAM_AUTHTOK_ERR</p>
<p>The module was unable to obtain the new authentication token.</p>
<p>PAM_AUTHTOK_RECOVERY_ERR</p>
<p>The module was unable to obtain the old authentication token.</p>
<p>PAM_AUTHTOK_LOCK_BUSY</p>
<p>Cannot change the authentication token since it is currently locked.</p>
<p>PAM_AUTHTOK_DISABLE_AGING</p>
<p>Authentication token aging has been disabled.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied.</p>
<p>PAM_TRY_AGAIN</p>
<p>Preliminary check was unsuccessful. Signals an immediate return to the application is desired.</p>
<p>PAM_SUCCESS</p>
<p>The authentication token was successfully updated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User unknown to password service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p>
