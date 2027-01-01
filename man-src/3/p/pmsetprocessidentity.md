---
title: "pmSetProcessIdentity(3)"
name: "pmsetprocessidentity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsetprocessidentity/"
description: "pmSetProcessIdentity – set process user and group id"
---

<p><b>pmSetProcessIdentity</b> - set process user and group id</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmSetProcessIdentity(const char *<i>username</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmSetProcessIdentity</b> provides a platform-independent method to set the user id of a process to that matching <i>username</i>.</p>
<p>If possible (when the caller is already running as root) <b>pmSetProcessIdentity</b> will set the group id of the process to that of the matching user, e.g. using <i>username</i> and <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3).</p>
<p>A return value of 0 indicates success, otherwise the return value is an error code that may be decoded with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
<p><b>pmSetProcessIdentity</b> is most often used in conjunction with <b>pmGetUsername</b>(3) at process start up.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b>pmGetUsername</b>(3), <b><a href="/docs/linux/man/3-setgid/">setgid</a></b>(3) and <b><a href="/docs/linux/man/3-setuid/">setuid</a></b>(3).</p>
