---
title: "sco(7)"
name: "sco"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sco/"
description: "sco – SCO transport"
---

<p>sco - SCO transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;bluetooth/bluetooth.h&gt;
#include &lt;bluetooth/sco.h&gt;
sco_socket = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_SCO);</code></pre><h2>DESCRIPTION</h2>
<p>The SCO logical transport, is a symmetric, point-to-point transport between the Central and a specific Peripheral. The SCO logical transport reserves slots and can therefore be considered as a circuit-switched connection between the Central and the Peripheral.</p>
<p>In addition to the reserved slots, when eSCO is supported, a retransmission window follows immediately after. Together, the reserved slots and the retransmission window form the complete eSCO window.</p> <h2>SOCKET ADDRESS</h2> 
<pre>struct sockaddr_sco {
    sa_family_t     sco_family;
    bdaddr_t        sco_bdaddr;
};
</pre>
<p>Example:</p> 
<pre>struct sockaddr_sco addr;
memset(&amp;addr, 0, sizeof(addr));
addr.sco_family = AF_BLUETOOTH;
bacpy(&amp;addr.sco_bdaddr, bdaddr);
</pre>
<h2>SOCKET OPTIONS (SOL_BLUETOOTH)</h2>
<p>The socket options listed below can be set by using <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> with the socket level set to SOL_BLUETOOTH.</p> <h3>BT_SECURITY (since Linux 2.6.30)</h3>
<p>Channel security level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Security Level</td> <td style="border-right-style: solid;">Link Key Type</td> <td>Encryption</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_SDP</b></td> <td style="border-right-style: solid;">0 (SDP Only)</td> <td style="border-right-style: solid;">None</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_LOW</b></td> <td style="border-right-style: solid;">1 (Low)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_MEDIUM</b></td> <td style="border-right-style: solid;">2 (Medium - default)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Desired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_HIGH</b></td> <td style="border-right-style: solid;">3 (High)</td> <td style="border-right-style: solid;">Authenticated</td> <td>Required</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_SECURITY_FIPS</b> (since Linux 3.15)</td> <td style="border-right-style: solid;">4 (Secure Only)</td> <td style="border-right-style: solid;">Authenticated (P-256 based Secure Simple Pairing and Secure Authentication)</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int level = BT_SECURITY_HIGH;
int err = setsockopt(sco_socket, SOL_BLUETOOTH, BT_SECURITY, &amp;level,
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
int err = setsockopt(sco_socket, SOL_BLUETOOTH, BT_DEFER_SETUP,
                     &amp;defer_setup, sizeof(defer_setup));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return err;
}
err = listen(sco_socket, 5);
if (err) {
    perror(&quot;listen&quot;);
    return err;
}
struct sockaddr_sco remote_addr = {0};
socklen_t addr_len = sizeof(remote_addr);
int new_socket = accept(sco_socket, (struct sockaddr*)&amp;remote_addr,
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
<h3>BT_VOICE (since Linux 3.11)</h3>
<p>Transport voice settings, possible values:</p> 
<pre>struct bt_voice {
    uint16_t setting;
};
</pre>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_VOICE_TRANSPARENT</b></td> <td style="border-right-style: solid;">0x0003</td> <td>Transparent output</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_VOICE_CVSD_16BIT</b></td> <td style="border-right-style: solid;">0x0060</td> <td>C-VSD output PCM 16-bit input</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_VOICE_TRANSPARENT_16BIT</b></td> <td style="border-right-style: solid;">0x0063</td> <td>Transparent output PCM 16-bit input</td> </tr>
</table>
<p>Example:</p> 
<pre>struct bt_voice voice;
memset(&amp;voice, 0, sizeof(voice));
voice.setting = BT_VOICE_TRANSPARENT;
int err = setsockopt(sco_socket, SOL_BLUETOOTH, BT_VOICE, &amp;voice,
                     sizeof(voice));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return 1;
}
</pre>
<h3>BT_PKT_STATUS (since Linux 5.9)</h3>
<p>Enable reporting packet status via <i>BT_SCM_PKT_STATUS</i> CMSG on received packets. Possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0</b></td> <td>Disable (default)</td> </tr> <tr> <td style="border-right-style: solid;"><b>1</b></td> <td>Enable</td> </tr>
</table> <dl> 
<dt><b>BT_SCM_PKT_STATUS</b></dt> 
<dd>Level <b>SOL_BLUETOOTH</b> CMSG with data:</dd>
</dl> 
<pre>uint8_t pkt_status;
</pre>
<p>The values are equal to the &quot;Packet_Status_Flag&quot; defined in Core Specification v6.0 Sec. 5.4.3 pp. 1877:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pkt_status</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x0</b></td> <td>Correctly received data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x1</b></td> <td>Possibly invalid data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x2</b></td> <td>No data received</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x3</b></td> <td>Data partially lost</td> </tr>
</table><h3>BT_PHY (since Linux 5.10)</h3>
<p>Transport supported PHY(s), read-only (no setsockopt support). Possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 0</td> <td>BR 1Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 1</td> <td>BR 1Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 3</td> <td>EDR 2Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 4</td> <td>EDR 2Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 6</td> <td>EDR 3Mbps 1SLOT</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 7</td> <td>EDR 3Mbps 3SLOT</td> </tr>
</table> <h3>BT_CODEC (since Linux 5.14)</h3>
<p>Transport codec offload, possible values:</p> 
<pre>struct bt_codec {
    uint8_t id;
    uint16_t cid;
    uint16_t vid;
    uint8_t data_path_id;
    uint8_t num_caps;
    struct codec_caps {
        uint8_t len;
        uint8_t data[];
    } caps[];
} __attribute__((packed));
struct bt_codecs {
    uint8_t num_codecs;
    struct bt_codec codecs[];
} __attribute__((packed));
</pre>
<p>Example:</p> 
<pre>char buffer[sizeof(struct bt_codecs) + sizeof(struct bt_codec)];
struct bt_codec *codecs = (void *)buffer;
memset(codecs, 0, sizeof(codecs));
codec-&gt;num_codecs = 1;
codecs-&gt;codecs[0].id = 0x05;
codecs-&gt;codecs[0].data_path_id = 1;
int err = setsockopt(sco_socket, SOL_BLUETOOTH, BT_CODEC, codecs,
                     sizeof(buffer));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return 1;
}
</pre>
<h2>SOCKET OPTIONS (SOL_SOCKET)</h2>
<p><b>SOL_SOCKET</b> level socket options that modify generic socket features (<b>SO_SNDBUF</b>, <b>SO_RCVBUF</b>, etc.) have their usual meaning, see <b><a href="/docs/linux/man/7-socket/">socket</a>(7)</b>.</p>
<p>The <b>SOL_SOCKET</b> level SCO socket options that have Bluetooth-specific handling in kernel are listed below.</p> <h3>SO_TIMESTAMPING, SO_TIMESTAMP, SO_TIMESTAMPNS</h3>
<p>See &lt;https://docs.kernel.org/networking/timestamping.html&gt;</p>
<p>For SCO sockets, software RX timestamps are supported. Software TX timestamps (SOF_TIMESTAMPING_TX_SOFTWARE) are supported since Linux 6.15.</p>
<p>The software RX timestamp is the time when the kernel received the packet from the controller driver.</p>
<p>The <b>SCM_TSTAMP_SND</b> timestamp is emitted when packet is sent to the controller driver.</p>
<p>The <b>SCM_TSTAMP_COMPLETION</b> timestamp is emitted when controller reports the packet completed. Completion timestamps are only supported on controllers that have SCO flow control. Other TX timestamp types are not supported.</p>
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
<p>The following ioctls with operation specific for SCO sockets are available.</p> <h3>SIOCETHTOOL (since Linux 6.16-rc1)</h3>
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
sk = socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_SCO);
if (sk &lt; 0)
    goto error;
if (ioctl(sk, SIOCETHTOOL, &amp;ifr))
    goto error;
sof_available = cmd.so_timestamping;
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7), scotest(1)</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
