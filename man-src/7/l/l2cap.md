---
title: "l2cap(7)"
name: "l2cap"
section: "7"
letter: "l"
url: "/docs/linux/man/7-l2cap/"
description: "l2cap – L2CAP protocol"
---

<p>l2cap - L2CAP protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;bluetooth/bluetooth.h&gt;
#include &lt;bluetooth/l2cap.h&gt;
l2cap_socket = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_L2CAP);</code></pre><h2>DESCRIPTION</h2>
<p>L2CAP is a protocol that provides an interface for higher-level protocols to send and receive data over a Bluetooth connection. L2CAP sits on top of the Bluetooth Host Controller Interface (HCI) and provides a set of channels that can be used by higher-level protocols to transmit data.</p>
<p>L2CAP provides a number of services to higher-level protocols, including segmentation and reassembly of large data packets and flow control to prevent overloading of the receiver. L2CAP also supports multiple channels per connection, allowing for concurrent data transmission using different protocols.</p> <h2>SOCKET ADDRESS</h2> 
<pre>struct sockaddr_l2 {
    sa_family_t     l2_family;
    unsigned short  l2_psm;
    bdaddr_t        l2_bdaddr;
    unsigned short  l2_cid;
    uint8_t         l2_bdaddr_type;
};
</pre>
<p>Example:</p> 
<pre>struct sockaddr_l2 addr;
memset(&amp;addr, 0, sizeof(addr));
addr.l2_family = AF_BLUETOOTH;
bacpy(&amp;addr.l2_bdaddr, bdaddr);
if (cid)
    addr.l2_cid = htobs(cid);
else
    addr.l2_psm = htobs(psm);
