---
title: "pam_get_data(3)"
name: "pam_get_data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_get_data/"
description: "pam_get_data – get module internal data"
---

<p>pam_get_data – get module internal data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_get_data(const pam_handle_t *pamh,
    const char *module_data_name,
    const void **data);</code></pre><h2>DESCRIPTION</h2>
<p>This function together with the <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3) function is useful to manage module-specific data meaningful only to the calling PAM module.</p>
<p>The <b>pam_get_data</b> function looks up the object associated with the (hopefully) unique string <i>module_data_name</i> in the PAM context specified by the <i>pamh</i> argument. A successful call to <b>pam_get_data</b> will result in <i>data</i> pointing to the object. Note, this data is <i>not</i> a copy and should be treated as <i>constant</i> by the module.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>Data was successful retrieved.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A NULL pointer was submitted as PAM handle or the function was called by an application.</p>
<p>PAM_NO_MODULE_DATA</p>
<p>No module specific data is present.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_end/">pam_end</a></b>(3), <b><a href="/docs/linux/man/3-pam_set_data/">pam_set_data</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>
