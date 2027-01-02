---
title: "iso(7)"
name: "iso"
section: "7"
letter: "i"
url: "/docs/linux/man/7-iso/"
description: "iso – ISO transport"
---

<p>iso - ISO transport</p> <h2>SYNOPSIS (since Linux 6.0 [experimental])</h2> 
<pre>#include &lt;sys/socket.h&gt;
#include &lt;bluetooth/bluetooth.h&gt;
#include &lt;bluetooth/iso.h&gt;
iso_socket = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_ISO);
</pre>
<h2>DESCRIPTION</h2>
<p>Bluetooth Isochronous Channels is a feature introduced in Bluetooth 5.2 that allow for the transmission of multiple, synchronized audio streams between devices.</p>
<p>For unicast/multi-stream audio, connected isochronous group (CIG), and connected isochronous stream (CIS) are used. A CIG is created by the central and it can include one or more CISs. A CIS is a point-to-point data transportation stream between a central and a certain peripheral, and is a bidirectional communication protocol with acknowledgment.</p>
<p>For broadcast audio, broadcast isochronous group (BIG) and broadcast isochronous stream (BIS) are used. There are two types of devices: isochronous broadcaster and synchronized receiver. A BIG is created by an isochronous broadcaster, and it can include one or more BISs. A BIS is a one-to-many data transportation stream.</p> <h2>SOCKET ADDRESS</h2> 
<pre>struct sockaddr_iso_bc {
    bdaddr_t        bc_bdaddr;
    uint8_t         bc_bdaddr_type;
    uint8_t         bc_sid;
    uint8_t         bc_num_bis;
    uint8_t         bc_bis[ISO_MAX_NUM_BIS];
};
struct sockaddr_iso {
    sa_family_t     iso_family;
    bdaddr_t        iso_bdaddr;
    uint8_t         iso_bdaddr_type;
    struct sockaddr_iso_bc iso_bc[];
};
</pre>
<p>Unicast example:</p> 
<pre>struct sockaddr_iso addr;
memset(&amp;addr, 0, sizeof(addr));
addr.iso_family = AF_BLUETOOTH;
bacpy(&amp;addr.iso_bdaddr, bdaddr);
addr.iso_bdaddr_type = BDADDR_LE_PUBLIC;
</pre>
<p>Broadcast example:</p> 
<pre>struct sockaddr_iso *addr;
size_t addr_len;
addr_len = sizeof(*addr) + sizeof(*addr-&gt;iso_bc);
memset(addr, 0, addr_len);
addr-&gt;iso_family = AF_BLUETOOTH;
bacpy(&amp;addr-&gt;iso_bdaddr, bdaddr);
addr-&gt;iso_bdaddr_type = BDADDR_LE_PUBLIC;
</pre>
<p>Broadcast Source (Broadcaster) example:</p> 
<pre>struct sockaddr_iso *addr;
size_t addr_len;
addr_len = sizeof(*addr) + sizeof(*addr-&gt;iso_bc);
memset(addr, 0, addr_len);
addr-&gt;iso_family = AF_BLUETOOTH;
/* Set address to BDADR_ANY(00:00:00:00:00:00) */
bacpy(&amp;addr-&gt;iso_bdaddr, BADDR_ANY);
addr-&gt;iso_bdaddr_type = BDADDR_LE_PUBLIC;
/* Connect to Broadcast address */
connect(iso_socket, (struct sockaddr *)addr, addr_len);
</pre>
<p>Broadcast Sink (Receiver) example:</p> 
<pre>struct sockaddr_iso *addr;
size_t addr_len;
addr_len = sizeof(*addr) + sizeof(*addr-&gt;iso_bc);
memset(addr, 0, addr_len);
addr-&gt;iso_family = AF_BLUETOOTH;
/* Set destination to Broadcaster address */
bacpy(&amp;addr-&gt;iso_bdaddr, bdaddr);
addr-&gt;iso_bdaddr_type = BDADDR_LE_PUBLIC;
/* Bind to Broadcaster address */
bind(iso_socket, (struct sockaddr *)addr, addr_len);
</pre>
<p>Broadcast Source (Broadcaster) or Broadcast Sink (Receiver) Periodic Advertising Sync Transfer (PAST):</p> 
<pre>struct sockaddr_iso *addr;
size_t addr_len;
addr_len = sizeof(*addr) + sizeof(*addr-&gt;iso_bc);
memset(addr, 0, addr_len);
addr-&gt;iso_family = AF_BLUETOOTH;
/* Set destination address to PAST destination address */
bacpy(&amp;addr-&gt;iso_bc-&gt;bc_bdaddr, (void *) bdaddr);
addr-&gt;iso_bc-&gt;bc_bdaddr_type = bdaddr_type;
/* Rebind already connected socket to PAST address */
bind(iso_socket, (struct sockaddr *)addr, addr_len);
</pre>
<h2>SOCKET OPTIONS (SOL_BLUETOOTH)</h2>
<p>The socket options listed below can be set by using <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> with the socket level set to SOL_BLUETOOTH.</p> <h3>BT_SECURITY</h3>
<p>Channel security level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Security Level</td> <td style="border-right-style: solid;">Link Key Type</td> <td>Encryption</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_SDP</b></td> <td style="border-right-style: solid;">0 (SDP Only)</td> <td style="border-right-style: solid;">None</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_LOW</b></td> <td style="border-right-style: solid;">1 (Low)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_MEDIUM</b></td> <td style="border-right-style: solid;">2 (Medium - default)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Desired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_HIGH</b></td> <td style="border-right-style: solid;">3 (High)</td> <td style="border-right-style: solid;">Authenticated</td> <td>Required</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_SECURITY_FIPS</b> (since Linux 3.15)</td> <td style="border-right-style: solid;">4 (Secure Only)</td> <td style="border-right-style: solid;">Authenticated (P-256 based Secure Simple Pairing and Secure Authentication)</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int level = BT_SECURITY_HIGH;
int err = setsockopt(iso_socket, SOL_BLUETOOTH, BT_SECURITY, &amp;level,
                     sizeof(level));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return 1;
}
</pre>
<h3>BT_DEFER_SETUP</h3>
<p>Channel defer connection setup, this control if the connection procedure needs to be authorized by userspace before responding which allows authorization at profile level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Description</td> <td>Authorization</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0</b></td> <td style="border-right-style: solid;">Disable (default)</td> <td>Not required</td> </tr> <tr> <td style="border-right-style: solid;"><b>1</b></td> <td style="border-right-style: solid;">Enable</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int defer_setup = 1;
int err = setsockopt(iso_socket, SOL_BLUETOOTH, BT_DEFER_SETUP,
                     &amp;defer_setup, sizeof(defer_setup));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return err;
}
err = listen(iso_socket, 5);
if (err) {
    perror(&quot;listen&quot;);
    return err;
}
struct sockaddr_iso remote_addr = {0};
socklen_t addr_len = sizeof(remote_addr);
int new_socket = accept(iso_socket, (struct sockaddr*)&amp;remote_addr,
                        &amp;addr_len);
