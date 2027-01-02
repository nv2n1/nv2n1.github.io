---
title: "bootpgw(8)"
name: "bootpgw"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bootpgw/"
description: "bootpd, bootpgw – Internet Boot Protocol server/gateway"
---

<p>bootpd, bootpgw – Internet Boot Protocol server/gateway</p> <h2>SYNOPSIS</h2>
<pre><code>bootpd [ -v ] [ -i -s -t timeout -d level -c chdir-path ] [ bootptab [ dumpfile ] ]
bootpgw [ -v ] [ -i -s -t timeout -d level ] server</code></pre><h2>DESCRIPTION</h2>
<p><b>Bootpd</b> implements an Internet Bootstrap Protocol (BOOTP) server as defined in RFC951, RFC1532, and RFC1533. This server also provides some extension to support the static part of Dynamic Host Configuration Protocol (DHCP) as specified in RFC1533. DHCP is used by Windows NT and 95. <b>Bootpgw</b> implements a simple BOOTP gateway which can be used to forward requests and responses between clients on one subnet and a BOOTP server (i.e. <b>bootpd</b>) on another subnet. While either <b>bootpd</b> or <b>bootpgw</b> will forward BOOTREPLY packets, only <b>bootpgw</b> will forward BOOTREQUEST packets.</p>
<p>One host on each network segment is normally configured to run either <b>bootpd</b> or <b>bootpgw</b> from <b>inetd</b> by including one of the following lines in the file <i>/etc/inetd.conf</i>:</p>
<dl> 
 
<dd>bootps dgram udp wait root /usr/sbin/bootpd bootpd bootptab <br/> bootps dgram udp wait root /usr/sbin/bootpgw bootpgw server</dd>
</dl>
<p>This mode of operation is referred to as &quot;inetd mode&quot; and causes <b>bootpd</b> (or <b>bootpgw</b>) to be started only when a boot request arrives. If it does not receive another packet within fifteen minutes of the last one it received, it will exit to conserve system resources. The <b>-t</b> option controls this timeout (see OPTIONS below).</p>
<p>It is also possible to run <b>bootpd</b> (or <b>bootpgw</b>) in &quot;standalone mode&quot; (without <b>inetd</b>) by simply invoking it from a shell like any other regular command. Standalone mode is particularly useful when <b>bootpd</b> is used with a large configuration database, where the start up delay might otherwise prevent timely response to client requests. (Automatic start up in standalone mode can be done by invoking <b>bootpd</b> from within <i>/etc/rc.local</i>, for example.) Standalone mode is less useful for <b>bootgw</b> which has very little start up delay because it does not read a configuration file.</p>
<p>Either program automatically detects whether it was invoked from inetd or from a shell and automatically selects the appropriate mode. The <b>-s</b> or <b>-i</b> option may be used to force standalone or inetd mode respectively (see OPTIONS).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Specifies the <i>timeout</i> value (in minutes) that a <b>bootpd</b> or <b>bootpgw</b> process will wait for a BOOTP packet before exiting. If no packets are received for <i>timeout</i> seconds, then the program will exit. A timeout value of zero means &quot;run forever&quot;. In standalone mode, this option is forced to zero.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Sets the <i>debug-level</i> variable that controls the amount of debugging messages generated. For example, -d4 or -d 4 will set the debugging level to 4. For compatibility with older versions of <b>bootpd</b>, omitting the numeric parameter (i.e. just -d) will simply increment the debug level by one.</dd> 
<dt><b>-c</b><i> chdir-path</i></dt> 
<dd>Sets the current directory used by <b>bootpd</b> while checking the existence and size of client boot files. This is useful when client boot files are specified as relative pathnames, and <b>bootpd</b> needs to use the same current directory as the TFTP server (typically <i>/tftpboot</i>). This option is not recognized by <b>bootpgw</b>.</dd> 
<dt><b>-i</b></dt> 
<dd>Force inetd mode. This option is obsolete, but remains for compatibility with older versions of <b>bootpd</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>Force standalone mode. This option is obsolete, but remains for compatibility with older versions of <b>bootpd</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and exit.</dd> 
<dt><i>bootptab</i></dt> 
<dd>Specifies the name of the configuration file from which <i>bootpd</i> loads its database of known clients and client options (<b>bootpd</b> only). Default is <i>/etc/bootptab</i>.</dd> 
<dt><i>dumpfile</i></dt> 
<dd>Specifies the name of the file that <b>bootpd</b> will dump its internal database into when it receives a <b>SIGUSR1</b> signal (<b>bootpd</b> only). This option is only recognized if <b>bootpd</b> was compiled with the -DDEBUG flag.</dd> 
<dt><i>server</i></dt> 
<dd>Specifies the name of a BOOTP server to which <b>bootpgw</b> will forward all BOOTREQUEST packets it receives (<b>bootpgw</b> only).</dd>
</dl> <h2>OPERATION</h2>
<p>Both <b>bootpd</b> and <b>bootpgw</b> operate similarly in that both listen for any packets sent to the <b>bootps</b> port, and both simply forward any BOOTREPLY packets. They differ in their handling of BOOTREQUEST packets.</p>
<p>When <b>bootpgw</b> is started, it determines the address of a BOOTP server whose name is provided as a command line parameter. When <b>bootpgw</b> receives a BOOTREQUEST packet, it sets the &quot;gateway address&quot; and &quot;hop count&quot; fields in the packet and forwards the packet to the BOOTP server at the address determined earlier. Requests are forwarded only if they indicate that the client has been waiting for at least three seconds.</p>
<p>When <b>bootpd</b> is started it reads a configuration file, (normally <i>/etc/bootptab</i>) that initializes the internal database of known clients and client options. This internal database is reloaded from the configuration file when <b>bootpd</b> receives a hangup signal (SIGHUP) or when it discovers that the configuration file has changed. Note that any changes to the configuration file should be atomic to avoid race conditions.</p>
<p>When <b>bootpd</b> receives a BOOTREQUEST packet, it looks for a database entry matching the client request. If the client is known, <b>bootpd</b> composes a BOOTREPLY packet using the database entry found above, and sends the reply to the client (possibly using a gateway). If the client is unknown, the request is discarded (with a notice if debug &gt; 0).</p>
<p>If <b>bootpd</b> is compiled with the -DDEBUG option, receipt of a <b>SIGUSR1</b> signal causes it to dump its internal database to the file <i>/tmp/bootpd.dump</i> or the dumpfile specified as a command line parameter.</p>
<p>During initialization, both programs determine the UDP port numbers to be used by calling <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3) (which normally uses <i>/etc/services</i>). Two service names (and port numbers) are used:</p>
<dl> 
 
