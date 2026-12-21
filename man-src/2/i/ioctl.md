---

title: "ioctl(2)"
name: "ioctl"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl/"
description: "ioctl – control device"
---

<p>ioctl – control device</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, ...);  /* glibc, BSD */
int ioctl(int fd, int op, ...);            /* musl, other UNIX */</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ioctl</b>() system call manipulates the underlying device parameters of special files. In particular, many operating characteristics of character special files (e.g., terminals) may be controlled with <b>ioctl</b>() operations. The argument <i>fd</i> must be an open file descriptor.</p>
<p>The second argument is a device-dependent operation code. The third argument is an untyped pointer to memory. It's traditionally <b>char *</b><i>argp</i> (from the days before <b>void *</b> was valid C), and will be so named for this discussion.</p>
<p>An <b>ioctl</b>() <i>op</i> has encoded in it whether the argument is an <i>in</i> parameter or <i>out</i> parameter, and the size of the argument <i>argp</i> in bytes. Macros and defines used in specifying an <b>ioctl</b>() <i>op</i> are located in the file <i>&lt;sys/ioctl.h&gt;</i>. See NOTES.</p> <h2>RETURN VALUE</h2>
<p>Usually, on success zero is returned. A few <b>ioctl</b>() operations use the return value as an output parameter and return a nonnegative value on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> references an inaccessible memory area.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> or <i>argp</i> is not valid.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>fd</i> is not associated with a character special device.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>The specified operation does not apply to the kind of object that the file descriptor <i>fd</i> references.</dd>
</dl> <h2>VERSIONS</h2>
<p>Arguments, returns, and semantics of <b>ioctl</b>() vary according to the device driver in question (the call is used as a catch-all for operations that don't cleanly fit the UNIX stream I/O model).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Version 7 AT&amp;T UNIX has <br/>
</p>
<pre><b>ioctl(int </b><i>fd</i><b>, int </b><i>op</i><b>, struct sgttyb *</b><i>argp</i><b>);</b></pre><p>(where <b>struct sgttyb</b> has historically been used by <b><a href="/docs/linux/man/2-stty/">stty</a></b>(2) and <b><a href="/docs/linux/man/2-gtty/">gtty</a></b>(2), and is polymorphic by operation type (like a <b>void *</b> would be, if it had been available)).</p>
<p>SysIII documents <i>arg</i> without a type at all.</p>
<p>4.3BSD has <br/>
</p>
<pre><b>ioctl(int </b><i>d</i><b>, unsigned long </b><i>op</i><b>, char *</b><i>argp</i><b>);</b></pre><p>(with <b>char *</b> similarly in for <b>void *</b>).</p>
<p>SysVr4 has <br/>
</p>
<pre><b>int ioctl(int </b><i>fd</i><b>, int </b><i>op</i><b>, ...  /* </b><i>arg</i><b> */);</b></pre><h2>NOTES</h2>
<p>In order to use this call, one needs an open file descriptor. Often the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) call has unwanted side effects, that can be avoided under Linux by giving it the <b>O_NONBLOCK</b> flag.</p> <h3>ioctl structure</h3>
<p>Ioctl <i>op</i> values are 32-bit constants. In principle these constants are completely arbitrary, but people have tried to build some structure into them.</p>
<p>The old Linux situation was that of mostly 16-bit constants, where the last byte is a serial number, and the preceding byte(s) give a type indicating the driver. Sometimes the major number was used: 0x03 for the <b>HDIO_*</b> ioctls, 0x06 for the <b>LP*</b> ioctls. And sometimes one or more ASCII letters were used. For example, <b>TCGETS</b> has value 0x00005401, with 0x54 = 'T' indicating the terminal driver, and <b>CYGETTIMEOUT</b> has value 0x00435906, with 0x43 0x59 = 'C' 'Y' indicating the cyclades driver.</p>
<p>Later (0.98p5) some more information was built into the number. One has 2 direction bits (00: none, 01: write, 10: read, 11: read/write) followed by 14 size bits (giving the size of the argument), followed by an 8-bit type (collecting the ioctls in groups for a common purpose or a common driver), and an 8-bit serial number.</p>
<p>The macros describing this structure live in <i>&lt;asm/ioctl.h&gt;</i> and are <b>_IO(type,nr)</b> and <b>{_IOR,_IOW,_IOWR}(type,nr,size)</b>. They use <i>sizeof(size)</i> so that size is a misnomer here: this third argument is a data type.</p>
<p>Note that the size bits are very unreliable: in lots of cases they are wrong, either because of buggy macros using <i>sizeof(sizeof(struct))</i>, or because of legacy values.</p>
<p>Thus, it seems that the new structure only gave disadvantages: it does not help in checking, but it causes varying values for the various architectures.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_fat/">ioctl_fat</a></b>(2), <b>ioctl_fs</b>(2), <b>ioctl_fsmap</b>(2), <b>ioctl_nsfs</b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b>ioctl_eventpoll</b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4)</p>
