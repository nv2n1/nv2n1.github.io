---
title: "uftdi(4)"
name: "uftdi"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uftdi/"
description: "uftdi – USB support for serial adapters based on the FTDI family of USB serial adapter chips."
---

<p><code>uftdi</code> – USB support for serial adapters based on the FTDI family of USB serial adapter chips.</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uftdi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uftdi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uftdi</code> driver provides support for various serial adapters based on the following FTDI chips:</p>

<ul> <li>FT8U100AX</li> <li>FT8U232AM</li> <li>FT8U232BM</li> <li>FT232R</li> <li>FT2232C</li> <li>FT2232D</li> <li>FT2232H</li> <li>FT4232H</li> <li>FT230X</li>
</ul>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p>
<p>Many of the supported chips provide additional functionality such as bitbang mode and the MPSSE engine for serial bus emulation. The <code>uftdi</code> driver provides access to that functionality with the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls, defined in <code>&lt;dev/usb/uftdiio.h&gt;</code>:</p>
<dl> 
<dt><code>UFTDIIOC_RESET_IO</code> (<var>int</var>)</dt> 
<dd>Reset the channel to its default configuration, flush RX and TX FIFOs.</dd> 
<dt><code>UFTDIIOC_RESET_RX</code> (<var>int</var>)</dt> 
<dd>Flush the RX FIFO.</dd> 
<dt><code>UFTDIIOC_RESET_TX</code> (<var>int</var>)</dt> 
<dd>Flush the TX FIFO.</dd> 
<dt><code>UFTDIIOC_SET_BITMODE</code> (<var>struct uftdi_bitmode</var>)</dt> 
<dd>Put the channel into the operating mode specified in <var>mode</var>, and set the pins indicated by ones in <var>iomask</var> to output mode. The <var>mode</var> must be one of the <var>uftdi_bitmodes</var> values. Setting <var>mode</var> to <code>UFTDI_BITMODE_NONE</code> returns the channel to standard UART mode. <pre>enum uftdi_bitmodes
{
	UFTDI_BITMODE_ASYNC = 0,
	UFTDI_BITMODE_MPSSE = 1,
	UFTDI_BITMODE_SYNC = 2,
	UFTDI_BITMODE_CPU_EMUL = 3,
	UFTDI_BITMODE_FAST_SERIAL = 4,
	UFTDI_BITMODE_CBUS = 5,
	UFTDI_BITMODE_NONE = 0xff,
};

struct uftdi_bitmode
{
	uint8_t mode;
	uint8_t iomask;
};</pre> <p>Manuals and application notes published by FTDI describe these modes in detail. To use most of these modes, you first put the channel into the desired mode, then you <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) data which either reflects pin state or is interpreted as MPSSE commands and parameters, depending on the mode.</p> </dd> 
<dt><code>UFTDIIOC_GET_BITMODE</code> (<var>struct uftdi_bitmode</var>)</dt> 
<dd>Return the current bitbang mode in the <var>mode</var> member, and the state of the DBUS0..DBUS7 pins at the time of the call in the <var>iomask</var> member. The pin state can be read while the chip is in any mode, including <code>UFTDI_BITMODE_NONE</code> (UART) mode.</dd> 
<dt><code>UFTDIIOC_SET_ERROR_CHAR</code> (<var>int</var>)</dt> 
<dd>Set the character which is inserted into the buffer to mark the point of an error such as FIFO overflow.</dd> 
<dt><code>UFTDIIOC_SET_EVENT_CHAR</code> (<var>int</var>)</dt> 
<dd>Set the character which causes a partial FIFO full of data to be returned immediately even if the FIFO is not full.</dd> 
<dt><code>UFTDIIOC_SET_LATENCY</code> (<var>int</var>)</dt> 
<dd>Set the amount of time to wait for a full FIFO, in milliseconds. If more than this much time elapses without receiving a new character, any characters in the FIFO are returned.</dd> 
<dt><code>UFTDIIOC_GET_LATENCY</code> (<var>int</var>)</dt> 
<dd>Get the current value of the latency timer.</dd> 
<dt><code>UFTDIIOC_GET_HWREV</code> (<var>int</var>)</dt> 
<dd>Get the hardware revision number. This is the <var>bcdDevice</var> value from the <var>usb_device_descriptor</var>.</dd> 
<dt><code>UFTDIIOC_READ_EEPROM</code> (<var>struct uftdi_eeio</var>)</dt> 
<dd>Read one or more words from the configuration eeprom. The FTDI chip performs eeprom I/O in 16-bit words. Set <var>offset</var> and <var>length</var> to values evenly divisible by two before the call, and the <var>data</var> array will contain the requested values from eeprom after the call. <pre>struct uftdi_eeio
{
	uint16_t offset;
	uint16_t length;
	uint16_t data[64];
};</pre> <p>The FT232R chip has an internal eeprom. An external serial eeprom is optional on other FTDI chips. The eeprom may contain 64, 128, or 256 words, depending on the part used. Multiple calls may be needed to read or write the larger parts. When no eeprom is present, all words in the returned data are 0xffff. An erased eeprom also reads as all 0xffff.</p> </dd> 
<dt><code>UFTDIIOC_WRITE_EEPROM</code> (<var>struct uftdi_eeio</var>)</dt> 
<dd>Write one or more words to the configuration eeprom. The <var>uftdi_eeio</var> values are as described for <code>UFTDIIOC_READ_EEPROM</code>. <p>The FTDI chip does a blind write to the eeprom, and it will appear to succeed even when no eeprom is present. To ensure a good write you must read back and verify the data. It is <i>not</i> necessary to erase before writing. Any position within the eeprom can be overwritten at any time.</p> </dd> 
<dt><code>UFTDIIOC_ERASE_EEPROM</code> (<var>int</var>)</dt> 
<dd>Erase the entire eeprom. This is useful primarily for test and debugging, as there is no need to erase before writing. To help prevent accidental erasure caused by calling the wrong ioctl, you must pass the special value <code>UFTDI_CONFIRM_ERASE</code> as the argument to this ioctl.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>uftdi</code> driver supports the following adapters:</p>

<ul> <li>B&amp;B Electronics USB-&gt;RS422/485 adapter</li> <li>Elexol USB MOD1 and USB MOD3</li> <li>HP USB-Serial adapter shipped with some HP laptops</li> <li>Inland UAS111</li> <li>QVS USC-1000</li> <li>Buffalo PC-OP-RS / Kurouto-shikou KURO-RS universal remote</li> <li>Prologix GPIB-USB Controller</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>uftdi</code> driver appeared in FreeBSD 4.8 from NetBSD 1.5.</p>
