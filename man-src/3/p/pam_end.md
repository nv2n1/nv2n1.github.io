---
title: "pam_end(3)"
name: "pam_end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_end/"
description: "pam_end – termination of PAM transaction"
---

<p>pam_end – termination of PAM transaction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int pam_end(pam_handle_t *pamh,
    int pam_status);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_end</b> function terminates the PAM transaction and is the last function an application should call in the PAM context. Upon return the handle <i>pamh</i> is no longer valid and all memory associated with it will be invalid.</p>
<p>The <i>pam_status</i> argument should be set to the value returned to the application by the last PAM library call.</p>
<p>The value taken by <i>pam_status</i> is used as an argument to the module specific callback function, <b>cleanup()</b> (See <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3) and <b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3)). In this way the module can be given notification of the pass/fail nature of the tear-down process, and perform any last minute tasks that are appropriate to the module before it is unlinked. This argument can be logically OR'd with <i>PAM_DATA_SILENT</i> to indicate that the module should not treat the call too seriously. It is generally used to indicate that the current closing of the library is in a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)ed process, and that the parent will take care of cleaning up things that exist outside of the current process space (files etc.).</p>
<p>This function <i>free</i>'s all memory for items associated with the <b><a href="/docs/linux/man/3-pam_set_item/">pam_set_item</a></b>(3) and <b><a href="/docs/linux/man/3-pam_get_item/">pam_get_item</a></b>(3) functions. Pointers associated with such objects are not valid anymore after <b>pam_end</b> was called.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>Transaction was successful terminated.</p>
<p>PAM_SYSTEM_ERR</p>
<p>System error, for example a NULL pointer was submitted as PAM handle or the function was called by a module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_start/">pam_start</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