<dd>bootps - BOOTP Server listening port <br/> bootpc - BOOTP Client destination port</dd>
</dl>
<p>If the port numbers cannot be determined using <i>getservbyname</i> then the values default to boopts=67 and bootpc=68.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/bootptab</i></dt> 
<dd>Database file read by <b>bootpd</b>.</dd> 
<dt><i>/tmp/bootpd.dump</i></dt> 
<dd>Debugging dump file created by <b>bootpd</b>.</dd> 
<dt><i>/etc/services</i></dt> 
<dd>Internet service numbers.</dd> 
<dt><i>/tftpboot</i></dt> 
<dd>Current directory typically used by the TFTP server and <b>bootpd</b>.  </dd>
</dl> <h2>BUGS</h2>
<p>Individual host entries must not exceed 1024 characters.</p>
 <h2>CREDITS</h2>
<p>This distribution is currently maintained by Walter L. Wimer &lt;walt+@cmu.edu&gt;.</p>
<p>The original BOOTP server was created by Bill Croft at Stanford University in January 1986.</p>
<p>The current version of <b>bootpd</b> is primarily the work of David Kovar, Drew D. Perkins, and Walter L. Wimer, at Carnegie Mellon University.</p>
<dl> 
<dt>Enhancements and bug-fixes have been contributed by:</dt> 
<dd>(in alphabetical order) <br/> Danny Backx &lt;db@sunbim.be&gt; <br/> John Brezak &lt;brezak@ch.hp.com&gt; <br/> Frank da Cruz &lt;fdc@cc.columbia.edu&gt; <br/> David R. Linn &lt;drl@vuse.vanderbilt.edu&gt; <br/> Jim McKim &lt;mckim@lerc.nasa.gov&gt; <br/> Pauline Middelink &lt;middelin@calvin.polyware.iaf.nl&gt; <br/> Martin Schulze &lt;joey@infodrom.north.de&gt; <br/> Gordon W. Ross &lt;gwr@mc.com&gt; <br/> Jason Zions &lt;jazz@hal.com&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bootptab</b>(5), <b><a href="/docs/linux/man/5-services/">services</a></b>(5), <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8), <b><a href="/docs/linux/man/5-inetd-conf/">inetd.conf</a></b>(5), <b>tftpd</b>(8).</p>
<p>DARPA Internet Request For Comments:</p>
<dl> 
<dt>RFC951</dt> 
<dd>Bootstrap Protocol</dd> 
<dt>RFC1532</dt> 
<dd>Clarifications and Extensions for the Bootstrap Protocol</dd> 
<dt>RFC1533</dt> 
<dd>DHCP Options and BOOTP Vendor Extensions</dd>
</dl>
