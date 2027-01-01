---
title: "etherswitch(4)"
name: "etherswitch"
section: "4"
letter: "e"
url: "/docs/linux/man/4-etherswitch/"
description: "etherswitch – Ethernet switch framework"
---

<p><code>etherswitch</code> – Ethernet switch framework</p> <h2>SYNOPSIS</h2>
<p>To compile the framework into the kernel, place the following lines in the kernel configuration file:</p><p>device etherswitch device miiproxy device iicbus</p><h2>DESCRIPTION</h2>
<p>The <code>etherswitch</code> driver provides a framework for Ethernet switch devices.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/etherswitch?</dt> 
<dd><code>etherswitch</code> device nodes</dd>
</dl> <h2>SEE ALSO</h2>
<p>arswitch(4), iicbus(4), ip17x(4), rtl8366rb(4), e6060sw(4), adm6996fc(4), ksz8995ma(4), ukswitch(4), etherswitchcfg(8)</p> <h2>HISTORY</h2>
<p>The <code>etherswitch</code> framework first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>Stefan Bethke</p>
