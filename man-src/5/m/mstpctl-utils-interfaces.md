---
title: "mstpctl-utils-interfaces(5)"
name: "mstpctl-utils-interfaces"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mstpctl-utils-interfaces/"
description: "mstpctl-utils-interfaces – mstpctl-utils extensions for the interfaces(5) file format"
---

<p>mstpctl-utils-interfaces – mstpctl-utils extensions for the <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) file format</p> <h2>DESCRIPTION</h2>
<p>/etc/network/interfaces contains network interface configuration information for the <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8) and <b><a href="/docs/linux/man/8-ifdown/">ifdown</a></b>(8) commands. This manpage describes the mstpctl extensions to the standard <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) file format.</p>
<p>The main extension is the mstpctl_ports option, with it you describe that the interface is a bridge and what ports does it have. Spanning Tree protocol parameters can also be specified. Currently multiple spanning trees are not supported by this extension (although mstpd/mstpctl supports MSTP without restrictions). This means that all settings here are applied to the CIST tree.</p>
<p>We'll see this with an example:</p>
<pre>auto br0
iface br0 inet static
    address 12.0.0.3
    netmask 255.255.255.0
    mstpctl_ports swp1 swp2 swp3 swp4
    mstpctl_stp on
    mstpctl_maxwait auto
    mstpctl_maxage 20
    mstpctl_fdelay 15
    mstpctl_maxhops 20
    mstpctl_txholdcount 6
    mstpctl_forcevers rstp
    mstpctl_portpathcost swp1=0 swp2=0
    mstpctl_portadminedge swp1=no swp2=no swp4=yes
    mstpctl_portautoedge swp1=yes swp2=yes
    mstpctl_portp2p swp1=no swp2=no
    mstpctl_portrestrrole swp1=no swp2=no
    mstpctl_bpduguard swp1=no swp2=no swp4=yes
    mstpctl_portrestrtcn swp1=no swp2=no
    mstpctl_treeprio 8
    mstpctl_treeportprio swp3=8
    mstpctl_hello 2
    mstpctl_portnetwork swp1=no
    mstpctl_portbpdufilter swp4=yes
