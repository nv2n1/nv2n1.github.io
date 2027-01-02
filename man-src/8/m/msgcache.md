---
title: "msgcache(8)"
name: "msgcache"
section: "8"
letter: "m"
url: "/docs/linux/man/8-msgcache/"
description: "msgcache – Cache client messages for later pickup by xymonfetch"
---

<p>msgcache – Cache client messages for later pickup by xymonfetch</p>
 <h2>SYNOPSIS</h2>
<pre><code>msgcache [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>msgcache</b> implements a Xymon message cache. It is intended for use with clients which cannot deliver their data to the Xymon server in the normal way. Instead of having the client tools connect to the Xymon server, msgcache runs locally and the client tools then deliver their data to the msgcache daemon. The msgcache daemon is then polled regularly by the <i>xymonfetch(8)</i> utility, which collects the client messages stored by msgcache and forwards them to the Xymon server.</p>
<p><b>NOTE:</b> When using msgcache, the <b>XYMSRV</b> setting for the clients should be <b>XYMSRV=127.0.0.1</b> instead of pointing at the real Xymon server.</p>
 <h2>RESTRICTIONS</h2>
<p>Clients delivering their data to msgcache instead of the real Xymon server will in general not notice this. Specifically, the client configuration data provided by the Xymon server when a client delivers its data is forwarded through the xymonfetch / msgcache chain, so the normal centralized client configuration works.</p>
<p>However, other commands which rely on clients communicating directly with the Xymon server will not work. This includes the <b>config</b> and <b>query</b> commands which clients may use to fetch configuration files and query the Xymon server for a current status.</p>
<p>The <b>download</b> command also does not work with msgcache. This means that the automatic client update facility will not work for clients communicating via msgcache.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--listen=IPADDRESS[:PORT]</dt> 
<dd>Defines the IP-address and portnumber where msgcache listens for incoming connections. By default, msgcache listens for connections on all network interfaces, port 1984.  </dd> 
<dt>--server=IPADDRESS[,IPADDRESS]</dt> 
<dd>Restricts which servers are allowed to pick up the cached messages. By default anyone can contact the msgcache utility and request all of the cached messages. This option allows only the listed servers to request the cached messages.  </dd> 
<dt>--max-age=N</dt> 
<dd>Defines how long cached messages are kept. If the message has not been picked up with N seconds after being delivered to msgcache, it is silently discarded. Default: N=600 seconds (10 minutes).  </dd> 
<dt>--daemon</dt> 
<dd>Run as a daemon, i.e. msgcache will detach from the terminal and run as a background task  </dd> 
<dt>--no-daemon</dt> 
<dd>Run as a foreground task. This option must be used when msgcache is started by <i>xymonlaunch(8)</i> which is the normal way of running msgcache.  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>Store the process ID of the msgcache task in FILENAME.  </dd> 
<dt>--logfile=FILENAME</dt> 
<dd>Log msgcache output to FILENAME.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymonfetch(8), xymon(7)</p>
