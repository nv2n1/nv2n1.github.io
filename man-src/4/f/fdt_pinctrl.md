---
title: "fdt_pinctrl(4)"
name: "fdt_pinctrl"
section: "4"
letter: "f"
url: "/docs/linux/man/4-fdt_pinctrl/"
description: "fdt_pinctrl – FDT I/O pin multiplexing support"
---

<p><code>fdt_pinctrl</code> – FDT I/O pin multiplexing support</p> <h2>SYNOPSIS</h2>
<pre><code>device fdt_pinctrl</code></pre><h2>DESCRIPTION</h2>
<p>Pin multiplexing is a technology used to re-purpose a single physical connection (depending on chip packaging it may be pin, ball, or pad) by routing its signal to any one of several different SoC internal devices. For example, based on the actual device design, a single SoC chip pin might perform any of these roles: SPI clock, I2C data, GPIO pin, or PWM signal. Function selection is performed by the pinmux controller, a SoC hardware block which is usually controlled by a set of registers. Pinmux controller capabilities and register format depend on the actual hardware implementation.</p>
<p>On fdt(4) based systems, the pinmux controller is represented by a node in the device tree. It may have any number of child nodes representing pin configuration groups. Properties of such nodes are hardware-specific and handled by individual pinctrl drivers.</p> <h3>Example 1</h3>
<p>Pinmux controller device tree node</p> <pre>pinctrl@7e220000 {
    compatible = &quot;vndr,soc1715-pinctrl&quot;;
    reg = &lt;0x7e220000 0x100&gt;

    spi0_pins: spi0 {
        vndr,pins = &lt;11 12&gt;
        vndr,functions = &lt;ALT0 ALT5&gt;
    }

    i2c0_pins: i2c0 {
        ...
    }
}</pre> <p>Client devices are hardware devices that require certain pin configurations to function properly. Depending on the state the device is in (active, idle) it might require different pin configurations. Each configuration is described by setting the pinctrl-N property to the list of phandles pointing to specific child nodes of the pinmux controller node. N is an integer value starting with 0 and incremented by 1 for every new set of pin configurations. pinctrl-0 is a default configuration that is applied in the fdt_pinctrl_configure_tree(9) call. In addition to referring to pin configurations by index, they can be referred to by name if the pinctrl-names property is set. The value of pinctrl-names is a list of strings with names for each pinctrl-N property. Client devices can request specific configuration using fdt_pinctrl_configure(9) and fdt_pinctrl_configure_by_name(9).</p> <h3>Example 2</h3> <pre>backlight@7f000000 {
    compatible = &quot;vndr,vndr-bl&quot;
    reg = &lt;0x7f000000 0x20&gt;
    ...
    pinctrl-name = &quot;active&quot;, &quot;idle&quot;
    pinctrl-0 = &lt;&amp;backlight_active_pins&gt;
    pinctrl-1 = &lt;&amp;backlight_idle_pins&gt;
}</pre> <p>The pinctrl driver should implement the FDT_PINCTRL_CONFIGURE method, register itself as a pin configuration handler by calling fdt_pinctrl_register function, and call fdt_pinctrl_configure_tree(9) to configure pins for all enabled devices (devices where the &quot;status&quot; property is not set to &quot;disabled&quot;).</p> <h2>SEE ALSO</h2>
<p>fdt_pinctrl(9)</p> <h2>HISTORY</h2>
<p>The <code>fdt_pinctrl</code> driver first appeared in FreeBSD 10.2.</p> <h2>AUTHORS</h2>
<p>The <code>fdt_pinctrl</code> device driver was developed by Ian Lepore &lt;<a href="mailto:ian@FreeBSD.org">ian@FreeBSD.org</a>&gt;. This manual page was written by Oleksandr Tymoshenko &lt;<a href="mailto:gonzo@FreeBSD.org">gonzo@FreeBSD.org</a>&gt;.</p>
