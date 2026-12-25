---
title: "pam_get_authtok_noverify(3)"
name: "pam_get_authtok_noverify"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_get_authtok_noverify/"
description: "pam_get_authtok, pam_get_authtok_verify, pam_get_authtok_noverify – get authentication token"
---

<p>pam_get_authtok, pam_get_authtok_verify, pam_get_authtok_noverify – get authentication token</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_ext.h&gt;
int pam_get_authtok(pam_handle_t *pamh,
    int item,
    const char **authtok,
    const char *prompt);
int
    pam_get_authtok_noverify(pam_handle_t *pamh,
    const char **authtok,
    const char *prompt);
int
    pam_get_authtok_verify(pam_handle_t *pamh,
    const char **authtok,
    const char *prompt);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_get_authtok</b> function returns the cached authentication token, or prompts the user if no token is currently cached. It is intended for internal use by Linux-PAM and PAM service modules. Upon successful return, <i>authtok</i> contains a pointer to the value of the authentication token. Note, this is a pointer to the <i>actual</i> data and should <b>not</b> be <i>free()</i>'ed or over-written!</p>
<p>The <i>prompt</i> argument specifies a prompt to use if no token is cached. If a NULL pointer is given, <b>pam_get_authtok</b> uses pre-defined prompts.</p>
<p>The following values are supported for <i>item</i>:</p>
<p>PAM_AUTHTOK</p>
<p>Returns the current authentication token. Called from <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3) <b>pam_get_authtok</b> will ask the user to confirm the new token by retyping it. If a prompt was specified, &quot;Retype&quot; will be used as prefix.</p>
<p>PAM_OLDAUTHTOK</p>
<p>Returns the previous authentication token when changing authentication tokens.</p>
<p>The <b>pam_get_authtok_noverify</b> function can only be used for changing the password (from <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3)). It returns the cached authentication token, or prompts the user if no token is currently cached. The difference to <b>pam_get_authtok</b> is, that this function does not ask a second time for the password to verify it. Upon successful return, <i>authtok</i> contains a pointer to the value of the authentication token. Note, this is a pointer to the <i>actual</i> data and should <b>not</b> be <i>free()</i>'ed or over-written!</p>
<p>The <b>pam_get_authtok_verify</b> function can only be used to verify a password for mistypes gotten by <b><a href="/docs/linux/man/3-pam_get_authtok_noverify/">pam_get_authtok_noverify</a></b>(3). This function asks a second time for the password and verify it with the password provided by <i>authtok</i> argument. In case of an error, the value of <i>authtok</i> is undefined. Else this argument will point to the <i>actual</i> data and should <b>not</b> be <i>free()</i>'ed or over-written!</p> <h2>OPTIONS</h2>
<p><b>pam_get_authtok</b> honours the following module options:</p>
<p>try_first_pass</p>
<p>Before prompting the user for their password, the module first tries the previous stacked module's password in case that satisfies this module as well.</p>
<p>use_first_pass</p>
<p>The argument <b>use_first_pass</b> forces the module to use a previous stacked modules password and will never prompt the user - if no password is available or the password is not appropriate, the user will be denied access.</p>
<p>use_authtok</p>
<p>When password changing enforce the module to set the new token to the one provided by a previously stacked <b>password</b> module. If no token is available token changing will fail.</p>
<p>authtok_type=XXX</p>
<p>The default action is for the module to use the following prompts when requesting passwords: &quot;New UNIX password: &quot; and &quot;Retype UNIX password: &quot;. The example word <i>UNIX</i> can be replaced with this option, by default it is empty.</p> <h2>RETURN VALUES</h2>
<p>PAM_AUTH_ERR</p>
<p>Authentication token could not be retrieved.</p>
<p>PAM_AUTHTOK_ERR</p>
<p>New authentication could not be retrieved.</p>
<p>PAM_SUCCESS</p>
<p>Authentication token was successfully retrieved.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A NULL pointer was specified as the PAM handle, or no space for an authentication token was provided.</p>
<p>PAM_TRY_AGAIN</p>
<p>New authentication tokens mismatch.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_get_authtok</b> function is a Linux-PAM extensions.</p>
