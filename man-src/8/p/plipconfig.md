---
title: "plipconfig(8)"
name: "plipconfig"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plipconfig/"
description: "plipconfig – fine tune PLIP device parameters"
---

<p>plipconfig – fine tune PLIP device parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plipconfig interface [nibble NN]
    [trigger NN]
  
  plipconfig [-V] [--version] [-h]
  [--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>Plipconfig</b> is used to (hopefully) improve PLIP performance by changing the default timing parameters used by the PLIP protocol. Results are dependent on the parallel port hardware, cable, and the CPU speed of each machine on each end of the PLIP link.</p>
<p>If the single <b>interface</b> argument is given, <b>plipconfig</b> displays the status of the given interface only. Otherwise, it will try to set the options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>nibble NN</b></dt> 
<dd>Sets the nibble wait value in microseconds. Default is 3000.</dd> 
<dt><b>trigger NN</b></dt> 
<dd>Sets the trigger wait value in microseconds. Default is 500.</dd>
</dl>
<p>PLIP speed can in some cases be improved by lowering the default values. Values which are too low may cause excess use of CPU, poor interrupt response time resulting in serial ports dropping characters, or in dropping of PLIP packets. Changing the plip MTU can also affect PLIP speed.</p> <h2>NOTE</h2>
<p>If you get no response it is far more likely the irq is wrong and needs setting with ifconfig. The few cases where the default parameters will be too fast are those using very long cables. Something you should never do as the parallel port is not specified or designed for driving long cable runs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)</p> <h2>BUGS</h2>
<p>Non.</p> <h2>AUTHOR</h2>
<p>John Paul Morrison, &lt;jmorriso@bogomips.ee.ubc.ca&gt;, &lt;ve7jpm@ve7jpm.ampr.org&gt;</p>
