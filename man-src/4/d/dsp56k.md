---
title: "dsp56k(4)"
name: "dsp56k"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dsp56k/"
description: "dsp56k – DSP56001 interface device"
---

<p>dsp56k – DSP56001 interface device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/dsp56k.h&gt;
ssize_t read(int fd, void *data, size_t length);
ssize_t write(int fd, void *data, size_t length);
int ioctl(int fd, DSP56K_UPLOAD, struct dsp56k_upload *program);
int ioctl(int fd, DSP56K_SET_TX_WSIZE, int wsize);
int ioctl(int fd, DSP56K_SET_RX_WSIZE, int wsize);
int ioctl(int fd, DSP56K_HOST_FLAGS, struct dsp56k_host_flags *flags);
int ioctl(int fd, DSP56K_HOST_CMD, int cmd);</code></pre><h2>CONFIGURATION</h2>
<p>The <i>dsp56k</i> device is a character device with major number 55 and minor number 0.</p> <h2>DESCRIPTION</h2>
<p>The Motorola DSP56001 is a fully programmable 24-bit digital signal processor found in Atari Falcon030-compatible computers. The <i>dsp56k</i> special file is used to control the DSP56001, and to send and receive data using the bidirectional handshaked host port.</p>
<p>To send a data stream to the signal processor, use <b><a href="/docs/linux/man/2-write/">write</a></b>(2) to the device, and <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to receive processed data. The data can be sent or received in 8, 16, 24, or 32-bit quantities on the host side, but will always be seen as 24-bit quantities in the DSP56001.</p>
<p>The following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) calls are used to control the <i>dsp56k</i> device:</p>
<dl> 
<dt><b>DSP56K_UPLOAD</b></dt> 
<dd>resets the DSP56001 and uploads a program. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument must be a pointer to a <i>struct dsp56k_upload</i> with members <i>.bin</i> pointing to a DSP56001 binary program, and <i>.len</i> set to the length of the program, counted in 24-bit words.</dd> 
<dt><b>DSP56K_SET_TX_WSIZE</b></dt> 
<dd>sets the transmit word size. Allowed values are in the range 1 to 4, and is the number of bytes that will be sent at a time to the DSP56001. These data quantities will either be padded with bytes containing zero, or truncated to fit the native 24-bit data format of the DSP56001.</dd> 
<dt><b>DSP56K_SET_RX_WSIZE</b></dt> 
<dd>sets the receive word size. Allowed values are in the range 1 to 4, and is the number of bytes that will be received at a time from the DSP56001. These data quantities will either truncated, or padded with a null byte ('\0'), to fit the native 24-bit data format of the DSP56001.</dd> 
<dt><b>DSP56K_HOST_FLAGS</b></dt> 
<dd>read and write the host flags. The host flags are four general-purpose bits that can be read by both the hosting computer and the DSP56001. Bits 0 and 1 can be written by the host, and bits 2 and 3 can be written by the DSP56001.</dd>
<dd>To access the host flags, the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument must be a pointer to a <i>struct dsp56k_host_flags</i>. If bit 0 or 1 is set in the <i>.dir</i> member, the corresponding bit in <i>.out</i> will be written to the host flags. The state of all host flags will be returned in the lower four bits of the <i>.status</i> member.</dd></dl>
<dl> 
<dt><b>DSP56K_HOST_CMD</b></dt> 
<dd>sends a host command. Allowed values are in the range 0 to 31, and is a user-defined command handled by the program running in the DSP56001.</dd>
</dl> <h2>FILES</h2>
<p><i>/dev/dsp56k</i></p> <h2>SEE ALSO</h2>
<p><i>linux/include/asm-m68k/dsp56k.h</i>, <i>linux/drivers/char/dsp56k.c</i>, <a href="http://dsp56k.nocrew.org/">http://dsp56k.nocrew.org/</a>, DSP56000/DSP56001 Digital Signal Processor User's Manual</p>
