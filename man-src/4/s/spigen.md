---
title: "spigen(4)"
name: "spigen"
section: "4"
letter: "s"
url: "/docs/linux/man/4-spigen/"
description: "spigen – SPI generic I/O device driver"
---

<p><code>spigen</code> – SPI generic I/O device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device spi device spibus device spigen</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>spigen_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>spigen</code> driver provides direct access to a slave device on the SPI bus. Each instance of a <code>spigen</code> device is associated with a single chip-select line on the bus, and all I/O performed through that instance is done with that chip-select line asserted.</p>
<p>SPI data transfers are inherently bi-directional; there are not separate read and write operations. When commands and data are sent to a device, data also comes back from the device, although in some cases the data may not be useful (or even documented or predictable for some devices). Likewise on a read operation, whatever data is in the buffer at the start of the operation is sent to (and typically ignored by) the device, with each outgoing byte then replaced in the buffer by the corresponding incoming byte. Thus, all buffers passed to the transfer functions are both input and output buffers.</p>
<p>The <code>spigen</code> driver provides access to the SPI slave device with the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls, defined in <code>&lt;sys/spigenio.h&gt;</code>:</p>
<dl> 
<dt><code>SPIGENIOC_TRANSFER</code> (<var>struct spigen_transfer</var>)</dt> 
<dd>Transfer a command and optional associated data to/from the device, using the buffers described by the st_command and st_data fields in the <var>spigen_transfer</var>. Set <var>st_data.iov_len</var> to zero if there is no data associated with the command. <pre>struct spigen_transfer {
	struct iovec st_command;
	struct iovec st_data;
};</pre> </dd> 
<dt><code>SPIGENIOC_TRANSFER_MMAPPED</code> (<var>spigen_transfer_mmapped</var>)</dt> 
<dd>Transfer a command and optional associated data to/from the device. The buffers for the transfer are a previously-mmap'd region. The length of the command and data within that region are described by the <var>stm_command_length</var> and <var>stm_data_length</var> fields of <var>spigen_transfer_mmapped</var>. If <var>stm_data_length</var> is non-zero, the data appears in the memory region immediately following the command (that is, at offset <var>stm_command_length</var> from the start of the mapped region). <pre>struct spigen_transfer_mmapped {
	size_t stm_command_length;
	size_t stm_data_length;
};</pre> </dd> 
<dt><code>SPIGENIOC_GET_CLOCK_SPEED</code> (<var>uint32_t</var>)</dt> 
<dd>Get the maximum clock speed (bus frequency in Hertz) to be used when communicating with this slave device.</dd> 
<dt><code>SPIGENIOC_SET_CLOCK_SPEED</code> (<var>uint32_t</var>)</dt> 
<dd>Set the maximum clock speed (bus frequency in Hertz) to be used when communicating with this slave device. The setting remains in effect for subsequent transfers; it is not necessary to reset this before each transfer. The actual bus frequency may be lower due to hardware limitiations of the SPI bus controller device.</dd> 
<dt><code>SPIGENIOC_GET_SPI_MODE</code> (<var>uint32_t</var>)</dt> 
<dd>Get the SPI mode (clock polarity and phase) to be used when communicating with this device.</dd> 
<dt><code>SPIGENIOC_SET_SPI_MODE</code> (<var>uint32_t</var>)</dt> 
<dd>Set the SPI mode (clock polarity and phase) to be used when communicating with this device. The setting remains in effect for subsequent transfers; it is not necessary to reset this before each transfer.</dd>
</dl> <h2>HINTS CONFIGURATION</h2>
<p>On a device.hints(5) based system, such as <code>MIPS</code>, these values are configurable for <code>spigen</code>:</p>
<dl> 
<dt><var>hint.spigen.%d.at</var></dt> 
<dd>The spibus the <code>spigen</code> instance is attached to.</dd> 
<dt><var>hint.spigen.%d.clock</var></dt> 
<dd>The maximum bus frequency to use when communicating with this device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd> 
<dt><var>hint.spigen.%d.cs</var></dt> 
<dd>The chip-select number to assert when performing I/O for this device. Set the high bit (1 &lt;&lt; 31) to invert the logic level of the chip select line.</dd> 
<dt><var>hint.spigen.%d.mode</var></dt> 
<dd>The SPI mode (0-3) to use when communicating with this device.</dd>
</dl> <h2>FDT CONFIGURATION</h2>
<p>On an fdt(4) based system, the spigen device is defined as a slave device subnode of the SPI bus controller node. All properties documented in the <var>spibus.txt</var> bindings document can be used with the <code>spigen</code> device. The most commonly-used ones are documented below.</p>
<p>The following properties are required in the <code>spigen</code> device subnode:</p>
<dl> 
<dt><var>compatible</var></dt> 
<dd>Must be the string &quot;freebsd,spigen&quot;.</dd> 
<dt><var>reg</var></dt> 
<dd>Chip select address of device.</dd> 
<dt><var>spi-max-frequency</var></dt> 
<dd>The maximum bus frequency to use when communicating with this slave device. Actual bus speed may be lower, depending on the capabilities of the SPI bus controller hardware.</dd>
</dl>
<p>The following properties are optional for the <code>spigen</code> device subnode:</p>
<dl> 
<dt><var>spi-cpha</var></dt> 
<dd>Empty property indicating the slave device requires shifted clock phase (CPHA) mode.</dd> 
<dt><var>spi-cpol</var></dt> 
<dd>Empty property indicating the slave device requires inverse clock polarity (CPOL) mode.</dd> 
<dt><var>spi-cs-high</var></dt> 
<dd>Empty property indicating the slave device requires chip select active high.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/spigen*</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>fdt(4), device.hints(5)</p> <h2>HISTORY</h2>
<p>The <code>spigen</code> driver appeared in FreeBSD 11.0. FDT support appeared in FreeBSD 11.2.</p>
