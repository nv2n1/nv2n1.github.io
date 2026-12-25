---
title: "pam_misc_setenv(3)"
name: "pam_misc_setenv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_misc_setenv/"
description: "pam_misc_setenv – BSD like PAM environment variable setting"
---

<p>pam_misc_setenv – BSD like PAM environment variable setting</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_misc.h&gt;
int pam_misc_setenv(pam_handle_t *pamh,
    const char *name,
    const char *value,
    int readonly);</code></pre><h2>DESCRIPTION</h2>
<p>This function performs a task equivalent to <b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), its syntax is, however, more like the BSD style function; <b>setenv()</b>. The <i>name</i> and <i>value</i> are concatenated with an '=' to form a name=value and passed to <b>pam_putenv()</b>. If, however, the PAM variable is already set, the replacement will only be applied if the last argument, <i>readonly</i>, is zero.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_putenv/">pam_putenv</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_misc_setenv</b> function is part of the <b>libpam_misc</b> Library and not defined in any standard.</p>
