---
title: "tipc-bearer(8)"
name: "tipc-bearer"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-bearer/"
description: "tipc-bearer – show or modify TIPC bearers"
---

<p>tipc-bearer – show or modify TIPC bearers</p>
 <h2>SYNOPSIS</h2>
<p>tipc bearer add media udp name NAME remoteip REMOTEIP</p><p>tipc bearer enable [ domain DOMAIN ] [ priority PRIORITY ] media { { eth | ib } device DEVICE } | { udp name NAME localip LOCALIP [ localport LOCALPORT ] [ remoteip REMOTEIP ] [ remoteport REMOTEPORT ] }</p><p>tipc bearer disable media { { eth | ib } device DEVICE } | { udp name NAME }</p><p>tipc bearer set { priority PRIORITY | tolerance TOLERANCE | window WINDOW } media { { eth | ib } device DEVICE } | { udp name NAME }</p><p>tipc bearer get [ priority | tolerance | window ] media { { eth | ib } device DEVICE } | { udp name NAME [ localip | localport | remoteip | remoteport ] }</p><p>tipc bearer list</p><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc bearer --help</b> will show bearer help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.</dd>
</dl> <h2>DESCRIPTION</h2> <h3>Bearer identification</h3>
<dl> 
<dt><b>media </b><i>MEDIA</i></dt> 
<dd>Specifies the TIPC media type for a particular bearer to operate on. Different media types have different ways of identifying a unique bearer. For example, <b>ib </b>and <b>eth</b> identify a bearer with a <i>DEVICE</i> while <b>udp</b> identifies a bearer with a <i>LOCALIP </i>and a <i>NAME</i> <p><b>ib</b> - Infiniband</p> <p><b>eth</b> - Ethernet</p> <p><b>udp</b> - User Datagram Protocol (UDP)</p>   </dd> 
<dt><b>name </b><i>NAME</i></dt> 
<dd>Logical bearer identifier valid for bearers on <b>udp</b> media.  </dd> 
<dt><b>device </b><i>DEVICE</i></dt> 
<dd>Physical bearer device valid for bearers on <b>eth</b> and <b>ib</b> media.  </dd>
</dl> <h3>Bearer properties</h3>
<dl> 
<dt><b>domain</b></dt> 
<dd>The addressing domain (region) in which a bearer will establish links and accept link establish requests.  </dd> 
<dt><b>priority</b></dt> 
<dd>Default link priority inherited by all links subsequently established over a bearer. A single bearer can only host one link to a particular node. This means the default link priority for a bearer typically affects which bearer to use when communicating with a particular node in a multi-bearer setup. For more info about link priority see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd> 
<dt><b>tolerance</b></dt> 
<dd>Default link tolerance inherited by all links subsequently established over a bearer. For more info about link tolerance see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd> 
<dt><b>window</b></dt> 
<dd>Default link window inherited by all links subsequently established over a bearer. For more info about the link window size see <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8)  </dd>
</dl> <h3>UDP bearer options</h3>
<dl> 
<dt><b>localip </b><i>LOCALIP</i></dt> 
<dd>Specify a local IPv4/IPv6 address for a <b>udp</b> bearer.  </dd> 
<dt><b>localport </b><i>LOCALPORT</i></dt> 
<dd>Specify the local port for a <b>udp</b> bearer. The default port 6118 is used if no port is specified.  </dd> 
<dt><b>remoteip </b><i>REMOTEIP</i></dt> 
<dd>Specify a remote IP for a <b>udp</b> bearer. If no remote IP is specified a <b>udp</b> bearer runs in multicast mode and tries to auto-discover its neighbours. The multicast IP address is generated based on the TIPC network ID. If a remote IP is specified the <b>udp</b> bearer runs in point-to-point mode. <p>Multiple <b>remoteip</b> addresses can be added via the <b>bearer add</b> command. Adding one or more unicast <b>remoteip</b> addresses to an existing <b>udp</b> bearer puts the bearer in replicast mode where IP multicast is emulated by sending multiple unicast messages to each configured <b>remoteip.</b> When a peer sees a TIPC discovery message from an unknown peer the peer address is automatically added to the <b>remoteip</b> (replicast) list, thus only one side of a link needs to be manually configured. A <b>remoteip</b> address cannot be added to a multicast bearer.</p>  </dd> 
<dt><b>remoteport </b><i>REMOTEPORT</i></dt> 
<dd>Specify the remote port for a <b>udp</b> bearer. The default port 6118 is used if no port is specified.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-link/">tipc-link</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
