---
title: "termios.h(7)"
name: "termios-h"
section: "7"
letter: "t"
url: "/docs/linux/man/7-termios-h/"
description: "termios.h – define values for termios"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>termios.h – define values for termios</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;termios.h&gt;</i> header shall contain the definitions used by the terminal I/O interfaces (see <i>Chapter 11</i>, <i>General Terminal Interface</i> for the structures and names defined).</p> <h3>The termios Structure</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following data types through <b>typedef</b>:</p>
<dl> 
<dt><b>cc_t</b></dt> 
<dd>Used for terminal special characters.</dd> 
<dt><b>speed_t</b></dt> 
<dd>Used for terminal baud rates.</dd> 
<dt><b>tcflag_t</b></dt> 
<dd>Used for terminal modes.</dd>
</dl>
<p>The above types shall be all unsigned integer types.</p>
<p>The implementation shall support one or more programming environments in which the widths of <b>cc_t</b>, <b>speed_t</b>, and <b>tcflag_t</b> are no greater than the width of type <b>long</b>. The names of these programming environments can be obtained using the <i>confstr</i>() function or the <i>getconf</i> utility.</p>
<p>The <i>&lt;termios.h&gt;</i> header shall define the <b>termios</b> structure, which shall include at least the following members:</p>
 <pre>tcflag_t  c_iflag     Input modes.
