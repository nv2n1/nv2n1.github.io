---
title: "xl2tpd-control(8)"
name: "xl2tpd-control"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xl2tpd-control/"
description: "xl2tpd-control – xl2tpd control utility."
---

<p>xl2tpd-control – xl2tpd control utility.</p>
 <h2>DESCRIPTION</h2>
<p>xl2tpd is an implementation of the Layer 2 Tunneling Protocol (RFC 2661). L2TP allows to tunnel PPP over UDP. Some ISPs use L2TP to tunnel user sessions from dial-in servers (modem banks, ADSL DSLAMs) to back-end PPP servers. Another important application is Virtual Private Networks where the IPsec protocol is used to secure the L2TP connection (L2TP/IPsec, RFC 3193).</p>
<p>xl2tpd works by opening a pseudo-tty for communicating with pppd. It runs completely in userspace but supports kernel mode L2TP.</p>
<p>xl2tpd supports IPsec SA Reference tracking to enable overlapping internak NAT'ed IP's by different clients (eg all clients connecting from their linksys internal IP 192.168.1.101) as well as multiple clients behind the same NAT router.</p>
 <h2>SYNOPSIS</h2>
<pre><code>xl2tpd-control [-c PATH] &lt;COMMAND&gt; &lt;TUNNEL_NAME&gt; [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>This option specifies xl2tpd control file.  </dd> 
<dt><b>-d</b></dt> 
<dd>This option enables debugging mode.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>add-lac</b></dt> 
<dd>Adds new or modify existing LAC (L2TP Access Concentrator) configuration. Configuration should be specified as a command options in &lt;key&gt;=&lt;value&gt; pairs format. See available options in <a href="/docs/linux/man/5-xl2tpd-conf/">xl2tpd.conf</a>(5).  </dd> 
<dt><b>connect-lac</b></dt> 
<dd>Establish new connection to LAC. Username and secret for tunnel can be passed as a command options.  </dd> 
<dt><b>disconnect-lac</b></dt> 
<dd>Disconnects tunnel.  </dd> 
<dt><b>remove-lac</b></dt> 
<dd>Removes existing LAC configuration. xl2tpd disconnects the tunnel before removing.  </dd> 
<dt><b>add-lns</b></dt> 
<dd>Adds new or modify existing LNS (L2TP Network Server) configuration.  </dd> 
<dt><b>remove-lns</b></dt> 
<dd>Removes existing LNS configuration.  </dd> 
<dt><b>status-lns</b></dt> 
<dd>Check the status of LNS.  </dd> 
<dt><b>available</b></dt> 
<dd>Check availability.  </dd>
</dl> <h2>BUGS</h2>
<p>Please use the github project page https://github.com/xelerance/xl2tpd to send bugreports, issues and any other feedback.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-xl2tpd-conf/">xl2tpd.conf</a>(5), <a href="/docs/linux/man/8-xl2tpd/">xl2tpd</a>(8), <a href="/docs/linux/man/8-pppd/">pppd</a>(8)</p>
 <h2>COPYLEFT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program (see the file LICENSE); if not, see https://www.gnu.org/licenses/, or contact Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
 <h2>CONTRIBUTORS</h2>
<p>Alexander Dorokhov &lt;alex.dorokhov@gmail.com&gt; <br/> Alexander Naumov &lt;alexander_naumov@opensuse.org&gt;</p>
 <h2>AUTHORS</h2>
<p>Forked from l2tpd by Xelerance: https://github.com/xelerance/xl2tpd</p>
<p>Michael Richardson &lt;mcr@xelerance.com&gt; <br/> Paul Wouters &lt;paul@xelerance.com&gt; <br/> Samir Hussain &lt;shussain@xelerance.com&gt;</p>
<p>Previous development was hosted at sourceforge (http://www.sourceforge.net/projects/l2tpd) by:</p>
<p>Scott Balmos &lt;sbalmos@iglou.com&gt; <br/> David Stipp &lt;dstipp@one.net&gt; <br/> Jeff McAdams &lt;jeffm@iglou.com&gt;</p>
<p>Based off of l2tpd version 0.61. Many thanks to Jacco de Leeuw &lt;jacco2@dds.nl&gt; for maintaining l2tpd.</p>
<p>Copyright (C)1998 Adtran, Inc. <br/> Mark Spencer &lt;markster@marko.net&gt;</p>