if (new_socket &lt; 0) {
    perror(&quot;accept&quot;);
    return new_socket;
}
/* To complete the connection setup of new_socket read 1 byte */
char c;
struct pollfd pfd;
memset(&amp;pfd, 0, sizeof(pfd));
pfd.fd = new_socket;
pfd.events = POLLOUT;
err = poll(&amp;pfd, 1, 0);
if (err) {
    perror(&quot;poll&quot;);
    return err;
}
if (!(pfd.revents &amp; POLLOUT)) {
    err = read(sk, &amp;c, 1);
    if (err &lt; 0) {
        perror(&quot;read&quot;);
        return err;
    }
}
</pre>
<h3>BT_PKT_STATUS</h3>
<p>Enable reporting packet status via <i>BT_SCM_PKT_STATUS</i> CMSG on received packets. Possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0</b></td> <td>Disable (default)</td> </tr> <tr> <td style="border-right-style: solid;"><b>1</b></td> <td>Enable</td> </tr>
</table> <dl> 
<dt><b>BT_SCM_PKT_STATUS</b></dt> 
<dd>Level <b>SOL_BLUETOOTH</b> CMSG with data:</dd>
</dl> 
<pre>uint8_t pkt_status;
</pre>
<p>The values are equal to the &quot;Packet_Status_Flag&quot; defined in Core Specification v6.1, 5.4.5. HCI ISO Data packets:</p>
<p>&lt;https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core-61/out/en/host-controller-interface/host-controller-interface-functional-specification.html#UUID-9b5fb085-278b-5084-ac33-bee2839abe6b&gt;</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pkt_status</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x0</b></td> <td>Valid data. The complete SDU was received correctly.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x1</b></td> <td>Possibly invalid data. The contents of the ISO_SDU_Fragment, may contain errors or part of the SDU may be missing. This is reported as 'data with possible errors'.</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x2</b></td> <td>Part(s) of the SDU were not received correctly. This is reported as 'lost data'.</td> </tr>
</table><h3>BT_PKT_SEQNUM (since Linux 6.17-rc1)</h3>
<p>Enable reporting packet ISO sequence number via <i>BT_SCM_PKT_SEQNUM</i> CMSG on received packets. Possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0</b></td> <td>Disable (default)</td> </tr> <tr> <td style="border-right-style: solid;"><b>1</b></td> <td>Enable</td> </tr>
</table> <dl> 
<dt><b>BT_SCM_PKT_SEQNUM</b></dt> 
<dd>Level <b>SOL_BLUETOOTH</b> CMSG with data:</dd>
</dl> 
<pre>uint16_t pkt_seqnum;
</pre>
<p>The values are equal to the &quot;Packet_Sequence_Number&quot; defined in Core Specification v6.1, 5.4.5. HCI ISO Data packets:</p>
<p>&lt;https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core-61/out/en/host-controller-interface/host-controller-interface-functional-specification.html#UUID-9b5fb085-278b-5084-ac33-bee2839abe6b&gt;</p><p>Example (Enable sequence numbers):</p> 
<pre>uint32_t opt = 1;
if (setsockopt(fd, SOL_BLUETOOTH, BT_PKT_SEQNUM, &amp;opt, sizeof(opt)) &lt; 0)
    goto error;
