---
title: "at45d(4)"
name: "at45d"
section: "4"
letter: "a"
url: "/docs/linux/man/4-at45d/"
description: "at45d – driver for DataFlash(tm) non-volatile storage devices"
---

<p><code>at45d</code> – driver for DataFlash(tm) non-volatile storage devices</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device at45d</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>at45d_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>at45d</code> driver provides support for the family of non-volatile storage devices known collectively as DataFlash(tm). DataFlash chips typically have part numbers beginning with AT45DB. The <code>at45d</code> driver supports only the SPI bus versions of each AT45DB device, indicated by the last digit of the part number being 1 or 2.</p>
<p>The <code>at45d</code> driver uses opcode 0x9f to read the manufacturer and device ID data to determine whether the device is supported. The device ID is looked up using a table of data within the driver which describes the attributes of each supported device, such as block size, sector size, and device capacity. When a supported device is found, the <code>at45d</code> driver creates a disk device and makes it accessible at /dev/flash/at45d?. The new disk device is then tasted by the available geom(4) modules as with any disk device.</p> <h2>HARDWARE</h2>
<p>The <code>at45d</code> driver provides support for the following devices:</p>

<ul> <li>AT45DB011B</li> <li>AT45DB021B</li> <li>AT45DB041x</li> <li>AT45DB081B</li> <li>AT45DB161x</li> <li>AT45DB321x</li> <li>AT45DB321x</li> <li>AT45DB641E</li> <li>AT45DB642x</li>
</ul> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, the <code>at45d</code> device is defined as a slave device subnode of the SPI bus controller node. All properties documented in the <var>spibus.txt</var> bindings document can be used with the <code>at45d</code> device. The most commonly-used ones are documented below.</p>
<p>The following properties are required in the <code>at45d</code> device subnode:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Must be the string &quot;atmel,at45&quot;.</dd> 
<dt><var>reg</var></dt> 
<dd>Chip select address of device.</dd> 
<dt><var>spi-max-frequency</var></dt> 
<dd>The maximum bus frequency to use when communicating with this slave device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd>
</dl>
<p>The following properties are optional for the <code>at45d</code> device subnode:</p>
<dl> 
<dt><var>freebsd,sectorsize</var></dt> 
<dd>The sector size of the disk created for this storage device. It must be a multiple of the device's page size. The default is the device page size.</dd> 
<dt><var>spi-cpha</var></dt> 
<dd>Empty property indicating the slave device requires shifted clock phase (CPHA) mode.</dd> 
<dt><var>spi-cpol</var></dt> 
<dd>Empty property indicating the slave device requires inverse clock polarity (CPOL) mode.</dd> 
<dt><var>spi-cs-high</var></dt> 
<dd>Empty property indicating the slave device requires chip select active high.</dd>
</dl> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>at45d</code>:</p>
<dl> 
<dt><var>hint.at45d.%d.at</var></dt> 
<dd>The spibus the <code>at45d</code> instance is attached to.</dd> 
<dt><var>hint.at45d.%d.clock</var></dt> 
<dd>The maximum bus frequency to use when communicating with this device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd> 
<dt><var>hint.at45d.%d.cs</var></dt> 
<dd>The chip-select number to assert when performing I/O for this device. Set the high bit (1 &lt;&lt; 31) to invert the logic level of the chip select line.</dd> 
<dt><var>hint.at45d.%d.mode</var></dt> 
<dd>The SPI mode (0-3) to use when communicating with this device.</dd> 
<dt><var>hint.at45d.%d.sectorsize</var></dt> 
<dd>The sector size of the disk created for this storage device. It must be a multiple of the device's page size. The default is the device page size.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/flash/at45d?</dt> 
<dd>Provides read/write access to the storage device.</dd> 
<dt>/dev/flash/spi?</dt> 
<dd>An alias for the /dev/at45d? device, for backwards compatibility with older versions of the driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), geom(4)</p> <h2>HISTORY</h2>
<p>The <code>at45d</code> driver first appeared in FreeBSD 6.0.</p>
