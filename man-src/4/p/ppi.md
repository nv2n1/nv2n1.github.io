---
title: "ppi(4)"
name: "ppi"
section: "4"
letter: "p"
url: "/docs/linux/man/4-ppi/"
description: "ppi – user-space interface to ppbus parallel 'geek' port"
---

<p><code>ppi</code> – user-space interface to ppbus parallel 'geek' port</p> <h2>SYNOPSIS</h2>
<p>device ppi</p><p>Minor numbering: unit numbers correspond directly to ppbus numbers.</p><pre><code>#include &lt;dev/ppbus/ppi.h&gt;
#include &lt;dev/ppbus/ppbconf.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ppi</code> driver provides a convenient means for user applications to manipulate the state of the parallel port, enabling easy low-speed I/O operations without the security problems inherent with the use of the /dev/io interface.</p> <h2>PROGRAMMING INTERFACE</h2>
<p>All I/O on the <code>ppi</code> interface is performed using <code>ioctl</code>() calls. Each command takes a single <var>uint8_t</var> argument, transferring one byte of data. The following commands are available:</p>
<dl> 
<dt><code>PPIGDATA</code>, <code>PPISDATA</code></dt> 
<dd>Get and set the contents of the data register.</dd> 
<dt><code>PPIGSTATUS</code>, <code>PPISSTATUS</code></dt> 
<dd>Get and set the contents of the status register.</dd> 
<dt><code>PPIGCTRL</code>, <code>PPISCTRL</code></dt> 
<dd>Get and set the contents of the control register. The following defines correspond to bits in this register. Setting a bit in the control register drives the corresponding output low. <dl> 
<dt><code>STROBE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>AUTOFEED</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>nINIT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SELECTIN</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PCD</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>PPIGEPP</code>, <code>PPISEPP</code></dt> 
<dd>Get and set the contents of the EPP control register.</dd> 
<dt><code>PPIGECR</code>, <code>PPISECR</code></dt> 
<dd>Get and set the contents of the ECP control register.</dd> 
<dt><code>PPIGFIFO</code>, <code>PPISFIFO</code></dt> 
<dd>Read and write the ECP FIFO (8-bit operations only).</dd>
</dl> <h2>EXAMPLES</h2>
<p>To present the value 0x5a to the data port, drive STROBE low and then high again, the following code fragment can be used:</p> <pre>	int		fd;
	uint8_t		val;

	val = 0x5a;
	ioctl(fd, PPISDATA, &amp;val);
	ioctl(fd, PPIGCTRL, &amp;val);
	val |= STROBE;
	ioctl(fd, PPISCTRL, &amp;val);
	val &amp;= ~STROBE;
	ioctl(fd, PPISCTRL, &amp;val);

</pre> <h2>BUGS</h2>
<p>The inverse sense of signals is confusing.</p>
<p>The <code>ioctl</code>() interface is slow, and there is no way (yet) to chain multiple operations together.</p>
<p>The headers required for user applications are not installed as part of the standard system.</p>
