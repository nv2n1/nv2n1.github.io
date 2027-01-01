---
title: "cardbus(4)"
name: "cardbus"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cardbus/"
description: "cardbus – CardBus bus driver"
---

<p><code>cardbus</code> – CardBus bus driver</p> <h2>SYNOPSIS</h2>
<pre><code>device cardbus</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cardbus</code> driver implements the CardBus bus. The <code>cardbus</code> driver supports all cardbus bridges in the system.</p> <h2>TUNABLES</h2>
<p>The driver supports the following tunable parameters, which may be added to /boot/loader.conf or set via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command:</p>
<dl> 
<dt><code>hw.cardbus.debug</code></dt> 
<dd>Non-zero values cause more verbose information to be printed when a 32-bit CardBus card is inserted or removed.</dd> 
<dt><code>hw.cardbus.cis_debug</code></dt> 
<dd>Non-zero value causes the CIS parsing of the 32-bit CardBus card to be much more verbose and include a complete CIS dump.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pccard(4), pccbb(4)</p>
