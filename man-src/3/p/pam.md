---
title: "pam(3)"
name: "pam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam/"
description: "pam – Pluggable Authentication Modules Library"
---

<p>pam – Pluggable Authentication Modules Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
#include &lt;security/pam_modules.h&gt;
#include &lt;security/pam_ext.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>PAM</b> is a system of libraries that handle the authentication tasks of applications (services) on the system. The library provides a stable general interface (Application Programming Interface - API) that privilege granting programs (such as <b><a href="/docs/linux/man/1-login/">login</a></b>(1) and <b><a href="/docs/linux/man/1-su/">su</a></b>(1)) defer to to perform standard authentication tasks.</p> <h3>Initialization and Cleanup</h3>
<p>The <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3) function creates the PAM context and initiates the PAM transaction. It is the first of the PAM functions that needs to be called by an application. The transaction state is contained entirely within the structure identified by this handle, so it is possible to have multiple transactions in parallel. But it is not possible to use the same handle for different transactions, a new one is needed for every new context.</p>
<p>The <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3) function terminates the PAM transaction and is the last function an application should call in the PAM context. Upon return the handle pamh is no longer valid and all memory associated with it will be invalid. It can be called at any time to terminate a PAM transaction.</p> <h3>Authentication</h3>
<p>The <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3) function is used to authenticate the user. The user is required to provide an authentication token depending upon the authentication service, usually this is a password, but could also be a finger print.</p>
<p>The <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3) function manages the user's credentials.</p> <h3>Account Management</h3>
<p>The <b><a href="/docs/linux/man/3-pam_acct_mgmt/">pam_acct_mgmt</a></b>(3) function is used to determine if the user's account is valid. It checks for authentication token and account expiration and verifies access restrictions. It is typically called after the user has been authenticated.</p> <h3>Password Management</h3>
<p>The <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3) function is used to change the authentication token for a given user on request or because the token has expired.</p> <h3>Session Management</h3>
<p>The <b><a href="/docs/linux/man/3-pam_open_session/">pam_open_session</a></b>(3) function sets up a user session for a previously successful authenticated user. The session should later be terminated with a call to <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3).</p> <h3>Conversation</h3>
<p>The PAM library uses an application-defined callback to allow a direct communication between a loaded module and the application. This callback is specified by the <i>struct pam_conv</i> passed to <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3) at the start of the transaction. See <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3) for details.</p> <h3>Data Objects</h3>
<p>The <b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3) and <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3) functions allow applications and PAM service modules to set and retrieve PAM information.</p>
<p>The <b><a href="/docs/linux/man/3-pam_get_user/">pam_get_user</a></b>(3) function is the preferred method to obtain the username.</p>
<p>The <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3) and <b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3) function allows PAM service modules to set and retrieve free-form data from one invocation to another.</p> <h3>Environment and Error Management</h3>
<p>The <b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenv/">pam_getenv</a></b>(3) and <b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3) functions are for maintaining a set of private environment variables.</p>
<p>The <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3) function returns a pointer to a string describing the given PAM error code.</p> <h2>RETURN VALUES</h2>
<p>The following return codes are known by PAM:</p>
<p>PAM_ABORT</p>
<p>Critical error, immediate abort.</p>
<p>PAM_ACCT_EXPIRED</p>
<p>User account has expired.</p>
<p>PAM_AUTHINFO_UNAVAIL</p>
<p>Authentication service cannot retrieve authentication info.</p>
<p>PAM_AUTHTOK_DISABLE_AGING</p>
<p>Authentication token aging disabled.</p>
<p>PAM_AUTHTOK_ERR</p>
<p>Authentication token manipulation error.</p>
<p>PAM_AUTHTOK_EXPIRED</p>
<p>Authentication token expired.</p>
<p>PAM_AUTHTOK_LOCK_BUSY</p>
<p>Authentication token lock busy.</p>
<p>PAM_AUTHTOK_RECOVERY_ERR</p>
<p>Authentication information cannot be recovered.</p>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure.</p>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_CONV_ERR</p>
<p>Conversation failure.</p>
<p>PAM_CRED_ERR</p>
<p>Failure setting user credentials.</p>
<p>PAM_CRED_EXPIRED</p>
<p>User credentials expired.</p>
<p>PAM_CRED_INSUFFICIENT</p>
<p>Insufficient credentials to access authentication data.</p>
<p>PAM_CRED_UNAVAIL</p>
<p>Authentication service cannot retrieve user credentials.</p>
<p>PAM_IGNORE</p>
<p>The return value should be ignored by PAM dispatch.</p>
<p>PAM_MAXTRIES</p>
<p>Have exhausted maximum number of retries for service.</p>
<p>PAM_MODULE_UNKNOWN</p>
<p>Module is unknown.</p>
<p>PAM_NEW_AUTHTOK_REQD</p>
<p>Authentication token is no longer valid; new one required.</p>
<p>PAM_NO_MODULE_DATA</p>
<p>No module specific data is present.</p>
<p>PAM_OPEN_ERR</p>
<p>Failed to load module.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied.</p>
<p>PAM_SERVICE_ERR</p>
<p>Error in service module.</p>
<p>PAM_SESSION_ERR</p>
<p>Cannot make/remove an entry for the specified session.</p>
<p>PAM_SUCCESS</p>
<p>Success.</p>
<p>PAM_SYMBOL_ERR</p>
<p>Symbol not found.</p>
<p>PAM_SYSTEM_ERR</p>
<p>System error.</p>
<p>PAM_TRY_AGAIN</p>
<p>Failed preliminary check by password service.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User not known to the underlying authentication module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_acct_mgmt/">pam_acct_mgmt</a></b>(3), <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_chauthtok/">pam_chauthtok</a></b>(3), <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_conv/">pam_conv</a></b>(3), <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenv/">pam_getenv</a></b>(3), <b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_user/">pam_get_user</a></b>(3), <b><a href="/docs/linux/man/3-pam_open_session/">pam_open_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3), <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3), <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p> <h2>NOTES</h2>
<p>The <i>libpam</i> interfaces are only thread-safe if each thread within the multithreaded application uses its own PAM handle.</p>
