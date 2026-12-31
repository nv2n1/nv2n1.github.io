---
title: "pppoe-server(8)"
name: "pppoe-server"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoe-server/"
description: "pppoe-server – user-space PPPoE server"
---

<p>pppoe-server – user-space PPPoE server</p> <h2>SYNOPSIS</h2>
<pre><code>pppoe-server [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pppoe-server</b> is a user-space server for PPPoE (Point-to-Point Protocol over Ethernet) for Linux and other UNIX systems. <b>pppoe-server</b> works in concert with the <b>pppoe</b> client to respond to PPPoE discovery packets and set up PPPoE sessions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b></dt> 
<dd>The <b>-F</b> option causes <b>pppoe-server</b> not to fork and become a daemon. The default is to fork and become a daemon.  </dd> 
<dt><b>-I <i>interface</i></b></dt> 
<dd>The <b>-I</b> option specifies the Ethernet interface to use. Under Linux, it is typically <i>eth0</i> or <i>eth1</i>. The interface should be &quot;up&quot; before you start <b>pppoe-server</b>, but need not have an IP address. You can supply multiple <b>-I</b> options if you want the server to respond on more than one interface.  </dd> 
<dt><b>-X <i>pidfile</i></b></dt> 
<dd>This option causes <b>pppoe-server</b> to write its process ID to <i>pidfile</i>. Additionally, it keeps the file locked so that only a single process may be started for a given <i>pidfile</i>.  </dd> 
<dt><b>-q <i>/path/to/pppd</i></b></dt> 
<dd>Specifies the full path to the <b>pppd</b> program. The default is determined at compile time. One use of this option is to supply a wrapper program that modifies the arguments passed to pppd. This lets you do things not directly supported by the server (for example, specify IPv6 addresses.)  </dd> 
<dt><b>-Q <i>/path/to/pppoe</i></b></dt> 
<dd>Specifies the full path to the <b>pppoe</b> program. The default is determined at compile time. This option is only relevant if you are <i>not</i> using kernel-mode PPPoE.  </dd> 
<dt><b>-T <i>timeout</i></b></dt> 
<dd>This option is passed directly to <b>pppoe</b>; see <b><a href="/docs/linux/man/8-pppoe/">pppoe</a></b>(8) for details. If you are using kernel-mode PPPoE, this option has <i>no effect</i>.  </dd> 
<dt><b>-C <i>ac_name</i></b></dt> 
<dd>Specifies which name to report as the access concentrator name. If not supplied, the host name is used.  </dd> 
<dt><b>-S <i>name</i></b></dt> 
<dd>Offer a service named <i>name</i>. Multiple <b>-S</b> options may be specified; each one causes the named service to be advertised in a Service-Name tag in the PADO frame. The first <b>-S</b> option specifies the default service, and is used if the PPPoE client requests a Service-Name of length zero.  </dd> 
<dt><b>-m <i>MSS</i></b></dt> 
<dd>This option is passed directly to <b>pppoe</b>; see <b><a href="/docs/linux/man/8-pppoe/">pppoe</a></b>(8) for details. If you are using kernel-mode PPPoE, this option has <i>no effect</i>.  </dd> 
<dt><b>-x <i>n</i></b></dt> 
<dd>Limit the number of sessions per peer MAC address to <i>n</i>. If a given MAC address attempts to create more than <i>n</i> sessions, then its PADI and PADR packets are ignored. If you set <i>n</i> to 0 (the default), then no limit is imposed on the number of sessions per peer MAC address.  </dd> 
<dt><b>-s</b></dt> 
<dd>This option is passed directly to <b>pppoe</b>; see <b><a href="/docs/linux/man/8-pppoe/">pppoe</a></b>(8) for details. In addition, it causes <b>pppd</b> to be invoked with the <i>sync</i> option.  </dd> 
<dt><b>-L <i>ip</i></b></dt> 
<dd>Sets the local IP address. This is passed to spawned <b>pppd</b> processes. If not specified, the default is 10.0.0.1. If specified as 0.0.0.0 the selection of local IP address is delegated to <b>pppd</b>.  </dd> 
<dt><b>-R <i>ip</i></b></dt> 
<dd>Sets the starting remote IP address. As sessions are established, IP addresses are assigned starting from <i>ip</i>. <b>pppoe-server</b> automatically keeps track of the pool of addresses and passes a valid remote IP address to <b>pppd</b>. If not specified, a starting address of 10.67.15.1 is used. If specified as 0.0.0.0 remote IP allocation will be delegated to <b>pppd</b>.  </dd> 
<dt><b>-D</b></dt> 
<dd>Delegate the allocation of IP addresses to <b>pppd</b>. If specified, no local and remote addresses passed to pppd.  </dd> 
<dt><b>-N <i>num</i></b></dt> 
<dd>Allows at most <i>num</i> concurrent PPPoE sessions. If not specified, the default is 64.  </dd> 
<dt><b>-M <i>string</i></b></dt> 
<dd>Sends <i>string</i> in a MOTM tag in a PADM packet right after sending the PADS to a client.  </dd> 
<dt><b>-H <i>url</i></b></dt> 
<dd>Sends <i>url</i> in a HURL tag in a PADM packet right after sending the PADS to a client. Note that <i>url</i> must start with either <b>http://</b> or <b>https://</b>.  </dd> 
<dt><b>-O <i>fname</i></b></dt> 
<dd>This option causes <b>pppoe-server</b> to tell <b>pppd</b> to use the option file <i>fname</i> instead of the default <i>/etc/ppp/pppoe-server-options</i>.  </dd> 
<dt><b>-p <i>fname</i></b></dt> 
<dd>Reads the specified file <i>fname</i> which is a text file consisting of one IP address per line. These IP addresses will be assigned to clients. The number of sessions allowed will equal the number of addresses found in the file. The <b>-p</b> option overrides both <b>-R</b> and <b>-N</b>. <p>In addition to containing IP addresses, the pool file can contain lines of the form:</p>  <pre>	a.b.c.d-e</pre> <p>which includes all IP addresses from a.b.c.d to a.b.c.e. For example, the line:</p>  <pre>	1.2.3.4-7</pre> <p>is equivalent to:</p>  <pre>	1.2.3.4
	1.2.3.5
	1.2.3.6
	1.2.3.7</pre>  </dd> 
<dt><b>-r</b></dt> 
<dd>Tells the PPPoE server to randomly permute session numbers. Instead of handing out sessions in order, the session numbers are assigned in an unpredictable order.  </dd> 
<dt><b>-u</b></dt> 
<dd>Tells the server to invoke <b>pppd</b> with the <i>unit</i> option. Note that this option only works for <b>pppd</b> version 2.4.0 or newer.  </dd> 
<dt><b>-o <i>offset</i></b></dt> 
<dd>Instead of numbering PPPoE sessions starting at 1, they will be numbered starting at <i>offset</i>+1. This allows you to run multiple servers on a given machine; just make sure that their session numbers do not overlap.  </dd> 
<dt><b>-f disc:sess</b></dt> 
<dd>The <b>-f</b> option sets the Ethernet frame types for PPPoE discovery and session frames. The types are specified as hexadecimal numbers separated by a colon. Standard PPPoE uses frame types 8863:8864. <i>You should not use this option</i> unless you are absolutely sure the peer you are dealing with uses non-standard frame types.  </dd> 
<dt><b>-k</b></dt> 
<dd>The <b>-k</b> option tells the server to use kernel-mode PPPoE on Linux. This option is available only on Linux kernels 2.4.0 and later, and only if the server was built with kernel-mode support.  </dd> 
<dt><b>-g path</b></dt> 
<dd>The <b>-g</b> option tells the server the full path to the pppoe.so or rp-pppoe.so plugin to use with kernel-mode PPPoE. If omitted, a compiled-in default is used; this default can be displayed using the <b>-h</b> option.  </dd> 
<dt><b>-i</b></dt> 
<dd>The <b>-i</b> option tells the server to completely ignore PADI frames if there are no free session slots.  </dd> 
<dt><b>-h</b></dt> 
<dd>The <b>-h</b> option prints a brief usage message and exits.  </dd> 
<dt><b>-U path</b></dt> 
<dd>The <b>-U</b> option creates a UNIX socket which can be connected to in order to manage pppoe-server at run-time. Please refer to the <b>CONTROL-SOCKET</b> section below for more detailed instructions.  </dd>
</dl> <h2>OPERATION</h2>
<p><b>pppoe-server</b> listens for incoming PPPoE discovery packets. When a session is established, it spawns a <b>pppd</b> process. The following options are passed to <b>pppd</b>:</p>

<pre>nodetach noaccomp nobsdcom nodeflate nopcomp novj novjccomp
default-asyncmap</pre>
<p>In addition, the local and remote IP address are set based on the <b>-L</b> and <b>-R</b> options. The <b>pty</b> option is supplied along with a <b>pppoe</b> command to initiate the PPPoE session. Finally, additional <b>pppd</b> options can be placed in the file <b>/etc/ppp/pppoe-server-options</b> (which must exist, even if it is just empty!)</p>
<p>Note that <b>pppoe-server</b> is meant mainly for testing PPPoE clients. It is <i>not</i> a high-performance server meant for production use.</p>
 <h2>CONTROL-SOCKET</h2>
<p>The control-socket was implemented as a secondary mechanism to improve run-time control of the pppoe-server. To use it you need to start pppoe-server with the <b>-U</b> option described above. You can then (in the absence of a control-client currently) use netcat to connect to the control socket, for example:</p>

<pre>nc -U /run/pppoe-server.control</pre>
<p>Assuming <b>-U /run/pppoe-server.control</b> was passed to pppoe-server.</p>
<p>The following commands are implemented:</p>

<dl> 
<dt><b>set drain {off|on|quit}</b></dt> 
<dd>This will set whether or not pppoe-server responds to PADI packets or not. When set to off pppoe-server will respond, else PADI packets will be ignored. This allows the pppoe-server to be drained from clients. In addition when set to quit will terminate pppoe-server when all pppoe-clients have terminated. <p>This allows for (mostly) seamless upgrades in that the currently running instance can be issued with &quot;set drain quit&quot; prior to starting a new interface on the same interfaces, thus allowing new connections to be made whilst maintaining proper state on existing clients.</p>  </dd> 
<dt><b>show status</b></dt> 
<dd>This will show basic status information for the connected-to pppoe-server.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>pppoe-server</b> was written by Dianne Skoll &lt;dianne@skoll.ca&gt;.</p>
<p>The <b>pppoe</b> home page is <i>https://dianne.skoll.ca/projects/rp-pppoe/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8), <a href="/docs/linux/man/8-pppoe/">pppoe</a>(8), <a href="/docs/linux/man/8-pppoe-sniff/">pppoe-sniff</a>(8), <a href="/docs/linux/man/8-pppoe-relay/">pppoe-relay</a>(8)</p>
