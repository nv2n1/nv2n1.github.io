---
title: "isatapd(8)"
name: "isatapd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isatapd/"
description: "isatapd – ISATAP client for Linux"
---

<p>isatapd – ISATAP client for Linux</p>
 <h2>SYNOPSIS</h2>
<pre><code>isatapd --help
isatapd [ --daemon ] [ --link device ] [ options ] [ router ] [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>isatapd</b> is a userspace program or daemon that sets up and maintains an ISATAP client tunnel by using the kernels ISATAP capabilities, first introduced with 2.6.25.</p>
<p>The program will create the tunnel, periodically query the specified routers, add them to the <i>potential router list</i> , send periodic router solicitations and parse router advertisements. <b>isatapd</b> will try to keep the tunnel up and running, even if the network topology changes.</p>
<p>See <b>NOTES</b> below for more information</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n --name</b> <i>name</i></dt> 
<dd>Name of the tunnel interface. Default is <i>is0</i>.</dd> 
<dt><b>-l --link</b> <i>device</i></dt> 
<dd>Tunnel link device. If specified, tunnel will be restricted to that device, allowing multiple instances of <b>isatapd</b> with different tunnels. The tunnel can only exist as long as the link device is up and has a IPv4 address configured. <p>If unspecified or <i>'auto'</i> , the outgoing IPv4 address will be guessed for the first <i>router</i> and the tunnel created accordingly. The tunnel device will only created, if there is a possible IPv4 source address to reach the first router.</p> </dd> 
<dt><b>-m --mtu </b><i>bytes</i><b></b></dt> 
<dd>Sets the MTU to <i>bytes</i> for the tunnel device, minimum is 1280. If unspecified, <i>'auto'</i> or 0, the kernel will choose the MTU, usually 1480.</dd> 
<dt><b>-t --ttl</b> <i>hoplimit</i></dt> 
<dd>Set the tunnel hoplimit, default is 64. Specifying <i>'auto'</i> or <i>'inherit'</i> will make the tunnel inherit the ttl from the linked device.</dd> 
<dt><b>-N --nopmtudisc</b></dt> 
<dd>Disable (IPv4) Path MTU Discovery on this tunnel. For this to work --ttl has to be set to inherit. Default: do Path MTU Discovery to reduce redundant fragmentation.</dd> 
<dt><b>-r --router</b> <i>router</i></dt> 
<dd>Set a potential router. <b>isatapd</b> will resolv the hostname, add the IPv4 address to the <i>PRL</i> and send periodic router solicitation messages. Up to 10 potential routers can be specified, the default is the unqualified domainname &quot;isatap&quot;.</dd> 
<dt><b>-i --interval</b> <i>seconds</i></dt> 
<dd>Default interval to send router solicitations. If the router lifetime is lower or interval is <i>'auto'</i> , the interval will be 80 of the router's lifetime. Can be used to force solicitations at a shorter interval. <p>Default: <i>auto</i></p> </dd> 
<dt><b>-D --check-dns</b> <i>seconds</i></dt> 
<dd>Interval to perform DNS resolution of configured routers and to recreate the PRL, if necessary. Set to 0 to disable. <p>Default: 3600 sec = 1 hour</p> </dd> 
<dt><b>-d --daemon</b></dt> 
<dd>fork to background. No logging is available yet.</dd> 
<dt><b>-p --pid</b> <i>file</i></dt> 
<dd>Store the pid as plaintext to <i>file</i>. The pid file will be write-locked to prevent multiple running instances. Useful for scripts and when running <b>isatapd</b> as a daemon.</dd> 
<dt><b>--user</b> <i>username</i></dt> 
<dd>Drop privileges to this user when running the solicitation loop. <p>Default: <i>nobody</i></p>  </dd> 
<dt><b>-v --verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>decrease verbosity</dd> 
<dt><b>-h --help</b></dt> 
<dd>print usage</dd> 
<dt><b>--version</b></dt> 
<dd>print version  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success <i>zero</i> is returned, otherwise a <i>non-zero</i> value is returned.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Force sending router solicitations and recreate the tunnel, if neccessary.</dd> 
<dt><b>SIGINT SIGTERM</b></dt> 
<dd>Gracefully shut down tunnel device and terminate.  </dd>
</dl> <h2>SYSLOG</h2>
<p><b>isatapd</b> logs to stderr when run in foreground and to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), using the facility <i>LOG_DAEMON</i>. Verbosity can be controlled with the <b>-v</b> and <b>-q</b> switches.</p>
 <h2>NOTES</h2>
<p>Network data will be processed by <b>isatapd</b> with privileges of an unprivileged user to minimize impact of bugs in the networking code. To create and maintain the tunnel device, root privileges are necessary.</p>
<p>Whenever the tunnel link interface goes down or the source address for the local tunnel endpoint changes, the tunnel device will be destroyed and recreated, if possible. Note that till then your tunnel might be in a unusable state.</p>
 <h2>AUTHORS</h2>
<p>Sascha Hlusiak &lt;mail@saschahlusiak.de&gt;</p>
<p>Kwong-Sang Yin &lt;kwong-sang.yin@boeing.com&gt;</p>
<p>Fred Templin &lt;fred.l.templin@boeing.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) <b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8)</p>
<p><b>http://www.ietf.org/rfc/rfc5214.txt</b></p>
