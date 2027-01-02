---
title: "netperfmeter(1)"
name: "netperfmeter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netperfmeter/"
description: "netperfmeter – Network Performance Meter"
---

<p><code>netperfmeter</code> – Network Performance Meter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>netperfmeter</code></td> <td>[Port]</td> </tr>
</table><table> <tr> <td><code>netperfmeter</code></td> <td>[Destination:Port] <code>-control-over-tcp</code> <code>-local=Address[,Address,...]</code> <code>-controllocal=Address[,Address,...]</code> <code>-runtime=Seconds</code> <code>-config=Name</code> <code>-scalar=Name</code> <code>-vector=Name</code> <code>-activenodename=Description</code> <code>-passivenodename=Description</code> <code>-quiet</code> <code>-verbose</code> <code>-verbosity=Level</code> <code>-v6only</code> <code>-pathmgr=name</code> <code>-scheduler=name</code> <code>-sndbuf=bytes</code> <code>-rcvbuf=bytes</code> <code>-tcp</code> <code>-sctp</code> <code>-udp</code> <code>-dccp</code> [FLOWSPEC] [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>netperfmeter</code> is a network performance meter for the UDP, TCP, MPTCP, SCTP and DCCP transport protocols. It simultaneously transmits bidirectional flows to an endpoint and measures the resulting flow bandwidths. The results are written as vector and scalar files.</p> <h2>ARGUMENTS</h2>
<p>The following arguments have to be provided:</p>
<dl> 
<dt>Port</dt> 
<dd>The port number for the passive side's data socket. The port number of the control socket will be port+1. Specifying a port number turns netperfmeter in passive mode, i.e. it will wait for incoming connections.</dd> 
<dt>Destination:Port</dt> 
<dd>Specifies the destination endpoint to connect to. This will turn netperfmeter in active mode, i.e. it will connect to the specified remote endpoint.</dd> 
<dt><code>-control-over-tcp</code></dt> 
<dd>Use TCP instead of SCTP for the control connection. This is useful for NAT traversal.</dd> 
<dt><code>-local=Address[,Address,...]</code></dt> 
<dd>Specifies address(es) of the local *data* endpoint. For TCP, UDP and DCCP, only the first address is used! On an active node, this option applies to the following flows, i.e. it must be set before specifying a flow!</dd> 
<dt><code>-controllocal=Address[,Address,...]</code></dt> 
<dd>Specifies address(es) of the local *control* endpoint (SCTP or TCP). For TCP, only the first address is used!</dd> 
<dt><code>-runtime</code></dt> 
<dd>Specifies the measurement runtime in seconds. After the given time span, netperfmeter will finish the measurement.</dd> 
<dt><code>-config=Name</code></dt> 
<dd>Specifies the name of the configuration file to write. Default is output.config.</dd> 
<dt><code>-vector=Name</code></dt> 
<dd>Specifies the name pattern of the vector files to write. If the suffix of this name is .bz2, the file will be BZip2-compressed on the fly. The vector name is automatically extended to name the flow vector files by adding -&lt;active|passive&gt;-&lt;flow_id&gt;-&lt;stream_id&gt; before the suffix. Default is vector.vec.bz2, hence the name of the vector file for flow 5, stream 2 on the passive node will be vector-passive-00000005-0002.vec.bz2.</dd> 
<dt><code>-scalar=Name</code></dt> 
<dd>Specifies the name pattern of the scalar files to write. If the suffix of this name is .bz2, the file will be BZip2-compressed on the fly. The scalar name is automatically extended to name the flow scalar files by adding -&lt;active|passive&gt;-&lt;flow_id&gt;-&lt;stream_id&gt; before the suffix. Default is scalar.vec.bz2, hence the name of the scalar file for flow 5, stream 2 on the passive node will be scalar-passive-00000005-0002.vec.bz2.</dd> 
<dt><code>-activenodename=Description</code></dt> 
<dd>Sets a textual description of the active node (e.g. Client).</dd> 
<dt><code>-passivenodename=Description</code></dt> 
<dd>Sets a textual description of the passive node (e.g. Server).</dd> 
<dt><code>-quiet</code></dt> 
<dd>Reduces verbosity of log output. May be specified multiple times.</dd> 
<dt><code>-verbose</code></dt> 
<dd>Increases verbosity of log output. May be specified multiple times.</dd> 
<dt><code>-verbosity=Level</code></dt> 
<dd>Sets the verbosity of the log output to a given level, from 0 (lowest) to 6 (highest).</dd> 
<dt><code>-v6only</code></dt> 
<dd>Use sockets with IPv6 only (by setting IPV6_V6ONLY socket option).</dd> 
<dt><code>-pathmgr=name</code></dt> 
<dd>Set MPTCP path manager for the passive node (MPTCP for Linux only. Requires socket options kernel patch!). On an active node, this option applies to the following flows, i.e. it must be set before specifying a flow!</dd> 
<dt><code>-scheduler=name</code></dt> 
<dd>Set MPTCP scheduler for the passive node (MPTCP for Linux only. Requires socket options kernel patch!). On an active node, this option applies to the following flows, i.e. it must be set before specifying a flow!</dd> 
<dt>rcvbuf=bytes</dt> 
<dd>Sets the receiver buffer size (on the listening socket) to the given number of bytes.</dd> 
<dt>sndbuf=bytes</dt> 
<dd>Sets the sender buffer size (on the listening socket) to the given number of bytes.</dd> 
<dt><code>-sctp</code></dt> 
<dd>Establish a new SCTP association. The streams of this association must be specified by one or more FLOWSPEC specifications as following parameters.</dd> 
<dt><code>-tcp</code></dt> 
<dd>Establish a new TCP or MPTCP connection. The flow of this connection must be specified by a FLOWSPEC specification as following parameter. MPTCP support in NetPerfMeter is realized as additional &quot;MPTCP&quot; socket (i.e. another TCP socket, but bound to another port number and with CMT enabled). That is, for MPTCP usage, it must contain the option cmt=mptcp (see below) to usage the MPTCP socket instead of the TCP socket.</dd> 
<dt><code>-udp</code></dt> 
<dd>Establish a new UDP connection. The flow of this connection must be specified by a FLOWSPEC specification as following parameter.</dd> 
<dt><code>-dccp</code></dt> 
<dd>Establish a new DCCP connection. The flow of this connection must be specified by a FLOWSPEC specification as following parameter. Note, that DCCP is not available on all platforms yet. Currently, only Linux provides DCCP in its official kernel.</dd> 
<dt>FLOWSPEC</dt> 
<dd>Specifies a new flow. The format is: outgoing_frame_rate:outgoing_frame_size:incoming_frame_rate:incoming_frame_size:option:... The first four parameters (outgoing_frame_rate:outgoing_frame_size:incoming_frame_rate:incoming_frame_size:option) may be substituted by the option &quot;default&quot;, creating a flow with some more or less useful default parameters. <dl> 
<dt>outgoing_frame_rate</dt> 
<dd>The frame rate of the outgoing transfer (i.e. active node to passive node). If set to const0, the sender will be saturarted, i.e. it will try to send as much as possible.</dd> 
<dt>outgoing_frame_size</dt> 
<dd>The frame size of the outgoing transfer (i.e. active node to passive node). If set to const0, there will be *no* data transmission in this direction.</dd> 
<dt>incoming_frame_rate</dt> 
<dd>The frame rate of the incoming transfer (i.e. passive node to active node). See outgoing_frame_rate for details.</dd> 
<dt>incoming_frame_size</dt> 
<dd>The frame size of the incoming transfer (i.e. active node to passive node). See outgoing_frame_size for details.</dd> 
<dt>Possible options:</dt> 
<dd> <dl> 
<dt>id=Flow Identifier</dt> 
<dd>Sets an ID number for the flow. The IDs within a measurement must be unique!</dd> 
<dt>description=Description</dt> 
<dd>Sets a textual description of the flow (e.g. HTTP-Flow). Do not use spaces in the description!</dd> 
<dt>maxmsgsize=Bytes</dt> 
<dd>Splits frames into messages of at most the given number of bytes. Messages may not exceed 65535 bytes.</dd> 
<dt>defragtimeout=Milliseconds</dt> 
<dd>Messages not received within this timeout after the last successfully received message are accounted as lost. NOTE: this also happens if the transport protocol is reliable and the message is actually received later!</dd> 
<dt>unordered=Fraction</dt> 
<dd>Specifies the fraction of the messages that will be sent in unordered mode (SCTP only).</dd> 
<dt>ordered=Fraction</dt> 
<dd>Specifies the fraction of the messages that will be sent in ordered mode (SCTP only).</dd> 
<dt>reliable=Fraction</dt> 
<dd>Specifies the fraction of the messages that will be sent in reliable mode (SCTP only).</dd> 
<dt>unreliable=Fraction</dt> 
<dd>Specifies the fraction of the messages that will be sent in unreliable mode (SCTP only).</dd> 
<dt>rtx_timeout=Milliseconds</dt> 
<dd>Sets the retransmission timeout for unreliable messages (SCTP only; not available on all platforms!)</dd> 
<dt>rtx_trials=Trials</dt> 
<dd>Sets the retransmission trials for unreliable messages (SCTP only; not available on all platforms!)</dd> 
<dt>rcvbuf=Bytes</dt> 
<dd>Sets the receiver buffer size to the given number of bytes.</dd> 
<dt>sndbuf=Bytes</dt> 
<dd>Sets the sender buffer size to the given number of bytes.</dd> 
<dt>onoff=t1,t2,...[,repeat]</dt> 
<dd>A list of time stamps when the flow should be activated or deactivated. If onoff is given, the flow is off at startup. At t1, it will be turned on; at t2, it will be turned off, etc.. Time stamps can be given as absolute values (e.g. onoff=0,10,30 - to turn on at t=0, turn off at t=10 and turn on again at t=30 until end of measurement) or relative values (e.g. on=10,+30,+60 - to turn on at t=10, turn off at t=40 and turn on again at t=100 until end of measurement). A repetition of the list is possible with the keyword &quot;repeat&quot; at the end of the list. Then, all values need to be relative values and the number of items must be even.</dd> 
<dt>error_on_abort=on|off</dt> 
<dd>By default, the active side stops with an error when a transmission tails (e.g. on connection abort). This parameter turns this behaviour on or off.</dd> 
<dt>nodelay=on|off</dt> 
<dd>Deactivate Nagle algorithm (TCP and SCTP only; default: off).</dd> 
<dt>debug=on|off</dt> 
<dd>Set debug mode on socket (currently: MPTCP for Linux only. Requires socket options kernel patch!).</dd> 
<dt>ndiffports=number</dt> 
<dd>Set number of different MPTCP subflows (MPTCP for Linux only. Requires socket options kernel patch!).</dd> 
<dt><code>-v6only</code></dt> 
<dd>Use socket with IPv6 only (by setting IPV6_V6ONLY socket option).</dd> 
<dt>pathmgr=name</dt> 
<dd>Set MPTCP path manager (MPTCP for Linux only. Requires socket options kernel patch!).</dd> 
<dt>scheduler=name</dt> 
<dd>Set MPTCP scheduler (MPTCP for Linux only. Requires socket options kernel patch!).</dd> 
<dt>cc=name</dt> 
<dd>Set congestion control name (TCP and MPTCP for Linux only).</dd> 
<dt>cmt=off|cmt|cmtrpv1|cmtrpv2|like-mptcp|mptcp-like|mptcp</dt> 
<dd>Configures usage of Concurrent Multipath Transfer (CMT): off (turned off; default), cmt (independent paths), cmtrpv1 (CMT/RPv1), cmtrpv1 (CMT/RPv2), mptcp/like-mptcp/mptcp-like (MPTCP), 0-255 (custom value). Currently only supported by CMT-SCTP on FreeBSD systems and MPTCP on Linux systems. Note: CMT for MPTCP always uses MPTCP congestion control.</dd> </dl> </dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Some netperfmeter usage examples:</p>
<dl> 
<dt>netperfmeter 9000</dt> 
<dd>Start in passive mode, i.e. accepting connections, on port 9000.</dd> 
<dt>netperfmeter 172.16.255.254:9000 -vector=output.vec.bz2 -scalar=output.sca.bz2 -sctp const5:exp1000:const3:exp500:description=&quot;Alpha&quot;:onoff=+10 const5:exp1000:const3:exp500:description=&quot;Beta&quot;:onoff=+30 -tcp const5:exp1000:const3:exp500:description=&quot;Gamma&quot;:onoff=+60 -runtime=300</dt> 
<dd>Start in active mode, i.e. establish connection to 172.16.255.254, port 9000. Frames will be segmented into messages of up to 4096 bytes. Write vectors to output.vec.bz2 (BZip2-compressed). Write scalars to output.sca.bz2 (BZip2-compressed). Establish SCTP association. At t=10s, start flow &quot;Alpha&quot; as first stream of this association, using a frame rate of 5 (constant) and average frame size of 1000 bytes (negative exponential distribution) for the outgoing data and a frame rate of 3 (constant) and average frame size of 500 bytes (negative exponential distribution) for the incoming data. At t=30s, start flow &quot;Beta&quot; as second stream on the SCTP association (same parameters as flow &quot;Alpha&quot;). Start TCP connection. At t=60s, start flow &quot;Gamma&quot; over the TCP connection (same parameters as flow &quot;Alpha&quot;). At t=300s, stop the measurement.</dd> 
<dt>netperfmeter 172.16.255.254:9000 -control-over-tcp -tcp const2:const1000</dt> 
<dd>Start in active mode, i.e. establish connection to 172.16.255.254, port 9000. The control connection uses TCP instead of SCTP.</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>
