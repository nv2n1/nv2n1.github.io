---
title: "icmp(4)"
name: "icmp"
section: "4"
letter: "i"
url: "/docs/linux/man/4-icmp/"
description: "icmp – Internet Control Message Protocol"
---

<p><code>icmp</code> – Internet Control Message Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
int
socket(AF_INET, SOCK_RAW, proto);</code></pre><h2>DESCRIPTION</h2>
<p>ICMP is the error and control message protocol used by IP and the Internet protocol family. It may be accessed through a “raw socket” for network monitoring and diagnostic functions. The <var>proto</var> parameter to the socket call to create an ICMP socket is obtained from <a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a>(3). ICMP sockets are connectionless, and are normally used with the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) calls, though the <a href="/docs/linux/man/2-connect/">connect</a>(2) call may also be used to fix the destination for future packets (in which case the <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-recv/">recv</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) or <a href="/docs/linux/man/2-send/">send</a>(2) system calls may be used).</p>
<p>Outgoing packets automatically have an IP header prepended to them (based on the destination address). Incoming packets are received with the IP header and options intact.</p> <h3>Types</h3>
<p>ICMP messages are classified according to the type and code fields present in the ICMP header. The abbreviations for the types and codes may be used in rules in pf.conf(5). The following types are defined:</p>
<table> <tr> <td><b>Num</b></td> <td><b>Abbrev.</b></td> <td><b>Description</b></td> </tr> <tr> <td>0</td> <td>echorep</td> <td>Echo reply</td> </tr> <tr> <td>3</td> <td>unreach</td> <td>Destination unreachable</td> </tr> <tr> <td>4</td> <td>squench</td> <td>Packet loss, slow down</td> </tr> <tr> <td>5</td> <td>redir</td> <td>Shorter route exists</td> </tr> <tr> <td>6</td> <td>althost</td> <td>Alternate host address</td> </tr> <tr> <td>8</td> <td>echoreq</td> <td>Echo request</td> </tr> <tr> <td>9</td> <td>routeradv</td> <td>Router advertisement</td> </tr> <tr> <td>10</td> <td>routersol</td> <td>Router solicitation</td> </tr> <tr> <td>11</td> <td>timex</td> <td>Time exceeded</td> </tr> <tr> <td>12</td> <td>paramprob</td> <td>Invalid IP header</td> </tr> <tr> <td>13</td> <td>timereq</td> <td>Timestamp request</td> </tr> <tr> <td>14</td> <td>timerep</td> <td>Timestamp reply</td> </tr> <tr> <td>15</td> <td>inforeq</td> <td>Information request</td> </tr> <tr> <td>16</td> <td>inforep</td> <td>Information reply</td> </tr> <tr> <td>17</td> <td>maskreq</td> <td>Address mask request</td> </tr> <tr> <td>18</td> <td>maskrep</td> <td>Address mask reply</td> </tr> <tr> <td>30</td> <td>trace</td> <td>Traceroute</td> </tr> <tr> <td>31</td> <td>dataconv</td> <td>Data conversion problem</td> </tr> <tr> <td>32</td> <td>mobredir</td> <td>Mobile host redirection</td> </tr> <tr> <td>33</td> <td>ipv6-where</td> <td>IPv6 where-are-you</td> </tr> <tr> <td>34</td> <td>ipv6-here</td> <td>IPv6 i-am-here</td> </tr> <tr> <td>35</td> <td>mobregreq</td> <td>Mobile registration request</td> </tr> <tr> <td>36</td> <td>mobregrep</td> <td>Mobile registration reply</td> </tr> <tr> <td>39</td> <td>skip</td> <td>SKIP</td> </tr> <tr> <td>40</td> <td>photuris</td> <td>Photuris</td> </tr>
</table>
<p>The following codes are defined:</p>
<table> <tr> <td><b>Num</b></td> <td><b>Abbrev.</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>0</td> <td>net-unr</td> <td>unreach</td> <td>Network unreachable</td> </tr> <tr> <td>1</td> <td>host-unr</td> <td>unreach</td> <td>Host unreachable</td> </tr> <tr> <td>2</td> <td>proto-unr</td> <td>unreach</td> <td>Protocol unreachable</td> </tr> <tr> <td>3</td> <td>port-unr</td> <td>unreach</td> <td>Port unreachable</td> </tr> <tr> <td>4</td> <td>needfrag</td> <td>unreach</td> <td>Fragmentation needed but DF bit set</td> </tr> <tr> <td>5</td> <td>srcfail</td> <td>unreach</td> <td>Source routing failed</td> </tr> <tr> <td>6</td> <td>net-unk</td> <td>unreach</td> <td>Network unknown</td> </tr> <tr> <td>7</td> <td>host-unk</td> <td>unreach</td> <td>Host unknown</td> </tr> <tr> <td>8</td> <td>isolate</td> <td>unreach</td> <td>Host isolated</td> </tr> <tr> <td>9</td> <td>net-prohib</td> <td>unreach</td> <td>Network administratively prohibited</td> </tr> <tr> <td>10</td> <td>host-prohib</td> <td>unreach</td> <td>Host administratively prohibited</td> </tr> <tr> <td>11</td> <td>net-tos</td> <td>unreach</td> <td>Invalid TOS for network</td> </tr> <tr> <td>12</td> <td>host-tos</td> <td>unreach</td> <td>Invalid TOS for host</td> </tr> <tr> <td>13</td> <td>filter-prohib</td> <td>unreach</td> <td>Prohibited access</td> </tr> <tr> <td>14</td> <td>host-preced</td> <td>unreach</td> <td>Precedence violation</td> </tr> <tr> <td>15</td> <td>cutoff-preced</td> <td>unreach</td> <td>Precedence cutoff</td> </tr> <tr> <td>0</td> <td>redir-net</td> <td>redir</td> <td>Shorter route for network</td> </tr> <tr> <td>1</td> <td>redir-host</td> <td>redir</td> <td>Shorter route for host</td> </tr> <tr> <td>2</td> <td>redir-tos-net</td> <td>redir</td> <td>Shorter route for TOS and network</td> </tr> <tr> <td>3</td> <td>redir-tos-host</td> <td>redir</td> <td>Shorter route for TOS and host</td> </tr> <tr> <td>0</td> <td>normal-adv</td> <td>routeradv</td> <td>Normal advertisement</td> </tr> <tr> <td>16</td> <td>common-adv</td> <td>routeradv</td> <td>Selective advertisement</td> </tr> <tr> <td>0</td> <td>transit</td> <td>timex</td> <td>Time exceeded in transit</td> </tr> <tr> <td>1</td> <td>reassemb</td> <td>timex</td> <td>Time exceeded in reassembly</td> </tr> <tr> <td>0</td> <td>badhead</td> <td>paramprob</td> <td>Invalid option pointer</td> </tr> <tr> <td>1</td> <td>optmiss</td> <td>paramprob</td> <td>Missing option</td> </tr> <tr> <td>2</td> <td>badlen</td> <td>paramprob</td> <td>Invalid length</td> </tr> <tr> <td>1</td> <td>unknown-ind</td> <td>photuris</td> <td>Unknown security index</td> </tr> <tr> <td>2</td> <td>auth-fail</td> <td>photuris</td> <td>Authentication failed</td> </tr> <tr> <td>3</td> <td>decrypt-fail</td> <td>photuris</td> <td>Decryption failed</td> </tr>
</table> <h3>MIB Variables</h3>
<p>The ICMP protocol implements a number of variables in the <var>net.inet.icmp</var> branch of the sysctl(3) MIB.</p>
<dl> 
<dt><var>maskrepl</var></dt> 
<dd>(<var>boolean</var>) Enable/disable replies to ICMP Address Mask Request packets. Defaults to false.</dd> 
<dt><var>maskfake</var></dt> 
<dd>(<var>unsigned integer</var>) When <var>maskrepl</var> is set and this value is non-zero, it will be used instead of the real address mask when the system replies to an ICMP Address Mask Request packet. Defaults to 0.</dd> 
<dt><var>icmplim</var></dt> 
<dd>(<var>integer</var>) Bandwidth limit for ICMP replies in packets/second. If set to zero, no limiting will occur. Defaults to 200.</dd> 
<dt><var>icmplim_output</var></dt> 
<dd>(<var>boolean</var>) Enable/disable logging of ICMP replies bandwidth limiting. Defaults to true.</dd> 
<dt><var>drop_redirect</var></dt> 
<dd>(<var>boolean</var>) Enable/disable dropping of ICMP Redirect packets. Defaults to false.</dd> 
<dt><var>log_redirect</var></dt> 
<dd>(<var>boolean</var>) Enable/disable logging of ICMP Redirect packets. Defaults to false.</dd> 
<dt><var>bmcastecho</var></dt> 
<dd>(<var>boolean</var>) Enable/disable ICMP replies received via broadcast or multicast. Defaults to false.</dd> 
<dt><var>reply_src</var></dt> 
<dd>(<var>str</var>) An interface name used for the ICMP reply source in response to packets which are not directly addressed to us. By default continue with normal source selection.</dd> 
<dt><var>reply_from_interface</var></dt> 
<dd>(<var>boolean</var>) Use the IP address of the interface the packet came through in for responses to packets which are not directly addressed to us. If enabled, this rule is processed before all others. By default, continue with normal source selection. Enabling this option is particularly useful on routers because it makes external traceroutes show the actual path a packet has taken instead of the possibly different return path.</dd> 
<dt><var>quotelen</var></dt> 
<dd>(<var>integer</var>) Number of bytes from original packet to quote in ICMP reply. This number is internally enforced to be at least 8 bytes (per RFC792) and at most the maximal space left in the ICMP reply mbuf.</dd> 
<dt><var>tstamprepl</var></dt> 
<dd>(<var>boolean</var>) Enable/disable replies to ICMP Timestamp packets. Defaults to true.</dd>
</dl> <h2>ERRORS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EISCONN</code>]</dt> 
<dd>when trying to establish a connection on a socket which already has one, or when trying to send a datagram with the destination address specified and the socket is already connected;</dd> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>when trying to send a datagram, but no destination address is specified, and the socket has not been connected;</dd> 
<dt>[<code>ENOBUFS</code>]</dt> 
<dd>when the system runs out of memory for an internal data structure;</dd> 
<dt>[<code>EADDRNOTAVAIL</code>]</dt> 
<dd>when an attempt is made to create a socket with a network address for which no network interface exists.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), pf.conf(5)</p> <h2>HISTORY</h2>
<p>The <code>icmp</code> protocol appeared in 4.3BSD.</p>
