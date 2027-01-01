---
title: "pcic(4)"
name: "pcic"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pcic/"
description: "pcic – PC Card bridge driver"
---

<p><code>pcic</code> – PC Card bridge driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pcic
device pccard</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pcic</code> driver provides support for older ISA and non-Yenta PCI PC Card bridges. The <code>pcic</code> driver supports most ExCA devices attached to the ISA bus or PCI devices that do not conform to the Yenta specification.</p>
<p>The following ISA devices, or true clones, are supported in the current code.</p>

<dl> 
<dt>Intel i82365SL Step A</dt> <dd style="width: auto;"> </dd> 
<dt>Intel i82365SL Step B</dt> <dd style="width: auto;"> </dd> 
<dt>Intel i82365SL Step C</dt> 
<dd>Intel's original 16-bit PC Card controller.</dd> 
<dt>Intel i82365SL-DF</dt> 
<dd>Intel's last version of this device. 3.3V support was added.</dd> 
<dt>VLSI 82C146</dt> 
<dd>An older VLSI part with some issues on some machines.</dd> 
<dt>Cirrus Logic PD-6710</dt> <dd style="width: auto;"> </dd> 
<dt>Cirrus Logic PD-6720</dt> <dd style="width: auto;"> </dd> 
<dt>Cirrus Logic PD-6722</dt> 
<dd>Cirrus Logic's pcic controller. Compatible with the i82365SL Step C with the addition of a different 3.3V control.</dd> 
<dt>Ricoh RF5C296</dt> <dd style="width: auto;"> </dd> 
<dt>Ricoh RF5C396</dt> 
<dd>Ricoh's PC Card bridge chips. These are compatible with the i82365SL Step C, but with yet another different 3.3V control.</dd> 
<dt>Vadem 365</dt> <dd style="width: auto;"> </dd> 
<dt>Vadem 465</dt> 
<dd>Compatible with i82365SL Step C.</dd> 
<dt>Vadem 468</dt> <dd style="width: auto;"> </dd> 
<dt>Vadem 469</dt> 
<dd>Like the earlier Vadem models, but with Vadem's own, incompatible, 3.3V control system.</dd> 
<dt>IBM PCIC</dt> 
<dd>IBM clone of the original i82365SL part, with its own ID register value. Has no 3.3V ability.</dd>
</dl>
<p>Many other vendors made parts in this arena, but most of them were compatible with one of the above chipsets.</p>
<p>The following PCI pcmcia bridges are supported:</p>

<dl> 
<dt>Cirrus Logic PD6729</dt> <dd style="width: auto;"> </dd> 
<dt>Cirrus Logic PD6730</dt> 
 
<dt>O2micro OZ6729</dt> <dd style="width: auto;"> </dd> 
<dt>O2micro OZ6730</dt> <dd style="width: auto;"> </dd>
</dl> <h2>BUGS</h2>
<p>This does not work at all at the moment.</p>