</pre> <h2>IFACE OPTIONS</h2>
<p>The below interface options for configuring STP parameters on an STP enabled bridge can be specified in /etc/network/interfaces.</p>
<dl> 
<dt><b>mstpctl_ports</b><i> interface specification</i></dt> 
<dd>this option must exist to specify the bridge and the ports which need to be added to the bridge.</dd>
</dl> <pre>mstpctl_ports swp1 swp4
</pre>
<p>Regular expressions can be used to select a number of interfaces</p>
<pre>mstpctl_ports regex (eth|vif).*
</pre><p>This means to evaluate (as in <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1)) the expressions that follow after &quot;regex&quot; until either the end or a &quot;noregex&quot; statement is reached.</p>
<dl> 
<dt><b>mstpctl_stp</b><i> yes|no</i></dt> 
<dd>turn spanning tree protocol on/off, default is no.</dd> 
<dt><b>mstpctl_maxwait</b><i> time|auto</i></dt> 
<dd>set max time in seconds to wait for initial STP convergence before allowing ifup to exit, default is auto (=<i>fdelay</i>*2+1).</dd> 
<dt><b>mstpctl_maxage</b><i> time</i></dt> 
<dd>set max message age to <i>time</i> seconds, default is 20.</dd> 
<dt><b>mstpctl_fdelay</b><i> time</i></dt> 
<dd>set bridge forward delay to <i>time</i> seconds, default is 15.</dd> 
<dt><b>mstpctl_maxhops</b><i> max_hops</i></dt> 
<dd>set bridge maximum hops to <i>max_hops</i>, default is 20.</dd> 
<dt><b>mstpctl_forcevers</b><i> mstp|rstp|stp</i></dt> 
<dd>forces the bridge to use specific STP protocol version. mstp is the default.</dd> 
<dt><b>mstpctl_txholdcount</b><i> tx_hold_count</i></dt> 
<dd>set bridge transmit hold count to <i>tx_hold_count</i>, default is 6.</dd> 
<dt><b>mstpctl_treeprio</b><i> priority</i></dt> 
<dd>set bridge tree priority, <i>priority</i> is between 0 and 15. Bridge priority affects bridge id, lowest priority bridge will be the root. Note that traditionally bridge priority is a multiple of 4096 and ranges from 0 to 15*4096 = 61440. mstpd is different - it throws out that useless &quot;multiple of 4096&quot; rule and expresses bridge priority in natural units (0-15). Default is 8.</dd> 
<dt><b>mstpctl_portpathcost</b><i> port cost</i></dt> 
<dd>set path cost for a port, default is 0 (= auto), <i>port</i> is the name of the interface to which this setting applies.</dd> 
<dt><b>mstpctl_portadminedge</b><i> port yes|no</i></dt> 
<dd>Enables/disables the admin edge state of the <i>port</i>, default is no.</dd> 
<dt><b>mstpctl_portautoedge</b><i> port yes|no</i></dt> 
<dd>Enables/disables the auto transition to/from edge state of the <i>port</i>, default is yes.</dd> 
<dt><b>mstpctl_portp2p</b><i> port yes|no|auto</i></dt> 
<dd>Enables/disables the point2point detection mode of the <i>port</i>, default is auto.</dd> 
<dt><b>mstpctl_portrestrrole</b><i> port yes|no</i></dt> 
<dd>Enables/disables the restrictions on the <i>port</i>'s ability to take root role, default is no (i.e. no restrictions on the port's role).</dd> 
<dt><b>mstpctl_portrestrtcn</b><i> port yes|no</i></dt> 
<dd>Enables/disables the restrictions on the <i>port</i>'s ability to propagate received topology change notification, default is no (i.e. no restrictions on the TCN propagation).</dd> 
<dt><b>mstpctl_bpduguard</b><i> port yes|no</i></dt> 
<dd>Enables/disables the bpduguard configuration of the <i>port</i>, default is no.</dd> 
<dt><b>mstpctl_treeportprio</b><i> port priority</i></dt> 
<dd>sets the <i>port</i>'s priority to <i>priority</i>. The priority value is a number between 0 and 15. Note that traditionally port priority is a multiple of 16 and ranges from 0 to 15*16 = 240. mstpd is different - it throws out that useless &quot;multiple of 16&quot; rule and expresses port priority in natural units (0-15). Default is 8.</dd> 
<dt><b>mstpctl_hello</b><i> time</i></dt> 
<dd>set hello time to <i>time</i> seconds, default is 2.</dd> 
<dt><b>mstpctl_ageing</b><i> time</i></dt> 
<dd>sets the ethernet (MAC) address ageing <i>time</i>, in seconds. Used only when protocol version is forced to STP, default is 300s. Note that this parameter differs from the other ones: it is only informational parameter. By setting it in the mstpd one do not change the real bridge's Ageing Time; it is supposed to be set as information to the mstpd that real Ageing Time in the real bridge was changed.</dd> 
<dt><b>mstpctl_portnetwork</b><i> port yes|no</i></dt> 
<dd>Enables/disables the bridge assurance capability for a <i>port</i>, default is no.</dd> 
<dt><b>mstpctl_portbpdufilter</b><i> port yes|no</i></dt> 
<dd>Enables/disables the bridge BPDU filter capability for a <i>port</i>, default is no.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/network/interfaces</i></dt> 
<dd>definitions of network interfaces See <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) for more information.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Satish Ashok &lt;sashok@cumulusnetworks.com&gt; based on <b>brctl-utils-interfaces</b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-brctl/">brctl</a></b>(8), <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5), <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8), <b><a href="/docs/linux/man/8-iwconfig/">iwconfig</a></b>(8), <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
