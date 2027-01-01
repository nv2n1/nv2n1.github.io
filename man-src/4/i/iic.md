---
title: "iic(4)"
name: "iic"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iic/"
description: "iic – I2C generic I/O device driver"
---

<p><code>iic</code> – I2C generic I/O device driver</p> <h2>SYNOPSIS</h2>
<p>device iic</p><pre><code>#include &lt;dev/iicbus/iic.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iic</code> device driver provides generic I/O to any iicbus(4) instance. In order to control I2C devices, use /dev/iic? with the following ioctls:</p>
<dl> 
<dt><code>I2CSTART</code></dt> 
<dd>(<var>struct iiccmd</var>) Sends the start condition to the slave specified by the <var>slave</var> element to the bus. The <var>slave</var> element consists of a 7-bit address and a read/write bit (that is, a 7-bit address &lt;&lt; 1 | r/w). A read operation is initiated when the read/write bit is set, or a write operation when it is cleared. All other elements are ignored. If successful, the file descriptor receives exclusive ownership of the underlying iicbus instance.</dd> 
<dt><code>I2CRPTSTART</code></dt> 
<dd>(<var>struct iiccmd</var>) Sends the repeated start condition to the slave specified by the <var>slave</var> element to the bus. The slave address should be specified as in <code>I2CSTART</code>. All other elements are ignored. <code>I2CSTART</code> must have previously been issued on the same file descriptor.</dd> 
<dt><code>I2CSTOP</code></dt> 
<dd>No argument is passed. Sends the stop condition to the bus. If <code>I2CSTART</code> was previously issued on the file descriptor, the current transaction is terminated and exclusive ownership of the underlying iicbus instance is released. Otherwise, no action is performed.</dd> 
<dt><code>I2CRSTCARD</code></dt> 
<dd>(<var>struct iiccmd</var>) Resets the bus. The argument is completely ignored. This command does not require <code>I2CSTART</code> to have been previously issued on the file descriptor. If it was previously issued, exclusive ownership of the underlying iicbus instance is released.</dd> 
<dt><code>I2CWRITE</code></dt> 
<dd>(<var>struct iiccmd</var>) Writes data to the iicbus(4). The bus must already be started by a previous <code>I2CSTART</code> on the file descriptor. The <var>slave</var> element is ignored. The <var>count</var> element is the number of bytes to write. The <var>last</var> element is a boolean flag. It must be zero when additional read commands will follow, or non-zero if this is the last command. The <var>buf</var> element is a pointer to the data to write to the bus.</dd> 
<dt><code>I2CREAD</code></dt> 
<dd>(<var>struct iiccmd</var>) Reads data from the iicbus(4). The bus must already be started by a previous <code>I2CSTART</code> on the file descriptor. The <var>slave</var> element is ignored. The <var>count</var> element is the number of bytes to read. The <var>last</var> element is a boolean flag. It must be zero when additional read commands will follow, or non-zero if this is the last command. The <var>buf</var> element is a pointer to where to store the data read from the bus. Short reads on the bus produce undefined results.</dd> 
<dt><code>I2CRDWR</code></dt> 
<dd>(<var>struct iic_rdwr_data</var>) Generic read/write interface. Allows for an arbitrary number of commands to be sent to an arbitrary number of devices on the bus. Any previous transaction started by <code>I2CSTART</code> must be terminated by <code>I2CSTOP</code> or <code>I2CRSTCARD</code> before <code>I2CRDWR</code> can be issued on the same file descriptor. A read transfer is specified if <code>IIC_M_RD</code> is set in <var>flags</var>. Otherwise the transfer is a write transfer. The <var>slave</var> element specifies the 7-bit address with the read/write bit for the transfer. The read/write bit will be handled by the iicbus stack based on the specified transfer operation. The <var>len</var> element is the number of (<var>struct iic_msg</var>) messages encoded on (<var>struct iic_rdwr_data</var>). The <var>buf</var> element is a buffer for that data. This ioctl is intended to be Linux compatible.</dd> 
<dt><code>I2CSADDR</code></dt> 
<dd>(<var>uint8_t</var>) Associate the specified address with the file descriptor for use by subsequent <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2) calls. The argument is an 8-bit address (that is, a 7-bit address &lt;&lt; 1). The read/write bit in the least-significant position is ignored. Any subsequent read or write operation will set or clear that bit as needed.</dd>
</dl>
<p>The following data structures are defined in <code>&lt;dev/iicbus/iic.h&gt;</code> and referenced above:</p> <pre>struct iiccmd {
	u_char slave;
	int count;
	int last;
	char *buf;
};

/* Designed to be compatible with linux's struct i2c_msg */
struct iic_msg
{
	uint16_t	slave;
	uint16_t	flags;
#define	IIC_M_WR	0	/* Fake flag for write */
#define	IIC_M_RD	0x0001	/* read vs write */
#define	IIC_M_NOSTOP	0x0002	/* do not send a I2C stop after message */
#define	IIC_M_NOSTART	0x0004	/* do not send a I2C start before message */
	uint16_t	len;	/* msg length */
	uint8_t *	buf;
};

struct iic_rdwr_data {
	struct iic_msg *msgs;
	uint32_t nmsgs;
};</pre> <p>It is also possible to use <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2), in which case the I2C start/stop handshake is managed by iicbus(4). The address used for the read/write operation is the one passed to the most recent <code>I2CSTART</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) or <code>I2CSADDR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) on the open /dev/iic? file descriptor. Closing the file descriptor clears any addressing state established by a previous <code>I2CSTART</code> or <code>I2CSADDR</code>, stops any transaction established by a not-yet-terminated <code>I2CSTART</code>, and releases iicbus ownership. Because addressing state is stored on a per-file-descriptor basis, it is permissible for multiple file descriptors to be simultaneously open on the same /dev/iic? device. Concurrent transactions on those descriptors are synchronized by the exclusive-ownership requests issued to the underlying iicbus instance.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), iicbus(4)</p> <h2>HISTORY</h2>
<p>The <code>iic</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu and M. Warner Losh.</p>
