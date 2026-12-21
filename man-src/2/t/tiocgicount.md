---
title: "TIOCGICOUNT(2)"
name: "tiocgicount"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocgicount/"
description: "TIOCMGET, TIOCMSET, TIOCMBIC, TIOCMBIS, TIOCMIWAIT, TIOCGICOUNT – modem control"
---

<p>TIOCMGET, TIOCMSET, TIOCMBIC, TIOCMBIS, TIOCMIWAIT, TIOCGICOUNT – modem control</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCMGET, int *argp);
int ioctl(int fd, TIOCMSET, const int *argp);
int ioctl(int fd, TIOCMBIC, const int *argp);
int ioctl(int fd, TIOCMBIS, const int *argp);
int ioctl(int fd, TIOCMIWAIT, int arg);
int ioctl(int fd, TIOCGICOUNT, struct serial_icounter_struct *argp);
#include &lt;linux/serial.h&gt;
struct serial_icounter_struct;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCMGET</b></dt> 
<dd>Get the status of modem bits.</dd> 
<dt><b>TIOCMSET</b></dt> 
<dd>Set the status of modem bits.</dd> 
<dt><b>TIOCMBIC</b></dt> 
<dd>Clear the indicated modem bits.</dd> 
<dt><b>TIOCMBIS</b></dt> 
<dd>Set the indicated modem bits.</dd>
</dl>
<p>The following bits are used by the above ioctls:</p>

<table> <tr> <td><b>TIOCM_LE</b></td> <td>DSR (data set ready/line enable)</td> </tr> <tr> <td><b>TIOCM_DTR</b></td> <td>DTR (data terminal ready)</td> </tr> <tr> <td><b>TIOCM_RTS</b></td> <td>RTS (request to send)</td> </tr> <tr> <td><b>TIOCM_ST</b></td> <td>Secondary TXD (transmit)</td> </tr> <tr> <td><b>TIOCM_SR</b></td> <td>Secondary RXD (receive)</td> </tr> <tr> <td><b>TIOCM_CTS</b></td> <td>CTS (clear to send)</td> </tr> <tr> <td><b>TIOCM_CAR</b></td> <td>DCD (data carrier detect)</td> </tr> <tr> <td><b>TIOCM_CD</b></td> <td>see TIOCM_CAR</td> </tr> <tr> <td><b>TIOCM_RNG</b></td> <td>RNG (ring)</td> </tr> <tr> <td><b>TIOCM_RI</b></td> <td>see TIOCM_RNG</td> </tr> <tr> <td><b>TIOCM_DSR</b></td> <td>DSR (data set ready)</td> </tr>
</table>
<dl> 
<dt><b>TIOCMIWAIT</b></dt> 
<dd>Wait for any of the 4 modem bits (DCD, RI, DSR, CTS) to change. The bits of interest are specified as a bit mask in <i>arg</i>, by ORing together any of the bit values, <b>TIOCM_RNG</b>, <b>TIOCM_DSR</b>, <b>TIOCM_CD</b>, and <b>TIOCM_CTS</b>. The caller should use <b>TIOCGICOUNT</b> to see which bit has changed.</dd> 
<dt><b>TIOCGICOUNT</b></dt> 
<dd>Get counts of input serial line interrupts (DCD, RI, DSR, CTS). The counts are written to the <i>serial_icounter_struct</i> structure pointed to by <i>argp</i>.</dd>
<dd>Note: both 1-&gt;0 and 0-&gt;1 transitions are counted, except for RI, where only 0-&gt;1 transitions are counted.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>EXAMPLES</h2>
<p>Check the condition of DTR on the serial port.</p>

<pre>#include &lt;asm/termbits.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
    int fd, serial;
    fd = open(&quot;/dev/ttyS0&quot;, O_RDONLY);
    ioctl(fd, TIOCMGET, &amp;serial);
    if (serial &amp; TIOCM_DTR)
        puts(&quot;TIOCM_DTR is set&quot;);
    else
        puts(&quot;TIOCM_DTR is not set&quot;);
    close(fd);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
