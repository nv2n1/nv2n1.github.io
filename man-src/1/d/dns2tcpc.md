---
title: "dns2tcpc(1)"
name: "dns2tcpc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dns2tcpc/"
description: "dns2tcpc – A tunneling tool that encapsulate TCP traffic over DNS."
---

<p>dns2tcpc – A tunneling tool that encapsulate TCP traffic over DNS.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dns2tcpc [ -h ] [ -c ] [ -z domain zone ] [ -d debug_level ] [ -r resource ] [ -k key ] [ -f config_file ] [ -e command ] [ -T request type ] [ -l local_port ] [ server ]</code></pre><h2>DESCRIPTION</h2>
<p>dns2tcpc is a network tool used to encapsulate TCP communications in DNS. When connections are received on a specific port all TCP traffic is sent to the remote dns2tcpd server and forwarded to a specific host and port. Multiple connections are supported.</p>
<p>dns2tcpc was written for demonstration purposes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help Menu</dd> 
<dt><b>-c</b></dt> 
<dd>Enable DNS compression. When used, be sure that all relay and DNS server support compression and really use it.</dd> 
<dt><b>-z</b> <b>domain zone</b></dt> 
<dd>Use this domain as endpoint.</dd> 
<dt><b>-d</b> <b>debug level</b></dt> 
<dd>Change debug level. Levels available are 1, 2 or 3.</dd> 
<dt><b>-r</b> <b>resource</b></dt> 
<dd>Remote resource to access.</dd> 
<dt><b>-k</b> <b>key</b></dt> 
<dd>Pre shared key used for authentication (identification).</dd> 
<dt><b>-f</b> <b>config file</b></dt> 
<dd>Configuration file to use.</dd> 
<dt><b>-T</b> <b>request type</b></dt> 
<dd>Request type to use. Actually only KEY and TXT requests are supported.</dd> 
<dt><b>-e</b> <b>command</b></dt> 
<dd>Command to execute, I/O are redirected in the tunnel.</dd> 
<dt><b>-l</b> <b>local_port</b></dt> 
<dd>Local port accepting incoming connections (or - for stdin on UNIX systems).</dd> 
<dt><b>-t</b> <b>connection timeout</b></dt> 
<dd>Maximum DNS server's answer delay in seconds. A valid delay is between 1 and 240 seconds. Default is 3.</dd> 
<dt><b>server</b></dt> 
<dd>DNS server to use. The first entry in resolv.conf file will be chosen if the server is not specified.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>By default ${HOME}/.dns2tcprc is used if no configuration file is specified. Here is an example :</p>
<dl> 
<dt> <br/> domain = dns2tcp.hsc.fr</dt> 
<dd> <pre>resource = ssltunnel
local_port = 4430
enable_compression = 0
debug_level = 1
key = mykey
# DNS to use
server = ns.hsc.fr</pre>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b></b>dns2tcpc -k mykey -z dns2tcp.hsc.fr mydns<b></b></dt> 
 
 
<dd>Ask the dns2tcp server to list available resources.</dd> 
<dt><b></b>ssh -o 'ProxyCommand dns2tcpc -r ssh -l - -z dns2tcp.hsc.fr -k mykey mydns' myserver<b></b></dt> 
 
 
<dd>Use dns2tcp as a proxy command with ssh. We try to connect to the ssh resource with the key 'mykey' and the DNS mydns.</dd> 
<dt><b></b>dns2tcpc -r socat-resource -e '/bin/bash -i' -k mykey -z dns2tcp.hsc.fr mydns<b></b></dt> 
 
 
<dd>Use dns2tcp as a reverse shell, the remote shell will appear on the socat-resource.</dd> 
<dt><b></b>dns2tcpc -d 1 -f /dev/null -r ssl-tunnel -l 2000 -k mykey -T KEY -z dns2tcp.hsc.fr mydns<b></b></dt> 
 
 
<dd>Do not use the default configuration file, bind local port 2000 and forward all the traffic on the remote ssl-tunnel resource, use the first debug level. Use KEY type DNS requests.</dd>
</dl> <h2>AUTHORS</h2>
<p>Olivier Dembour &lt;olivier.dembour@hsc.fr&gt;</p>
