---
title: "pppoe(8)"
name: "pppoe"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoe/"
description: "pppoe – user-space PPPoE client."
---

<p>pppoe – user-space PPPoE client.</p> <h2>SYNOPSIS</h2>
<p>pppd pty 'pppoe [pppoe_options]' [pppd_options]</p><p>pppoe -A [pppoe_options]</p><h2>DESCRIPTION</h2>
<p><b>pppoe</b> is a user-space client for PPPoE (Point-to-Point Protocol over Ethernet) for Linux and other UNIX systems. <b>pppoe</b> works in concert with the <b>pppd</b> PPP daemon to provide a PPP connection over Ethernet, as is used by many DSL service providers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-I <i>interface</i></b></dt> 
<dd>The <b>-I</b> option specifies the Ethernet interface to use. Under Linux, it is typically <i>eth0</i> or <i>eth1</i>. The interface should be &quot;up&quot; before you start <b>pppoe</b>, but should <i>not</i> be configured to have an IP address.  </dd> 
<dt><b>-T <i>timeout</i></b></dt> 
<dd>The <b>-T</b> option causes <b>pppoe</b> to exit if no session traffic is detected for <i>timeout</i> seconds. I recommend that you use this option as an extra safety measure, but if you do, you should make sure that PPP generates enough traffic so the timeout will normally not be triggered. The best way to do this is to use the <i>lcp-echo-interval</i> option to <b>pppd</b>. You should set the PPPoE timeout to be about four times the LCP echo interval.  </dd> 
<dt><b>-D <i>file_name</i></b></dt> 
<dd>The <b>-D</b> option causes every packet to be dumped to the specified <i>file_name</i>. This is intended for debugging only; it produces huge amounts of output and greatly reduces performance.  </dd> 
<dt><b>-V</b></dt> 
<dd>The <b>-V</b> option causes <b>pppoe</b> to print its version number and exit.  </dd> 
<dt><b>-A</b></dt> 
<dd>The <b>-A</b> option causes <b>pppoe</b> to send a PADI packet and then print the names of access concentrators in each PADO packet it receives. Do not use this option in conjunction with <b>pppd</b>; the <b>-A</b> option is meant to be used interactively to give interesting information about the access concentrator.  </dd> 
<dt><b>-S <i>service_name</i></b></dt> 
<dd>Specifies the desired service name. <b>pppoe</b> will only initiate sessions with access concentrators which can provide the specified service. In most cases, you should <i>not</i> specify this option. Use it only if you know that there are multiple access concentrators or know that you need a specific service name.  </dd> 
<dt><b>-C <i>ac_name</i></b></dt> 
<dd>Specifies the desired access concentrator name. <b>pppoe</b> will only initiate sessions with the specified access concentrator. In most cases, you should <i>not</i> specify this option. Use it only if you know that there are multiple access concentrators. If both the <b>-S</b> and <b>-C</b> options are specified, they must <i>both</i> match for <b>pppoe</b> to initiate a session.  </dd> 
<dt><b>-U</b></dt> 
<dd>Causes <b>pppoe</b> to use the Host-Uniq tag in its discovery packets. This lets you run multiple <b>pppoe</b> daemons without having their discovery packets interfere with one another. You must supply this option to <i>all</i> <b>pppoe</b> daemons if you intend to run multiple daemons simultaneously. The specific Host-Uniq value used is the hexadecimal representation of the <b>pppoe</b> process's PID.  </dd> 
<dt><b>-W value</b></dt> 
<dd>Causes <b>pppoe</b> to use the Host-Uniq tag in its discovery packets, and furthermore to set the value of Host-Uniq to <i>value</i>. Use with caution. Note that <b>-W</b> and <b>-U</b> are mutually-incompatible.  </dd> 
<dt><b>-s</b></dt> 
<dd>Causes <b>pppoe</b> to use <i>synchronous</i> PPP encapsulation. If you use this option, then you <i>must</i> use the <b>sync</b> option with <b>pppd</b>. You are encouraged to use this option if it works, because it greatly reduces the CPU overhead of <b>pppoe</b>. However, it MAY be unreliable on slow machines -- there is a race condition between pppd writing data and pppoe reading it. For this reason, the default setting is asynchronous. If you encounter bugs or crashes with Synchronous PPP, turn it off -- don't e-mail me for support!  </dd> 
<dt><b>-m <i>MSS</i></b></dt> 
<dd>Causes <b>pppoe</b> to <i>clamp</i> the TCP maximum segment size at the specified value. Because of PPPoE overhead, the maximum segment size for PPPoE is smaller than for normal Ethernet encapsulation. This could cause problems for machines on a LAN behind a gateway using PPPoE. If you have a LAN behind a gateway, and the gateway connects to the Internet using PPPoE, you are strongly recommended to use a <b>-m 1412</b> option. This avoids having to set the MTU on all the hosts on the LAN.  </dd> 
<dt><b>-H <i>MAC</i></b></dt> 
<dd>Causes <b>pppoe</b> to use the indicated Ethernet MAC address as the source address for sending packets. <i>MAC</i> must be specified in the <i>AA</i>:<i>BB</i>:<i>CC</i>:<i>DD</i>:<i>EE</i>:<i>FF</i> syntax. If this option is specified, <b>pppoe</b> puts the interface into promiscuous mode.  </dd> 
<dt><b>-p <i>file</i></b></dt> 
<dd>Causes <b>pppoe</b> to write its process-ID to the specified file. This can be used to locate and kill <b>pppoe</b> processes.  </dd> 
<dt><b>-e <i>sess:mac</i></b></dt> 
<dd>Causes <b>pppoe</b> to skip the discovery phase and move directly to the session phase. The session is given by <i>sess</i> and the MAC address of the peer by <i>mac</i>. This mode is <i>not</i> meant for normal use; it is designed only for <b><a href="/docs/linux/man/8-pppoe-server/">pppoe-server</a></b>(8).  </dd> 
<dt><b>-n</b></dt> 
<dd>Causes <b>pppoe</b> not to open a discovery socket. This mode is <i>not</i> meant for normal use; it is designed only for <b><a href="/docs/linux/man/8-pppoe-server/">pppoe-server</a></b>(8).  </dd> 
<dt><b>-k</b></dt> 
<dd>Causes <b>pppoe</b> to terminate an existing session by sending a PADT frame, and then exit. You must use the <b>-e</b> option in conjunction with this option to specify the session to kill. This may be useful for killing sessions when a buggy peer does not realize the session has ended.  </dd> 
<dt><b>-d</b></dt> 
<dd>Causes <b>pppoe</b> to perform discovery and then exit, after printing session information to standard output. The session information is printed in exactly the format expected by the <b>-e</b> option. This option lets you initiate a PPPoE discovery, perform some other work, and then start the actual PPP session. <i>Be careful</i>; if you use this option in a loop, you can create many sessions, which may annoy your peer.  </dd> 
<dt><b>-f disc:sess</b></dt> 
<dd>The <b>-f</b> option sets the Ethernet frame types for PPPoE discovery and session frames. The types are specified as hexadecimal numbers separated by a colon. Standard PPPoE uses frame types 8863:8864. <i>You should not use this option</i> unless you are absolutely sure the peer you are dealing with uses non-standard frame types. If your ISP uses non-standard frame types, complain!  </dd> 
<dt><b>-h</b></dt> 
<dd>The <b>-h</b> option causes <b>pppoe</b> to print usage information and exit.  </dd>
</dl> <h2>PPPOE BACKGROUND</h2>
<p>PPPoE (Point-to-Point Protocol over Ethernet) is described in RFC 2516 and is a protocol which allows the session abstraction to be maintained over bridged Ethernet networks.</p>
<p>PPPoE works by encapsulating PPP frames in Ethernet frames. The protocol has two distinct stages: The <i>discovery</i> and the <i>session</i> stage.</p>
<p>In the discovery stage, the host broadcasts a special PADI (PPPoE Active Discovery Initiation) frame to discover any <i>access</i> <i>concentrators</i>. The access concentrators (typically, only one access concentrator) reply with PADO (PPPoE Active Discovery Offer) packets, announcing their presence and the services they offer. The host picks one of the access concentrators and transmits a PADR (PPPoE Active Discovery Request) packet, asking for a session. The access concentrator replies with a PADS (PPPoE Active Discovery Session-Confirmation) packet. The protocol then moves to the session stage.</p>
<p>In the session stage, the host and access concentrator exchange PPP frames embedded in Ethernet frames. The normal Ethernet MTU is 1500 bytes, but the PPPoE overhead plus two bytes of overhead for the encapsulated PPP frame mean that the MTU of the PPP interface is at most 1492 bytes. This causes <i>all kinds of problems</i> if you are using a Linux machine as a firewall and interfaces behind the firewall have an MTU greater than 1492. In fact, to be safe, I recommend setting the MTU of machines behind the firewall to 1412, to allow for worst-case TCP and IP options in their respective headers.</p>
<p>Normally, PPP uses the Link Control Protocol (LCP) to shut down a PPP link. However, the PPPoE specification allows the link to be shut down with a special PADT (PPPoE Active Discovery Terminate) packet. This client recognizes this packet and will correctly terminate if a terminate request is received for the PPP session.</p>
 <h2>DESIGN GOALS</h2>
