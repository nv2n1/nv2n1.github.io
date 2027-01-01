---
title: "smb(4)"
name: "smb"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smb/"
description: "smb – SMB generic I/O device driver"
---

<p><code>smb</code> – SMB generic I/O device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device smb</code></pre><h2>DESCRIPTION</h2>
<p>The <i>smb</i> character device driver provides generic I/O to any smbus(4) instance. To control SMB devices, use /dev/smb? with the ioctls described below. Any of these ioctl commands takes a pointer to <var>struct smbcmd</var> as its argument.</p> <pre>#include &lt;sys/types.h&gt;

struct smbcmd {
	u_char cmd;
	u_char reserved;
	u_short op;
	union {
		char    byte;
		char    buf[2];
		short   word;
	} wdata;
	union {
		char    byte;
		char    buf[2];
		short   word;
	} rdata;
	int  slave;
	char *wbuf;     /* use wdata if NULL */
	int  wcount;
	char *rbuf;     /* use rdata if NULL */
	int  rcount;
};</pre> <p>The <var>slave</var> field is always used, and provides the address of the SMBus slave device. The slave address is specified in the seven most significant bits (i.e., “left-justified”). The least significant bit of the slave address must be zero.</p>

<table> <tr> <td><i>Ioctl</i></td> <td><i>Description</i>  </td> </tr> <tr> <td><code>SMB_QUICK_WRITE</code></td> <td><i>QuickWrite</i> does not transfer any data. It just issues the device address with write intent to the bus.</td> </tr> <tr> <td><code>SMB_QUICK_READ</code></td> <td><i>QuickRead</i> does not transfer any data. It just issues the device address with read intent to the bus.</td> </tr> <tr> <td><code>SMB_SENDB</code></td> <td><i>SendByte</i> sends the byte provided in <var>cmd</var> to the device.</td> </tr> <tr> <td><code>SMB_RECVB</code></td> <td><i>ReceiveByte</i> reads a single byte from the device which is returned in <var>cmd</var>.</td> </tr> <tr> <td><code>SMB_WRITEB</code></td> <td><i>WriteByte</i> first sends the byte from <var>cmd</var> to the device, followed by the byte given in <var>wdata.byte</var>.</td> </tr> <tr> <td><code>SMB_WRITEW</code></td> <td><i>WriteWord</i> first sends the byte from <var>cmd</var> to the device, followed by the word given in <var>wdata.word</var>. Note that the SMBus byte-order is little-endian by definition.</td> </tr> <tr> <td><code>SMB_READB</code></td> <td><i>ReadByte</i> first sends the byte from <var>cmd</var> to the device, then reads one byte of data from the device. Returned data is stored in <var>rdata.byte</var>.</td> </tr> <tr> <td><code>SMB_READW</code></td> <td><i>ReadWord</i> first sends the byte from <var>cmd</var> to the device, then reads one word of data from the device. Returned data is stored in <var>rdata.word</var>.</td> </tr> <tr> <td><code>SMB_PCALL</code></td> <td><i>ProcedureCall</i> first sends the byte from <var>cmd</var> to the device, followed by the word provided in <var>wdata.word</var>. It then reads one word of data from the device and returns it in <var>rdata.word</var>.</td> </tr> <tr> <td><code>SMB_BWRITE</code></td> <td><i>BlockWrite</i> first sends the byte from <var>cmd</var> to the device, then the byte from <var>wcount</var> followed by <var>wcount</var> bytes of data that are taken from the buffer pointed to by <var>wbuf</var>. The SMBus specification mandates that no more than 32 bytes of data can be transferred in a single block read or write command. This value can be read from the constant <code>SMB_MAXBLOCKSIZE</code>.</td> </tr> <tr> <td><code>SMB_BREAD</code></td> <td><i>BlockRead</i> first sends the byte from <var>cmd</var> to the device, then reads a count of data bytes that the device is going to provide and then reads that many bytes. The count is returned in <var>rcount.</var> The data is returned in the buffer pointed to by <var>rbuf</var>.</td> </tr>
</table>
<p>The <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) system calls are not implemented by this driver.</p> <h2>ERRORS</h2>
<p>The <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands can cause the following driver-specific errors:</p>
<dl> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>Device did not respond to selection.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>Device still in use.</dd> 
<dt>[<code>ENODEV</code>]</dt> 
<dd>Operation not supported by device (not supposed to happen).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>General argument error.</dd> 
<dt>[<code>EWOULDBLOCK</code>]</dt> 
<dd>SMBus transaction timed out.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), smbus(4)</p> <h2>HISTORY</h2>
<p>The <code>smb</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu and extended by <br/> Michael Gmelin ⟨freebsd@grem.de⟩.</p>
