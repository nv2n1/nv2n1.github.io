---
title: "rfcomm(7)"
name: "rfcomm"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rfcomm/"
description: "rfcomm – RFCOMM protocol"
---

<p>rfcomm - RFCOMM protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;bluetooth/bluetooth.h&gt;
#include &lt;bluetooth/rfcomm.h&gt;
rfcomm_socket = socket(PF_BLUETOOTH, SOCK_STREAM, BTPROTO_RFCOMM);</code></pre><h2>DESCRIPTION</h2>
<p>The RFCOMM protocol provides emulation of serial ports over the L2CAP(7) protocol. The protocol is based on the ETSI standard TS 07.10.</p>
<p>RFCOMM is a simple transport protocol, with additional provisions for emulating the 9 circuits of RS-232 (EIATIA-232-E) serial ports.</p> <h2>SOCKET ADDRESS</h2> 
<pre>struct sockaddr_rc {
    sa_family_t rc_family;
    unsigned short rc_bdaddr;
    unsigned char rc_channel;
};
</pre>
<p>Example:</p> 
<pre>struct sockaddr_rc addr;
memset(&amp;addr, 0, sizeof(addr));
addr.rc_family = AF_BLUETOOTH;
bacpy(&amp;addr.rc_bdaddr, bdaddr);
addr.rc_channel = channel;
</pre>
<h2>SOCKET OPTIONS</h2>
<p>The socket options listed below can be set by using <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> with the socket level set to SOL_BLUETOOTH.</p> <h3>BT_SECURITY (since Linux 2.6.30)</h3>
<p>Channel security level, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Security Level</td> <td style="border-right-style: solid;">Link Key Type</td> <td>Encryption</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_SDP</b></td> <td style="border-right-style: solid;">0 (SDP Only)</td> <td style="border-right-style: solid;">None</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_LOW</b></td> <td style="border-right-style: solid;">1 (Low)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Not required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_MEDIUM</b></td> <td style="border-right-style: solid;">2 (Medium - default)</td> <td style="border-right-style: solid;">Unauthenticated</td> <td>Desired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_SECURITY_HIGH</b></td> <td style="border-right-style: solid;">3 (High)</td> <td style="border-right-style: solid;">Authenticated</td> <td>Required</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_SECURITY_FIPS</b> (since Linux 3.15)</td> <td style="border-right-style: solid;">4 (Secure Only)</td> <td style="border-right-style: solid;">Authenticated (P-256 based Secure Simple Pairing and Secure Authentication)</td> <td>Required</td> </tr>
</table>
<p>Example:</p> 
<pre>int level = BT_SECURITY_HIGH;
int err = setsockopt(rfcomm_socket, SOL_BLUETOOTH, BT_SECURITY, &amp;level,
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
int err = setsockopt(rfcomm_socket, SOL_BLUETOOTH, BT_DEFER_SETUP,
                     &amp;defer_setup, sizeof(defer_setup));
if (err == -1) {
    perror(&quot;setsockopt&quot;);
    return err;
}
err = listen(rfcomm_socket, 5);
if (err) {
    perror(&quot;listen&quot;);
    return err;
}
struct sockaddr_rc remote_addr = {0};
socklen_t addr_len = sizeof(remote_addr);
int new_socket = accept(rfcomm_socket, (struct sockaddr*)&amp;remote_addr,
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
</table> <h3>BT_CHANNEL_POLICY (since Linux 3.10)</h3>
<p>High-speed (AMP) channel policy, possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_ONLY</b></td> <td style="border-right-style: solid;">0 (default)</td> <td>BR/EDR only</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_PREFERRED</b></td> <td style="border-right-style: solid;">1</td> <td>BR/EDR Preferred</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_CHANNEL_POLICY_BREDR_PREFERRED</b></td> <td style="border-right-style: solid;">2</td> <td>AMP Preferred</td> </tr>
</table> <h3>BT_PHY (since Linux 5.10)</h3>
<p>Channel supported PHY(s), possible values:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 0</td> <td>BR 1Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 1</td> <td>BR 1Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_1M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 2</td> <td>BR 1Mbps 5SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 3</td> <td>EDR 2Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 4</td> <td>EDR 2Mbps 3SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_2M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 5</td> <td>EDR 2Mbps 5SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_1SLOT</b></td> <td style="border-right-style: solid;">BIT 6</td> <td>EDR 3Mbps 1SLOT</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_3SLOT</b></td> <td style="border-right-style: solid;">BIT 7</td> <td>EDR 3Mbps 3SLOT</td> </tr> <tr> <td style="border-right-style: solid;"><b>BT_PHY_BR_3M_5SLOT</b></td> <td style="border-right-style: solid;">BIT 8</td> <td>EDR 3Mbps 5SLOT</td> </tr>
</table> <h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7), <a href="/docs/linux/man/1-rctest/">rctest</a>(1)</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
