---
title: "ALTQ(4)"
name: "altq"
section: "4"
letter: "a"
url: "/docs/linux/man/4-altq/"
description: "ALTQ – alternate queuing of network packets"
---

<p><code>ALTQ</code> – alternate queuing of network packets</p> <h2>SYNOPSIS</h2>
<p>options ALTQ</p><p>options ALTQ_CBQ options ALTQ_CODEL options ALTQ_RED options ALTQ_RIO options ALTQ_HFSC options ALTQ_CDNR options ALTQ_PRIQ options ALTQ_FAIRQ</p><h2>DESCRIPTION</h2>
<p>The <code>ALTQ</code> system is a framework which provides several disciplines for queuing outgoing network packets. This is done by modifications to the interface packet queues. See altq(9) for details.</p>
<p>The user interface for <code>ALTQ</code> is implemented by the pfctl(8) utility, so please refer to the pfctl(8) and the pf.conf(5) man pages for a complete description of the <code>ALTQ</code> capabilities and how to use it.</p> <h3>Kernel Options</h3>
<p>The following options in the kernel configuration file are related to <code>ALTQ</code> operation:</p>

<dl> 
<dt><code>ALTQ</code></dt> 
<dd>Enable <code>ALTQ</code>.</dd> 
<dt><code>ALTQ_CBQ</code></dt> 
<dd>Build the “Class Based Queuing” discipline.</dd> 
<dt><code>ALTQ_CODEL</code></dt> 
<dd>Build the “Controlled Delay” discipline.</dd> 
<dt><code>ALTQ_RED</code></dt> 
<dd>Build the “Random Early Detection” extension.</dd> 
<dt><code>ALTQ_RIO</code></dt> 
<dd>Build “Random Early Drop” for input and output.</dd> 
<dt><code>ALTQ_HFSC</code></dt> 
<dd>Build the “Hierarchical Packet Scheduler” discipline.</dd> 
<dt><code>ALTQ_CDNR</code></dt> 
<dd>Build the traffic conditioner. This option is meaningless at the moment as the conditioner is not used by any of the available disciplines or consumers.</dd> 
<dt><code>ALTQ_PRIQ</code></dt> 
<dd>Build the “Priority Queuing” discipline.</dd> 
<dt><code>ALTQ_FAIRQ</code></dt> 
<dd>Build the “Fair Queuing” discipline.</dd> 
<dt><code>ALTQ_NOPCC</code></dt> 
<dd>Required if the TSC is unusable.</dd> 
<dt><code>ALTQ_DEBUG</code></dt> 
<dd>Enable additional debugging facilities.</dd>
</dl>
<p>Note that <code>ALTQ</code>-disciplines cannot be loaded as kernel modules. In order to use a certain discipline you have to build it into a custom kernel. The pf(4) interface, that is required for the configuration process of <code>ALTQ</code> can be loaded as a module.</p> <h2>SUPPORTED DEVICES</h2>
<p>The driver modifications described in altq(9) are required to use a certain network card with <code>ALTQ</code>. They have been applied to the following hardware drivers: ae(4), age(4), alc(4), ale(4), an(4), aue(4), axe(4), bce(4), bfe(4), bge(4), bxe(4), cas(4), cxgbe(4), dc(4), de(4), ed(4), em(4), ep(4), epair(4), et(4), fxp(4), gem(4), hme(4), igb(4), ixgbe(4), jme(4), le(4), liquidio(4), msk(4), mxge(4), my(4), nfe(4), nge(4), npe(4), qlxgb(4), re(4), rl(4), sf(4), sge(4), <a href="/docs/linux/man/4-sis/">sis</a>(4), sk(4), ste(4), stge(4), ti(4), txp(4), udav(4), vge(4), vr(4), vte(4), and xl(4).</p>
<p>The ndis(4) framework also has support for <code>ALTQ</code> and thus all encapsulated drivers.</p>
<p>The tun(4) and ng_iface(4) pseudo drivers also do support <code>ALTQ</code>.</p> <h2>SEE ALSO</h2>
<p>pf(4), pf.conf(5), ipfw(8), pfctl(8), altq(9)</p> <h2>HISTORY</h2>
<p>The <code>ALTQ</code> system first appeared in March 1997 and found home in the KAME project (http://www.kame.net). It was imported to FreeBSD in 5.3 .</p>