tcflag_t  c_oflag     Output modes.
tcflag_t  c_cflag     Control modes.
tcflag_t  c_lflag     Local modes.
cc_t      c_cc[NCCS]  Control characters.</pre> <p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constant:</p>
<dl> 
<dt>NCCS</dt> 
<dd>Size of the array <i>c_cc</i> for control characters.</dd>
</dl>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as subscripts for the array <i>c_cc</i>:</p>
<table style="border-style: solid;"> <tr> <td colspan="2" style="text-align: center; border-right-style: solid;"><b>Subscript Usage</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Canonical Mode</b></td> <td style="text-align: center; border-right-style: solid;"><b>Non-Canonical Mode</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">VEOF</td> <td style="border-right-style: solid;"></td> <td>EOF character.</td> </tr> <tr> <td style="border-right-style: solid;">VEOL</td> <td style="border-right-style: solid;"></td> <td>EOL character.</td> </tr> <tr> <td style="border-right-style: solid;">VERASE</td> <td style="border-right-style: solid;"></td> <td>ERASE character.</td> </tr> <tr> <td style="border-right-style: solid;">VINTR</td> <td style="border-right-style: solid;">VINTR</td> <td>INTR character.</td> </tr> <tr> <td style="border-right-style: solid;">VKILL</td> <td style="border-right-style: solid;"></td> <td>KILL character.</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">VMIN</td> <td>MIN value.</td> </tr> <tr> <td style="border-right-style: solid;">VQUIT</td> <td style="border-right-style: solid;">VQUIT</td> <td>QUIT character.</td> </tr> <tr> <td style="border-right-style: solid;">VSTART</td> <td style="border-right-style: solid;">VSTART</td> <td>START character.</td> </tr> <tr> <td style="border-right-style: solid;">VSTOP</td> <td style="border-right-style: solid;">VSTOP</td> <td>STOP character.</td> </tr> <tr> <td style="border-right-style: solid;">VSUSP</td> <td style="border-right-style: solid;">VSUSP</td> <td>SUSP character.</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">VTIME</td> <td>TIME value.</td> </tr>
</table>
<p>The subscript values shall be suitable for use in <b>#if</b> preprocessing directives and shall be distinct, except that the VMIN and VTIME subscripts may have the same values as the VEOF and VEOL subscripts, respectively.</p> <h3>Input Modes</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as flags in the <i>c_iflag</i> field. The <i>c_iflag</i> field describes the basic terminal input control.</p>
<dl> 
<dt>BRKINT</dt> 
<dd>Signal interrupt on break.</dd> 
<dt>ICRNL</dt> 
<dd>Map CR to NL on input.</dd> 
<dt>IGNBRK</dt> 
<dd>Ignore break condition.</dd> 
<dt>IGNCR</dt> 
<dd>Ignore CR.</dd> 
<dt>IGNPAR</dt> 
<dd>Ignore characters with parity errors.</dd> 
<dt>INLCR</dt> 
<dd>Map NL to CR on input.</dd> 
<dt>INPCK</dt> 
<dd>Enable input parity check.</dd> 
<dt>ISTRIP</dt> 
<dd>Strip character.</dd> 
<dt>IXANY</dt> 
<dd>Enable any character to restart output.</dd> 
<dt>IXOFF</dt> 
<dd>Enable start/stop input control.</dd> 
<dt>IXON</dt> 
<dd>Enable start/stop output control.</dd> 
<dt>PARMRK</dt> 
<dd>Mark parity errors.</dd>
</dl> <h3>Output Modes</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as flags in the <i>c_oflag</i> field. The <i>c_oflag</i> field specifies the system treatment of output.</p>
<dl> 
<dt>OPOST</dt> 
<dd>Post-process output.</dd> 
<dt>ONLCR</dt> 
<dd>Map NL to CR-NL on output.</dd> 
<dt>OCRNL</dt> 
<dd>Map CR to NL on output.</dd> 
<dt>ONOCR</dt> 
<dd>No CR output at column 0.</dd> 
<dt>ONLRET</dt> 
<dd>NL performs CR function.</dd> 
<dt>OFDEL</dt> 
<dd>Fill is DEL.</dd> 
<dt>OFILL</dt> 
<dd>Use fill characters for delay.</dd> 
<dt>NLDLY</dt> 
<dd>Select newline delays:</dd>
</dl> <dl> 
<dt>NL0</dt> 
<dd>Newline type 0.</dd> 
<dt>NL1</dt> 
<dd>Newline type 1.</dd>
</dl> <dl> 
<dt>CRDLY</dt> 
<dd>Select carriage-return delays:</dd>
</dl> <dl> 
<dt>CR0</dt> 
<dd>Carriage-return delay type 0.</dd> 
<dt>CR1</dt> 
<dd>Carriage-return delay type 1.</dd> 
<dt>CR2</dt> 
<dd>Carriage-return delay type 2.</dd> 
<dt>CR3</dt> 
<dd>Carriage-return delay type 3.</dd>
</dl> <dl> 
<dt>TABDLY</dt> 
<dd>Select horizontal-tab delays:</dd>
</dl> <dl> 
<dt>TAB0</dt> 
<dd>Horizontal-tab delay type 0.</dd> 
<dt>TAB1</dt> 
<dd>Horizontal-tab delay type 1.</dd> 
<dt>TAB2</dt> 
<dd>Horizontal-tab delay type 2.</dd> 
<dt>TAB3</dt> 
<dd>Expand tabs to spaces.</dd>
</dl> <dl> 
<dt>BSDLY</dt> 
<dd>Select backspace delays:</dd>
</dl> <dl> 
<dt>BS0</dt> 
<dd>Backspace-delay type 0.</dd> 
<dt>BS1</dt> 
<dd>Backspace-delay type 1.</dd>
</dl> <dl> 
<dt>VTDLY</dt> 
<dd>Select vertical-tab delays:</dd>
</dl> <dl> 
<dt>VT0</dt> 
<dd>Vertical-tab delay type 0.</dd> 
<dt>VT1</dt> 
<dd>Vertical-tab delay type 1.</dd>
</dl> <dl> 
<dt>FFDLY</dt> 
<dd>Select form-feed delays:</dd>
</dl> <dl> 
<dt>FF0</dt> 
<dd>Form-feed delay type 0.</dd> 
<dt>FF1</dt> 
<dd>Form-feed delay type 1.</dd>
</dl> <h3>Baud Rate Selection</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as values of objects of type <b>speed_t</b>.</p>
<p>The input and output baud rates are stored in the <b>termios</b> structure. These are the valid values for objects of type <b>speed_t</b>. Not all baud rates need be supported by the underlying hardware.</p>
<dl> 
<dt>B0</dt> 
<dd>Hang up</dd> 
<dt>B50</dt> 
<dd>50 baud</dd> 
<dt>B75</dt> 
<dd>75 baud</dd> 
<dt>B110</dt> 
<dd>110 baud</dd> 
<dt>B134</dt> 
<dd>134.5 baud</dd> 
<dt>B150</dt> 
<dd>150 baud</dd> 
<dt>B200</dt> 
<dd>200 baud</dd> 
<dt>B300</dt> 
<dd>300 baud</dd> 
<dt>B600</dt> 
<dd>600 baud</dd> 
<dt>B1200</dt> 
<dd>1200 baud</dd> 
<dt>B1800</dt> 
<dd>1800 baud</dd> 
<dt>B2400</dt> 
<dd>2400 baud</dd> 
<dt>B4800</dt> 
<dd>4800 baud</dd> 
<dt>B9600</dt> 
<dd>9600 baud</dd> 
<dt>B19200</dt> 
<dd>19200 baud</dd> 
<dt>B38400</dt> 
<dd>38400 baud</dd>
</dl> <h3>Control Modes</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as flags in the <i>c_cflag</i> field. The <i>c_cflag</i> field describes the hardware control of the terminal; not all values specified are required to be supported by the underlying hardware.</p>
<dl> 
<dt>CSIZE</dt> 
<dd>Character size:</dd>
</dl> <dl> 
<dt>CS5</dt> 
<dd>5 bits</dd> 
<dt>CS6</dt> 
<dd>6 bits</dd> 
<dt>CS7</dt> 
<dd>7 bits</dd> 
<dt>CS8</dt> 
<dd>8 bits</dd>
</dl> <dl> 
<dt>CSTOPB</dt> 
<dd>Send two stop bits, else one.</dd> 
<dt>CREAD</dt> 
<dd>Enable receiver.</dd> 
<dt>PARENB</dt> 
<dd>Parity enable.</dd> 
<dt>PARODD</dt> 
<dd>Odd parity, else even.</dd> 
<dt>HUPCL</dt> 
<dd>Hang up on last close.</dd> 
<dt>CLOCAL</dt> 
<dd>Ignore modem status lines.</dd>
</dl>
<p>The implementation shall support the functionality associated with the symbols CS7, CS8, CSTOPB, PARODD, and PARENB.</p> <h3>Local Modes</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use as flags in the <i>c_lflag</i> field. The <i>c_lflag</i> field of the argument structure is used to control various terminal functions.</p>
<dl> 
<dt>ECHO</dt> 
<dd>Enable echo.</dd> 
<dt>ECHOE</dt> 
<dd>Echo erase character as error-correcting backspace.</dd> 
<dt>ECHOK</dt> 
<dd>Echo KILL.</dd> 
<dt>ECHONL</dt> 
<dd>Echo NL.</dd> 
<dt>ICANON</dt> 
<dd>Canonical input (erase and kill processing).</dd> 
<dt>IEXTEN</dt> 
<dd>Enable extended input character processing.</dd> 
<dt>ISIG</dt> 
<dd>Enable signals.</dd> 
<dt>NOFLSH</dt> 
<dd>Disable flush after interrupt or quit.</dd> 
<dt>TOSTOP</dt> 
<dd>Send SIGTTOU for background output.</dd>
</dl> <h3>Attribute Selection</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use with <i>tcsetattr</i>():</p>
<dl> 
<dt>TCSANOW</dt> 
<dd>Change attributes immediately.</dd> 
<dt>TCSADRAIN</dt> 
<dd>Change attributes when output has drained.</dd> 
<dt>TCSAFLUSH</dt> 
<dd>Change attributes when output has drained; also flush pending input.</dd>
</dl> <h3>Line Control</h3>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use with <i>tcflush</i>():</p>
<dl> 
<dt>TCIFLUSH</dt> 
<dd>Flush pending input.</dd> 
<dt>TCIOFLUSH</dt> 
<dd>Flush both pending input and untransmitted output.</dd> 
<dt>TCOFLUSH</dt> 
<dd>Flush untransmitted output.</dd>
</dl>
<p>The <i>&lt;termios.h&gt;</i> header shall define the following symbolic constants for use with <i>tcflow</i>():</p>
<dl> 
<dt>TCIOFF</dt> 
<dd>Transmit a STOP character, intended to suspend input data.</dd> 
<dt>TCION</dt> 
<dd>Transmit a START character, intended to restart input data.</dd> 
<dt>TCOOFF</dt> 
<dd>Suspend output.</dd> 
<dt>TCOON</dt> 
<dd>Restart output.</dd>
</dl>
<p>The <i>&lt;termios.h&gt;</i> header shall define the <b>pid_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>speed_t cfgetispeed(const struct termios *);
speed_t cfgetospeed(const struct termios *);
int     cfsetispeed(struct termios *, speed_t);
int     cfsetospeed(struct termios *, speed_t);
int     tcdrain(int);
int     tcflow(int, int);
int     tcflush(int, int);
int     tcgetattr(int, struct termios *);
pid_t   tcgetsid(int);
int     tcsendbreak(int, int);
int     tcsetattr(int, int, const struct termios *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The following names are reserved for XSI-conformant systems to use as an extension to the above; therefore strictly conforming applications shall not use them:</p>
<table> <tr> <td>CBAUD</td> <td>EXTB</td> <td>VDSUSP</td> </tr> <tr> <td>DEFECHO</td> <td>FLUSHO</td> <td>VLNEXT</td> </tr> <tr> <td>ECHOCTL</td> <td>LOBLK</td> <td>VREPRINT</td> </tr> <tr> <td>ECHOKE</td> <td>PENDIN</td> <td>VSTATUS</td> </tr> <tr> <td>ECHOPRT</td> <td>SWTCH</td> <td>VWERASE</td> </tr> <tr> <td>EXTA</td> <td>VDISCARD</td> </tr>
</table> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>cfgetispeed</i>()</i>, <i><i>cfgetospeed</i>()</i>, <i><i>cfsetispeed</i>()</i>, <i><i>cfsetospeed</i>()</i>, <i><i>confstr</i>()</i>, <i><i>tcdrain</i>()</i>, <i><i>tcflow</i>()</i>, <i><i>tcflush</i>()</i>, <i><i>tcgetattr</i>()</i>, <i><i>tcgetsid</i>()</i>, <i><i>tcsendbreak</i>()</i>, <i><i>tcsetattr</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>, <i><i>getconf</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
