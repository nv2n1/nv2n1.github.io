---
title: "rtapi_io(3)"
name: "rtapi_io"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_io/"
description: "rtapi_io.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_io.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_io.h&gt;</p>
<p>unsigned char rtapi_inb(unsigned short int port);</p>
<p>unsigned short rtapi_inw(unsigned short int port);</p>
<p>unsigned int rtapi_inl(unsigned short int port);</p>
<p>unsigned void rtapi_outb(unsigned char value, unsigned short int port);</p>
<p>unsigned void rtapi_outw(unsigned short value, unsigned short int port);</p>
<p>unsigned void rtapi_inl(unsigned int value, unsigned short int port);</p>
<p>int rtapi_ioperm(unsigned long from, unsigned long num, int turn_on);</p>
<p>unsigned void rtapi_outl(unsigned int value, unsigned short int port);</p>
 <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register and the kernel space implementation of rtapi_ioperm always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Call from init/cleanup code and from realtime tasks. These functions will cause illegal instruction exceptions in non-realtime components, as well as in uspace rtapi_app when it is not setuid root.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-inb/">inb</a>(3)</b>, <b>inw(3)</b>, <b>inl(3)</b>, <b><a href="/docs/linux/man/3-outb/">outb</a>(3)</b>, <b>outw(3)</b>, <b>outl(3)</b>, <b>ioperm(3)</b>,</p> <h2>AUTHOR</h2>
<p>Jeff Epler</p>