</pre>
<p>Example (Read packet and its sequence number):</p> 
<pre>char data_buf[256];
uint16_t seqnum;
union {
    char buf[CMSG_SPACE(sizeof(uint16_t))];
    struct cmsghdr align;
} control;
struct iovec data = {
    .iov_base = data_buf,
    .iov_len = sizeof(data_buf),
};
struct msghdr msg = {
    .msg_iov = &amp;data,
    .msg_iovlen = 1,
    .msg_control = control.buf,
    .msg_controllen = sizeof(control.buf),
};
struct scm_timestamping tss;
res = recvmsg(fd, &amp;msg, 0);
if (res &lt; 0)
    goto error;
for (cmsg = CMSG_FIRSTHDR(&amp;msg); cmsg; cmsg = CMSG_NXTHDR(&amp;msg, cmsg)) {
    if (cmsg-&gt;cmsg_level == SOL_BLUETOOTH &amp;&amp; cmsg-&gt;cmsg_type == BT_PKT_SEQNUM)
        memcpy(&amp;seqnum, CMSG_DATA(cmsg), sizeof(seqnum));
}
</pre>
<h2>SOCKET OPTIONS (SOL_SOCKET)</h2>
<p><b>SOL_SOCKET</b> level socket options that modify generic socket features (<b>SO_SNDBUF</b>, <b>SO_RCVBUF</b>, etc.) have their usual meaning, see <b><a href="/docs/linux/man/7-socket/">socket</a>(7)</b>.</p>
<p>The <b>SOL_SOCKET</b> level ISO socket options that have Bluetooth-specific handling in kernel are listed below.</p> <h3>SO_TIMESTAMPING, SO_TIMESTAMP, SO_TIMESTAMPNS</h3>
<p>See &lt;https://docs.kernel.org/networking/timestamping.html&gt;</p>
<p>For ISO sockets, software RX timestamps are supported. Software TX timestamps (SOF_TIMESTAMPING_TX_SOFTWARE) are supported since Linux 6.15.</p>
<p>The software RX timestamp is the time when the kernel received the packet from the controller driver.</p>
<p>The <b>SCM_TSTAMP_SND</b> timestamp is emitted when packet is sent to the controller driver.</p>
<p>The <b>SCM_TSTAMP_COMPLETION</b> timestamp is emitted when controller reports the packet completed. Completion timestamps are only supported on controllers that have ISO flow control. Other TX timestamp types are not supported.</p>
<p>You can use <b>SIOCETHTOOL</b> to query supported flags.</p>
<p>The timestamps are in <b>CLOCK_REALTIME</b> time.</p>
<p>Example (Enable RX timestamping):</p> 
<pre>int flags = SOF_TIMESTAMPING_SOFTWARE |
    SOF_TIMESTAMPING_RX_SOFTWARE;
