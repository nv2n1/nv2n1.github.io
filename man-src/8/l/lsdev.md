---
title: "lsdev(8)"
name: "lsdev"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsdev/"
description: "lsdev – display information about installed hardware"
---

<p>lsdev – display information about installed hardware</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsdev</code></pre><h2>DESCRIPTION</h2>
<p><b>lsdev</b> gathers information about your computer's installed hardware from the <b>interrupts,</b> <b>ioports</b> and <b>dma</b> files in the <b>/proc</b> directory, thus giving you a quick overview of which hardware uses what I/O addresses and what IRQ and DMA channels.</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/proc/interrupts</b></dt> 
<dd>IRQ channels.  </dd> 
<dt><b>/proc/ioports</b></dt> 
<dd>I/O memory addresses.  </dd> 
<dt><b>/proc/dma</b></dt> 
<dd>DMA channels.  </dd>
</dl> <h2>BUGS</h2>
<p><b>lsdev</b> can't always figure out which lines in the three examined files refer to one and the same device, because these files sometimes use different names for the same piece of hardware. For example, in some kernels the keyboard is referred to as `kbd' in <b>/proc/ioports</b> and as `keyboard' in <b>/proc/interrupts.</b> This should be fixed in the kernel, not in <b>lsdev</b> (as has indeed happened for this particular example).</p>
<p>The program does however try to match lines by stripping anything after a space or open parenthesis from the name, so that e.g. the `serial' lines from <b>/proc/interrupts</b> match the `serial(set)' lines from <b>/proc/ioports.</b> This attempt at DWIM might be considered a bug in itself.</p>
<p>This program only shows the kernel's <b>idea</b> of what hardware is present, not what's actually physically available.</p>
 <h2>SEE ALSO</h2>
<p>procinfo(8).</p>
 <h2>AUTHOR</h2>
<p>Sander van Malssen &lt;svm@kozmix.cistron.nl&gt;</p>
