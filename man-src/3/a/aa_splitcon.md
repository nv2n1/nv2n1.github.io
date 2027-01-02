---
title: "aa_splitcon(3)"
name: "aa_splitcon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aa_splitcon/"
description: "aa_splitcon – split the confinement context into a label and mode"
---

<p>aa_splitcon – split the confinement context into a label and mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
char *aa_splitcon(char *con, char **mode);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The <b>aa_splitcon()</b> function splits a confinement context into separate label and mode strings. The @con string is modified so that the label portion is NUL terminated. The enforcement mode is also NUL terminated and the parenthesis surrounding the mode are removed. If @mode is non-NULL, it will point to the first character in the enforcement mode string on success.</p>
<p>The Linux kernel's /proc/&lt;PID&gt;/attr/current interface appends a trailing newline character to AppArmor contexts that are read from that file. If @con contains a single trailing newline character, it will be stripped by <b>aa_splitcon()</b> prior to all other processing.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first character in the label string. NULL is returned on error.</p> <h2>EXAMPLE</h2>
<pre> Context                        Label               Mode 
 -----------------------------  ------------------  -------
 unconfined                     unconfined          NULL
 unconfined\n                   unconfined          NULL
 /bin/ping (enforce)            /bin/ping           enforce
 /bin/ping (enforce)\n          /bin/ping           enforce
 /usr/sbin/rsyslogd (complain)  /usr/sbin/rsyslogd  complain
</pre> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>aa_getcon</b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>
