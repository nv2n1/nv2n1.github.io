---
title: "vde_tunctl(8)"
name: "vde_tunctl"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vde_tunctl/"
description: "vde_tunctl – create and manage persistent TUN/TAP interfaces"
---

<p>vde_tunctl – create and manage persistent TUN/TAP interfaces</p> <h2>SYNOPSIS</h2>
<p>vde_tunctl [-f clone-dev] [-u owner] [-g group] [-n] [-t dev-name]</p><p>vde_tunctl [-f clone-dev] -d dev-name</p><h2>DESCRIPTION</h2>
<p><b>vde_tunctl</b> allows the host sysadmin to preconfigure a TUN/TAP device for use by a particular user. That user may open and use the device, but may not change any aspects of the host side of the interface.</p>
<p>vde_tunctl is an extension of <b>tunctl</b>.</p>
<p>vde_tunctl defines tap interfaces unless <i>dev-name</i> begins by &quot;tun&quot; or the option -n appears in the command line.</p> <h2>USAGE</h2>
<p>To create an interface for use by a particular user, invoke tunctl without the -d option:</p>

<pre># <b>vde_tunctl -u someuser</b>  
Set 'tap0' persistent and owned by uid 500 </pre>
<p>Then, configure the interface as normal:</p>

<pre># <b>ifconfig tap0 192.168.0.254 up</b>  
# <b>route add -host 192.168.0.253 dev tap0</b>  
# <b>bash -c 'echo 1 &gt; /proc/sys/net/ipv4/conf/tap0/proxy_arp'</b>  
# <b>arp -Ds 192.168.0.253 eth0 pub</b>        </pre>
<p>To delete the interface, use the -d option:</p>

<pre># <b>vde_tunctl -d tap0</b>  
Set 'tap0' nonpersistent </pre>
<p>To create or destroy a tun interface (instead of tap):</p>
<pre># <b>vde_tunctl -n -u someuser</b>
Set 'tun0' persistent and owned by uid 500
# <b>vde_tunctl -d tun0</b>
Set 'tun0' nonpersistent</pre>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1) <b>vde_plug2tap</b>(1)</p> <h2>AUTHOR</h2>
<p>tunctl was written by Jeff Dike jdike@karaya.com</p>
<p>This manual page is based on tunctl manual page written by Matt Zimmerman mdz@debian.org for the <b>Debian GNU/Linux</b> system.</p>
