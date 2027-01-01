---
title: "gpiobus(4)"
name: "gpiobus"
section: "4"
letter: "g"
url: "/docs/linux/man/4-gpiobus/"
description: "gpiobus – GPIO bus system"
---

<p><code>gpiobus</code> – GPIO bus system</p> <h2>SYNOPSIS</h2>
<p>To compile these devices into your kernel and use the device hints, place the following lines in your kernel configuration file:</p><p>device gpio device gpioc device gpioiic device gpioled</p><p>Additional device entries for the ARM architecture include:</p><p>device a10_gpio device bcm_gpio device imx51_gpio device lpcgpio device mv_gpio device ti_gpio device gpio_avila device gpio_cambria device zy7_gpio device pxagpio</p><p>Additional device entries for the MIPS architecture include:</p><p>device ar71xxx_gpio device octeon_gpio device rt305_gpio</p><p>Additional device entries for the POWERPC architecture include:</p><p>device wiigpio device macgpio</p><h2>DESCRIPTION</h2>
<p>The <code>gpiobus</code> system provides a simple interface to the GPIO pins that are usually available on embedded architectures and can provide bit banging style devices to the system.</p>
<p>The acronym <code>GPIO</code> means “General-Purpose Input/Output.”</p>
<p>The BUS physically consists of multiple pins that can be configured for input/output, IRQ delivery, SDA/SCL <i>iicbus</i> use, etc.</p>
<p>On some embedded architectures (like MIPS), discovery of the bus and configuration of the pins is done via device.hints(5) in the platform's kernel config(5) file.</p>
<p>On some others (like ARM), where FDT(4) is used to describe the device tree, the bus discovery is done via the DTS passed to the kernel, being either statically compiled in, or by a variety of ways where the boot loader (or Open Firmware enabled system) passes the DTS blob to the kernel at boot.</p>
<p>On a device.hints(5) based system these hints can be used to configure drivers for devices attached to <code>gpiobus</code> pins:</p>
<dl> 
<dt><var>hint.driver.unit.at</var></dt> 
<dd>The <code>gpiobus</code> where the device is attached. For example, &quot;gpiobus0&quot;. <var>driver</var> and <var>unit</var> are the driver name and the unit number for the device driver.</dd> 
<dt><var>hint.driver.unit.pins</var></dt> 
<dd>This is a bitmask of the pins on the <code>gpiobus</code> that are connected to the device. The pins will be allocated to the specified driver instance. Only pins with numbers from 0 to 31 can be specified using this hint.</dd> 
<dt><var>hint.driver.unit.pin_list</var></dt> 
<dd>This is a list of pin numbers of pins on the <code>gpiobus</code> that are connected to the device. The pins will be allocated to the specified driver instance. This is a more user friendly alternative to the <var>pins</var> hint. Additionally, this hint allows specifying pin numbers greater than 31. The numbers can be decimal or hexadecimal with 0x prefix. Any non-digit character can be used as a separator. For example, it can be a comma, a slash or a space. The separator can be followed by any number of space characters.</dd>
</dl>
<p>The following device.hints(5) are only provided by the <code>ar71xx_gpio</code> driver:</p>
<dl> 
<dt><var>hint.gpio.%d.pinmask</var></dt> 
<dd>This is a bitmask of pins on the GPIO board that we would like to expose for use to the host operating system. To expose pin 0, 4 and 7, use the bitmask of 10010001 converted to the hexadecimal value 0x0091.</dd> 
<dt><var>hint.gpio.%d.pinon</var></dt> 
<dd>This is a bitmask of pins on the GPIO board that will be set to ON at host start. To set pin 2, 5 and 13 to be set ON at boot, use the bitmask of 10000000010010 converted to the hexadecimal value 0x2012.</dd> 
<dt><var>hint.gpio.function_set</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hint.gpio.function_clear</var></dt> 
<dd>These are bitmasks of pins that will remap a pin to handle a specific function (USB, UART TX/RX, etc) in the Atheros function registers. This is mainly used to set/clear functions that we need when they are set up or not set up by uBoot.</dd>
</dl>
<p>Simply put, each pin of the GPIO interface is connected to an input/output of some device in a system.</p> <h2>SEE ALSO</h2>
<p>gpioiic(4), gpioled(4), iicbus(4), device.hints(5), gpioctl(8)</p> <h2>HISTORY</h2>
<p>The <code>gpiobus</code> manual page first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Sean Bruno &lt;<a href="mailto:sbruno@FreeBSD.org">sbruno@FreeBSD.org</a>&gt;.</p>
