---
title: "sd_get_machine_names(3)"
name: "sd_get_machine_names"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_get_machine_names/"
description: "sd_get_seats, sd_get_sessions, sd_get_uids, sd_get_machine_names – Determine available seats, sessions, logged in users and virtual machines/containers"
---

<p>sd_get_seats, sd_get_sessions, sd_get_uids, sd_get_machine_names – Determine available seats, sessions, logged in users and virtual machines/containers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-login.h&gt;
int
  sd_get_seats(char ***seats);
int
    sd_get_sessions(char ***sessions);
int sd_get_uids(uid_t **users);
int
    sd_get_machine_names(char ***machines);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_get_seats()</b> may be used to determine all currently available local seats. Returns the number of seat identifiers and if the input pointer is non-<b>NULL</b>, a <b>NULL</b>-terminated array of seat identifiers is stored at the address. The returned array and all strings it references need to be freed with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use. Note that instead of an empty array <b>NULL</b> may be returned and should be considered equivalent to an empty array.</p>
<p>Similarly, <b>sd_get_sessions()</b> may be used to determine all current login sessions.</p>
<p>Similarly, <b>sd_get_uids()</b> may be used to determine all Unix users who currently have login sessions.</p>
<p>Similarly, <b>sd_get_machine_names()</b> may be used to determine all current virtual machines and containers on the system.</p>
<p>Note that the returned lists are not sorted and in an undefined order.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_get_seats()</b>, <b>sd_get_sessions()</b>, <b>sd_get_uids()</b> and <b>sd_get_machine_names()</b> return the number of entries in the arrays. On failure, these calls return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_get_machine_names()</b> was added in version 203.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b><a href="/docs/linux/man/3-sd_session_get_seat/">sd_session_get_seat</a></b>(3)</p>
