---
title: "iicmux(4)"
name: "iicmux"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iicmux/"
description: "iicmux – I2C bus mulitiplexer framework"
---

<p><code>iicmux</code> – I2C bus mulitiplexer framework</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device iicmux</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iicmux_load="YES"</code></pre><p>Note that it is usually not necessary to explicitly load the driver module, as it will be loaded automatically along with the driver for the specific mux hardware in use.</p><h2>DESCRIPTION</h2>
<p>The <code>iicmux</code> framework provides support code to help implement drivers for various I2C bus multiplexer (mux) hardware. <code>iicmux</code> is not a standalone driver, it is a collection of support functions and driver methods which are used by individual mux hardware drivers. It will be loaded automatically when needed by a mux hardware driver. This manual page provides an overview of the I2C mux framework and its behavior.</p>
<p>Generally speaking, an I2C mux is connected to an upstream I2C bus, and to one or more downstream I2C buses, and it can be commanded to connect any one of the downstream buses to the upstream bus. Some hardware may be able to connect multiple downstream buses at the same time, but that concept is not supported by <code>iicmux</code>.</p>
<p>The <code>iicmux</code> framework operates automatically when I2C slave devices initiate I/O. It does not require (or even allow for) any external control to select the active downstream bus.</p>
<p>When there is no I/O in progress, the mux is said to be in the “idle” state. Some mux hardware has the ability to disconnect all downstream buses when in an idle state. Other hardware must always have one of the downstream buses connected. Individual mux hardware drivers typically provide a way to select which downstream bus (if any) should be connected while in the idle state. In the absence of such configuration, whichever downstream bus was last used remains connected to the upstream bus.</p>
<p>When an I2C slave device on a bus downstream of a mux initiates I/O, it first requests exclusive use of the bus by calling <code>iicbus_request_bus</code>(). This request is communicated to the bus's parent, which is the <code>iicmux</code> framework mux driver. Once exclusive bus ownership is obtained, the mux driver connects the upstream I2C bus to the downstream bus which hosts the slave device that requested bus ownership. The mux hardware maintains that upstream-to-downstream connection until the slave device calls <code>iicbus_release_bus</code>(). Before releasing ownership, the mux driver returns the mux hardware to the idle state.</p> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, an I2C mux device node is defined as a child node of its upstream I2C bus when the mux device is an I2C slave itself. It may be defined as a child node of any other bus or device in the system when it is not an I2C slave, in which case the <var>i2c-parent</var> property indicates which upstream bus the mux is attached to. In either case, the children of the mux node are additional I2C buses, which will have one or more I2C slave devices described in their child nodes.</p>
<p>Drivers using the <code>iicmux</code> framework conform to the standard <code>i2c/i2c-mux.txt</code> bindings document.</p> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, these values are configurable for <code>iicmux</code> framework drivers :</p>
<dl> 
<dt><var>hint.&lt;driver&gt;.&lt;unit&gt;.at</var></dt> 
<dd>The upstream iicbus(4) the <code>iicmux</code> instance is attached to.</dd>
</dl>
<p>When configured via hints, the driver automatically adds an iicbus instance for every downstream bus supported by the chip. There is currently no way to indicate used versus unused downstream buses.</p> <h2>SEE ALSO</h2>
<p>iicbus(4),</p> <h2>HISTORY</h2>
<p>The <code>iicmux</code> framework first appeared in FreeBSD 13.0.</p>