addr.l2_bdaddr_type = bdaddr_type;
</pre>
<h2>SOCKET OPTIONS (SOL_BLUETOOTH)</h2>
<p>The socket options listed below can be set by using <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> with the socket level set to SOL_BLUETOOTH.</p> <h3>BT_SECURITY (since Linux 2.6.30)</h3>
<p>Channel security level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Security Level</td> <td style="border-right-style: solid;">Link Key Type</td> <td>Encryption</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_SDP</b></td> <td style="border-right-style: solid;">0 (SDP Only)</td> <td style="border-right-style: solid;">None</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_LOW</b></td> <td style="border-right-style: solid;">1 (Low)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_MEDIUM</b></td> <td style="border-right-style: solid;">2 (Medium - default)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Desired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_HIGH</b></td> <td style="border-right-style: solid;">3 (High)</td> <td style="border-right-style: solid;">Authenticated</td> <td>Required</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_SECURITY_FIPS</b> (since Linux 3.15)</td> <td style="border-right-style: solid;">4 (Secure Only)</td> <td style="border-right-style: solid;">Authenticated (P-256 based Secure Simple Pairing and Secure Authentication)</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int level = BT_SECURITY_HIGH;
int err = setsockopt(l2cap_socket, SOL_BLUETOOTH, BT_SECURITY, &amp;level,
                     sizeof(level));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return 1;
}
</pre>
<h3>BT_DEFER_SETUP (since Linux 2.6.30)</h3>
<p>Channel defer connection setup, this control if the connection procedure needs to be authorized by userspace before responding which allows authorization at profile level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Description</td> <td>Authorization</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0</b></td> <td style="border-right-style: solid;">Disable (default)</td> <td>Not required</td> </tr> <tr> <td style="border-right-style: solid;"><b>1</b></td> <td style="border-right-style: solid;">Enable</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int defer_setup = 1;
int err = setsockopt(l2cap_socket, SOL_BLUETOOTH, BT_DEFER_SETUP,
                     &amp;defer_setup, sizeof(defer_setup));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return err;
}
err = listen(l2cap_socket, 5);
if (err) {
    perror(&quot;listen&quot;);
    return err;
}
struct sockaddr_l2 remote_addr = {0};
socklen_t addr_len = sizeof(remote_addr);
int new_socket = accept(l2cap_socket, (struct sockaddr*)&amp;remote_addr,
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
<h3>BT_FLUSHABLE (since Linux 2.6.39)</h3>
<p>Channel flushable flag, this control if the channel data can be flushed or not, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_FLUSHABLE_OFF</b></td> <td style="border-right-style: solid;">0x00 (default)</td> <td>Do not flush data</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_FLUSHABLE_ON</b></td> <td style="border-right-style: solid;">0x01</td> <td>Flush data</td> </tr>
</table> <h3>BT_POWER (since Linux 3.1)</h3>
<p>Channel power policy, this control if the channel shall force exit of sniff mode or not, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_POWER_FORCE_ACTIVE_OFF</b></td> <td style="border-right-style: solid;">0x00</td> <td>Don't force exit of sniff mode</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_POWER_FORCE_ACTIVE_ON</b></td> <td style="border-right-style: solid;">0x01 (default)</td> <td>Force exit of sniff mode</td> </tr>
</table> <h3>BT_CHANNEL_POLICY (since Linux 3.10)</h3>
<p>High-speed (AMP) channel policy, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_ONLY</b></td> <td style="border-right-style: solid;">0 (default)</td> <td>BR/EDR only</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_PREFERRED</b></td> <td style="border-right-style: solid;">1</td> <td>BR/EDR Preferred</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_PREFERRED</b></td> <td style="border-right-style: solid;">2</td> <td>AMP Preferred</td> </tr>
</table> <h3>BT_PHY (since Linux 5.10)</h3>
<p>Channel supported PHY(s), possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 0</td> <td>BR 1Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 1</td> <td>BR 1Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 2</td> <td>BR 1Mbps 5SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 3</td> <td>EDR 2Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 4</td> <td>EDR 2Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 5</td> <td>EDR 2Mbps 5SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 6</td> <td>EDR 3Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 7</td> <td>EDR 3Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 8</td> <td>EDR 3Mbps 5SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_LE_1M_TX</b></td> <td style="border-right-style: solid;">BIT 9</td> <td>LE 1Mbps TX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_LE_1M_RX</b></td> <td style="border-right-style: solid;">BIT 10</td> <td>LE 1Mbps RX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_LE_2M_TX</b></td> <td style="border-right-style: solid;">BIT 11</td> <td>LE 2Mbps TX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_LE_2M_RX</b></td> <td style="border-right-style: solid;">BIT 12</td> <td>LE 2Mbps RX</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_LE_CODED_TX</b></td> <td style="border-right-style: solid;">BIT 13</td> <td>LE Coded TX</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_PHY_LE_CODED_RX</b></td> <td style="border-right-style: solid;">BIT 14</td> <td>LE Coded RX</td> </tr>
</table> <h3>BT_MODE (since Linux 5.10)</h3>
<p>Channel Mode, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Description</td> <td>Link</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_MODE_BASIC</b></td> <td style="border-right-style: solid;">0x00 (default)</td> <td style="border-right-style: solid;">Basic mode</td> <td>Any</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_MODE_ERTM</b></td> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Enhanced Retransmission mode</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_MODE_STREAM</b></td> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Stream mode</td> <td>BR/EDR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_MODE_LE_FLOWCTL</b></td> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Credit based flow control mode</td> <td>LE</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_MODE_EXT_FLOWCTL</b></td> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Extended Credit based flow control mode</td> <td>Any</td> </tr>
</table> <h2>SOCKET OPTIONS (SOL_SOCKET)</h2>
<p><b>SOL_SOCKET</b> level socket options that modify generic socket features (<b>SO_SNDBUF</b>, <b>SO_RCVBUF</b>, etc.) have their usual meaning, see <b><a href="/docs/linux/man/7-socket/">socket</a>(7)</b>.</p>
<p>The <b>SOL_SOCKET</b> level L2CAP socket options that have Bluetooth-specific handling in kernel are listed below.</p> <h3>SO_TIMESTAMPING, SO_TIMESTAMP, SO_TIMESTAMPNS</h3>
<p>See &lt;https://docs.kernel.org/networking/timestamping.html&gt;</p>
<p>For L2CAP sockets, software RX timestamps are supported. Software TX timestamps (SOF_TIMESTAMPING_TX_SOFTWARE, SOF_TIMESTAMPING_TX_COMPLETION) are supported since Linux 6.15.</p>
<p>The software RX timestamp is the time when the kernel received the packet from the controller driver.</p>
<p>The <b>SCM_TSTAMP_SND</b> timestamp is emitted when packet is sent to the controller driver. The <b>SCM_TSTAMP_COMPLETION</b> timestamp is emitted when controller reports the packet completed. Other TX timestamp types are not supported.</p>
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
    SOF_TIMESTAMPING_TX_COMPLETION |
    SOF_TIMESTAMPING_OPT_ID;
setsockopt(fd, SOL_SOCKET, SO_TIMESTAMPING, &amp;flags, sizeof(flags));
</pre>
<p>Example (Read TX timestamps):</p> 
<pre>union {
    char buf[2 * CMSG_SPACE(sizeof(struct scm_timestamping))];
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
<p>The following ioctls with operation specific for L2CAP sockets are available.</p> <h3>SIOCETHTOOL (since Linux 6.16-rc1)</h3>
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
sk = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_L2CAP);
if (sk &lt; 0)
    goto error;
if (ioctl(sk, SIOCETHTOOL, &amp;ifr))
    goto error;
sof_available = cmd.so_timestamping;
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7), <a href="/docs/linux/man/1-l2test/">l2test</a>(1)</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
