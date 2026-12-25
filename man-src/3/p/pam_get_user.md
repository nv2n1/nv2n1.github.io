---
title: "pam_get_user(3)"
name: "pam_get_user"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_get_user/"
description: "pam_get_user – get user name"
---

<p>pam_get_user – get user name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_get_user(const pam_handle_t *pamh,
    const char **user,
    const char *prompt);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_get_user</b> function returns the name of the user specified by <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3). If no user was specified it returns what <b>pam_get_item (pamh, PAM_USER, ... );</b> would have returned. If this is NULL it obtains the username via the <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3) mechanism, it prompts the user with the first non-NULL string in the following list:</p>

<p>•The <i>prompt</i> argument passed to the function.</p>

<p>•What is returned by pam_get_item (pamh, PAM_USER_PROMPT, ... );</p>

<p>•The default prompt: &quot;login: &quot;</p>
<p>By whatever means the username is obtained, a pointer to it is returned as the contents of <i>*user</i>. Note, this memory should <b>not</b> be <i>free()</i>'d or <i>modified</i> by the module.</p>
<p>This function sets the <i>PAM_USER</i> item associated with the <b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3) and <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3) functions.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>User name was successful retrieved.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A NULL pointer was submitted.</p>
<p>PAM_CONV_ERR</p>
<p>The conversation method supplied by the application failed to obtain the username.</p>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_ABORT</p>
<p>Error resuming an old conversation.</p>
<p>PAM_CONV_AGAIN</p>
<p>The conversation method supplied by the application is waiting for an event.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
