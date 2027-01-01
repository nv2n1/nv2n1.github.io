---
title: "pccbb(4)"
name: "pccbb"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pccbb/"
description: "pccbb – cardbus bridge driver"
---

<p><code>pccbb</code> – cardbus bridge driver</p> <h2>SYNOPSIS</h2>
<pre><code>device cbb
device pccard
device cardbus
device exca</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pccbb</code> driver implements the Yenta specification for CardBus bridges.</p>
<p>The following PCI cardbus and pcmcia bridges are supported:</p>

<ul> <li>Cirrus Logic PD6832</li> <li>Cirrus Logic PD6833</li> <li>Cirrus Logic PD6834  </li> <li>O2micro OZ6812</li> <li>O2micro OZ6832</li> <li>O2micro OZ6833</li> <li>O2micro OZ6836</li> <li>O2micro OZ6860</li> <li>O2micro OZ6872</li> <li>O2micro OZ6912</li> <li>O2micro OZ6922</li> <li>O2micro OZ6933</li> <li>O2micro OZ6972</li> <li>O2Micro OZ711E1</li> <li>O2Micro OZ711M1</li>
</ul>
<ul> <li>Ricoh RL4C475</li> <li>Ricoh RL4C476</li> <li>Ricoh RL4C477</li> <li>Ricoh RL4C478  </li> <li>TI PCI-1031</li> <li>TI PCI-1130</li> <li>TI PCI-1131</li> <li>TI PCI-1210</li> <li>TI PCI-1211</li> <li>TI PCI-1220</li> <li>TI PCI-1221</li> <li>TI PCI-1225</li> <li>TI PCI-1250</li> <li>TI PCI-1251</li> <li>TI PCI-1251B</li> <li>TI PCI-1260</li> <li>TI PCI-1260B</li> <li>TI PCI-1410</li> <li>TI PCI-1420</li> <li>TI PCI-1450</li> <li>TI PCI-1451</li> <li>TI PCI-1510</li> <li>TI PCI-1515</li> <li>TI PCI-1520</li> <li>TI PCI-1530</li> <li>TI PCI-1620</li> <li>TI PCI-4410</li> <li>TI PCI-4450</li> <li>TI PCI-4451</li> <li>TI PCI-4510</li> <li>TI PCI-4520</li> <li>TI PCI-[67]x[12]1</li> <li>TI PCI-[67]x20</li> <li>ENE CB710</li> <li>ENE CB720</li> <li>ENE CB1211</li> <li>ENE CB1255</li> <li>ENE CB1410</li> <li>ENE CB1420  </li> <li>Toshiba ToPIC95</li> <li>Toshiba ToPIC95B</li> <li>Toshiba ToPIC97</li> <li>Toshiba ToPIC100</li>
</ul> <h2>TUNABLES</h2>
<p>The driver supports the following tunable parameters, which may be added to /boot/loader.conf or set via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command:</p>
<dl> 
<dt><code>hw.cbb.debug</code></dt> 
<dd>Non-zero values cause more verbose information to be printed to aid in debugging problems with the bridge chipset.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cardbus(4), exca(4), pccard(4)</p>
