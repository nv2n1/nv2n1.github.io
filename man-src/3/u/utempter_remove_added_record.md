---
title: "utempter_remove_added_record(3)"
name: "utempter_remove_added_record"
section: "3"
letter: "u"
url: "/docs/linux/man/3-utempter_remove_added_record/"
description: "utempter_add_record, utempter_remove_added_record, utempter_remove_record, utempter_set_helper – utempter interface"
---

<p><code>utempter_add_record</code>, <code>utempter_remove_added_record</code>, <code>utempter_remove_record</code>, <code>utempter_set_helper</code> – utempter interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utempter.h&gt;
int
utempter_add_record(int fd, const char *host);
int
utempter_remove_added_record(void);
int
utempter_remove_record(int fd);
void
utempter_set_helper(const char *pathname);</code></pre><h2>DESCRIPTION</h2>
<p><code>utempter_add_record</code>() function adds a login record to the database for the TTY belonging to the pseudo-terminal master file descriptor <var>fd</var>, using the username corresponding with the real user ID of the calling process and the optional hostname <var>host</var>. This function spawns a privileged process to perform the actual logging.</p>
<p><code>utempter_remove_record</code>() function marks the login session as being closed for the TTY belonging to the pseudo-terminal master file descriptor <var>fd</var>. This function spawns a privileged process to perform the actual logging.</p>
<p><code>utempter_remove_added_record</code>() function has the same properties as the previously mentioned function, except that it uses an internally cached value of the file descriptor passed to the login functions.</p>
<p><code>utempter_set_helper</code>() function changes default helper path to the specified value. The pointer passed to this function must remain valid all the time while utempter interface is in use.</p> <h2>RETURN VALUES</h2>
<p>On error, zero is returned. On success, a non-zero value is returned.</p> <h2>NOTES</h2>
<p>During execution of the privileged process spawned by these functions, SIGCHLD signal handler will be temporarily set to the default action.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-pututline/">pututline</a>(3), <a href="/docs/linux/man/3-sigaction/">sigaction</a>(3), <a href="/docs/linux/man/3-updwtmp/">updwtmp</a>(3).</p> <h2>HISTORY</h2>
<p>These functions appeared in ALT Linux Sisyphus in October 2001.</p>
