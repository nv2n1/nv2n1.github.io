---
title: "rpcbind(8)"
name: "rpcbind"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpcbind/"
description: "rpcbind – universal addresses to RPC program number mapper"
---

<p>n</p><h2>NAME</h2>
<p><code>rpcbind</code> – universal addresses to RPC program number mapper</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpcbind</code></td> <td>[<code>-adhiLlsr</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>rpcbind</code> utility is a server that converts RPC program numbers into universal addresses. It must be running on the host to be able to make RPC calls on a server on that machine.</p>
<p>When an RPC service is started, it tells <code>rpcbind</code> the address at which it is listening, and the RPC program numbers it is prepared to serve. When a client wishes to make an RPC call to a given program number, it first contacts <code>rpcbind</code> on the server machine to determine the address where RPC requests should be sent.</p>
<p>The <code>rpcbind</code> utility should be started before any other RPC service. Normally, standard RPC servers are started by port monitors, so <code>rpcbind</code> must be started before port monitors are invoked.</p>
<p>When <code>rpcbind</code> is started, it checks that certain name-to-address translation-calls function correctly. If they fail, the network configuration databases may be corrupt. Since RPC services cannot function correctly in this situation, <code>rpcbind</code> reports the condition and terminates.</p>
<p>The <code>rpcbind</code> utility can only be started by the super-user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>When debugging (<code>-d</code>), do an abort on errors.</dd> 
<dt><code>-d</code></dt> 
<dd>Run in debug mode. In this mode, <code>rpcbind</code> will log additional information during operation, and will abort on certain errors if <code>-a</code> is also specified. With this option, the name-to-address translation consistency checks are shown in detail.</dd> 
<dt><code>-f</code></dt> 
<dd>Do not fork and become a background process.</dd> 
<dt><code>-h</code></dt> 
<dd>Specify specific IP addresses to bind to for UDP requests. This option may be specified multiple times and can be used to restrict the interfaces rpcbind will respond to. When specifying IP addresses with <code>-h</code>, <code>rpcbind</code> will automatically add <code>127.0.0.1</code> and if IPv6 is enabled, <code>::1</code> to the list. If no <code>-h</code> option is specified, <code>rpcbind</code> will bind to <code>INADDR_ANY</code>, which could lead to problems on a multi-homed host due to <code>rpcbind</code> returning a UDP packet from a different IP address than it was sent to. Note that when <code>rpcbind</code> is controlled via systemd's socket activation, the <code>-h</code> option is ignored. In this case, you need to edit the <code>ListenStream</code> and <code>ListenDgram</code> definitions in <code>/usr/lib/systemd/system/rpcbind.socket</code> instead.</dd> 
<dt><code>-i</code></dt> 
<dd>“Insecure” mode. Allow calls to SET and UNSET from any host. Normally <code>rpcbind</code> accepts these requests only from the loopback interface for security reasons. This change is necessary for programs that were compiled with earlier versions of the rpc library and do not make those requests using the loopback interface.</dd> 
<dt><code>-l</code></dt> 
<dd>Turn on libwrap connection logging.</dd> 
<dt><code>-s</code></dt> 
<dd>Cause <code>rpcbind</code> to change to the user daemon as soon as possible. This causes <code>rpcbind</code> to use non-privileged ports for outgoing connections, preventing non-privileged clients from using <code>rpcbind</code> to connect to services from a privileged port.</dd> 
<dt><code>-w</code></dt> 
<dd>Cause <code>rpcbind</code> to do a &quot;warm start&quot; by read a state file when <code>rpcbind</code> starts up. The state file is created when <code>rpcbind</code> terminates.</dd> 
<dt><code>-r</code></dt> 
<dd>Turn on remote calls. Cause <code>rpcbind</code> to open up random listening ports. Note that rpcinfo need this feature turned on for work properly. (This flag is a Debian extension.)</dd>
</dl> <h2>FILES</h2>
<p>If &quot;/etc/default/rpcbind&quot; exists, rpcbind will use the specified options at launch time <code>rpcbind</code> Otherwise rpcbind will try to load configuration from &quot;/etc/rppcbind.conf&quot; <code>rpcbind</code> The default options are set as &quot;-w -f&quot;.</p> <h2>NOTES</h2>
<p>All RPC servers must be restarted if <code>rpcbind</code> is restarted.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-rpcinfo/">rpcinfo</a>(8)</p> <h2>LINUX PORT</h2>
<p>Aurelien Charbon &lt;aurelien.charbon@bull.net&gt;</p>
