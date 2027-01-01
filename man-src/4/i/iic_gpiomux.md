---
title: "iic_gpiomux(4)"
name: "iic_gpiomux"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iic_gpiomux/"
description: "iic_gpiomux – driver for I2C mux hardware controlled via GPIO"
---

<p><code>iic_gpiomux</code> – driver for I2C mux hardware controlled via GPIO</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device iic_gpiomux</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iic_gpiomux_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iic_gpiomux</code> driver supports any type of I2C bus multiplexer (mux) hardware that is controlled by manipulating the state of one or more GPIO pins. It automatically connects an upstream I2C bus to one of the downstream buses as needed when slave devices on the downstream buses initiate I/O. More information on the automatic switching behavior is available in iicmux(4).</p> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, an <code>iic_gpiomux</code> device node may be defined as a child node of any arbitrary bus in the FDT data. The <var>i2c-parent</var> property indicates the connection to the upstream I2C bus. The children of the <code>iic_gpiomux</code> node are additional i2c buses, which will have their own i2c slave devices described in their child nodes.</p>
<p>The <code>iic_gpiomux</code> driver conforms to the standard <code>i2c/i2c-mux-gpio.txt</code> bindings document.</p> <h2>SEE ALSO</h2>
<p>iicbus(4), iicmux(4),</p> <h2>HISTORY</h2>
<p>The <code>iic_gpiomux</code> driver first appeared in FreeBSD 13.0.</p>
