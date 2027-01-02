---
title: "pam_debuginfo(8)"
name: "pam_debuginfo"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_debuginfo/"
description: "pam_debuginfo – PAM module logging information for debugging"
---

<p>pam_debuginfo – PAM module logging information for debugging</p> <h2>SYNOPSIS</h2>
<pre><code>pam_debuginfo.so [...]</code></pre><h2>DESCRIPTION</h2>
<p>This is a PAM module which logs a lot of useful information for debugging. It logs the following information:</p>

<p>•Service name</p>

<p>•PAM type</p>

<p>•PAM flags</p>

<p>•UID</p>

<p>•EUID</p>

<p>•PAM items</p>

<p>•SELinux status</p>

<p>•NoNewPrivs status</p> <h2>OPTIONS</h2>
<p><b>loglevel=</b><i>level</i></p>
<p>Define with which <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) level the information should be printed. Valid values are debug, info, notice, warning, error, critical, alert and emerg.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b>, <b>session</b>) are provided.</p> <h2>RETURN VALUES</h2>
<p>PAM_IGNORE</p>
<p>Returned by all service types.</p> <h2>EXAMPLES</h2>
<p>Add the following line to e.g. /etc/pam.d/login to log all information via <b>syslog</b>(8):</p>
 <pre>      auth     optional  pam_debuginfo.so
      account  optional  pam_debuginfo.so
      password optional  pam_debuginfo.so
      session  optional  pam_debuginfo.so
    </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p> <h2>AUTHOR</h2>
<p>pam_debuginfo was written by Thorsten Kukuk &lt;kukuk@suse.com&gt;.</p>
