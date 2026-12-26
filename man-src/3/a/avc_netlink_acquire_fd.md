---

title: "avc_netlink_acquire_fd(3)"
name: "avc_netlink_acquire_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_netlink_acquire_fd/"
description: "avc_netlink_open, avc_netlink_close, avc_netlink_acquire_fd, avc_netlink_release_fd, avc_netlink_check_nb, avc_netlink_loop – SELinux netlink processing"
---

<p>avc_netlink_open, avc_netlink_close, avc_netlink_acquire_fd, avc_netlink_release_fd, avc_netlink_check_nb, avc_netlink_loop – SELinux netlink processing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_netlink_open(int blocking);
void avc_netlink_close(void);
int avc_netlink_acquire_fd(void);
void avc_netlink_release_fd(void);
void avc_netlink_loop(void);
int avc_netlink_check_nb(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions enable applications to handle notification of SELinux events via netlink. The userspace AVC normally checks for netlink messages on each call to <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3). Applications may wish to override this behavior and check for notification separately, for example in a <b><a href="/docs/linux/man/2-select/">select</a></b>(2) loop. These functions also permit netlink monitoring without requiring a call to <b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3).</p>
<p><b>avc_netlink_open</b>() opens a netlink socket to receive SELinux notifications. The socket descriptor is stored internally; use <b><a href="/docs/linux/man/3-avc_netlink_acquire_fd/">avc_netlink_acquire_fd</a></b>(3) to take ownership of it in application code. The <i>blocking</i> argument controls whether the O_NONBLOCK flag is set on the socket descriptor. <b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3) calls this function internally, specifying non-blocking behavior.</p>
<p><b>avc_netlink_close</b>() closes the netlink socket. This function is called automatically by <b><a href="/docs/linux/man/3-avc_destroy/">avc_destroy</a></b>(3).</p>
<p><b>avc_netlink_acquire_fd</b>() returns the netlink socket descriptor number and informs the userspace AVC not to check the socket descriptor automatically on calls to <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3). If no such socket descriptor exists, <b><a href="/docs/linux/man/3-avc_netlink_acquire_fd/">avc_netlink_acquire_fd</a></b>(3) will first call <b><a href="/docs/linux/man/3-avc_netlink_open/">avc_netlink_open</a></b>(3) and then return the resulting fd.</p>
<p><b>avc_netlink_release_fd</b>() returns control of the netlink socket to the userspace AVC, re-enabling automatic processing of notifications.</p>
<p><b>avc_netlink_check_nb</b>() checks the netlink socket for pending messages and processes them. Callbacks for policyload and enforcing changes will be called; see <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3). This function does not block.</p>
<p><b>avc_netlink_loop</b>() enters a loop blocking on the netlink socket and processing messages as they are received. This function will not return unless an error occurs on the socket, in which case the socket is closed.</p> <h2>RETURN VALUE</h2>
<p><b>avc_netlink_acquire_fd</b>() returns a non-negative file descriptor number on success. Other functions with a return value return zero on success. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>AUTHOR</h2>
<p>Originally KaiGai Kohei. Updated by Mike Palmiotto &lt;mike.palmiotto@crunchydata.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
