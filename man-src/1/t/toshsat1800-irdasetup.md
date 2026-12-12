---

title: "toshsat1800-irdasetup(1)"
name: "toshsat1800-irdasetup"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toshsat1800-irdasetup/"
description: "toshsat1800-irdasetup – IrDA setup utility for Toshiba Satellite 1800"
---

<p> toshsat1800-irdasetup &#8211; IrDA setup utility for Toshiba Satellite 1800 </p>
<h2>SYNOPSIS</h2>
<p> <code>toshsat1800-irdasetup</code> [<i>options</i>]</p>
<h2>DESCRIPTION</h2>
<p> IrDA configurator for laptops with ALI1533 bridge (LPC47N227 SuperIO), smc-ircc and not initializing BIOS (tested on Toshiba Satellite 1800-514) to be used with Linux kernel.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-a</code>, <code>--skip-decoding-cfg</code> skip ISA bridge decoding configuration</dt>
<dt><code>-b</code>, <code>--skip-smc-ircc-cfg</code> skip SMC-IRCC configuration</dt>
<dt><code>-v</code>, <code>--vendor</code>=<i>VALUE</i> look for the specified ISA bridge PCI vendor id</dt>
<dt><code>-x</code>, <code>--device</code>=<i>VALUE</i> look for the specified ISA bridge PCI device id</dt>
<dt><code>-c</code>, <code>--cfgbase</code>=<i>VALUE</i> set SMC-IRCC IO cfgbase address</dt>
<dt><code>-s</code>, <code>--sirbase</code>=<i>VALUE</i> set SMC-IRCC IO sirbase address</dt>
<dt><code>-f</code>, <code>--firbase</code>=<i>VALUE</i> set SMC-IRCC IO firbase address</dt>
<dt><code>-m</code>, <code>--dma</code>=<i>VALUE</i> set SMC-IRCC DMA channel</dt>
<dt><code>-i</code>, <code>--irq</code>=<i>VALUE</i> set SMC-IRCC IRQ</dt>
<dt><code>-p</code>, <code>--print</code> print ISA bridge configuration</dt>
<dt><code>-h</code>, <code>--help</code> show this help</dt>
</dl>
<h2>SEE ALSO</h2>
<p> More detailed information in /usr/share/doc/toshset/README.IrDA or online at <a rel="nofollow" href="http://www.csai.unipa.it/peri/toshsat1800-irdasetup/">http://www.csai.unipa.it/peri/toshsat1800-irdasetup/</a></p>
<h2>AUTHOR</h2>
<p> toshsat1800-irdasetup was written by Daniele Peri &lt;peri [at] csai.unipa.it&gt;. </p>
<p> This manual page was written by Roberto C. Sanchez &lt;roberto [at] connexer.com&gt;, for the Debian project (but may be used by others). </p>
