---
title: "pam_set_data(3)"
name: "pam_set_data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_set_data/"
description: "pam_set_data – set module internal data"
---

<p>pam_set_data – set module internal data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int pam_set_data(pam_handle_t *pamh,
    const char *module_data_name,
    void *data,
    void (*cleanup)(pam_handle_t *pamh, void *data, int error_status));</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_set_data</b> function associates a pointer to an object with the (hopefully) unique string <i>module_data_name</i> in the PAM context specified by the <i>pamh</i> argument.</p>
<p>PAM modules may be dynamically loadable objects. In general such files should not contain <i>static</i> variables. This function and its counterpart <b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3), provide a mechanism for a module to associate some data with the handle <i>pamh</i>. Typically a module will call the <b>pam_set_data</b> function to register some data under a (hopefully) unique <i>module_data_name</i>. The data is available for use by other modules too but <i>not</i> by an application. Since this functions stores only a pointer to the <i>data</i>, the module should not modify or free the content of it.</p>
<p>The function <b>cleanup()</b> is associated with the <i>data</i> and, if non-NULL, it is called when this data is over-written or following a call to <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3).</p>
<p>The <i>error_status</i> argument is used to indicate to the module the sort of action it is to take in cleaning this data item. As an example, Kerberos creates a ticket file during the authentication phase, this file might be associated with a data item. When <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3) is called by the module, the <i>error_status</i> carries the return value of the <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3) or other <i>libpam</i> function as appropriate. Based on this value the Kerberos module may choose to delete the ticket file (<i>authentication failure</i>) or leave it in place.</p>
<p>The <i>error_status</i> may have been logically OR'd with either of the following two values:</p>
<p>PAM_DATA_REPLACE</p>
<p>When a data item is being replaced (through a second call to <b>pam_set_data</b>) this mask is used. Otherwise, the call is assumed to be from <b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3).</p>
<p>PAM_DATA_SILENT</p>
<p>Which indicates that the process would prefer to perform the <b>cleanup()</b> quietly. That is, discourages logging/messages to the user. It is generally used to indicate that the current closing of the library is in a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)ed process, and that the parent will take care of cleaning up things that exist outside of the current process space (files etc.).</p> <h2>RETURN VALUES</h2>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_SUCCESS</p>
<p>Data was successful stored.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A NULL pointer was submitted as PAM handle or the function was called by an application.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3), <b><a href="/docs/linux/man/3-pam_get_data/">pam_get_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