<p>My design goals for this PPPoE client were as follows, in descending order of importance:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>It must work.  </dd> 
<dt><b>o</b></dt> 
<dd>It must be a user-space program and not a kernel patch.  </dd> 
<dt><b>o</b></dt> 
<dd>The code must be easy to read and maintain.  </dd> 
<dt><b>o</b></dt> 
<dd>It must be fully compliant with RFC 2516, the proposed PPPoE standard.  </dd> 
<dt><b>o</b></dt> 
<dd>It must never hang up forever -- if the connection is broken, it must detect this and exit, allowing a wrapper script to restart the connection.  </dd> 
<dt><b>o</b></dt> 
<dd>It must be fairly efficient.  </dd>
</dl>
<p>I believe I have achieved all of these goals, but (of course) am open to suggestions, patches and ideas. See my home page, https://dianne.skoll.ca/projects/rp-pppoe/, for contact information.</p>
 <h2>NOTES</h2>
<p>For best results, you must give <b>pppd</b> an mtu option of 1492. I have observed problems with excessively-large frames unless I set this option. Also, if <b>pppoe</b> is running on a firewall machine, all machines behind the firewall should have MTU's of 1412.</p>
<p>If you have problems, check your system logs. <b>pppoe</b> logs interesting things to syslog. You may have to turn on logging of <i>debug</i>-level messages for complete diagnosis.</p>
 <h2>AUTHORS</h2>
<p><b>pppoe</b> was written by Dianne Skoll &lt;dianne@skoll.ca&gt;, with much inspiration from an earlier version by Luke Stras.</p>
<p>The <b>pppoe</b> home page is <i>https://dianne.skoll.ca/projects/rp-pppoe/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8), <a href="/docs/linux/man/8-pppoe-sniff/">pppoe-sniff</a>(8), <a href="/docs/linux/man/8-pppoe-server/">pppoe-server</a>(8), <a href="/docs/linux/man/8-pppoe-relay/">pppoe-relay</a>(8)</p>
