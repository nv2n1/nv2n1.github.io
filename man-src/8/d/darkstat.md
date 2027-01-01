---
title: "darkstat(8)"
name: "darkstat"
section: "8"
letter: "d"
url: "/docs/linux/man/8-darkstat/"
description: "darkstat – network statistics gatherer"
---

<p>darkstat – network statistics gatherer</p> <h2>SYNOPSIS</h2>
<pre><code>darkstat [ -i interface ] [ -r file ] [ --snaplen bytes ] [ --pppoe ] [ --syslog ] [ --verbose ] [ --no-daemon ] [ --no-promisc ] [ --no-dns ] [ --no-macs ] [ --no-lastseen ] [ -p port ] [ -b bindaddr ] [ --base path ] [ -f filter ] [ -l network/netmask ] [ --local-only ] [ --chroot dir ] [ --user username ] [ --daylog filename ] [ --import filename ] [ --export filename ] [ --pidfile filename ] [ --hosts-max count ] [ --hosts-keep count ] [ --ports-max count ] [ --ports-keep count ] [ --highest-port port ] [ --wait secs ] [ --hexdump ]</code></pre><h2>DESCRIPTION</h2>
<p><i>darkstat</i> is a packet sniffer that runs as a background process, gathers all sorts of statistics about network usage, and serves them over HTTP.</p>
<p>All settings are passed on the commandline.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> interface</i></dt> 
<dd>Capture traffic on the specified network interface. This is the only mandatory commandline argument.</dd> 
<dt><b>-r</b><i> file</i></dt> 
<dd>Instead of capturing live traffic, read it from a <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) capture file. This is only useful for development and benchmarking. The <b>-r</b> and <b>-i</b> arguments are mutually exclusive.</dd> 
<dt><b>--snaplen</b><i> bytes</i></dt> 
<dd>How many bytes to capture from the start of each packet. You should not need to specify this; <i>darkstat</i> will calculate it automatically.</dd> 
<dt><b>--pppoe</b></dt> 
<dd>Don't use this. <p>Instead, capture on the tunnel interface that your PPPoE software provides, for example <b>tun0</b> on <i>FreeBSD</i>, <b>pppoe0</b> on <i>OpenBSD</i> or <i>NetBSD</i>.</p> <p>If you really must, you can capture on an Ethernet interface and pass this argument to have <i>darkstat</i> decode PPPoE frames and ignore everything else. Make sure you also specify your local address with the <b>-l</b> argument!</p> </dd> 
<dt><b>--syslog</b></dt> 
<dd>Errors, warnings, and verbose messages will go to <b>syslog</b> (facility daemon, priority debug) instead of <b>stderr</b>. <p>On some systems, these messages end up in <b>/var/log/debug</b> by default.</p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Produce more verbose debugging messages.</dd> 
<dt><b>--no-daemon</b></dt> 
<dd>Do not detach from the controlling terminal; stay in the foreground.</dd> 
<dt><b>--no-promisc</b></dt> 
<dd>Do not use promiscuous mode to capture. Note that an interface may already be in promiscuous mode, or may later enter promiscuous mode, due to circumstances beyond <i>darkstat</i>'s control. If this is a problem, use <b>-f</b> to specify an appropriate <b>bpf</b>(4) filter.</dd> 
<dt><b>--no-dns</b></dt> 
<dd>Do not resolve IPs to host names. This can significantly reduce memory footprint on small systems as an extra process is created for DNS resolution.</dd> 
<dt><b>--no-macs</b></dt> 
<dd>Do not display MAC addresses in the hosts table.</dd> 
<dt><b>--no-lastseen</b></dt> 
<dd>Do not display the last seen time in the hosts table.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>Bind the web interface to the specified port. The default is 667.</dd> 
<dt><b>-b</b><i> bindaddr</i></dt> 
<dd>Bind the web interface to the specified address. The default is to listen on all interfaces.</dd> 
<dt><b>--base</b><i> path</i></dt> 

</dl>
<p>Specify the path of the base URL. This can be useful if <i>darkstat</i> is accessed via a reverse proxy.</p><p>For example, if you use Apache's <i>mod_proxy</i> and want to avoid a complicated setup with <i>mod_proxy_html</i> (and <i>mod_header</i> to unset the <i>Accept-Encoding</i> header), just set the base path to something like <i>stats</i> and use a config similar to the following snippet:</p>

<dl> 
 
