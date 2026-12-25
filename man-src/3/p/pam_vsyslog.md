---
title: "pam_vsyslog(3)"
name: "pam_vsyslog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_vsyslog/"
description: "pam_syslog, pam_vsyslog – send messages to the system logger"
---

<p>pam_syslog, pam_vsyslog – send messages to the system logger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;syslog.h&gt;
#include &lt;security/pam_ext.h&gt;
void
    pam_syslog(const pam_handle_t *pamh,
    int priority,
    const char *fmt, ...);
void
    pam_vsyslog(const pam_handle_t *pamh,
    int priority,
    const char *fmt,
    va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_syslog</b> function logs messages using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) and is intended for internal use by Linux-PAM and PAM service modules. The <i>priority</i> argument is formed by ORing the facility and the level values as documented in the <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) manual page.</p>
<p>The <b>pam_vsyslog</b> function performs the same task as <b>pam_syslog()</b> with the difference that it takes a set of arguments which have been obtained using the <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) variable argument list macros.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_syslog</b> and <b>pam_vsyslog</b> functions are Linux-PAM extensions.</p>
