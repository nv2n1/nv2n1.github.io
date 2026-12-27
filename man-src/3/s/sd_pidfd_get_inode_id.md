---
title: "sd_pidfd_get_inode_id(3)"
name: "sd_pidfd_get_inode_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_pidfd_get_inode_id/"
description: "sd_pidfd_get_inode_id – Acquire the 64-bit inode ID of a PID file descriptor (PIDFD)"
---

<p>sd_pidfd_get_inode_id – Acquire the 64-bit inode ID of a PID file descriptor (PIDFD)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-daemon.h&gt;
int sd_pidfd_get_inode_id(int pidfd, uint64_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_pidfd_get_inode_id()</b> may be invoked to acquire the 64-bit inode ID of a PID file descriptor (PIDFD), which can be used to reliably identify a process for the current boot.</p>
<p>As a typical example, the service manager sets <i>$MAINPIDFDID</i> and <i>$MANAGERPIDFDID</i> environment variables to the inode IDs of the service main process and the service manager itself, respectively, if such functionality is supported by the kernel.</p>
<p>On 64-bit architectures, the inode ID can be directly obtained via a call to <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) on a given pidfd. However, on 32-bit architectures struct stat's .st_ino field is also 32-bit, which similar to PIDs is subject to reuse. Therefore, a second mechanism leveraging <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2) has been added to kernel in v6.14. This helper is added to simplify downstream handling of pidfd/pidfs internals.</p> <h2>RETURN VALUE</h2>
<p>On success, the function returns 0 or a positive integer. On failure, a negative errno-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EOPNOTSUPP</b></p>
<p>The stable PIDFD inode ID is not supported by the running kernel, or the system is 32-bit and <b>name_to_handle_at()</b> is unavailable.</p>
<p><b>-EBADF</b></p>
<p>The specified file descriptor is invalid, or is not a PIDFD.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_pidfd_get_inode_id()</b> was added in version 258.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5)</p>
