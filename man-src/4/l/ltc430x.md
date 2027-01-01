---
title: "ltc430x(4)"
name: "ltc430x"
section: "4"
letter: "l"
url: "/docs/linux/man/4-ltc430x/"
description: "ltc430x – driver for LTC4305 and LTC4306 I2C mux chips"
---

<p><code>ltc430x</code> – driver for LTC4305 and LTC4306 I2C mux chips</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ltc430x</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ltc430x_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ltc430x</code> driver supports the LTC4305 and LTC4306 I2C bus multiplexer (mux) chips. It automatically connects an upstream I2C bus to one of several downstream buses as needed when slave devices on the downstream buses initiate I/O. More information on the automatic switching behavior is available in iicmux(4).</p> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, an <code>ltc430x</code> device node is defined as a child node of its upstream i2c bus. The children of the <code>ltc430x</code> node are additional i2c buses, which will have their own i2c slave devices described in their child nodes.</p>
<p>The <code>ltc430x</code> driver conforms to the standard <code>i2c/i2c-mux-ltc4306.txt</code> bindings document, except that the following optional properties are not currently supported and will be ignored if present:</p>
<ul> <li>enable-gpios</li> <li>gpio-controller</li> <li>#gpio-cells</li> <li>ltc,downstream-accelerators-enable</li> <li>ltc,upstream-accelerators-enable</li>
</ul> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, these values are configurable for <code>ltc430x</code>:</p>
<dl> 
<dt><var>hint.ltc430x.&lt;unit&gt;.at</var></dt> 
<dd>The upstream iicbus(4) the <code>ltc430x</code> instance is attached to.</dd>
</dl>
<p>When configured via hints, the driver automatically adds an iicbus instance for every downstream bus supported by the chip. There is currently no way to indicate used versus unused channels.</p> <h2>SEE ALSO</h2>
<p>iicbus(4), iicmux(4),</p> <h2>HISTORY</h2>
<p>The <code>ltc430x</code> driver first appeared in FreeBSD 13.0.</p>
