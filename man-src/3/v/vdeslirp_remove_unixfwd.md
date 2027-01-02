---
title: "vdeslirp_remove_unixfwd(3)"
name: "vdeslirp_remove_unixfwd"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vdeslirp_remove_unixfwd/"
description: "vdeslirp_add_fwd, vdeslirp_remove_fwd, vdeslirp_add_unixfwd, vdeslirp_remove_unixfwd, vdeslirp_add_cmdexec – simple API for slirp, port forwarding"
---

<p>vdeslirp_add_fwd, vdeslirp_remove_fwd, vdeslirp_add_unixfwd, vdeslirp_remove_unixfwd, vdeslirp_add_cmdexec – simple API for slirp, port forwarding</p> <h2>SYNOPSIS</h2>
<pre><code>#include *libvdeslirp.h*
int vdeslirp_add_fwd(struct vdeslirp *slirp, int is_udp, struct in_addr host_addr, int host_port, struct in_addr guest_addr, int guest_port);
int vdeslirp_remove_fwd(struct vdeslirp *slirp, int is_udp, struct in_addr host_addr, int host_port);
int vdeslirp_add_unixfwd(struct vdeslirp *slirp, char *path, struct in_addr guest_addr, int guest_port);
int vdeslirp_remove_unixfwd(struct vdeslirp *slirp, struct in_addr guest_addr, int guest_port);
int vdeslirp_add_cmdexec(struct vdeslirp *slirp, const char *cmdline, struct in_addr *guest_addr, int guest_port);
int vdeslirp_remove_cmdexec(struct vdeslirp *slirp, struct in_addr guest_addr, int guest_port);</code></pre><h2>DESCRIPTION</h2>
<p>Slirp, see libvdelirp(3), is a TCP/IP emulator. Slirp generates a virtual network using standard user privileges (no need for root access of CAP_NET_ADMIN). These functions manage port forwarding services.</p>
<p><b>vdeslirp_add_fwd</b> and <b>vdeslirp_remove_fwd</b> respectively add and remove udp or tcp port forwarding services (depending upon the value of is_udp). <i>host_addr</i> and <i>host_port</i> are the IP address and port number bound for the service in the host system. All the connections or datagrams to <i>host_addr</i> and <i>host_port</i> will be diverted to <i>guest_addr</i> and <i>guest_port</i> in the slirp virtual network.</p>
<p><b>vdeslirp_add_unixfwd</b> and <b>vdeslirp_remove_unixfwd</b> respectively add and remove a forwarding service towards a <b>PF_UNIX</b> stream socket on the hosting system. All the connections from a node of the virtual network to <i>guest_addr</i> and <i>guest_port</i> will be diverted to the <b>PF_UNIX</b> bound to the pathname path. This feature is commonly used to run X-window clients in the virtual network (e.g. the value of path could be <b>/tmp/.X11-unix/X0</b>).</p>
<p>If libslirp does not support <b>slirp_add_unix</b>, <b>vdeslirp_add_unixfwd</b> is implemented by a workaround based on <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1).</p>
<p><b>vdeslirp_cmd_fwd</b> adds a forwarding service to a command. A TCP connection to <i>guest_addr</i> and <i>guest_port</i> activates the command <i>cmdline</i>. Data exchanged on the TCP connection is forwarded as stdin/stdout to the command.</p>
<p><b>vdeslirp_remove_cmdexec</b> removes a command forwarding service.</p> <h2>RETURN VALUE</h2>
<p>All these functions return 0 in case of success, -1 otherwise (and <b>errno</b> is set consequently). <b>vdeslirp_remove_cmdexec</b> and <b>vdeslirp_remove_unixfwd</b> return -1 and set errno to <b>ENOSYS</b> if libslirp does not support <b>slirp_remove_guestfwd</b>.</p> <h2>SEE ALSO</h2>
<p><b>libvdeslirp</b>(3), <b>libvdeslirpcfg</b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to *info@virtualsquare.org*</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
