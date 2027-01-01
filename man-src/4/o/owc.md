---
title: "owc(4)"
name: "owc"
section: "4"
letter: "o"
url: "/docs/linux/man/4-owc/"
description: "owc – Dallas Semiconductor 1-Wire Controller"
---

<p><code>owc</code> – Dallas Semiconductor 1-Wire Controller</p> <h2>SYNOPSIS</h2>
<pre><code>device owc</code></pre><h2>DESCRIPTION</h2>
<p>The <code>owc</code> module implements Dallas Semiconductor 1-Wire signaling. It attaches the ow(4) driver 1-Wire bus protocol. The <code>owc</code> device implements the Link Layer of the 1-Wire bus protocol stack.</p>
<p>Bit banging a pin on a gpiobus(4) is the only supported controller. Both standard and overdrive transfer timings are implemented. Strong pull-up functionality needed to support parasitic mode is not implemented.</p>
<p>To enable 1-Wire for FDT systems requires modifying the DTS for your board to add something like:</p> <pre>/ {
	...
	onewire {
		compatible = &quot;w1-gpio&quot;;
		gpios = &lt;&amp;gpio 4 1&gt;;
	};
	...
};</pre> <p>The gpios property describes the GPIO pin the 1-Wire bus is connected to. For more details about the <var>gpios</var> property, please consult /usr/src/sys/dts/bindings-gpio.txt.</p>
<p>On a device.hints(5) based system these values are required for the <code>owc</code>:</p>
<dl> 
<dt><var>hint.owc.%d.at</var></dt> 
<dd>The <code>gpiobus</code> you are attaching to.</dd> 
<dt><var>hint.owc.%d.pins</var></dt> 
<dd>This is a bitmask that defines a pin on the <code>gpiobus</code> that is to be used for the 1-Wire bus. For instance, to configure pin 10, use the bitmask of 0x400. Please note that this mask should have only one bit set (any other bits - i.e., pins - will be ignored).</dd>
</dl> <h2>SEE ALSO</h2>
<p>gpiobus(4), ow(4), ow_temp(4), owll(9), own(9)</p> <h2>LEGAL</h2>
<p>1-Wire is a registered trademark of Maxim Integrated Products, Inc.</p> <h2>HISTORY</h2>
<p>The <code>owc</code> driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>owc</code> device driver and this manual page were written by Warner Losh.</p> <h2>CAVEATS</h2>
<p>The gpio driver implements timing by busy waiting, which can cause a high load on slower systems.</p> <h2>BUGS</h2>
<p>Overdrive mode has not actually been tested.</p>
