---
title: "curvedns(8)"
name: "curvedns"
section: "8"
letter: "c"
url: "/docs/linux/man/8-curvedns/"
description: "curvedns – high-speed high-security elliptic-curve cryptography DNS server"
---

<p><b>curvedns</b> - high-speed high-security elliptic-curve cryptography DNS server</p> <h2>SYNOPSIS</h2>
<pre><code>curvedns listening_IPs listening_port target_DNS_server_IP target_DNS_server_port</code></pre><h2>DESCRIPTION</h2>
<p>curvedns(8) is a daemon that implements the DNSCurve protocol acting as a forwarder to an authoritative DNS server. The daemon is started with four mandatory command line arguments:</p>
<ul> <li><i>listening_IPs</i>: The IP addresses on which CurveDNS should listen. If you have more IP addresses, separate them by a comma (,). Notice both IPv4 and IPv6 addresses can be used. Valid inputs are for example: 192.168.0.1 and fe80::1,10.3.11.86 If you want CurveDNS to listen on all IP addresses use 0.0.0.0 (for IPv4 hosts) or :: (for IPv6 hosts).</li> <li><i>listening_port</i>: The port number on which CurveDNS should listen. If you want to use a port number beneath 1024, you must be root - nevertheless, CurveDNS will eventually drop the root privileges once it has done all the tasks that need root.</li> <li><i>target_DNS_server_IP</i>: This is the IP address of the authoritative name server we are forwarding non-DNSCurve queries to. This can be either an IPv4 or IPv6 address.</li> <li><i>target_DNS_server_port</i>: The port number of the authoritative name server we are forwarding for. Usually this will be 53.</li>
</ul>
<dl> 
 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>curvedns(8) does not use a configuration files. Instead all remaining configuration uses environment variables. Mandatory environment variables:</p>
<dl> 
<dt>•</dt> 
<dd><i>CURVEDNS_PRIVATE_KEY</i>: the hexadecimal representation of the server's private (secret) key.</dd>
</dl>
<p>Optional environment variables:</p>
<ul> <li><i>CURVEDNS_INTERNAL_TIMEOUT</i>: number of seconds when to consider the target server has timeout (default: 1.2)</li> <li><i>CURVEDNS_UDP_TRIES</i>: total number of tries towards the target server before we drop the query (default: 2)</li> <li><i>CURVEDNS_TCP_NUMBER</i>: number of simultaneous TCP connections that are allowed (default: 25)</li> <li><i>CURVEDNS_TCP_TIMEOUT</i>: number of seconds before the TCP session to the client times out (default: 60.0)</li> <li><i>CURVEDNS_SHARED_SECRETS</i>: number of shared secrets that can be cached (default: 5000)</li>
</ul>
<dl> 
 
<dd>Depending on your query load and the number of clients, increasing the number of cached shared secrets can improve performance. It is a good idea to temporarily set the debug level (see next option) to debug when you alter this value. Using this level, curvedns will log the amount of memory it reserved for the shared secret cache during startup. In this way you can check whether this will suit your system's physical memory boundaries.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><i>CURVEDNS_DEBUG</i>: the debug level to control what events to log (default : 2)</dd>
<dd>Available debug levels: 1 (fatal), 2 (error), 3 (warning), 4 (info), 5 (debug)</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>CURVEDNS_SOURCE_IP</i>: the IP address CurveDNS will use as source IP address when it forwards the query to the authoritative name server (default: let kernel decide).</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>man (1) <i>curvedns-keygen</i></li> <li>Installation and configuration from github <i>https://github.com/curvedns/curvedns/blob/master/INSTALL.md</i></li>
</ul>
<dl> 
 

</dl> <h2>MANPAGE AUTHOR</h2>
<p>Stephane Neveu <i>stefneveu@gmail.com</i></p>
