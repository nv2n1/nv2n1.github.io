---
title: "hci(7)"
name: "hci"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hci/"
description: "hci – Bluetooth HCI protocol"
---

<p>hci - Bluetooth HCI protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;bluetooth/bluetooth.h&gt;
#include &lt;bluetooth/hci.h&gt;
hci_socket = socket(PF_BLUETOOTH, SOCK_RAW, BTPROTO_HCI);</code></pre><h2>DESCRIPTION</h2>
<p>Bluetooth Host Controller Interface (HCI) is the standard protocol to communicate with Bluetooth adapters. HCI protocol provides a uniform command method for the Host to access Controller capabilities and to control connections to other Controllers.</p> <h2>SOCKET ADDRESS</h2> 
<pre>struct sockaddr_hci {
    sa_family_t    hci_family;
    unsigned short hci_dev;
    unsigned short hci_channel;
};
</pre>
<p>Possible values for hci_channel:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Define</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_CHANNEL_RAW</b></td> <td style="border-right-style: solid;">0x00</td> <td>Raw channel - Used for raw HCI communication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_CHANNEL_USER</b></td> <td style="border-right-style: solid;">0x01</td> <td>User channel - Used for userspace HCI communication (disables kernel processing)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_CHANNEL_MONITOR</b></td> <td style="border-right-style: solid;">0x02</td> <td>Monitor channel - Used for monitoring HCI traffic (<a href="/docs/linux/man/1-btmon/">btmon</a>(1))</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_CHANNEL_CONTROL</b></td> <td style="border-right-style: solid;">0x03</td> <td>Control channel - Used to manage local adapters (bluetoothd(7))</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_CHANNEL_LOGGING</b></td> <td style="border-right-style: solid;">0x04</td> <td>Logging channel - Used to inject logging messages (bluetoothd(7))</td> </tr>
</table>
<p>Example:</p> 
<pre>struct sockaddr_hci addr;
memset(&amp;addr, 0, sizeof(addr));
addr.hci_family = AF_BLUETOOTH;
addr.hci_dev = HCI_DEV_NONE;
addr.hci_channel = HCI_CHANNEL_CONTROL;
</pre>
<h2>SOCKET OPTIONS</h2>
<p>The socket options listed below can be set by using <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> with the socket level set to SOL_BLUETOOTH or SOL_HCI (HCI_FILTER).</p> <h3>HCI_FILTER (since Linux 2.6)</h3>
<p>Filter by HCI events, requires hci_channel to be set to HCI_CHANNEL_RAW, possible values:</p> 
<pre>struct hci_filter {
    uint32_t type_mask;
    uint32_t event_mask[2];
    uint16_t opcode;
};
</pre>
<p>Example:</p> 
<pre>struct hci_filter flt;
memset(&amp;flt, 0, sizeof(flt));
flt.type_mask = 1 &lt;&lt; BT_H4_EVT_PKT;
flt.event_mask[0] = 0xffffffff;
flt.event_mask[1] = 0xffffffff;
setsockopt(fd, SOL_HCI, HCI_FILTER, &amp;flt, sizeof(flt));
</pre>
<h3>BT_SNDBUF (since Linux 5.16)</h3>
<p>Set send buffer size, requires hci_channel to be set to HCI_CHANNEL_MONITOR, HCI_CHANNEL_CONTROL or HCI_CHANNEL_LOGGING.</p>
<p>Default value is 1028.</p>
<p>Example:</p> 
<pre>uint16_t mtu = UINT16_MAX;
int err;
err = setsockopt(fd, SOL_BLUETOOTH, BT_SNDMTU, &amp;mtu, sizeof(mtu));
</pre>
<h3>BT_RCVBUF (since Linux 5.16)</h3>
<p>Set receive buffer size, requires hci_channel to be set to HCI_CHANNEL_MONITOR, HCI_CHANNEL_CONTROL or HCI_CHANNEL_LOGGING.</p>
<p>Default value is 1028.</p>
<p>Example:</p> 
<pre>uint16_t mtu;
socklen_t len;
int err;
len = sizeof(mtu);
err = getsockopt(sock, SOL_BLUETOOTH, BT_RCVMTU, mtu, &amp;len);
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7)</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
