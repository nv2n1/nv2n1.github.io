---
title: "sgsnemu(8)"
name: "sgsnemu"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sgsnemu/"
description: "sgsnemu – Serving GPRS Support Node Emulator"
---

<p>sgsnemu – Serving GPRS Support Node Emulator</p> <h2>SYNOPSIS</h2>
<p>sgsnemu --help</p><p>sgsnemu --version</p><p>sgsnemu [ --debug ] [ --conf file ] [ --pidfile file ] [ --statedir file ] [ --dns host ] [ --listen host ] [ --remote host ] [ --contexts num ] [ --timelimit seconds ] [ --gtpversion version ] [ --apn apn ] [ --selmode selmode ] [ --imsi imsi ] [ --nsapi nsapi ] [ --msisdn msisdn ] [ --qos qos ] [ --charging charging ] [ --uid uid ] [ --pwd pwd ] [ --createif ] [ --net net ] [ --defaultroute ] [ --ipup script ] [ --ipdown script ] [ --pinghost host ] [ --pingrate num ] [ --pingsize num ] [ --pingcount num ]</p><h2>DESCRIPTION</h2>
<p><b>sgsnemu</b> is part of the <b>OsmoGGSN</b> project, and implements a Serving GPRS Support Node (SGSN) emulator. It can be used for testing Gateway GPRS Support Nodes (GGSNs), GPRS core networks as well as GPRS roaming connections.</p>
<p>The GPRS functionality and protocols has been standardised by the Third Generation Partnership Project (3GPP). According to the 3GPP specifications an SGSN has several interfaces. <b>sgsnemu</b> implements the Gn/Gp interface which is used towards GGSNs.</p>
<p>The Gn/Gp interface can be seen as the uplink interface of the SGSN. It is used for communicating with a GGSN which is typically connected to the Internet. The Gn/Gp interface uses the GPRS tunneling protocol (GTP). User data packets (typically IP packets) are tunneled over GTP, which again uses UDP over IP.</p>

