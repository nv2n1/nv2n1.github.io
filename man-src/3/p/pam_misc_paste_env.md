---
title: "pam_misc_paste_env(3)"
name: "pam_misc_paste_env"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_misc_paste_env/"
description: "pam_misc_paste_env – transcribing an environment to that of PAM"
---

<p>pam_misc_paste_env – transcribing an environment to that of PAM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_misc.h&gt;
int
    pam_misc_paste_env(pam_handle_t *pamh,
    const char * const *user);</code></pre><h2>DESCRIPTION</h2>
<p>This function takes the supplied list of environment pointers and <i>uploads</i> its contents to the PAM environment. Success is indicated by PAM_SUCCESS.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_misc_paste_env</b> function is part of the <b>libpam_misc</b> Library and not defined in any standard.</p>
