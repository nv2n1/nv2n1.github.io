---
title: "sd_seat_can_graphical(3)"
name: "sd_seat_can_graphical"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_seat_can_graphical/"
description: "sd_seat_get_active, sd_seat_get_sessions, sd_seat_can_tty, sd_seat_can_graphical – Determine state of a specific seat"
---

<p>sd_seat_get_active, sd_seat_get_sessions, sd_seat_can_tty, sd_seat_can_graphical – Determine state of a specific seat</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-login.h&gt;
int
    sd_seat_get_active(const char *seat,
    char **session,
  uid_t *uid);
int
    sd_seat_get_sessions(const char *seat,
    char ***ret_sessions,
    uid_t **ret_uids,
    unsigned int *ret_n_uids);
int
    sd_seat_can_tty(const char *seat);
int
    sd_seat_can_graphical(const char *seat);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_seat_get_active()</b> may be used to determine which session is currently active on a seat, if there is any. Returns the session identifier and the user identifier of the Unix user the session is belonging to. Either the session or the user identifier parameter can be passed <b>NULL</b>, in case only one of the parameters shall be queried. The returned string needs to be freed with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use.</p>
<p><b>sd_seat_get_sessions()</b> may be used to determine all sessions on the specified seat. Returns two arrays, one (<b>NULL</b> terminated) with the session identifiers of the sessions and one with the user identifiers of the Unix users the sessions belong to. An additional parameter may be used to return the number of entries in the latter array. This value is the same as the return value if the return value is nonnegative. The output parameters may be passed as <b>NULL</b> in case these output values are not needed. The arrays and the strings referenced by them need to be freed with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use. Note that instead of an empty array <b>NULL</b> may be returned and should be considered equivalent to an empty array.</p>
<p><b>sd_seat_can_tty()</b> may be used to determine whether a specific seat provides TTY functionality, i.e. is useful as a text console.</p>
<p><b>sd_seat_can_graphical()</b> may be used to determine whether a specific seat provides graphics functionality, i.e. is useful as a graphics display.</p>
<p>If the <i>seat</i> parameter of any of these functions is passed as <b>NULL</b>, the operation is executed for the seat of the session of the calling process, if there is any.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_seat_get_active()</b> returns 0 or a positive integer. On success, <b>sd_seat_get_sessions()</b> returns the number of entries in the session identifier array. If the test succeeds, <b>sd_seat_can_tty()</b> and <b>sd_seat_can_graphical()</b> return a positive integer, if it fails 0. On failure, these calls return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENODATA</b></p>
<p>The given field is not specified for the described seat.</p>
<p><b>-ENXIO</b></p>
<p>The specified seat is unknown.</p>
<p><b>-EINVAL</b></p>
<p>An input parameter was invalid (out of range, or <b>NULL</b>, where that is not accepted).</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_seat_can_tty()</b> and <b>sd_seat_can_graphical()</b> were added in version 186.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b><a href="/docs/linux/man/3-sd_session_get_seat/">sd_session_get_seat</a></b>(3)</p>
