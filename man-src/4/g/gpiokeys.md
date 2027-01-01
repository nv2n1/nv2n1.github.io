---
title: "gpiokeys(4)"
name: "gpiokeys"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gpiokeys/"
description: "gpiokeys – GPIO keys device driver"
---

<p><code>gpiokeys</code> – GPIO keys device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>options FDT device gpio device gpiokeys</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>gpiokeys_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gpiokeys</code> driver provides a way to represent a set of general purpose inputs as a keyboard(4) device. At the moment the driver supports only FDT(4) based systems. The DTS determines what pins are mapped to buttons and what key codes are generated for each virtual button. The keyboard(4) device can be used from userland to monitor for input changes.</p>
<p>On an FDT(4) based system the DTS part for a <code>gpiokeys</code> device usually looks like:</p> <pre>/ {

	...

	gpio_keys {
		compatible = &quot;gpio-keys&quot;;

		btn1 {
			label = &quot;button1&quot;;
			linux,code = &lt;KEY_1&gt;;
			gpios = &lt;&amp;gpio 0 3 GPIO_ACTIVE_LOW&gt;
		};

		btn2 {
			label = &quot;button2&quot;;
			linux,code = &lt;KEY_2&gt;;
			gpios = &lt;&amp;gpio 0 4 GPIO_ACTIVE_LOW&gt;
		};
	};
};</pre> <p>For more details about the <var>gpios</var> property, please consult /usr/src/sys/dts/bindings-gpio.txt.</p>
<p>The <code>gpiokeys</code> driver supports two properties for specifying a key code.</p>
<p>The property <var>freebsd,code</var> specifies a FreeBSD native scancode compatible with kbdmap(5) keyboard maps.</p>
<p>The property <var>linux,code</var> specifies an evdev scancode. That scancode is internally translated to a native scancode. Note that not all evdev scancodes have corresponding native scancodes. If a scancode cannot be translated, then a diagnostic message is printed and the input is ignored.</p>
<p>The property <var>label</var> is a descriptive name of a button. It is used for diagnostic messages only. This property is optional. If not set, the node name is used in its place.</p>
<p>The property <var>autorepeat</var> determines whether autorepeat is enabled for a button.</p>
<p>The property <var>debounce-interval</var> defines debouncing interval time in milliseconds. If not specified the interval defaults to 5.</p> <h2>SEE ALSO</h2>
<p>fdt(4), gpio(4), keyboard(4), kbdmap(5)</p> <h2>HISTORY</h2>
<p>The <code>gpiokeys</code> manual page first appeared in FreeBSD 12.2.</p> <h2>AUTHORS</h2>
<p>The <code>gpiokeys</code> driver was written by Oleksandr Tymoshenko &lt;<a href="mailto:gonzo@FreeBSD.org">gonzo@FreeBSD.org</a>&gt;. This manual page was written by <br/> Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
