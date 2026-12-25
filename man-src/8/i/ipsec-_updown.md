---
title: "ipsec-_updown(8)"
name: "ipsec-_updown"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-_updown/"
description: "ipsec-_updown – routing manipulation script"
---

<p>ipsec-_updown – routing manipulation script</p> <h2>SYNOPSIS</h2>
<pre><code>_updown is invoked by pluto when it has brought up a new
    connection. This script is used to insert the appropriate routing entries
    for IPsec operation on some kernel IPsec stacks, and may do other necessary
    work that is kernel or user specific, such as defining custom firewall
    rules. The interface to the script is documented in the pluto man page.</code></pre><h2>VARIABLES</h2>
<p>The <b>_updown</b> is passed along a number of variables which can be used to act differently based on the information:</p>
<p><i>PLUTO_VERB</i></p>
<p>specifies the name of the operation to be performed, which can be one of <b>prepare-host</b>, <b>prepare-client</b>, <b>up-host</b>, <b>up-client</b>, <b>down-host</b> or <b>down-client</b>. If the address family for security gateway to security gateway communications is IPv6, then a suffix of -v6 is added to this verb.</p>
<p><i>PLUTO_CONNECTION</i></p>
<p>is the name of the connection for which we are routing.</p>
<p><i>PLUTO_NEXT_HOP</i></p>
<p>is the next hop to which packets bound for the peer must be sent.</p>
<p><i>PLUTO_INTERFACE</i></p>
<p>is the name of the real interface used by encrypted traffic and IKE traffic.</p>
<p><i>PLUTO_ME</i></p>
<p>is the IP address of our host.</p>
<p><i>PLUTO_MY_CLIENT</i></p>
<p>is the IP address / count of our client subnet. If the client is just the host, this will be the host's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><i>PLUTO_MY_CLIENT_NET</i></p>
<p>is the IP address of our client net. If the client is just the host, this will be the host's own IP address.</p>
<p><i>PLUTO_MY_CLIENT_MASK</i></p>
<p>is the mask for our client net. If the client is just the host, this will be 255.255.255.255.</p>
<p><i>PLUTO_PEER</i></p>
<p>is the IP address of our peer.</p>
<p><i>PLUTO_PEER_CLIENT</i></p>
<p>is the IP address / count of the peer's client subnet. If the client is just the peer, this will be the peer's own IP address / max (where max is 32 for IPv4 and 128 for IPv6).</p>
<p><i>PLUTO_PEER_CLIENT_NET</i></p>
<p>is the IP address of the peer's client net. If the client is just the peer, this will be the peer's own IP address.</p>
<p><i>PLUTO_PEER_CLIENT_MASK</i></p>
<p>is the mask for the peer's client net. If the client is just the peer, this will be 255.255.255.255.</p>
<p><i>PLUTO_MY_PROTOCOL</i></p>
<p>lists the protocols allowed over this IPsec SA.</p>
<p><i>PLUTO_PEER_PROTOCOL</i></p>
<p>lists the protocols the peer allows over this IPsec SA.</p>
<p><i>PLUTO_MY_PORT</i></p>
<p>lists the ports allowed over this IPsec SA.</p>
<p><i>PLUTO_PEER_PORT</i></p>
<p>lists the ports the peer allows over this IPsec SA.</p>
<p><i>PLUTO_MY_ID</i></p>
<p>lists our id.</p>
<p><i>PLUTO_PEER_ID</i></p>
<p>lists our peer's id.</p>
<p><i>PLUTO_PEER_CA</i></p>
<p>lists the peer's CA.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b>ipsec-pluto</b>(8)</p> <h2>HISTORY</h2>
<p>Man page written for the Linux FreeS/WAN project &lt;<b>https://www.freeswan.org/</b>&gt; by Michael Richardson. Original program written by Henry Spencer.</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