setsockopt(fd, SOL_SOCKET, SO_TIMESTAMPING, &amp;flags, sizeof(flags));
</pre>
<p>Example (Read packet and its RX timestamp):</p> 
<pre>char data_buf[256];
union {
    char buf[CMSG_SPACE(sizeof(struct scm_timestamping))];
    struct cmsghdr align;
} control;
struct iovec data = {
    .iov_base = data_buf,
    .iov_len = sizeof(data_buf),
};
struct msghdr msg = {
    .msg_iov = &amp;data,
    .msg_iovlen = 1,
    .msg_control = control.buf,
    .msg_controllen = sizeof(control.buf),
};
struct scm_timestamping tss;
res = recvmsg(fd, &amp;msg, MSG_ERRQUEUE | MSG_DONTWAIT);
if (res &lt; 0)
    goto error;
for (cmsg = CMSG_FIRSTHDR(&amp;msg); cmsg; cmsg = CMSG_NXTHDR(&amp;msg, cmsg)) {
    if (cmsg-&gt;cmsg_level == SOL_SOCKET &amp;&amp; cmsg-&gt;cmsg_type == SCM_TIMESTAMPING)
        memcpy(&amp;tss, CMSG_DATA(cmsg), sizeof(tss));
}
tstamp_clock_realtime = tss.ts[0];
</pre>
<p>Example (Enable TX timestamping):</p> 
<pre>int flags = SOF_TIMESTAMPING_SOFTWARE |
    SOF_TIMESTAMPING_TX_SOFTWARE |
    SOF_TIMESTAMPING_OPT_ID;
setsockopt(fd, SOL_SOCKET, SO_TIMESTAMPING, &amp;flags, sizeof(flags));
</pre>
<p>Example (Read TX timestamps):</p> 
<pre>union {
    char buf[CMSG_SPACE(sizeof(struct scm_timestamping))];
    struct cmsghdr align;
} control;
struct iovec data = {
    .iov_base = NULL,
    .iov_len = 0
};
struct msghdr msg = {
    .msg_iov = &amp;data,
    .msg_iovlen = 1,
    .msg_control = control.buf,
    .msg_controllen = sizeof(control.buf),
};
struct cmsghdr *cmsg;
struct scm_timestamping tss;
struct sock_extended_err serr;
int res;
res = recvmsg(fd, &amp;msg, MSG_ERRQUEUE | MSG_DONTWAIT);
if (res &lt; 0)
    goto error;
for (cmsg = CMSG_FIRSTHDR(&amp;msg); cmsg; cmsg = CMSG_NXTHDR(&amp;msg, cmsg)) {
    if (cmsg-&gt;cmsg_level == SOL_SOCKET &amp;&amp; cmsg-&gt;cmsg_type == SCM_TIMESTAMPING)
        memcpy(&amp;tss, CMSG_DATA(cmsg), sizeof(tss));
    else if (cmsg-&gt;cmsg_level == SOL_BLUETOOTH &amp;&amp; cmsg-&gt;cmsg_type == BT_SCM_ERROR)
        memcpy(&amp;serr, CMSG_DATA(cmsg), sizeof(serr));
}
tstamp_clock_realtime = tss.ts[0];
tstamp_type = serr-&gt;ee_info;      /* SCM_TSTAMP_SND or SCM_TSTAMP_COMPLETION */
tstamp_seqnum = serr-&gt;ee_data;
</pre>
<h2>IOCTLS</h2>
<p>The following ioctls with operation specific for ISO sockets are available.</p> <h3>SIOCETHTOOL (since Linux 6.16-rc1)</h3>
<p>Supports only command <i>ETHTOOL_GET_TS_INFO</i>, which may be used to query supported <i>SOF_TIMESTAMPING_*</i> flags. The <i>SOF_TIMESTAMPING_OPT_*</i> flags are always available as applicable.</p>
<p>Example:</p> 
<pre>#include &lt;linux/ethtool.h&gt;
#include &lt;linux/sockios.h&gt;
#include &lt;net/if.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/ioctl.h&gt;
...
struct ifreq ifr = {};
struct ethtool_ts_info cmd = {};
int sk;
snprintf(ifr.ifr_name, sizeof(ifr.ifr_name), &quot;hci0&quot;);
ifr.ifr_data = (void *)&amp;cmd;
cmd.cmd = ETHTOOL_GET_TS_INFO;
sk = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_ISO);
if (sk &lt; 0)
    goto error;
if (ioctl(sk, SIOCETHTOOL, &amp;ifr))
    goto error;
sof_available = cmd.so_timestamping;
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7), isotest(1)</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
