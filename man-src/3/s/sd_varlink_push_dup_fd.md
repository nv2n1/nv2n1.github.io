---
title: "sd_varlink_push_dup_fd(3)"
name: "sd_varlink_push_dup_fd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_push_dup_fd/"
description: "sd_varlink_push_fd, sd_varlink_push_dup_fd – Submit a file descriptor to send along with the next outgoing Varlink message"
---

<p>sd_varlink_push_fd, sd_varlink_push_dup_fd – Submit a file descriptor to send along with the next outgoing Varlink message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_push_fd(sd_varlink *link, int fd);
int sd_varlink_push_dup_fd(sd_varlink *link, int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_push_fd()</b> submits a file descriptor to send along with the next outgoing Varlink message. Takes a Varlink connection object and a file descriptor as parameter. The file descriptor is not duplicated, and hence ownership of the file descriptor is passed to the Varlink connection object (only on success; on failure the caller retains ownership). Once the file descriptor has been written to the underlying transport socket it is automatically closed. The calling application code should not touch the file descriptor or close it on its own, otherwise it will interfere with the Varlink protocol implementation. This call is only supported if the backing transport supports file descriptor passing (effectively this means the functionality is supported on local <b>AF_UNIX</b> only), and the concept is not part of the Varlink protocol, but simply a feature of the underlying transport.</p>
<p><b>sd_varlink_push_dup_fd()</b> is identical to <b>sd_varlink_push_fd()</b>, except that the file descriptor is duplicated automatically, and the calling application code hence retains ownership of the provided file descriptor, and must close it on its own.</p>
<p>Note that file descriptor passing is only permitted after a call to <b>sd_varlink_set_allow_fd_passing_output()</b> that enables it, otherwise these calls will fail with <b>-EPERM</b>.</p>
<p>Note that on Linux a maximum of 253 file descriptors may be enqueued on <b>AF_UNIX</b> sockets at once. Attempting to enqueue more on a single Varlink message will fail with <b>-ENOBUFS</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_varlink_push_fd()</b> and <b>sd_varlink_push_dup_fd()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-EBADF</b></p>
<p>The provided file descriptor is not valid.</p>
<p><b>-EPERM</b></p>
<p>File descriptor passing has not been enabled via <b>sd_varlink_set_allow_fd_passing_output()</b>.</p>
<p><b>-ENOBUFS</b></p>
<p>The maximum of 253 file descriptors have already been submitted for the next outgoing Varlink message, no further descriptors may be enqueued for this message.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_push_fd()</b> and <b>sd_varlink_push_dup_fd()</b> were added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3)</p>
