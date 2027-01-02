---
title: "l2tpns(8)"
name: "l2tpns"
section: "8"
letter: "l"
url: "/docs/linux/man/8-l2tpns/"
description: "l2tpns – Layer 2 tunneling protocol network server (LNS)"
---

<p>l2tpns – Layer 2 tunneling protocol network server (LNS)</p> <h2>SYNOPSIS</h2>
<pre><code>l2tpns [-d] [-v] [-c file] [-h hostname]</code></pre><h2>DESCRIPTION</h2>
<p><b>l2tpns</b> is a daemon for terminating layer 2 tunneling protocol (L2TP: RFC2661) sessions.</p>
<p><b>l2tpns</b> is a complete L2TP implementation. It supports the LAC, LNS, PPPOE and DHCPv6 server.</p>
<p>Once running, <b>l2tpns</b> may be controlled by telnetting to port 23 on the machine running the daemon and with the <b>nsctl</b> utility.</p> <h2>OPTIONS</h2>
<p><b>-d</b> Detach from terminal and fork into the background. By default l2tpns will stay in the foreground</p>
<p><b>-v</b> Increase verbosity for debugging. Can be used multiple times</p>
<p><b>-c</b> <i>file</i> Specify configuration file</p>
<p><b>-h</b> <i>hostname</i> Force hostname to <i>hostname</i></p> <h2>FILES</h2>
<p><i>/etc/l2tpns/startup-config</i></p>
<p>The default configuration file</p>
<p><i>/etc/l2tpns/ip_pool</i></p>
<p>IP address pool configuration</p>
<p><i>/etc/l2tpns/users</i></p>
<p>Username/password configuration for access to admin interface</p> <h2>SIGNALS</h2>
<p><b>SIGHUP</b></p>
<p>Reload the config from disk and re-open log file</p>
<p><b>SIGTERM</b>, <b>SIGINT</b></p>
<p>Stop process. Tunnels and sessions are not terminated. This signal should be used to stop l2tpns on a cluster node where there are other machines to continue handling traffic</p>
<p><b>SIGQUIT</b></p>
<p>Shut down tunnels and sessions, exit process when complete</p> <h2>MANAGED RADIUS ATTRIBUTE</h2>
<p><b>Ascend-Client-Primary-DNS</b>, <b>Ascend-Client-Secondary-DNS</b></p>
<p>Specifies a primary and secondary DNS server address to send to user</p>
<p><b>Delegated-IPv6-Prefix</b></p>
<p>Assign a network address IPv6 prefix to a user by DHCPv6</p>
<p><b>Framed-IP-Address</b></p>
<p>The address to be configured for the user (IPv4 address of the interface ppp)</p>
<p><b>Framed-Route</b></p>
<p>provides routing information to be configured for the user</p>
<p><b>Framed-IPv6-Route</b></p>
<p>Has the same action as <b>Delegated-IPv6-Prefix</b>. <b>Delegated-IPv6-Prefix</b> is the correct one to use</p>
<p><b>Framed-IPv6-Address</b></p>
<p>IPv6 address to be assigned to the user by DHCPv6 (IPv6 address of the interface ppp)</p>
<p><b>Idle-Timeout</b></p>
<p>disconnects the session if no data for more than <b>Idle-Timeout</b> (in seconds)</p>
<p><b>Session-Timeout</b></p>
<p>disconnects the user session when the time <b>Session-Timeout</b> is reached (in seconds)</p>
<p><b>Tunnel-Type</b>, <b>Tunnel-Medium-Type</b>, <b>Tunnel-Server-Endpoint</b>, <b>Tunnel-Password</b>, <b>Tunnel-Assignment-Id</b></p>
<p>attributes returned by the Radius of the remote LNS server (LAC functionality)</p>
<dl> 
 
<dd> <pre>example, Radius that return the information of 2 remote LNS server with which must be open a L2TP TUNNEL:
- Tunnel-Type: 1 = L2TP
- Tunnel-Medium-Type: 1 = IPv4
- Tunnel-Password: 1 = &quot;TheSecretL2TP&quot;
- Tunnel-Server-Endpoint: 1 = &quot;88.xx.xx.x1&quot;
- Tunnel-Assignment-Id: 1 = &quot;friendisp_lns1&quot;
- Tunnel-Type: 2 = L2TP
- Tunnel-Medium-Type: 2 = IPv4
- Tunnel-Password: 2 = &quot;TheSecretL2TP&quot;
- Tunnel-Server-Endpoint: 2 = &quot;88.xx.xx.x2&quot;
- Tunnel-Assignment-Id: 2 = &quot;friendisp_lns2&quot;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>startup-config</b>(5), <b>nsctl</b>(8)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jonathan McDowell <a href="mailto:noodles@earth.li">noodles@earth.li</a> and Fernando Alves (<a href="mailto:fendo@sameswifi.fr">fendo@sameswifi.fr</a>), for the Debian GNU/Linux system (but may be used by others).</p>
