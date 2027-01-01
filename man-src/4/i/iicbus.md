---
title: "iicbus(4)"
name: "iicbus"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iicbus/"
description: "iicbus – I2C bus system"
---

<p><code>iicbus</code> – I2C bus system</p> <h2>SYNOPSIS</h2>
<p>device iicbus device iicbb</p><p>device iic device ic device iicsmb</p><h2>DESCRIPTION</h2>
<p>The <i>iicbus</i> system provides a uniform, modular and architecture-independent system for the implementation of drivers to control various I2C devices and to utilize different I2C controllers.</p> <h2>I2C</h2>
<p>I2C is an acronym for Inter Integrated Circuit bus. The I2C bus was developed in the early 1980's by Philips semiconductors. Its purpose was to provide an easy way to connect a CPU to peripheral chips in a TV-set.</p>
<p>The BUS physically consists of 2 active wires and a ground connection. The active wires, SDA and SCL, are both bidirectional. Where SDA is the Serial DAta line and SCL is the Serial CLock line.</p>
<p>Every component hooked up to the bus has its own unique address whether it is a CPU, LCD driver, memory, or complex function chip. Each of these chips can act as a receiver and/or transmitter depending on its functionality. Obviously an LCD driver is only a receiver, while a memory or I/O chip can both be transmitter and receiver. Furthermore there may be one or more BUS MASTERs.</p>
<p>The BUS MASTER is the chip issuing the commands on the BUS. In the I2C protocol specification it is stated that the IC that initiates a data transfer on the bus is considered the BUS MASTER. At that time all the others are regarded to as the BUS SLAVEs. As mentioned before, the IC bus is a Multi-MASTER BUS. This means that more than one IC capable of initiating data transfer can be connected to it.</p> <h2>DEVICES</h2>
<p>Some I2C device drivers are available:</p>

<table> <tr> <td><i>Devices</i></td> <td><i>Description</i></td> </tr> <tr> <td><b>iic</b></td> <td>general i/o operation</td> </tr> <tr> <td><b>ic</b></td> <td>network IP interface</td> </tr> <tr> <td><b>iicsmb</b></td> <td>I2C to SMB software bridge</td> </tr>
</table> <h2>INTERFACES</h2>
<p>The I2C protocol may be implemented by hardware or software. Software interfaces rely on very simple hardware, usually two lines twiddled by 2 registers. Hardware interfaces are more intelligent and receive 8-bit characters they write to the bus according to the I2C protocol.</p>
<p>I2C interfaces may act on the bus as slave devices, allowing spontaneous bidirectional communications, thanks to the multi-master capabilities of the I2C protocol.</p>
<p>Some I2C interfaces are available:</p>

<table> <tr> <td><i>Interface</i></td> <td><i>Description</i></td> </tr> <tr> <td><b>pcf</b></td> <td>Philips PCF8584 master/slave interface</td> </tr> <tr> <td><b>iicbb</b></td> <td>generic bit-banging master-only driver</td> </tr> <tr> <td><b>lpbb</b></td> <td>parallel port specific bit-banging interface</td> </tr> <tr> <td><b>bktr</b></td> <td>Brooktree848 video chipset, hardware and software master-only interface</td> </tr>
</table> <h2>BUS FREQUENCY CONFIGURATION</h2>
<p>The operating frequency of an I2C bus may be fixed or configurable. The bus may be used as part of some larger standard interface, and that interface specification may require a fixed frequency. The driver for that hardware would not honor an attempt to configure a different speed. A general purpose I2C bus, such as those found in many embedded systems, will often support multiple bus frequencies.</p>
<p>When a system supports multiple I2C buses, a different frequency can be configured for each bus by number, represented by the <var>%d</var> in the variable names below. Buses can be configured using any combination of device hints, Flattened Device Tree (FDT) data, tunables set via loader(8), or at runtime using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). When configuration is supplied using more than one method, FDT and hint data will be overridden by a tunable, which can be overridden by <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h3>Device Hints</h3>
<p>Set <var>hint.iicbus.%d.frequency</var> to the frequency in Hz, on systems that use device hints to configure I2C devices. The hint is also honored by systems that use FDT data if no frequency is configured using FDT.</p> <h3>Flattened Device Tree Data</h3>
<p>Configure the I2C bus speed using the FDT standard <var>clock-frequency</var> property of the node describing the I2C controller hardware.</p> <h3>Sysctl and Tunable</h3>
<p>Set <var>dev.iicbus.%d.frequency</var> in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5). The same variable can be changed at any time with <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). Reset the bus using i2c(8) or the iic(4) <var>I2CRSTCARD</var> ioctl to make the change take effect.</p> <h2>SEE ALSO</h2>
<p>bktr(4), fdt(4), iic(4), iicbb(4), lpbb(4), pcf(4), i2c(8)</p> <h2>HISTORY</h2>
<p>The <code>iicbus</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p>
