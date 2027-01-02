---
title: "xymonfetch(8)"
name: "xymonfetch"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymonfetch/"
description: "xymonfetch – fetch client data from passive clients"
---

<p>xymonfetch – fetch client data from passive clients</p> <h2>SYNOPSIS</h2>
<pre><code>xymonfetch [--server=XYMON.SERVER.IP] [options]</code></pre><h2>DESCRIPTION</h2>
<p>This utility is used to collect data from Xymon clients.</p>
<p>Normally, Xymon clients will themselves take care of sending all of their data directly to the Xymon server. In that case, you do not need this utility at all. However, in some network setups clients may be prohibited from establishing a connection to an external server such as the Xymon server, due to firewall policies. In such a setup you can configure the client to store all of the client data locally by enabling the <i>msgcache(8)</i> utility on the client, and using <b>xymonfetch</b> on the Xymon server to collect data from the clients.</p>
<p>xymonfetch will only collect data from clients that have the <b>pulldata</b> tag listed in the <i>hosts.cfg(5)</i> file. The IP-address listed in the hosts.cfg file must be correct, since this is the IP-address where xymonfetch will attempt to contact the client. If the msgcache daemon is running on a non-standard IP-address or portnumber, you can specify the portnumber as in <b>pulldata=192.168.1.2:8084</b> for contacting the msgcache daemon using IP 192.168.1.2 port 8084. If the IP-address is omitted, the default IP in the hosts.cfg file is used. If the port number is omitted, the portnumber from the XYMONDPORT setting in <i>xymonserver.cfg(5)</i> is used (normally, this is port 1984).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--server=XYMON.SERVER.IP</dt> 
<dd>Defines the IP address of the Xymon server where the collected client messages are forwarded to. By default, messages are sent to the loopback address 127.0.0.1, i.e. to a Xymon server running on the same host as xymonfetch.  </dd> 
<dt>--interval=N</dt> 
<dd>Sets the interval (in seconds) between polls of a client. Default: 60 seconds.  </dd> 
<dt>--id=N</dt> 
<dd>Used when you have a setup with multiple Xymon servers. In that case, you must run xymonfetch on each of the Xymon servers, with xymonfetch instance using a different value of N. This allows several Xymon servers to pick up data from the clients running msgcache, and msgcache can distinguish between which messages have already been forwarded to which server. <br/> N is a number in the range 1-31.  </dd> 
<dt>--log-interval=N</dt> 
<dd>Limit how often xymonfetch will log problems with fetching data from a host, in seconds. Default: 900 seconds (15 minutes). This is to prevent a host that is down or where msgcache has not been started from flooding the xymonfetch logs. Note that this is ignored when debugging is enabled.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>msgcache(8), xymond(8), xymon(7)</p>
