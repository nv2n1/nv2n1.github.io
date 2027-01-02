---
title: "osmo-ggsn(8)"
name: "osmo-ggsn"
section: "8"
letter: "o"
url: "/docs/linux/man/8-osmo-ggsn/"
description: "osmo-ggsn – Gateway GPRS Support Node."
---

<p>osmo-ggsn – Gateway GPRS Support Node.</p> <h2>SYNOPSIS</h2>
<p>osmo-ggsn --help</p><p>osmo-ggsn --version</p><p>osmo-ggsn [ --help ] [ --daemonize ] [ --config-file file ] [ --version ]</p><h2>DESCRIPTION</h2>
<p><b>osmo-ggsn</b> is part of the <b>OsmoGGSN</b> project, and implements a Gateway GPRS Support Node. It is used by mobile operators as the interface between the Internet and the rest of the mobile network infrastructure.</p>
<p>The GPRS functionality and protocols has been standardised by the Third Generation Partnership Project (3GPP). According to the 3GPP specifications a GGSN has two interfaces: The Gn/Gp interface and the Gi interface.</p>
<p>The Gn/Gp interface can be seen as the downlink interface of the GGSN. It is used for communicating with the Serving GPRS Support Node (SGSN) which again interfaces to the radio access network. The Gn/Gp interface uses the GPRS tunneling protocol (GTP). User data packets (typically IP packets) are tunneled over GTP, which again uses UDP over IP.</p>
<p>The other interface can be thought of as the uplink interface, and interfaces the GGSN to an external data network. Gi is most often an interface to the Internet. <b>osmo-ggsn</b> uses the <b>TUN/TAP driver</b> for the Gi interface. A tun network interface is established when the <b>osmo-ggsn</b> is started.</p>
<p><b>osmo-ggsn</b> will accept incoming connections from mobile stations through the radio access network and the SGSN. When a connection request is received the ggsn will allocate a dynamic IP address for the mobile station, and allow the mobile station to access the Gi interface. Connections are terminated by either the mobile station or the SGSN. Runtime errors are reported using the Osmocom logging framework.</p>
<p>Typically <b>osmo-ggsn</b> will be deployed with two Ethernet interfaces. One for the Gn/Gp interface, and one for the Gi interface. Policy routing and firewall rules should be used in order to separate Gi traffic from Gn/Gp traffic.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>--daemonize</b></dt> 
<dd>Run in background as a daemon (default = off)  </dd> 
<dt><b>--config-file</b><i> file</i></dt> 
<dd>Read configuration <i>file</i> (default = ./openggsn.cfg)  </dd>
</dl> <h2>FILES</h2>
<p><i>./osmo-ggsn.cfg</i></p>
<p>The configuration file for <b>osmo-ggsn.</b></p><p><i>/var/run/osmo-ggsn.pid</i></p><p>Process ID file.</p><p><i>/var/lib/osmo-ggsn</i></p><p>Directory holding nonvolatile data.</p>
 <h2>BUGS</h2>
<p>Report all bugs to the OsmoGGSN bug tracking list at <i>https://osmocom.org/projects/openggsn</i></p>
<p><b>osmo-ggsn</b> has very limited management support. Currently both SNMP as well as billing mechanisms are missing.</p>

 <h2>SEE ALSO</h2>
<p><b>sgsnemu</b>(8)</p>
 <h2>NOTES</h2>
<p>Besides the long options documented in this man page <b>osmo-ggsn</b> also accepts a number of short options with the same functionality. Use <b>osmo-ggsn --help</b> for a full list of all the available options.</p>
<p>The TUN/TAP driver is required for proper operation of <b>osmo-ggsn.</b> For linux kernels later than 2.4.7 the TUN/TAP driver is included in the kernel, but typically needs to be loaded manually with <b>modprobe tun.</b> For automatic loading the line <b>alias char-major-10-200 tun</b> can be added to <b>/etc/modules.conf.</b> For other platforms see <i>http://vtun.sourceforge.net/tun/</i> for information on how to install and configure the tun driver.</p>
<p><b>osmo-ggsn</b> uses the GPRS Tunneling Protocol (GTP) as specified by the Third Generation Partnership Project (3GPP). 3GPP protocols specifications can be found at <i>http://www.3gpp.org</i></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003 by Mondru AB. Copyright (C) 2017 Harald Welte</p>
<p>The contents of this file may be used under the terms of the GNU General Public License Version 2, provided that the above copyright notice and this permission notice is included in all copies or substantial portions of the software.</p>
 <h2>AUTHORS</h2>
<p>Jens Jakobsen &lt;jj@openggsn.org&gt; Harald Welte &lt;laforge@gnumonks.org&gt;</p>
