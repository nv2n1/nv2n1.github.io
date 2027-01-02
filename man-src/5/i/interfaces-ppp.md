---
title: "interfaces-ppp(5)"
name: "interfaces-ppp"
section: "5"
letter: "i"
url: "/docs/linux/man/5-interfaces-ppp/"
description: "interfaces-ppp – PPP extensions for the interfaces(5) file format"
---

<p><b>interfaces-ppp</b> - PPP extensions for the <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5) file format</p> <h2>DESCRIPTION</h2>
<p>The Point-to-Point Protocol (PPP) usually is used for dial-up lines, most common for over Digital Subscriber Lines (DSL) to connect to an Internet Service Provider (ISP). The following options allow to set up PPP dial-up connections.</p> <h2>PPP-RELATED OPTIONS</h2>
<p><b>ppp-provider</b> <i>provider</i></p>
<p>Denotes the file name of the <i>provider</i> configuration file within the <i>/etc/ppp/peers/</i> directory which should be used to set up the PPP connection.</p>
<p><b>ppp-physdev</b> <i>interfaces</i></p>
<p>Denotes the physical (underlay) interface which is used to set up the PPP connection.</p> <h2>EXAMPLES</h2>
<p>A PPP connection to <i>local-ISP</i>:</p>
 <pre>auto ppp0
iface ppp0
	ppp-provider local-ISP</pre> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
