---
title: "gpioled(4)"
name: "gpioled"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gpioled/"
description: "gpioled – GPIO LED generic device driver"
---

<p><code>gpioled</code> – GPIO LED generic device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device gpio device gpioled</p><h2>DESCRIPTION</h2>
<p>The <code>gpioled</code> driver provides glue to attach a led(4) compatible device to a GPIO pin. Each LED in the system has a name which is used to export a device as /dev/led/&lt;name&gt;. The GPIO pin can then be controlled by writing to this device as described in led(4).</p>
<p>On a device.hints(5) based system, like <code>MIPS</code>, these values are configurable for <code>gpioled</code>:</p>
<dl> 
<dt><var>hint.gpioled.%d.at</var></dt> 
<dd>The gpiobus you are attaching to. Normally assigned to gpiobus0.</dd> 
<dt><var>hint.gpioled.%d.name</var></dt> 
<dd>Arbitrary name of device in /dev/led/ to create for led(4).</dd> 
<dt><var>hint.gpioled.%d.pins</var></dt> 
<dd>Which pin on the GPIO interface to map to this instance. Please note that this mask should only ever have one bit set (any other bits - i.e., pins - will be ignored).</dd> 
<dt><var>hint.gpioled.%d.invert</var></dt> 
<dd>If set to 1, the pin will be set to 0 to light the LED, and 1 to clear it.</dd> 
<dt><var>hint.gpioled.%d.state</var></dt> 
<dd>The initial state of the LED when the driver takes control over it. If set to 1 or 0, the LED will be on or off correspondingly. If set to -1, the LED will be kept in its original state.</dd>
</dl>
<p>On a FDT(4) based system, like <code>ARM</code>, the DTS part for a <code>gpioled</code> device usually looks like:</p> <pre>gpio: gpio {

	gpio-controller;
	...

	led0 {
		compatible = &quot;gpioled&quot;;
		gpios = &lt;&amp;gpio 16 2 0&gt;;		/* GPIO pin 16. */
		name = &quot;ok&quot;;
	};

	led1 {
		compatible = &quot;gpioled&quot;;
		gpios = &lt;&amp;gpio 17 2 0&gt;;		/* GPIO pin 17. */
		name = &quot;user-led1&quot;;
	};
};</pre> <p>Optionally, you can choose to combine all the LEDs under a single “gpio-leds” compatible node:</p> <pre>simplebus0 {

	...

	leds {
		compatible = &quot;gpio-leds&quot;;

		led0 {
			gpios = &lt;&amp;gpio 16 2 0&gt;;
			name = &quot;ok&quot;
		};

		led1 {
			gpios = &lt;&amp;gpio 17 2 0&gt;;
			name = &quot;user-led1&quot;
		};
	};
};</pre> <p>Both methods are equally supported and it is possible to have the LEDs defined with any sort of mix between the methods. The only restriction is that a GPIO pin cannot be mapped by two different (gpio)leds.</p>
<p>For more details about the <var>gpios</var> property, please consult /usr/src/sys/dts/bindings-gpio.txt.</p>
<p>The property <var>name</var> is the arbitrary name of the device in /dev/led/ to create for led(4).</p> <h2>SEE ALSO</h2>
<p>fdt(4), gpio(4), gpioiic(4), led(4)</p> <h2>HISTORY</h2>
<p>The <code>gpioled</code> manual page first appeared in FreeBSD 10.1.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Luiz Otavio O Souza.</p>
