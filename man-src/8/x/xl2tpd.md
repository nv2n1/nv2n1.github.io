---
title: "xl2tpd(8)"
name: "xl2tpd"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xl2tpd/"
description: "xl2tpd – Layer 2 Tunneling Protocol Daemon."
---

<p>xl2tpd – Layer 2 Tunneling Protocol Daemon.</p>
 <h2>DESCRIPTION</h2>
<p>xl2tpd is an implementation of the Layer 2 Tunneling Protocol (RFC 2661). L2TP allows to tunnel PPP over UDP. Some ISPs use L2TP to tunnel user sessions from dial-in servers (modem banks, ADSL DSLAMs) to back-end PPP servers. Another important application is Virtual Private Networks (VPN) where the IPsec protocol is used to secure the L2TP connection (L2TP/IPsec, RFC 3193).</p>
<p>xl2tpd works by opening a pseudo-tty for communicating with pppd. It runs completely in userspace but supports kernel mode L2TP.</p>
<p>xl2tpd supports IPsec SA Reference tracking to enable overlapping internak NAT'ed IP's by different clients (eg all clients connecting from their linksys internal IP 192.168.1.101) as well as multiple clients behind the same NAT router.</p>
<p>This implementation is based on L2TPd 0.61 from http://www.marko.net/l2tp and patches collected by Jacco de Leeuw at http://www.jacco2.dds.nl/networking/openswan-l2tp.html.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>This option prevents xl2tpd from detaching from the terminal and daemonizing.  </dd> 
<dt><b>-l</b></dt> 
<dd>This option tells xl2tpd to use syslog for logging even when <b>-D</b> was specified.  </dd> 
<dt><b>-c &lt;config_file&gt;</b></dt> 
<dd>Set an alternate config file. Fallback configuration file is /etc/l2tpd/l2tpd.conf.  </dd> 
<dt><b>-s &lt;secret_file&gt;</b></dt> 
<dd>Tells xl2tpd to use an alternate &quot;secrets&quot; file.  </dd> 
<dt><b>-p &lt;pid_file&gt;</b></dt> 
<dd>Set an alternate pid file. Default is /var/run/xl2tpd/xl2tpd.pid.  </dd> 
<dt><b>-C &lt;control_file&gt;</b></dt> 
<dd>Set an alternate control file.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/xl2tpd/xl2tpd.conf</dt> 
<dd>Configuration file of xl2tpd, used by default.  </dd> 
<dt>/etc/xl2tpd/l2tp-secrets</dt> 
<dd>Secrets file, used by default.  </dd> 
<dt>/var/run/xl2tpd/l2tp-control</dt> 
<dd>Control file, used by default.  </dd>
</dl> <h2>BUGS</h2>
<p>Please use the github project page https://github.com/xelerance/xl2tpd to send bugreports, issues and any other feedback.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-xl2tpd-conf/">xl2tpd.conf</a>(5), xl2tpd-control(8), <a href="/docs/linux/man/8-pppd/">pppd</a>(8)</p>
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
<p>Based off of l2tpd version 0.61. Many thanks to Jacco de Leeuw &lt;jacco2@dds.nl&gt; for maintaining l2tpd. <br/> Copyright (C)1998 Adtran, Inc. <br/> Mark Spencer &lt;markster@marko.net&gt;</p>
