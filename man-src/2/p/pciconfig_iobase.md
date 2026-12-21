---

title: "pciconfig_iobase(2)"
name: "pciconfig_iobase"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pciconfig_iobase/"
description: "pciconfig_read, pciconfig_write, pciconfig_iobase – pci device information handling"
---

<p>pciconfig_read, pciconfig_write, pciconfig_iobase – pci device information handling</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pci.h&gt;
int pciconfig_read(unsigned long bus, unsigned long dfn,
                   unsigned long off, unsigned long size,
                   unsigned char *buf);
int pciconfig_write(unsigned long bus, unsigned long dfn,
                   unsigned long off, unsigned long size,
                   unsigned char *buf);
int pciconfig_iobase(int which, unsigned long bus,
                   unsigned long devfn);</code></pre><h2>DESCRIPTION</h2>
<p>Most of the interaction with PCI devices is already handled by the kernel PCI layer, and thus these calls should not normally need to be accessed from user space.</p>
<dl> 
<dt><b>pciconfig_read</b>()</dt> 
<dd>Reads to <i>buf</i> from device <i>dev</i> at offset <i>off</i> value.</dd> 
<dt><b>pciconfig_write</b>()</dt> 
<dd>Writes from <i>buf</i> to device <i>dev</i> at offset <i>off</i> value.</dd> 
<dt><b>pciconfig_iobase</b>()</dt> 
<dd>You pass it a bus/devfn pair and get a physical address for either the memory offset (for things like prep, this is 0xc0000000), the IO base for PIO cycles, or the ISA holes if any.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>pciconfig_read</b>()</dt> 
<dd>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</dd> 
<dt><b>pciconfig_write</b>()</dt> 
<dd>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</dd> 
<dt><b>pciconfig_iobase</b>()</dt> 
<dd>Returns information on locations of various I/O regions in physical memory according to the <i>which</i> value. Values for <i>which</i> are: <b>IOBASE_BRIDGE_NUMBER</b>, <b>IOBASE_MEMORY</b>, <b>IOBASE_IO</b>, <b>IOBASE_ISA_IO</b>, <b>IOBASE_ISA_MEM</b>.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> value is invalid. This does not apply to <b>pciconfig_iobase</b>().</dd> 
<dt><b>EIO</b></dt> 
<dd>I/O error.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>For <b>pciconfig_iobase</b>(), &quot;hose&quot; value is NULL. For the other calls, could not find a slot.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The system has not implemented these calls (<b>CONFIG_PCI</b> not defined).</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>This return value is valid only for <b>pciconfig_iobase</b>(). It is returned if the value for <i>which</i> is invalid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>User does not have the <b>CAP_SYS_ADMIN</b> capability. This does not apply to <b>pciconfig_iobase</b>().</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.0.26/2.1.11.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
