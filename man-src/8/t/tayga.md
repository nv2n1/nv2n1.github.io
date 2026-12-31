---
title: "tayga(8)"
name: "tayga"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tayga/"
description: "tayga – stateless NAT64 daemon"
---

<p>tayga – stateless NAT64 daemon</p>
 <h2>SYNOPSIS</h2>
<p>tayga [OPTION]...</p><p>tayga --mktun [OPTION]...</p><p>tayga --rmtun [OPTION]...</p><h2>DESCRIPTION</h2>
<p>TAYGA is a stateless NAT64 daemon for Linux. Using the in-kernel TUN network driver, TAYGA receives IPv4 and IPv6 packets from the host's network stack, translates them to the other protocol, and then sends the translated packets back to the host using the same TUN interface.</p>
<p>Translation is compliant with IETF RFC 6145, and address mapping is performed in accordance with RFC 6052 or RFC 7757. Optionally, TAYGA may be configured to dynamically map IPv6 hosts to addresses drawn from a configured IPv4 address pool.</p>
<p>As a stateless NAT, TAYGA requires a one-to-one mapping between IPv4 addresses and IPv6 addresses. Mapping multiple IPv6 addresses onto a single IPv4 address can be achieved by mapping IPv6 addresses to private IPv4 addresses with TAYGA and then using a stateful NAT44 (such as the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) MASQUERADE target) to map the private IPv4 addresses onto the desired single IPv4 address.</p>
<p>TAYGA's configuration is stored in the <a href="/docs/linux/man/5-tayga-conf/">tayga.conf</a>(5) file, which is usually found in /etc/tayga.conf or /usr/local/etc/tayga.conf.</p>
 <h2>INVOCATION</h2>
<p>Without the <b>--mktun</b> or <b>--rmtun</b> options, the `tayga` executable runs as a daemon, translating packets as described above.</p>
<p>The <b>--mktun</b> and <b>--rmtun</b> options instruct TAYGA to create or destroy, respectively, its configured TUN device as a &quot;persistent&quot; interface and then immediately exit.</p>
<p>Persistent TUN devices remain present on the host system even when TAYGA is not running. This allows host-side network parameters and firewall rules to be configured prior to commencement of packet translation. This may simplify network configuration on the host; for example, systems which use a Debian-style /etc/network/interfaces file may configure TAYGA's TUN device at boot by running `tayga --mktun` as a &quot;pre-up&quot; command and then configuring the TUN device as any other network interface.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>configfile</i><b> | --config </b><i>configfile</i></dt> 
<dd>Read configuration options from <i>configfile</i></dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug messages (enables <b>--nodetach</b> as well)</dd> 
<dt><b>-n | --nodetach</b></dt> 
<dd>Do not detach from terminal</dd> 
<dt><b>-u </b><i>userid</i><b> | --user </b><i>userid</i></dt> 
<dd>Set uid to <i>userid</i> after initialization</dd> 
<dt><b>-g </b><i>groupid</i><b> | --group </b><i>groupid</i></dt> 
<dd>Set gid to <i>groupid</i> after initialization</dd> 
<dt><b>-r | --chroot</b></dt> 
<dd>chroot() to data-dir (specified in config file)</dd> 
<dt><b>-p </b><i>pidfile</i><b> | --pidfile </b><i>pidfile</i></dt> 
<dd>Write process ID of daemon to <i>pidfile</i></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Nathan Lutchansky &lt;lutchann@litech.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Nathan Lutchansky <br/> License GPLv2+: GNU GPL version 2 or later <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-tayga-conf/">tayga.conf</a></b>(5) <br/> <b>&lt;http://www.litech.org/tayga/&gt;</b></p>
