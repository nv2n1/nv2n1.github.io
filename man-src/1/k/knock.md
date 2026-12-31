---

title: "knock(1)"
name: "knock"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knock/"
description: "knock – port-knock client"
---

<p>knock – port-knock client</p> <h2>SYNOPSIS</h2>
<pre><code>knock [options] &lt;host&gt; &lt;port[:proto]&gt; [port[:proto]] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>knock</b> is a <i>port-knock</i> client. It sends TCP/UDP packets to each specified <i>port</i> on <i>host</i>, creating a special knock sequence on the listening server (see the <b>knockd</b> manpage for more info on this).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udp</b></dt> 
<dd>Make all port hits use UDP (default is TCP). If you want each port to use a different protocol (TCP or UDP), then you can specify the protocol on a per-port basis. See the example below.</dd> 
<dt><b>-d &lt;t&gt;, --delay &lt;t&gt;</b></dt> 
<dd>Wait &lt;t&gt; milliseconds between each port hit. This can be used in situations where a router mistakes your stream of SYN packets as a port scan and blocks them. If the packet rate is slowed with --delay, then the router should let the packets through.</dd> 
<dt><b>-4, --ipv4 &lt;version&gt;</b></dt> 
<dd>Force usage of IPv4.</dd> 
<dt><b>-6, --ipv6 &lt;version&gt;</b></dt> 
<dd>Force usage of IPv6.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output verbose status messages.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Syntax help.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>knock myserver.example.com 123:tcp 456:udp 789:tcp
knock -u myserver.example.com 8284 4721 18592 42912</pre> <h2>SEE ALSO</h2>
<p><b>knockd</b> is the accompanying port-knock server.</p> <h2>AUTHOR</h2>
<pre>Judd Vinet &lt;jvinet@zeroflux.org&gt;</pre>
