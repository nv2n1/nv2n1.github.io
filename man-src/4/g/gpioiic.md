---
title: "gpioiic(4)"
name: "gpioiic"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gpioiic/"
description: "gpioiic – GPIO I2C bit-banging device driver"
---

<p><code>gpioiic</code> – GPIO I2C bit-banging device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device gpio device gpioiic device iicbb device iicbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>gpioiic_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gpioiic</code> driver provides an IIC bit-banging interface using two GPIO pins for the SCL and SDA lines on the bus.</p>
<p><code>gpioiic</code> simulates an open collector kind of output when managing the pins on the bus, even on systems which don't directly support configuring gpio pins in that mode. The pins are never driven to the logical value of '1'. They are driven to '0' or switched to input mode (Hi-Z/tri-state), and an external pullup resistor pulls the line to the 1 state unless some other device on the bus is driving it to 0.</p> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as MIPS, these values are configurable for <code>gpioiic</code>:</p>
<dl> 
<dt><var>hint.gpioiic.%d.at</var></dt> 
<dd>The <code>gpiobus</code> you are attaching to. Normally just gpiobus0 on systems with a single bank of gpio pins.</dd> 
<dt><var>hint.gpioiic.%d.pins</var></dt> 
<dd>This is a bitmask of the pins on the <code>gpiobus</code> that are to be used for SCLOCK and SDATA from the GPIO IIC bit-banging bus. To configure pin 0 and 7, use the bitmask of 0b10000001 and convert it to a hexadecimal value of 0x0081. Please note that this mask should only ever have two bits set (any other bits - i.e., pins - will be ignored). Because <code>gpioiic</code> must be a child of the gpiobus, both gpio pins must be part of that bus.</dd> 
<dt><var>hint.gpioiic.%d.scl</var></dt> 
<dd>Indicates which bit in the <var>hint.gpioiic.%d.pins</var> should be used as the SCLOCK source. Optional, defaults to 0.</dd> 
<dt><var>hint.gpioiic.%d.sda</var></dt> 
<dd>Indicates which bit in the <var>hint.gpioiic.%d.pins</var> should be used as the SDATA source. Optional, defaults to 1.</dd>
</dl> <h2>FDT CONFIGURATION</h2>
<p>On an FDT(4) based system, such as ARM, the DTS node for <code>gpioiic</code> conforms to the standard bindings document i2c/i2c-gpio.yaml. The device node typically appears at the root of the device tree. The following is an example of a <code>gpioiic</code> node with one slave device on the IIC bus:</p> <pre>/ {
	gpioiic0 {
		compatible = &quot;i2c-gpio&quot;;
		pinctrl-names = &quot;default&quot;;
		pinctrl-0 = &lt;&amp;pinctrl_gpioiic0&gt;;
		scl-gpios = &lt;&amp;gpio1  5 GPIO_ACTIVE_HIGH&gt;;
		sda-gpios = &lt;&amp;gpio7 11 GPIO_ACTIVE_HIGH&gt;;
		status = &quot;okay&quot;;

		/* One slave device on the i2c bus. */
		rtc@51 {
			compatible=&quot;nxp,pcf2127&quot;;
			reg = &lt;0x51&gt;;
			status = &quot;okay&quot;;
		};
	};
};</pre> <p>Where:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Should be set to &quot;i2c-gpio&quot;. The deprecated string &quot;gpioiic&quot; is also accepted for backwards compatibility.</dd> 
<dt><var>scl-gpios</var> <var>sda-gpios</var></dt> 
<dd>These properties indicate which GPIO pins should be used for clock and data on the GPIO IIC bit-banging bus. There is no requirement that the two pins belong to the same gpio controller.</dd> 
<dt><var>pinctrl-names pinctrl-0</var></dt> 
<dd>These properties may be required to configure the chosen pins as gpio pins, unless the pins default to that state on your system.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), gpio(4), iic(4), iicbb(4), iicbus(4)</p> <h2>HISTORY</h2>
<p>The <code>gpioiic</code> manual page first appeared in FreeBSD 10.1.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Luiz Otavio O Souza.</p>