<dd>ProxyPass /stats/ http://localhost:667/stats/ <br/> ProxyPassReverse /stats/ http://localhost:667/stats/</dd>
</dl>
<p>The default is <i>/</i> (i.e. the root).</p> <dl> 
<dt><b>-f</b><i> filter</i></dt> 
<dd>Use the specified filter expression when capturing traffic. The filter syntax is beyond the scope of this manual page; please refer to the <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8) documentation.</dd> 
<dt><b>-l</b><i> network/netmask</i></dt> 
<dd>Define a &quot;local network&quot; according to the network and netmask addresses. All traffic entering or leaving this network will be graphed, as opposed to the default behaviour of only graphing traffic to and from the local host.</dd>
</dl> <p>The rule is that if <b>ip_addr &amp; netmask == network</b>, then that address is considered local. See the usage example below.</p> <dl> 
<dt><b>--local-only</b></dt> 
<dd>Make the web interface only display hosts on the &quot;local network.&quot; This is intended to be used together with the <b>-l</b> argument.</dd> 
<dt><b>--chroot</b><i> dir</i></dt> 
<dd>Force <i>darkstat</i> to <b>chroot()</b> into the specified directory. Without this argument, a default directory will be used, which is determined at build time. Usually <i>/var/empty</i> or <i>/var/lib/empty</i>.</dd>
</dl> <p>For security reasons, this directory should be empty, and the user that <i>darkstat</i> is running as should not have write access to it.</p>
<p>However, if you wish to use <b>--daylog</b> or <b>--export</b>, <i>darkstat</i> will need write access to the chroot. If you are uncomfortable with the security implications, don't use any functionality that requires write access.</p> <dl> 
<dt><b>--user</b><i> username</i></dt> 
<dd>Force <i>darkstat</i> to drop privileges to the <b>uid</b> and <b>gid</b> of the specified user. Without this argument, a default value will be used, which is set at build time. Usually <b>nobody</b>.</dd>
</dl> <p>For security reasons, this should not be <b>root</b>.</p> <dl> 
<dt><b>--daylog</b><i> filename</i></dt> 

</dl>
<p>Log daily traffic statistics into the named file, relative to the chroot directory. If you wish to use <b>--daylog</b>, you must first specify a <b>--chroot</b> directory, and it must be writeable by the <i>darkstat</i> user. A writeable chroot has security implications; if you are uncomfortable with this, do not use the <b>--daylog</b> functionality.</p><p>If the daylog argument is not specified, no logging is performed.</p>
<p>The daylog format is:</p>
<p>localtime|time_t|bytes_in|bytes_out|pkts_in|pkts_outs</p>
<p>Lines starting with a # are comments stating when logging started and stopped.</p> <dl> 
<dt><b>--import</b><i> filename</i></dt> 
<dd>Upon starting, import a <i>darkstat</i> database from the named file, relative to the chroot directory. If you wish to use <b>--import</b>, you must first specify a <b>--chroot</b> directory. If the import is unsuccessful, <i>darkstat</i> will start with an empty database.</dd> 
<dt><b>--export</b><i> filename</i></dt> 
<dd>On shutdown, or upon receiving SIGUSR1 or SIGUSR2, export the in-memory database to the named file, relative to the chroot directory. If you wish to use <b>--export</b>, you must first specify a <b>--chroot</b> directory, and it must be writeable by the <i>darkstat</i> user. A writeable chroot has security implications - if you are uncomfortable with this, do not use the <b>--export</b> functionality.</dd> 
<dt><b>--pidfile</b><i> filename</i></dt> 

</dl>
<p>Creates a file containing the process ID of <i>darkstat</i>. This file will be unlinked upon clean shutdown. As with all pidfiles, if <i>darkstat</i> dies uncleanly, a stale pidfile can be left over.</p><p>For example, start <i>darkstat</i> with:</p>
<dl> 
 
<dd>darkstat -i fxp0 --chroot /var/run/darkstat --pidfile darkstat.pid</dd>
</dl>
<p>And stop with:</p>
<dl> 
 
