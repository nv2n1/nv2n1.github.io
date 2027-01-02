---
title: "rtapi_outb(3)"
name: "rtapi_outb"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_outb/"
description: "rtapi_outb, rtapi_inb – Perform hardware I/O"
---

<p>rtapi_outb, rtapi_inb – Perform hardware I/O</p>
 <h2>SYNTAX</h2>
<p>void rtapi_outb(unsigned char <i>byte</i>, unsigned int <i>port</i>)</p>
<p>unsigned char rtapi_inb(unsigned int <i>port</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>port</i></dt> 
<dd>The address of the I/O port</dd> 
<dt><i>byte</i></dt> 
<dd>The byte to be written to the port  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_outb</b> writes a byte to a hardware I/O port. <b>rtapi_inb</b> reads a byte from a hardware I/O port.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code and from within realtime tasks. Not available in non-realtime components.</p>
 <h2>RETURN VALUE</h2>
<p><b>rtapi_inb</b> returns the byte read from the given I/O port</p>
 <h2>NOTES</h2>
<p>The I/O address should be within a region previously allocated by <b>rtapi_request_region</b>. Otherwise, another real-time module or the Linux kernel might attempt to access the I/O region at the same time.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_region(3rtapi)</b></p>
