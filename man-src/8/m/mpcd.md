---
title: "mpcd(8)"
name: "mpcd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mpcd/"
description: "mpcd – ATM MPOA (Multi-Protocol Over ATM) client daemon"
---

<p>mpcd – ATM MPOA (Multi-Protocol Over ATM) client daemon</p> <h2>SYNOPSIS</h2>
<pre><code>mpcd [ -s Control ATM address ] [ -l Data ATM address ] [ -c MPS control ATM address ] [ -i Interface number ] [ -m MPS MAC address ] [ -L LEC address [ -n ELAN name ] [ -C LECS Address ]]</code></pre><h2>DESCRIPTION</h2>
<p>MPOA client <small>(MPC) is responsible for creating and receiving</small> internetwork layer shortcuts. Using these shortcuts MPCs forward unicast internetwork layer packets effectively over ATM without need for routing protocols.</p>
<p><small>MPC</small> has two roles; ingress and egress. In ingress role <small>MPC</small> detects flows destined outside it's own subnet and tries to establish shortcuts to those destinations. In egress role <small>MPC</small> accepts shortcuts and packets arriving on those shortcuts. Maintaining shortcuts is done with the help of <small>MPOA</small> server <small>(MPS).</small></p>
<p>Just as the Linux <small>LAN</small> Emulation client, <small>MPOA</small> client is also divided in two parts. The parts are kernel component and a daemon process. The daemon opens and receives data shortcuts and control connections with the kernel component. The kernel component tallies packets flowing out from the <small>LANE</small> device and makes the decision if a packet should be forwarded using <small>LANE</small> or <small>MPOA</small> shortcuts.</p>
<p>If the daemon is killed with <b>SIGHUP</b> it will close all the open connections, purge ingress and egress cache entries, query <small>LECS</small> if applicable and then restart itself.</p>
<p>Linux MPOA client only supports non-LLC-muxed shortcuts. The number of supported MPOA clients is unlimited.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s Control ATM address</dt> 
<dd>Local ATM address this MPC uses for MPOA control connections.</dd> 
<dt>-l Data ATM address</dt> 
<dd>Local ATM address from and to which MPOA shortcuts are established.</dd> 
<dt>-c MPS control ATM address</dt> 
<dd>ATM address of MPS. Only needed if MPS can not advertise it by itself.</dd> 
<dt>-i Interface number</dt> 
<dd>The interface number of LEC this MPC serves. E.g. 2 for &quot;lec2&quot;.</dd> 
<dt>-m MPS MAC address</dt> 
<dd>MAC address of default router where MPS recides. Only useful if the MPOA server fails to advertise itself.</dd> 
<dt>-L LEC address</dt> 
<dd>Listen address of the <small>LANE</small> client zeppelin. mpcd uses this address as its own <small>ATM</small> address when it queries <small>LECS</small> for <small>MPC</small> configuration parameters. If this option is not present then mpcd <b>will not</b> use <small>LECS</small> to query for configuration parameters. This option is normally the same as zeppelin's -l option.</dd> 
<dt>-n ELAN name</dt> 
<dd>Name of the <small>ELAN</small> for which mpcd asks for parameters when it connects to <small>LECS.</small> If this option is not given, <small>LECS</small> should respond with parameters belonging to the default <small>ELAN</small> if one exists. This option is normally the same as zeppelin's -n option.</dd> 
<dt>-C LECS address</dt> 
<dd>ATM address of <small>LECS</small> mpcd asks for parameters. If this option is left empty and -L is given, mpcd uses ATM Forum assigned Well-Known <small>LECS</small> address. This option is normally the same as zeppelin's -c option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This script snippet shows how to run LANE and MPOA. After UNI signalling and ILMI have been started LANE (zeppelin) and MPOA (mpcd) are started. The commented out line shows how to start mpcd so that it queries <small>LECS</small> for <small>MPC</small> parameters.</p>
<p>Arguments jaarli[1-3] are local ATM addresses listed in file <i>/etc/hosts.atm.</i></p>
<p>ATM=/usr/src/atm <br/> case &quot;$1&quot; in <br/> start) <br/> cd $ATM <br/> if [ -x sigd/atmsigd ] ; then</p>
<p><br/> sigd/atmsigd -b</p><p><br/> fi
<br/> if [ -x ilmid/ilmid ] ; then</p><p><br/> ilmid/ilmid -b -x</p><p><br/> fi
<br/> if [ -x led/zeppelin ] ; then</p><p><br/> led/zeppelin -2 -n sampo -i2 -l jaarli3 &amp;
<br/> ifconfig lec2 10.10.10.208 \</p><p><br/> netmask 255.255.255.192 \
<br/> broadcast 10.10.10.255</p><p><br/> ifconfig lec2 up
<br/> route add default gw 10.10.10.193</p><p><br/> fi
<br/> if [ -x mpoad/mpcd ] ; then</p><p><br/> mpoad/mpcd -i2 -s jaarli1 -l jaarli2 &amp;
<br/> #mpoad/mpcd -i2 -s jaarli1 -l jaarli2 \
<br/> -L jaarli3 -n sampo &amp;</p><p><br/> fi
<br/> ;;
<br/>
esac
<br/>
exit 0</p><h2>BUGS</h2>
<p>Supports only Ethernet type of ELANs. Probably others too.</p> <h2>AUTHORS</h2>
<p>Heikki Vatiainen &lt;hessu@cs.tut.fi&gt;, Sampo Saaristo &lt;s156953@cs.tut.fi&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-zeppelin/">zeppelin</a>(8),</b> <b><a href="/docs/linux/man/8-atmsigd/">atmsigd</a>(8)</b></p>
