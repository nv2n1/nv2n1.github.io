---
title: "flexd(8)"
name: "flexd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flexd/"
description: "flexd – flexnet routing daemon backend for URONode."
---

<p>flexd – flexnet routing daemon backend for URONode.</p> <h2>SYNOPSIS</h2>
<pre><code>routing daemon</code></pre><h2>DESCRIPTION</h2>
<p><b>Flexd</b> is a simple flexnet routing daemon back end. The purpose of this daemon is to import pc/FlexNet destinations into URONode for auto-ax25 routing. It's quite normal sometimes for flexd to generate an error upon bootup if it can't make a connect to the neighbor flex node in flexd.conf. When it can connect, it will do so automatically.</p> <h2>COMMANDS</h2>
<p>There are no commands for flexd. The runtime parameters are in flexd.conf</p> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/etc/ax25/flexd.conf</b></dt> 
<dd>flexd configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Brian Rogers N1URO &lt;n1uro@n1uro.com&gt;</p> <h2>THANKS TO</h2>
<p>Stefano Noferi IZ5AWZ &lt;iz5awz@radio-gw.cnuce.cnr.it&gt; <br/> Tomi Manninen OH2BNS &lt;tpmannin@cc.hut.fi&gt; <br/> Alan Cox GW4PTS &lt;gw4pts@gw4pts.ampr.org&gt; <br/> Roy PE1RJA &lt;roy@esrac.ele.tue.nl&gt;</p>