<dd>kill `cat /var/run/darkstat/darkstat.pid`</dd>
</dl>
<p>By default, <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) will send SIGTERM, which will cause <i>darkstat</i> to shut down cleanly.</p> <dl> 
<dt><b>--hosts-max</b><i> count</i></dt> 
<dd>The maximum number of hosts that will be kept in the hosts table. This is used to limit how much accounting data will be kept in memory. The number of <b>--hosts-max</b> must be greater than <b>--hosts-keep</b></dd> 
<dt><b>--hosts-keep</b><i> count</i></dt> 
<dd>When the hosts table hits <b>--hosts-max</b> and traffic is seen from a new host, we clean out the hosts table, keeping only the top <b>--hosts-keep</b> number of hosts, sorted by total traffic.</dd> 
<dt><b>--ports-max</b><i> count</i></dt> 
<dd>The maximum number of ports that will be tracked for each host. This is used to limit how much accounting data will be kept in memory. The number of <b>--ports-max</b> must be greater than <b>--ports-keep</b></dd> 
<dt><b>--ports-keep</b><i> count</i></dt> 
<dd>When a ports table fills up, this many ports are kept and the rest are discarded.</dd> 
<dt><b>--highest-port</b><i> port</i></dt> 
<dd>Ports that are numerically higher than this will not appear in the per-host ports tables, although their traffic will still be accounted for. This can be used to hide ephemeral ports. By default, all ports are tracked.</dd> 
<dt><b>--wait</b><i> secs</i></dt> 
<dd>Don't use this. It's a hack to help victims of <i>NetworkManager</i> and similar systems.</dd>
</dl> <p>You should start <i>darkstat</i> after the capture interface has come up. If you can't, specifying the <b>--wait</b> option will make <i>darkstat</i> sleep up to the specified number of seconds for the interface to become ready. Zero means wait indefinitely.</p> <dl> 
<dt><b>--hexdump</b></dt> 
<dd>Show hex dumps of received traffic. This is only for debugging, and implies <b>--verbose</b> and <b>--no-daemon</b>.</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<p>To gather statistics on the <i>fxp0</i> interface:</p>
<dl> 
 
<dd>darkstat -i fxp0</dd>
</dl>
<p>We want to account for traffic on the Internet-facing interface, but only serve web pages to our private local network where we have the IP address 192.168.0.1:</p>
<dl> 
 
<dd>darkstat -i fxp0 -b 192.168.0.1</dd>
</dl>
<p>We want to serve web pages on the standard HTTP port:</p>
<dl> 
 
<dd>darkstat -i fxp0 -p 80</dd>
</dl>
<p>We are on Optus (cable) and don't want to account for the constant ARP traffic we are receiving:</p>
<dl> 
 
<dd>darkstat -i fxp0 -f &quot;not arp&quot;</dd>
</dl>
<p>We only want to account for SSH traffic:</p>
<dl> 
 
<dd>darkstat -i fxp0 -f &quot;port 22&quot;</dd>
</dl>
<p>We don't want to account for traffic between internal IPs:</p>
<dl> 
 
<dd>darkstat -i fxp0 -f &quot;not (src net 192.168.0 and dst net 192.168.0)&quot;</dd>
</dl>
<p>(For a full reference on filter syntax, refer to the <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8) manpage)</p>
<p>We have a network consisting of a gateway server (192.168.1.1) and a few workstations (192.168.1.2, 192.168.1.3, etc.) and we want to graph all traffic entering and leaving the local network, not just the gateway server (which is running <i>darkstat</i>):</p>
<dl> 
 
<dd>darkstat -i fxp0 -l 192.168.1.0/255.255.255.0</dd>
</dl>
<p>On some systems, we can't capture on a &quot;decoded&quot; interface but only on <i>nas0</i> which returns PPPoE encapsulated packets. Do PPPoE decoding, and override the local IP manually since it cannot be automatically detected. Note the /32 netmask:</p>
<dl> 
 
<dd>darkstat -i nas0 --pppoe -l 192.168.1.1/255.255.255.255</dd>
</dl> <h2>SIGNALS</h2>
<p>To shut <i>darkstat</i> down cleanly, send a SIGTERM or SIGINT signal to the <i>darkstat</i> parent process.</p>
<p>Sending the SIGUSR1 signal will cause <i>darkstat</i> to empty out its in-memory database. If an <b>--export</b> file was set, it will first save the database to file. Sending SIGUSR2 will save the database without emptying it.</p> <h2>FREQUENTLY ASKED QUESTIONS</h2> <h3>How many bytes does each bar on the graph represent?</h3>
<p>Hover your mouse cursor over a bar and you should get a tooltip saying exactly how many bytes in and out the bar represents.</p> <h3>Why aren't there labels / tics / a scale on the graphs?</h3>
<p>Because implementing them is hard. And doing so <i>correctly</i>, and in a way that works across all browsers, looks pretty much impossible.</p>
<p>I might attempt it some day. In the meantime, patches would be gladly accepted.</p> <h3>Why are the graphs blank? All the bars are zero.</h3>
<p>The graphs only show traffic in/out of the local host, which is determined by getting the IP address of the interface you're sniffing on.</p>
<p>You can use the <b>-l</b> argument to override the local address for accounting purposes. You can also use it to do accounting for a whole subnet by specifying an appropriate netmask.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8)</p> <h2>HISTORY</h2>
<p><i>darkstat</i> was written in 2001, largely as a result of a certain Australian cable Internet provider introducing a 3GB monthly traffic limit.</p> <h2>AUTHORS</h2>
<p>Emil Mikulic and others. (see the AUTHORS file)</p> <h2>WEBSITE</h2>
<p>https://unix4lyfe.org/darkstat/</p>
