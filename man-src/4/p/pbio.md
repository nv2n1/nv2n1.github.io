---
title: "pbio(4)"
name: "pbio"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pbio/"
description: "pbio – 8255 parallel peripheral interface basic I/O driver"
---

<p><code>pbio</code> – 8255 parallel peripheral interface basic I/O driver</p> <h2>SYNOPSIS</h2>
<p>device pbio</p><p>In /boot/device.hints: hint.pbio.0.at="isa" hint.pbio.0.port="0x360"</p><pre><code>#include &lt;dev/pbio/pbioio.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pbio</code> driver supports direct access to the Intel 8255A programmable peripheral interface (PPI) chip running in mode 0 (simple I/O). Such an interface provides 24 digital I/O lines. The driver is designed for performing I/O under program control using peripherals such as the Advantech PCL-724 card, which emulates the Intel 8255A PPI in mode 0. Other 8255A-based peripherals such as the BMC Messsysteme PIO24II card have also been reported to work.</p>
<p>The PPI provides two 8-bit ports (port A and port B) and two 4-bit ports (port C upper, port C lower). Each port can be individually programmed for input and (latched) output, and appears at a different offset of the device's base I/O address.</p>
<p>A separate register allows the configuration of ports for input or output. The device is so simple, that reliably probing for it when input data arrives at its terminals is impossible; therefore the kernel configuration has to specify the device's base address. The device driver provides four character devices that correspond to the peripheral's I/O ports. Opening a device for read or write automatically configures the corresponding hardware port for input or output. At boot time all ports are set configured for input to avoid damaging external circuitry.</p>
<p>A set of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests allow polled input and paced output to be efficiently performed at the driver level without expensive user/kernel context switching. The driver can perform I/O in three different ways:</p>
<dl> 
<dt>Basic</dt> 
<dd>The read or write operation returns immediately after reading or writing the data to the port at bus speed.</dd> 
<dt>Paced</dt> 
<dd>Data is transferred from or to the port at intervals specified by a separate <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call.</dd> 
<dt>Differential</dt> 
<dd>(Input only.) Only port values that differ from the previous port value are returned.</dd>
</dl>
<p>The pacing interval is specified in <i>Hz</i> unit increments. Setting a pace of <var>n</var> seconds will result in no more than one value being read or written every <var>n</var> seconds. Single byte read/write operations will take at least <var>n</var> seconds to complete.</p>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are supported:</p>
<dl> 
<dt><code>PBIO_SETDIFF</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the driver for differential input if the integer is non-zero. The input pace speed determines the periodic interval the driver will use to examine the port for a changed value.</dd> 
<dt><code>PBIO_GETDIFF</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the integer to the last set value for differential input.</dd> 
<dt><code>PBIO_SETIPACE</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the driver's input pacing speed to the value of that integer.</dd> 
<dt><code>PBIO_GETIPACE</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the integer to the last set value for the input pace.</dd> 
<dt><code>PBIO_SETOPACE</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the driver's output pacing speed to the value of that integer.</dd> 
<dt><code>PBIO_GETOPACE</code></dt> 
<dd>accepts a pointer to an integer as the third argument, and sets the integer to the last set value for the output pace.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/pbio0a</dt> 
<dd>Port A (8 bit I/O).</dd> 
<dt>/dev/pbio0b</dt> 
<dd>Port B (8 bit I/O).</dd> 
<dt>/dev/pbio0ch</dt> 
<dd>Port C upper (4 bit I/O).</dd> 
<dt>/dev/pbio0cl</dt> 
<dd>Port C lower (4 bit I/O).</dd>
</dl> <h2>SEE ALSO</h2>
<p><cite>Diomidis Spinellis, The information furnace: Consolidated home control, <i>Personal and Ubiquitous Computing</i>, 1, 7, 53-69, 2003.</cite></p> <h2>HISTORY</h2>
<p>The <code>pbio</code> device was first used under FreeBSD 4.1.</p> <h2>AUTHORS</h2>
<p>Diomidis D. Spinellis &lt;<a href="mailto:dds@aueb.gr">dds@aueb.gr</a>&gt;</p> <h2>BUGS</h2>
<p>One of the PCL-724 card's inputs can optionally be wired to generate an interrupt. This feature is not supported.</p>
