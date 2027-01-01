---
title: "mx25l(4)"
name: "mx25l"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mx25l/"
description: "mx25l – driver for SpiFlash(tm) compatible non-volatile storage devices"
---

<p><code>mx25l</code> – driver for SpiFlash(tm) compatible non-volatile storage devices</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device mx25l</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mx25l_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mx25l</code> driver provides support for the family of non-volatile storage devices known collectively as SpiFlash(tm). SpiFlash chips typically have part numbers beginning with EN25, IS25, MX25, S25, SST25, or W25.</p>
<p>The <code>mx25l</code> driver uses opcode 0x9f to read the manufacturer and device ID data to determine whether the device is supported. The device ID is looked up using a table of data within the driver which describes the attributes of each supported device, such as block size, sector size, and device capacity. When a supported device is found, the <code>mx25l</code> driver creates a disk device and makes it accessible at /dev/flash/mx25l?. The new disk device is then tasted by the available geom(4) modules as with any disk device.</p> <h2>HARDWARE</h2>
<p>The <code>mx25l</code> driver provides support for the following devices:</p>

<ul> <li>AT25DF641</li> <li>EN25F32</li> <li>EN25P32</li> <li>EN25P64</li> <li>EN25Q32</li> <li>EN25Q64</li> <li>GD25Q64</li> <li>M25P32</li> <li>M25P64</li> <li>MX25L1606E</li> <li>MX25LL128</li> <li>MX25LL256</li> <li>MX25LL32</li> <li>MX25LL64</li> <li>S25FL032</li> <li>S25FL064</li> <li>S25FL128</li> <li>S25FL256S</li> <li>SST25VF010A</li> <li>SST25VF032B</li> <li>W25Q128</li> <li>W25Q256</li> <li>W25Q32</li> <li>W25Q64</li> <li>W25Q64BV</li> <li>W25X32</li> <li>W25X64</li>
</ul> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, the <code>mx25l</code> device is defined as a slave device subnode of the SPI bus controller node. All properties documented in the <var>spibus.txt</var> bindings document can be used with the <code>mx25l</code> device. The most commonly-used ones are documented below.</p>
<p>The following properties are required in the <code>mx25l</code> device subnode:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Must be the string &quot;jedec,spi-nor&quot;.</dd> 
<dt><var>reg</var></dt> 
<dd>Chip select address of device.</dd> 
<dt><var>spi-max-frequency</var></dt> 
<dd>The maximum bus frequency to use when communicating with this slave device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd>
</dl>
<p>The following properties are optional for the <code>mx25l</code> device subnode:</p>
<dl> 
<dt><var>spi-cpha</var></dt> 
<dd>Empty property indicating the slave device requires shifted clock phase (CPHA) mode.</dd> 
<dt><var>spi-cpol</var></dt> 
<dd>Empty property indicating the slave device requires inverse clock polarity (CPOL) mode.</dd> 
<dt><var>spi-cs-high</var></dt> 
<dd>Empty property indicating the slave device requires chip select active high.</dd>
</dl> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>mx25l</code>:</p>
<dl> 
<dt><var>hint.mx25l.%d.at</var></dt> 
<dd>The spibus the <code>mx25l</code> instance is attached to.</dd> 
<dt><var>hint.mx25l.%d.clock</var></dt> 
<dd>The maximum bus frequency to use when communicating with this device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd> 
<dt><var>hint.mx25l.%d.cs</var></dt> 
<dd>The chip-select number to assert when performing I/O for this device. Set the high bit (1 &lt;&lt; 31) to invert the logic level of the chip select line.</dd> 
<dt><var>hint.mx25l.%d.mode</var></dt> 
<dd>The SPI mode (0-3) to use when communicating with this device.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/flash/mx25l?</dt> 
<dd>Provides read/write access to the storage device.</dd> 
<dt>/dev/flash/spi?</dt> 
<dd>An alias for the /dev/mx25l? device, for backwards compatibility with older versions of the driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), geom(4)</p> <h2>HISTORY</h2>
<p>The <code>mx25l</code> driver first appeared in FreeBSD 8.0.</p>
