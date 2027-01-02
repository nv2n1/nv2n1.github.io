---
title: "ass(1)"
name: "ass"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ass/"
description: "ass – autonomous system scanner"
---

<p>ass – autonomous system scanner</p> <h2>SYNOPSIS</h2>
<pre><code>ass [-v[v[v]]] -i &lt;interface&gt; [-p] [-c] [-A] [-M] [-P IER12] -a &lt;autonomous system start&gt; -b &lt;autonomous system stop&gt; [-S &lt;spoofed source IP&gt;] [-D &lt;destination ip&gt;] [-T &lt;packets per delay&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ass</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p>ASS, the autonomous system scanner, is designed to find the AS of the router. It supports the following protocols: IRDP, IGRP, EIGRP, RIPv1, RIPv2, CDP, HSRP and OSPF.</p>
<p>In passive mode (./ass -i eth0), it just listens to routing protocol packets (like broadcast and multicast hellos).</p>
<p>In active mode (./ass -i eth0 -A), it tries to discover routers by asking for information. This is done to the appropriate address for each protocol (either broadcast or multicast addresses). If you specify a destination address, this will be used but may be not as effective as the defaults.</p>
<p>EIGRP scanning is done differently: While scanning, ASS listens for HELLO packets and then scans the AS directly on the router who advertised himself. You can force EIGRP scanning into the same AS-Scan behavior as IGRP uses by giving a destination or into multicast scanning by the option -M.</p>
<p>For Active mode, you can select the protocols you want to scan for. If you don't select them, all are scanned. You select protcols by giving the option -P and any combination of the following chars: IER12, where:</p>
<p>I = IGRP</p>
<p>E = EIGRP</p>
<p>R = IRDP</p>
<p>1 = RIPv1</p>
<p>2 = RIPv2</p>
<p>ASS output might look a little strange, but has it's meanings:</p>
<p>Routers are identified by the sender's IP address of the packet. This may lead to several routers showing up as more then one since they used different sender interfaces. In the brackets, the protocols this router runs are shown.</p>
<p>Routing protocols are shown as one or more indented lines. First, there is the routing protocol name (like EIGRP), followed by the autonomous system number in brackets. Aligned to the right is the target network if applicable.</p>
<p>IGRP routing info shows the target network and in brackets the following values: Delay, Bandwidth, MTU, Reliability, Load and Hopcount.</p>
<p>The IRDP info is limmited to the announced gateway (router) and it's preference</p>
<p>RIPv1 info just gives you the classified target network (remember RIPv1 network boundaries) and it's metric</p>
<p>RIPv2 info contains after the target network the following infos: Netmask, next hop, arbitrary tag, and the metric. An additional line may appear on the routers section that gives you the authentication if enabled in the protocol. For text auth, the password is there.</p>
<p>The basic EIGRP just gives you the autonomous system number, the IOS and EIGRP version as found in the HELLO packet</p>
<p>The EIGRP routes section depends on the type of route. All of them include the fields destination network, destination mask and in the last line (in brackets) the values for Delay, Bandwidth, MTU, Reliability, Load and Hopcount. External routes also include the originating router, the originating autonomous system, the external metric and the source of this route.</p>
<p>HSRP info is not routing, therefore the third field is the virtual IP address of the standby group, followed by the state, the auth string, Hello, Hold and priority values.</p>
<p>OSPF info includes the destination network as well as the Area in IP format, the authentication used (and, if applicable the auth string), netmask, designated and backup router and the values for Dead, Priority and Hello.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-i &lt;interface&gt;</b></dt> 
<dd>interface</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-A</b></dt> 
<dd>Active mode scanning</dd> 
<dt><b>-P &lt;protocols&gt;</b></dt> 
<dd>Select protocols to scan</dd> 
<dt><b>-M</b></dt> 
<dd>EIGRP systems are scanned using the multicast address and not by HELLO enumeration and direct query</dd> 
<dt><b>-a &lt;autonomous system&gt;</b></dt> 
<dd>autonomous system to start from</dd> 
<dt><b>-b &lt;autonomous system&gt;</b></dt> 
<dd>autonomous system to stop with</dd> 
<dt><b>-S &lt;spoofed source IP&gt;</b></dt> 
<dd>maybe you need this</dd> 
<dt><b>-D &lt;destination IP&gt;</b></dt> 
<dd>If you don't specify this, the appropriate address per protocol is used</dd> 
<dt><b>-p</b></dt> 
<dd>don't run in promiscuous mode (bad idea)</dd> 
<dt><b>-c</b></dt> 
<dd>terminate after scanning. This is not recommended since answers may arrive later and you could see some traffic that did not show up during your scans</dd> 
<dt><b>-T &lt;packets per delay&gt;</b></dt> 
<dd>how many packets should we wait some milliseconds (-T 1 is the slowest scan -T 100 begins to become unreliable)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Vince Mulhollon &lt;vlm@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