<p><b>sgsnemu</b> will establish a number of connections to the GGSN. An internal ping facility will transmit ping requests through the established connections. Alternatively a local network interface can be created. In this case <b>sgsnemu</b> will forward packets between the local network interface and the established connections on the Gn/Gp interface.</p>
<p><b>sgsnemu</b> uses the <b>TUN/TAP driver</b> for the local interface. A tun network interface is established for each connection established to the GGSN.</p>
<p>Runtime errors are reported using the Osmocom logging framework.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>--debug</b></dt> 
<dd>Run in debug mode (default = off)  </dd> 
<dt><b>--conf</b><i> file</i></dt> 
<dd>Read configuration <i>file</i> where each line corresponds to one command line option, but with the leading '--' removed. Command line options override the options given in the configuration file.  </dd> 
<dt><b>--pidfile</b><i> file</i></dt> 
<dd>Filename of process id <i>file</i> (default = ./sgsnemu.pid)  </dd> 
<dt><b>--statedir</b><i> path</i></dt> 
<dd><i>path</i> to directory of nonvolatile data (default = ./)  </dd> 
<dt><b>--dns</b><i> host</i></dt> 
<dd>DNS server to use for APN lookups. If omitted the default system DNS configuration will be used.  </dd> 
<dt><b>--listen</b><i> host</i></dt> 
<dd>Local interface IP address to use for the Gn/Gp interface. If omitted <b>sgsnemu</b> will listen to any IP address.  </dd> 
<dt><b>--remote</b><i> host</i></dt> 
<dd>GGSN <i>host</i> to connect to. If DNS is setup correctly it should be possible to specify the access point name (APN) as the remote host.  </dd> 
<dt><b>--contexts</b><i> num</i></dt> 
<dd>Number of contexts to establish. (default = 1). For multiple contexts the the first context is established using imsi + 0 and msisdn + 0. The second context is established using imsi + 1 and msisdn + 1. The third....  </dd> 
<dt><b>--timelimit</b><i> seconds</i></dt> 
<dd>Exit <b>sgsnemu</b> after <i>seconds.</i> When using the ping facility <b>sgsnemu</b> will also exit after <b>--pingcount</b> packets has been transmitted.  </dd> 
<dt><b>--gtpversion</b><i> version</i></dt> 
<dd><i>version</i> of GTP to use when establishing a context (default = 1). If not able to establish a GTPv1 context sgsnemu will fall back to using GTPv0.  </dd> 
<dt><b>--apn</b><i> apn</i></dt> 
<dd><i>apn</i> to use when connecting to the GGSN (default = internet). APN is an abbreviation of Access Point Name.  </dd> 
<dt><b>--selmode</b><i> selmode</i></dt> 
<dd>Selection mode to use when connecting to the GGSN (default = 0x01). The encoding of the selection mode is as follows: 0: MS or network provided APN, subscribed verified, 1: MS provided APN, subscription not verified, 2: Network provided APN, subscription not verified.   </dd> 
<dt><b>--imsi</b><i> imsi</i></dt> 
<dd><i>imsi</i> to use when connecting to the GGSN (default = 240010123456789). IMSI is an abbreviation of International Mobile Subscriber Identity. Must be exactly 15 digits. See the <i>contexts</i> option for the the use of the <i>imsi</i> option with multiple contexts.  </dd> 
<dt><b>--nsapi</b><i> nsapi</i></dt> 
<dd><i>nsapi</i> to use when connecting to the GGSN (default = 0). Must be between 0 and 15.  </dd> 
<dt><b>--msisdn</b><i> msisdn</i></dt> 
<dd><i>msisdn</i> to use when connecting to the GGSN (default = 46702123456). MSISDN is an abbreviation of International Mobile Integrated Services Digital Network. Effectively a phone number in international format without the leading 00 or 011. See the <i>contexts</i> option for the the use of the <i>msisdn</i> option with multiple contexts.  </dd> 
<dt><b>--qos</b><i> qos</i></dt> 
<dd><i>qos</i> to use when connecting to the GGSN (default = 0x0b921f). QoS is an abbreviation of Quality of Service. See 3GPP specification 09.60 for the format of this string.  </dd> 
<dt><b>--charging</b><i> charging</i></dt> 
<dd>Charging characteristics to use when connecting to the GGSN (default = 0x0800). 0x0800 = Normal, 0x0400 = Prepaid, 0x0200 = Flat rate, 0x0100 = Hot billing. See 3GPP specification 32.015 for the format of this field.  </dd> 
<dt><b>--uid</b><i> uid</i></dt> 
<dd>User ID to send to GGSN as protocol configuration option.  </dd> 
<dt><b>--pwd</b><i> pws</i></dt> 
<dd>Password to send to GGSN as protocol configuration option.  </dd> 
<dt><b>--createif</b></dt> 
<dd>Create a local tun interface. This interface will be used for forwarding packets to and from the Gn/Gp interface. Use with caution as the Gn/Gp interface is normally be routed to the Internet by the GGSN. Only one interface will be created, even if several contexts are established. The interface will be given an IP address for each established context, or the address can be specified with the <i>net</i> option.  </dd> 
<dt><b>--net</b><i> net</i></dt> 
<dd>Network address of the local interface. The <i>net</i> option is only valid when the <i>createif</i> option is used. The <i>net</i> option is given in cidr format (net/mask bits). If the <i>net</i> option omitted an IP address is allocated for each context established.  </dd> 
<dt><b>--defaultroute</b></dt> 
<dd>Create a defaultroute to the local tun interface.  </dd> 
<dt><b>--ipup</b><i> script</i></dt> 
<dd>Script executed after the tun network interface has been brought up. Executed with the following parameters: &lt;devicename&gt; &lt;ip address&gt;  </dd> 
<dt><b>--ipdown</b><i> script</i></dt> 
<dd>Script executed after the tun network interface has been taken down. Executed with the following parameters: &lt;devicename&gt; &lt;ip address&gt;  </dd> 
<dt><b>--pinghost</b><i> host</i></dt> 
<dd>Ping <i>host</i> through the Gn/GP interface. Ping statistics are reported much like done by the original ping program. Use this facility for performance test of GGSNs.  </dd> 
<dt><b>--pingrate</b><i> num</i></dt> 
<dd>Number of ping requests per second (default = 1)  </dd> 
<dt><b>--pingsize</b><i> num</i></dt> 
<dd>The size of each ping requests in octets (default = 56)   </dd> 
<dt><b>--pingcount</b><i> num</i></dt> 
<dd>Number of ping requests to send (default = 0). A value of 0 (zero) indicates infinite.  </dd> 
<dt><b>--pingquiet</b></dt> 
<dd>Do not print information for each packet received (default = off). Is quite useful for high pingrates.   </dd>
</dl> <h2>FILES</h2>
<p><i>sgsnemu.conf</i></p>
<p>The configuration file for <b>sgsnemu.</b></p><p><i>.sgsnemu.pid</i></p><p>Process ID file.</p><p><i>./</i></p><p>Directory holding nonvolatile data.</p>
 <h2>BUGS</h2>
<p>Report all bugs to the OsmoGGSN bug tracking list at <i>http://osmocom.org/projects/openggsn/issues</i></p>

 <h2>SEE ALSO</h2>
<p><b>ggsn</b>(8)</p>
 <h2>NOTES</h2>
<p>Besides the long options documented in this man page <b>sgsnemu</b> also accepts a number of short options with the same functionality. Use <b>sgsnemu --help</b> for a full list of all the available options.</p>
<p>The TUN/TAP driver is required for proper operation of <b>sgsnemu.</b> For linux kernels later than 2.4.7 the TUN/TAP driver is included in the kernel, but typically needs to be loaded manually with <b>modprobe tun.</b> For automatic loading the line <b>alias char-major-10-200 tun</b> can be added to <b>/etc/modules.conf.</b> For other platforms see <i>http://vtun.sourceforge.net/tun/</i> for information on how to install and configure the tun driver.</p>
<p><b>sgsnemu</b> uses the GPRS Tunneling Protocol (GTP) as specified by the Third Generation Partnership Project (3GPP). 3GPP protocols specifications can be found at <i>http://www.3gpp.org</i></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004 by Mondru AB.</p>
<p>The contents of this file may be used under the terms of the GNU General Public License Version 2, provided that the above copyright notice and this permission notice is included in all copies or substantial portions of the software.</p>
 <h2>AUTHORS</h2>
<p>Jens Jakobsen &lt;jj@openggsn.org&gt;</p>
