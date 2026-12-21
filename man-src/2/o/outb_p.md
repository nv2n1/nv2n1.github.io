---

title: "outb_p(2)"
name: "outb_p"
section: "2"
letter: "o"
url: "/docs/linux/man/2-outb_p/"
description: "outb, outw, outl, outsb, outsw, outsl, inb, inw, inl, insb, insw, insl, outb_p, outw_p, outl_p, inb_p, inw_p, inl_p – port I/O"
---

<p>outb, outw, outl, outsb, outsw, outsl, inb, inw, inl, insb, insw, insl, outb_p, outw_p, outl_p, inb_p, inw_p, inl_p – port I/O</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/io.h&gt;
unsigned char inb(unsigned short port);
unsigned char inb_p(unsigned short port);
unsigned short inw(unsigned short port);
unsigned short inw_p(unsigned short port);
unsigned int inl(unsigned short port);
unsigned int inl_p(unsigned short port);
void outb(unsigned char value, unsigned short port);
void outb_p(unsigned char value, unsigned short port);
void outw(unsigned short value, unsigned short port);
void outw_p(unsigned short value, unsigned short port);
void outl(unsigned int value, unsigned short port);
void outl_p(unsigned int value, unsigned short port);
void insb(unsigned long count;
           unsigned short port, void addr[count],
           unsigned long count);
void insw(unsigned long count;
           unsigned short port, void addr[count],
           unsigned long count);
void insl(unsigned long count;
           unsigned short port, void addr[count],
           unsigned long count);
void outsb(unsigned long count;
           unsigned short port, const void addr[count],
           unsigned long count);
void outsw(unsigned long count;
           unsigned short port, const void addr[count],
           unsigned long count);
void outsl(unsigned long count;
           unsigned short port, const void addr[count],
           unsigned long count);</code></pre><h2>DESCRIPTION</h2>
<p>This family of functions is used to do low-level port input and output. The out* functions do port output, the in* functions do port input; the b-suffix functions are byte-width and the w-suffix functions word-width; the _p-suffix functions pause until the I/O completes.</p>
<p>They are primarily designed for internal kernel use, but can be used from user space.</p>
<p>You must compile with <b>-O</b> or <b>-O2</b> or similar. The functions are defined as inline macros, and will not be substituted in without optimization enabled, causing unresolved references at link time.</p>
<p>You use <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2) or alternatively <b><a href="/docs/linux/man/2-iopl/">iopl</a></b>(2) to tell the kernel to allow the user space application to access the I/O ports in question. Failure to do this will cause the application to receive a segmentation fault.</p> <h2>VERSIONS</h2>
<p><b>outb</b>() and friends are hardware-specific. The <i>value</i> argument is passed first and the <i>port</i> argument is passed second, which is the opposite order from most DOS implementations.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2), <b><a href="/docs/linux/man/2-iopl/">iopl</a></b>(2)</p>
