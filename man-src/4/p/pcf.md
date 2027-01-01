---
title: "pcf(4)"
name: "pcf"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pcf/"
description: "pcf – Philips I2C bus controller"
---

<p><code>pcf</code> – Philips I2C bus controller</p> <h2>SYNOPSIS</h2>
<p>device pcf</p><p>In /boot/device.hints: hint.pcf.0.at="isa" hint.pcf.0.port="0x320" hint.pcf.0.irq="5"</p><p>For one or more iicbus busses: device iicbus</p><h2>DESCRIPTION</h2>
<p>The <i>pcf</i> driver provides support to the Philips PCF8584 I2C controller for the iicbus(4) system.</p>
<p>The PCF8584 is an integrated circuit designed in CMOS technology which serves as an interface between most standard parallel-bus microcontrollers/microprocessors and the serial I2C-bus. The PCF8584 provides both master and slave functions. Communication with I2C-bus is carried out on a byte-wise basis using interrupt or polled handshake. It controls all the I2C-bus specific sequences, protocol, arbitration and timing. The PCF8584 allows parallel-bus systems to communicate bidirectionally with the I2C-bus.</p> <h2>SEE ALSO</h2>
<p>iicbus(4)</p> <h2>HISTORY</h2>
<p>The <code>pcf</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p>
