---

title: "cfsetospeed(3)"
name: "cfsetospeed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfsetospeed/"
description: "cfgetospeed, cfgetispeed, cfsetispeed, cfsetospeed, cfsetspeed – get and set line speed"
---

<p>cfgetospeed, cfgetispeed, cfsetispeed, cfsetospeed, cfsetspeed – get and set line speed</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
speed_t cfgetispeed(const struct termios *termios_p);
speed_t cfgetospeed(const struct termios *termios_p);
int cfsetispeed(struct termios *termios_p, speed_t speed);
int cfsetospeed(struct termios *termios_p, speed_t speed);
#define _DEFAULT_SOURCE  /* See feature_test_macros(7) */
#include &lt;termios.h&gt;
int cfsetspeed(struct termios *termios_p, speed_t speed);</code></pre><h2>DESCRIPTION</h2>
<p>The baud rate functions are provided for getting and setting the values of the input and output baud rates in the <i>termios</i> structure. The new values do not take effect until <b><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></b>(3) is successfully called.</p>
<p>Setting the speed to <b>B0</b> instructs the modem to &quot;hang up&quot;. The actual bit rate corresponding to <b>B38400</b> may be altered with <b><a href="/docs/linux/man/8-setserial/">setserial</a></b>(8); doing so is discouraged as it may break other applications later trying to use the same serial port.</p>
<p>The input and output baud rates are stored in the <i>termios</i> structure.</p>
<p><b>cfgetospeed</b>() returns the output baud rate stored in the <i>termios</i> structure pointed to by <i>termios_p</i>.</p>
<p><b>cfsetospeed</b>() sets the output baud rate stored in the <i>termios</i> structure pointed to by <i>termios_p</i> to <i>speed</i>, which must be one of these constants:</p> <dl> 
<dt><b>B0</b></dt> 
 
<dt><b>B50</b></dt> 
 
<dt><b>B75</b></dt> 
 
<dt><b>B110</b></dt> 
 
<dt><b>B134</b></dt> 
 
<dt><b>B150</b></dt> 
 
<dt><b>B200</b></dt> 
 
<dt><b>B300</b></dt> 
 
<dt><b>B600</b></dt> 
 
<dt><b>B1200</b></dt> 
 
<dt><b>B1800</b></dt> 
 
<dt><b>B2400</b></dt> 
 
<dt><b>B4800</b></dt> 
 
<dt><b>B9600</b></dt> 
 
<dt><b>B19200</b></dt> 
 
<dt><b>B38400</b></dt> 
 
<dt><b>B57600</b></dt> 
 
<dt><b>B115200</b></dt> 
 
<dt><b>B230400</b></dt> 
 
<dt><b>B460800</b></dt> 
 
<dt><b>B500000</b></dt> 
 
<dt><b>B576000</b></dt> 
 
<dt><b>B921600</b></dt> 
 
<dt><b>B1000000</b></dt> 
 
<dt><b>B1152000</b></dt> 
 
<dt><b>B1500000</b></dt> 
 
<dt><b>B2000000</b></dt> 

</dl> <p>These constants are additionally supported on the SPARC architecture:</p> <dl> 
<dt><b>B76800</b></dt> 
 
<dt><b>B153600</b></dt> 
 
<dt><b>B307200</b></dt> 
 
<dt><b>B614400</b></dt> 

</dl> <p>These constants are additionally supported on non-SPARC architectures:</p> <dl> 
<dt><b>B2500000</b></dt> 
 
<dt><b>B3000000</b></dt> 
 
<dt><b>B3500000</b></dt> 
 
<dt><b>B4000000</b></dt> 

</dl> <p>Due to differences between architectures, portable applications should check if a particular <b>B</b><i>nnn</i> constant is defined prior to using it.</p>
<p>The zero baud rate, <b>B0</b>, is used to terminate the connection. If <b>B0</b> is specified, the modem control lines shall no longer be asserted. Normally, this will disconnect the line. <b>CBAUDEX</b> is a mask for the speeds beyond those defined in POSIX.1 (57600 and above). Thus, <b>B57600</b> &amp; <b>CBAUDEX</b> is nonzero.</p>
<p>Setting the baud rate to a value other than those defined by <b>B</b><i>nnn</i> constants is possible via the <b>TCSETS2</b> ioctl; see <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2).</p>
<p><b>cfgetispeed</b>() returns the input baud rate stored in the <i>termios</i> structure.</p>
<p><b>cfsetispeed</b>() sets the input baud rate stored in the <i>termios</i> structure to <i>speed</i>, which must be specified as one of the <b>B</b><i>nnn</i> constants listed above for <b>cfsetospeed</b>(). If the input baud rate is set to the literal constant <b>0</b> (not the symbolic constant <b>B0</b>), the input baud rate will be equal to the output baud rate.</p>
<p><b>cfsetspeed</b>() takes the same arguments as <b>cfsetispeed</b>(), and sets both input and output speed.</p> <h2>RETURN VALUE</h2>
<p><b>cfgetispeed</b>() returns the input baud rate stored in the <i>termios</i> structure.</p>
<p><b>cfgetospeed</b>() returns the output baud rate stored in the <i>termios</i> structure.</p>
<p>All other functions return:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>on success.</dd> 
<dt><b>-1</b></dt> 
<dd>on failure and set <i>errno</i> to indicate the error.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cfgetispeed (), cfgetospeed (), cfsetispeed (), cfsetospeed (), cfsetspeed ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>UNIX V7 and several later systems have a list of baud rates where after the values <b>B0</b> through <b>B9600</b> one finds the two constants <b>EXTA</b>, <b>EXTB</b> (&quot;External A&quot; and &quot;External B&quot;). Many systems extend the list with much higher baud rates.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>cfgetispeed</b>()</dt> 
 
<dt><b>cfgetospeed</b>()</dt> 
 
<dt><b>cfsetispeed</b>()</dt> 
 
<dt><b>cfsetospeed</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>cfsetspeed</b>()</dt> 
<dd>BSD.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>cfgetispeed</b>()</dt> 
 
<dt><b>cfgetospeed</b>()</dt> 
 
<dt><b>cfsetispeed</b>()</dt> 
 
<dt><b>cfsetospeed</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>cfsetspeed</b>()</dt> 
<dd>4.4BSD.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>speed_t</b>(3type), <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type)</p>
