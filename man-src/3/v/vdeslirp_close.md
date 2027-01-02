---
title: "vdeslirp_close(3)"
name: "vdeslirp_close"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vdeslirp_close/"
description: "vdeslirp_open, vdeslirp_send, vdeslirp_recv, vdeslirp_fd, vdeslirp_close – simple API for slirp"
---

<p>vdeslirp_open, vdeslirp_send, vdeslirp_recv, vdeslirp_fd, vdeslirp_close – simple API for slirp</p> <h2>SYNOPSIS</h2>
<pre><code>#include *libvdeslirp.h*
struct vdeslirp *vdeslirp_open(SlirpConfig *cfg);
ssize_t vdeslirp_send(struct vdeslirp *slirp, const void *buf, size_t count);
ssize_t vdeslirp_recv(struct vdeslirp *slirp, void *buf, size_t count);
int vdeslirp_fd(struct vdeslirp *slirp);
int vdeslirp_close(struct vdeslirp *slirp);</code></pre><p>These functions are provided by libvdeslirp. Link with -lvdeslirp.</p><h2>DESCRIPTION</h2>
<p>Slirp is a TCP/IP emulator. Slirp generates a virtual network using standard user privileges (no need for root access or CAP_NET_ADMIN). This implementation uses libslirp.</p>
<p><b>vdeslirp_open</b> creates a slirp network. The <b>SlirpConfig</b> structure is defined by libslirp and contains the following fields:</p>
<dl> 
 
<dd> <pre>typedef struct SlirpConfig {
    /* Version must be provided */
    uint32_t version;
    /*
     * Fields introduced in SlirpConfig version 1 begin
     */
    int restricted;
    bool in_enabled;
    struct in_addr vnetwork;
    struct in_addr vnetmask;
    struct in_addr vhost;
    bool in6_enabled;
    struct in6_addr vprefix_addr6;
    uint8_t vprefix_len;
    struct in6_addr vhost6;
    const char *vhostname;
    const char *tftp_server_name;
    const char *tftp_path;
    const char *bootfile;
    struct in_addr vdhcp_start;
    struct in_addr vnameserver;
    struct in6_addr vnameserver6;
    const char **vdnssearch;
    const char *vdomainname;
    /* Default: IF_MTU_DEFAULT */
    size_t if_mtu;
    /* Default: IF_MRU_DEFAULT */
    size_t if_mru;
    /* Prohibit connecting to 127.0.0.1:* */
    bool disable_host_loopback;
    /*
     * Enable emulation code (*warning*: this code isn't safe, it is not
     * recommended to enable it)
     */
    bool enable_emu;
    /*
     * Fields introduced in SlirpConfig version 2 begin
     */
} SlirpConfig;
    </pre> </dd>
</dl>
<p><b>libvdeslirp</b> provides helper functions to fill in the fields of this structure, see <b>libvdeslirpcfg</b>(3).</p>
<p>Programs using <b>libvdeslirp</b> can send and receive packets using <b>vdeslirp_send</b> and <b>vdeslirp_recv</b> as if they were connected to host network (commonly the Internet) by a NAT/Masquerading router. <b>vdeslirp_fd</b> provides a valid file descriptor which can be used to wait for incoming packets (using select or poll) and <b>vdeslirp_close</b> terminates a slirp network created by <b>vdeslirp_open</b>.</p> <h2>RETURN VALUE</h2>
<p><b>vdeslirp_open</b> returns the <b>struct vdeslirp</b> pointer in case of success. NULL is returned otherwise. The return value of <b>vdeslirp_open</b> is the descriptor that must be passed as first argument to all the other functions of this man page. <b>vdeslirp_send</b> and <b>vdeslirp_recv</b> return the number of bytes sent or received, -1 in case of error. <b>vdeslirp_fd</b> returns a valid file descriptor which can be used to wait for incoming packets (using select or poll). <b>vdeslirp_close</b> returns zero in case of success, -1 in case of error. In case of failure, <b>errno</b> is set to indicate the type of error.</p> <h2>SEE ALSO</h2>
<p><b>libvdeslirpfwd</b>(3), <b>libvdeslirpcfg</b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to *info@virtualsquare.org*</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
