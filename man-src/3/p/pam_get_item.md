---
title: "pam_get_item(3)"
name: "pam_get_item"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_get_item/"
description: "pam_get_item – getting PAM information"
---

<p>pam_get_item – getting PAM information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_get_item(const pam_handle_t *pamh,
    int item_type,
    const void **item);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_get_item</b> function allows applications and PAM service modules to access and retrieve PAM information of <i>item_type</i>. Upon successful return, <i>item</i> contains a pointer to the value of the corresponding item. Note, this is a pointer to the <i>actual</i> data and should <b>not</b> be <i>free()</i>'ed or over-written! The following values are supported for <i>item_type</i>:</p>
<p>PAM_SERVICE</p>
<p>The service name (which identifies that PAM stack that the PAM functions will use to authenticate the program).</p>
<p>PAM_USER</p>
<p>The username of the entity under whose identity service will be given. That is, following authentication, <i>PAM_USER</i> identifies the local entity that gets to use the service. Note, this value can be mapped from something (eg., &quot;anonymous&quot;) to something else (eg. &quot;guest119&quot;) by any module in the PAM stack. As such an application should consult the value of <i>PAM_USER</i> after each call to a PAM function.</p>
<p>PAM_USER_PROMPT</p>
<p>The string used when prompting for a user's name. The default value for this string is a localized version of &quot;login: &quot;.</p>
<p>PAM_TTY</p>
<p>The terminal name prefixed by /dev/ for device files. In the past, graphical X-based applications used to store the <i>$DISPLAY</i> variable here, but with the introduction of <i>PAM_XDISPLAY</i> this usage is deprecated.</p>
<p>PAM_RUSER</p>
<p>The requesting user name: local name for a locally requesting user or a remote user name for a remote requesting user.</p><p>Generally an application or module will attempt to supply the value that is most strongly authenticated (a local account before a remote one. The level of trust in this value is embodied in the actual authentication stack associated with the application, so it is ultimately at the discretion of the system administrator.</p>
<p><i>PAM_RUSER@PAM_RHOST</i> should always identify the requesting user. In some cases, <i>PAM_RUSER</i> may be NULL. In such situations, it is unclear who the requesting entity is.</p> <p>PAM_RHOST</p>
<p>The requesting hostname (the hostname of the machine from which the <i>PAM_RUSER</i> entity is requesting service). That is <i>PAM_RUSER@PAM_RHOST</i> does identify the requesting user. In some applications, <i>PAM_RHOST</i> may be NULL. In such situations, it is unclear where the authentication request is originating from.</p>
<p>PAM_AUTHTOK</p>
<p>The authentication token (often a password). This token should be ignored by all module functions besides <b><a href="/docs/linux/man/3-pam_sm_authenticate/">pam_sm_authenticate</a></b>(3) and <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3). In the former function it is used to pass the most recent authentication token from one stacked module to another. In the latter function the token is used for another purpose. It contains the currently active authentication token.</p>
<p>PAM_OLDAUTHTOK</p>
<p>The old authentication token. This token should be ignored by all module functions except <b><a href="/docs/linux/man/3-pam_sm_chauthtok/">pam_sm_chauthtok</a></b>(3).</p>
<p>PAM_CONV</p>
<p>The pam_conv structure. See <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3).</p>
<p>The following additional items are specific to Linux-PAM and should not be used in portable applications:</p>
<p>PAM_FAIL_DELAY</p>
<p>A function pointer to redirect centrally managed failure delays. See <b><a href="/docs/linux/man/3-pam_fail_delay/">pam_fail_delay</a></b>(3).</p>
<p>PAM_XDISPLAY</p>
<p>The name of the X display. For graphical, X-based applications the value for this item should be the <i>$DISPLAY</i> variable. This value may be used independently of <i>PAM_TTY</i> for passing the name of the display.</p>
<p>PAM_XAUTHDATA</p>
<p>A pointer to a structure containing the X authentication data required to make a connection to the display specified by <i>PAM_XDISPLAY</i>, if such information is necessary. See <b><a href="/docs/linux/man/3-pam_xauth_data/">pam_xauth_data</a></b>(3).</p>
<p>PAM_AUTHTOK_TYPE</p>
<p>The default action is for the module to use the following prompts when requesting passwords: &quot;New UNIX password: &quot; and &quot;Retype UNIX password: &quot;. The example word <i>UNIX</i> can be replaced with this item, by default it is empty. This item is used by <b><a href="/docs/linux/man/3-pam_get_authtok/">pam_get_authtok</a></b>(3).</p>
<p>If a service module wishes to obtain the name of the user, it should not use this function, but instead perform a call to <b><a href="/docs/linux/man/3-pam_get_user/">pam_get_user</a></b>(3).</p>
<p>Only a service module is privileged to read the authentication tokens, PAM_AUTHTOK and PAM_OLDAUTHTOK.</p> <h2>RETURN VALUES</h2>
<p>PAM_BAD_ITEM</p>
<p>The application attempted to set an undefined or inaccessible item.</p>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_PERM_DENIED</p>
<p>The value of <i>item</i> was NULL.</p>
<p>PAM_SUCCESS</p>
<p>Data was successful updated.</p>
<p>PAM_SYSTEM_ERR</p>
<p>The <i>pam_handle_t</i> passed as first argument was invalid.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
