---

title: "termios(3)"
name: "termios"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termios/"
description: "termios – terminal input/output settings"
---

<p>termios – terminal input/output settings</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
struct termios {
	// At least these members, in no particular order
	tcflag_t  c_iflag;
	tcflag_t  c_oflag;
	tcflag_t  c_cflag;
	tcflag_t  c_lflag;
	cc_t      c_cc[NCCS];
};</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>.c_iflag</i></dt> 
<dd>Input modes.</dd> 
<dt><i>.c_oflag</i></dt> 
<dd>Output modes.</dd> 
<dt><i>.c_cflag</i></dt> 
<dd>Control modes.</dd> 
<dt><i>.c_lflag</i></dt> 
<dd>Local modes.</dd> 
<dt><i>.c_cc</i></dt> 
<dd>Special characters.</dd>
</dl>
<p>The values that may be assigned to these fields are described below. In the case of the first four bit-mask fields, the definitions of some of the associated flags that may be set are exposed only if a specific feature test macro (see <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)) is defined, as noted in brackets (&quot;[]&quot;).</p>
<p>In the descriptions below, &quot;not in POSIX&quot; means that the value is not specified in POSIX.1-2001, and &quot;XSI&quot; means that the value is specified in POSIX.1-2001 as part of the XSI extension.</p>
<p>The below symbolic subscript values are all different, except that <b>VTIME</b>, <b>VMIN</b> may have the same value as <b>VEOL</b>, <b>VEOF</b>, respectively. In noncanonical mode, the special character meaning is replaced by the timeout meaning. For an explanation of <b>VMIN</b> and <b>VTIME</b>, see the description of noncanonical mode below.</p> <h3><i>.c_iflag</i> flag constants</h3>
<dl> 
<dt><b>IGNBRK</b></dt> 
<dd>Ignore BREAK condition on input.</dd> 
<dt><b>BRKINT</b></dt> 
<dd>If <b>IGNBRK</b> is set, a BREAK is ignored. If it is not set but <b>BRKINT</b> is set, then a BREAK causes the input and output queues to be flushed, and if the terminal is the controlling terminal of a foreground process group, it will cause a <b>SIGINT</b> to be sent to this foreground process group. When neither <b>IGNBRK</b> nor <b>BRKINT</b> are set, a BREAK reads as a null byte (<b>'\0'</b>), except when <b>PARMRK</b> is set, in which case it reads as the sequence \377 \0 \0.</dd> 
<dt><b>IGNPAR</b></dt> 
<dd>Ignore framing errors and parity errors.</dd> 
<dt><b>PARMRK</b></dt> 
<dd>If this bit is set, input bytes with parity or framing errors are marked when passed to the program. This bit is meaningful only when <b>INPCK</b> is set and <b>IGNPAR</b> is not set. The way erroneous bytes are marked is with two preceding bytes, \377 and \0. Thus, the program actually reads three bytes for one erroneous byte received from the terminal. If a valid byte has the value \377, and <b>ISTRIP</b> (see below) is not set, the program might confuse it with the prefix that marks a parity error. Therefore, a valid byte \377 is passed to the program as two bytes, \377 \377, in this case.</dd>
<dd>If neither <b>IGNPAR</b> nor <b>PARMRK</b> is set, read a character with a parity error or framing error as \0.</dd></dl>
<dl> 
<dt><b>INPCK</b></dt> 
<dd>Enable input parity checking.</dd> 
<dt><b>ISTRIP</b></dt> 
<dd>Strip off eighth bit.</dd> 
<dt><b>INLCR</b></dt> 
<dd>Translate NL to CR on input.</dd> 
<dt><b>IGNCR</b></dt> 
<dd>Ignore carriage return on input.</dd> 
<dt><b>ICRNL</b></dt> 
<dd>Translate carriage return to newline on input (unless <b>IGNCR</b> is set).</dd> 
<dt><b>IUCLC</b></dt> 
<dd>(not in POSIX) Map uppercase characters to lowercase on input.</dd> 
<dt><b>IXON</b></dt> 
<dd>Enable XON/XOFF flow control on output.</dd> 
<dt><b>IXANY</b></dt> 
<dd>(XSI) Typing any character will restart stopped output. (The default is to allow just the START character to restart output.)</dd> 
<dt><b>IXOFF</b></dt> 
<dd>Enable XON/XOFF flow control on input.</dd> 
<dt><b>IMAXBEL</b></dt> 
<dd>(not in POSIX) Ring bell when input queue is full. Linux does not implement this bit, and acts as if it is always set.</dd> 
<dt><b>IUTF8</b> (since Linux 2.6.4)</dt> 
<dd>(not in POSIX) Input is UTF8; this allows character-erase to be correctly performed in cooked mode.</dd>
</dl> <h3><i>.c_oflag</i> flag constants</h3>
<dl> 
<dt><b>OPOST</b></dt> 
<dd>Enable implementation-defined output processing.</dd> 
<dt><b>OLCUC</b></dt> 
<dd>(not in POSIX) Map lowercase characters to uppercase on output.</dd> 
<dt><b>ONLCR</b></dt> 
<dd>(XSI) Map NL to CR-NL on output.</dd> 
<dt><b>OCRNL</b></dt> 
<dd>Map CR to NL on output.</dd> 
<dt><b>ONOCR</b></dt> 
<dd>Don't output CR at column 0.</dd> 
<dt><b>ONLRET</b></dt> 
<dd>The NL character is assumed to do the carriage-return function; the kernel's idea of the current column is set to 0 after both NL and CR.</dd> 
<dt><b>OFILL</b></dt> 
<dd>Send fill characters for a delay, rather than using a timed delay.</dd> 
<dt><b>OFDEL</b></dt> 
<dd>Fill character is ASCII DEL (0177). If unset, fill character is ASCII NUL ('\0'). (Not implemented on Linux.)</dd> 
<dt><b>NLDLY</b></dt> 
<dd>Newline delay mask. Values are <b>NL0</b> and <b>NL1</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd> 
<dt><b>CRDLY</b></dt> 
<dd>Carriage return delay mask. Values are <b>CR0</b>, <b>CR1</b>, <b>CR2</b>, or <b>CR3</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd> 
<dt><b>TABDLY</b></dt> 
<dd>Horizontal tab delay mask. Values are <b>TAB0</b>, <b>TAB1</b>, <b>TAB2</b>, <b>TAB3</b> (or <b>XTABS</b>, but see the <b>BUGS</b> section). A value of TAB3, that is, XTABS, expands tabs to spaces (with tab stops every eight columns). [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd> 
<dt><b>BSDLY</b></dt> 
<dd>Backspace delay mask. Values are <b>BS0</b> or <b>BS1</b>. (Has never been implemented.) [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd> 
<dt><b>VTDLY</b></dt> 
<dd>Vertical tab delay mask. Values are <b>VT0</b> or <b>VT1</b>.</dd> 
<dt><b>FFDLY</b></dt> 
<dd>Form feed delay mask. Values are <b>FF0</b> or <b>FF1</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd>
</dl> <h3><i>.c_cflag</i> flag constants</h3>
<dl> 
<dt><b>CBAUD</b></dt> 
<dd>(not in POSIX) Baud speed mask (4+1 bits). [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>CBAUDEX</b></dt> 
<dd>(not in POSIX) Extra baud speed mask (1 bit), included in <b>CBAUD</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd>
<dd>(POSIX says that the baud speed is stored in the <i>termios</i> structure without specifying where precisely, and provides <b>cfgetispeed</b>() and <b>cfsetispeed</b>() for getting at it. Some systems use bits selected by <b>CBAUD</b> in <i>.c_cflag</i>, other systems use separate fields, for example, <i>sg_ispeed</i> and <i>sg_ospeed</i>.)</dd></dl>
<dl> 
<dt><b>CSIZE</b></dt> 
<dd>Character size mask. Values are <b>CS5</b>, <b>CS6</b>, <b>CS7</b>, or <b>CS8</b>.</dd> 
<dt><b>CSTOPB</b></dt> 
<dd>Set two stop bits, rather than one.</dd> 
<dt><b>CREAD</b></dt> 
<dd>Enable receiver.</dd> 
<dt><b>PARENB</b></dt> 
<dd>Enable parity generation on output and parity checking for input.</dd> 
<dt><b>PARODD</b></dt> 
<dd>If set, then parity for input and output is odd; otherwise even parity is used.</dd> 
<dt><b>HUPCL</b></dt> 
<dd>Lower modem control lines after last process closes the device (hang up).</dd> 
<dt><b>CLOCAL</b></dt> 
<dd>Ignore modem control lines.</dd> 
<dt><b>LOBLK</b></dt> 
<dd>(not in POSIX) Block output from a noncurrent shell layer. For use by <b>shl</b> (shell layers). (Not implemented on Linux.)</dd> 
<dt><b>CIBAUD</b></dt> 
<dd>(not in POSIX) Mask for input speeds. The values for the <b>CIBAUD</b> bits are the same as the values for the <b>CBAUD</b> bits, shifted left <b>IBSHIFT</b> bits. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>] (Not implemented in glibc, supported on Linux via <b>TCGET</b>* and <b>TCSET</b>* ioctls; see <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2))</dd> 
<dt><b>CMSPAR</b></dt> 
<dd>(not in POSIX) Use &quot;stick&quot; (mark/space) parity (supported on certain serial devices): if <b>PARODD</b> is set, the parity bit is always 1; if <b>PARODD</b> is not set, then the parity bit is always 0. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>CRTSCTS</b></dt> 
<dd>(not in POSIX) Enable RTS/CTS (hardware) flow control. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd>
</dl> <h3><i>.c_lflag</i> flag constants</h3>
<dl> 
<dt><b>ISIG</b></dt> 
<dd>When any of the characters INTR, QUIT, SUSP, or DSUSP are received, generate the corresponding signal.</dd> 
<dt><b>ICANON</b></dt> 
<dd>Enable canonical mode (described below).</dd> 
<dt><b>XCASE</b></dt> 
<dd>(not in POSIX; not supported under Linux) If <b>ICANON</b> is also set, terminal is uppercase only. Input is converted to lowercase, except for characters preceded by \. On output, uppercase characters are preceded by \ and lowercase characters are converted to uppercase. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b> or <b>_XOPEN_SOURCE</b>]</dd> 
<dt><b>ECHO</b></dt> 
<dd>Echo input characters.</dd> 
<dt><b>ECHOE</b></dt> 
<dd>If <b>ICANON</b> is also set, the ERASE character erases the preceding input character, and WERASE erases the preceding word.</dd> 
<dt><b>ECHOK</b></dt> 
<dd>If <b>ICANON</b> is also set, the KILL character erases the current line.</dd> 
<dt><b>ECHONL</b></dt> 
<dd>If <b>ICANON</b> is also set, echo the NL character even if ECHO is not set.</dd> 
<dt><b>ECHOCTL</b></dt> 
<dd>(not in POSIX) If <b>ECHO</b> is also set, terminal special characters other than TAB, NL, START, and STOP are echoed as <b>^X</b>, where X is the character with ASCII code 0x40 greater than the special character. For example, character 0x08 (BS) is echoed as <b>^H</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>ECHOPRT</b></dt> 
<dd>(not in POSIX) If <b>ICANON</b> and <b>ECHO</b> are also set, characters are printed as they are being erased. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>ECHOKE</b></dt> 
<dd>(not in POSIX) If <b>ICANON</b> is also set, KILL is echoed by erasing each character on the line, as specified by <b>ECHOE</b> and <b>ECHOPRT</b>. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>DEFECHO</b></dt> 
<dd>(not in POSIX) Echo only when a process is reading. (Not implemented on Linux.)</dd> 
<dt><b>FLUSHO</b></dt> 
<dd>(not in POSIX; not supported under Linux) Output is being flushed. This flag is toggled by typing the DISCARD character. [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>NOFLSH</b></dt> 
<dd>Disable flushing the input and output queues when generating signals for the INT, QUIT, and SUSP characters.</dd> 
<dt><b>TOSTOP</b></dt> 
<dd>Send the <b>SIGTTOU</b> signal to the process group of a background process which tries to write to its controlling terminal.</dd> 
<dt><b>PENDIN</b></dt> 
<dd>(not in POSIX; not supported under Linux) All characters in the input queue are reprinted when the next character is read. (<b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) handles typeahead this way.) [requires <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>]</dd> 
<dt><b>IEXTEN</b></dt> 
<dd>Enable implementation-defined input processing. This flag, as well as <b>ICANON</b> must be enabled for the special characters EOL2, LNEXT, REPRINT, WERASE to be interpreted, and for the <b>IUCLC</b> flag to be effective.</dd>
</dl> <h3><i>.c_cc</i> array indices</h3>
<p>The <i>.c_cc</i> array defines the terminal special characters. The symbolic indices (initial values) and meaning are:</p>
<dl> 
<dt><b>VDISCARD</b></dt> 
<dd>(not in POSIX; not supported under Linux; 017, SI, Ctrl-O) Toggle: start/stop discarding pending output. Recognized when <b>IEXTEN</b> is set, and then not passed as input.</dd> 
<dt><b>VDSUSP</b></dt> 
<dd>(not in POSIX; not supported under Linux; 031, EM, Ctrl-Y) Delayed suspend character (DSUSP): send <b>SIGTSTP</b> signal when the character is read by the user program. Recognized when <b>IEXTEN</b> and <b>ISIG</b> are set, and the system supports job control, and then not passed as input.</dd> 
<dt><b>VEOF</b></dt> 
<dd>(004, EOT, Ctrl-D) End-of-file character (EOF). More precisely: this character causes the pending tty buffer to be sent to the waiting user program without waiting for end-of-line. If it is the first character of the line, the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) in the user program returns 0, which signifies end-of-file. Recognized when <b>ICANON</b> is set, and then not passed as input.</dd> 
<dt><b>VEOL</b></dt> 
<dd>(0, NUL) Additional end-of-line character (EOL). Recognized when <b>ICANON</b> is set.</dd> 
<dt><b>VEOL2</b></dt> 
<dd>(not in POSIX; 0, NUL) Yet another end-of-line character (EOL2). Recognized when <b>ICANON</b> is set.</dd> 
<dt><b>VERASE</b></dt> 
<dd>(0177, DEL, rubout, or 010, BS, Ctrl-H, or also #) Erase character (ERASE). This erases the previous not-yet-erased character, but does not erase past EOF or beginning-of-line. Recognized when <b>ICANON</b> is set, and then not passed as input.</dd> 
<dt><b>VINTR</b></dt> 
<dd>(003, ETX, Ctrl-C, or also 0177, DEL, rubout) Interrupt character (INTR). Send a <b>SIGINT</b> signal. Recognized when <b>ISIG</b> is set, and then not passed as input.</dd> 
<dt><b>VKILL</b></dt> 
<dd>(025, NAK, Ctrl-U, or Ctrl-X, or also @) Kill character (KILL). This erases the input since the last EOF or beginning-of-line. Recognized when <b>ICANON</b> is set, and then not passed as input.</dd> 
<dt><b>VLNEXT</b></dt> 
<dd>(not in POSIX; 026, SYN, Ctrl-V) Literal next (LNEXT). Quotes the next input character, depriving it of a possible special meaning. Recognized when <b>IEXTEN</b> is set, and then not passed as input.</dd> 
<dt><b>VMIN</b></dt> 
<dd>Minimum number of characters for noncanonical read (MIN).</dd> 
<dt><b>VQUIT</b></dt> 
<dd>(034, FS, Ctrl-\) Quit character (QUIT). Send <b>SIGQUIT</b> signal. Recognized when <b>ISIG</b> is set, and then not passed as input.</dd> 
<dt><b>VREPRINT</b></dt> 
<dd>(not in POSIX; 022, DC2, Ctrl-R) Reprint unread characters (REPRINT). Recognized when <b>ICANON</b> and <b>IEXTEN</b> are set, and then not passed as input.</dd> 
<dt><b>VSTART</b></dt> 
<dd>(021, DC1, Ctrl-Q) Start character (START). Restarts output stopped by the Stop character. Recognized when <b>IXON</b> is set, and then not passed as input.</dd> 
<dt><b>VSTATUS</b></dt> 
<dd>(not in POSIX; not supported under Linux; status request: 024, DC4, Ctrl-T). Status character (STATUS). Display status information at terminal, including state of foreground process and amount of CPU time it has consumed. Also sends a <b>SIGINFO</b> signal (not supported on Linux) to the foreground process group.</dd> 
<dt><b>VSTOP</b></dt> 
<dd>(023, DC3, Ctrl-S) Stop character (STOP). Stop output until Start character typed. Recognized when <b>IXON</b> is set, and then not passed as input.</dd> 
<dt><b>VSUSP</b></dt> 
<dd>(032, SUB, Ctrl-Z) Suspend character (SUSP). Send <b>SIGTSTP</b> signal. Recognized when <b>ISIG</b> is set, and then not passed as input.</dd> 
<dt><b>VSWTCH</b></dt> 
<dd>(not in POSIX; not supported under Linux; 0, NUL) Switch character (SWTCH). Used in System V to switch shells in <i>shell layers</i>, a predecessor to shell job control.</dd> 
<dt><b>VTIME</b></dt> 
<dd>Timeout in deciseconds for noncanonical read (TIME).</dd> 
<dt><b>VWERASE</b></dt> 
<dd>(not in POSIX; 027, ETB, Ctrl-W) Word erase (WERASE). Recognized when <b>ICANON</b> and <b>IEXTEN</b> are set, and then not passed as input.</dd>
</dl>
<p>An individual terminal special character can be disabled by setting the value of the corresponding <i>.c_cc</i> element to <b>_POSIX_VDISABLE</b>.</p> <h3>Canonical and noncanonical mode</h3>
<p>The setting of the <b>ICANON</b> canon flag in <i>.c_lflag</i> determines whether the terminal is operating in canonical mode (<b>ICANON</b> set) or noncanonical mode (<b>ICANON</b> unset). By default, <b>ICANON</b> is set.</p>
<p>In canonical mode:</p>
<dl> 
<dt>•</dt> 
<dd>Input is made available line by line. An input line is available when one of the line delimiters is typed (NL, EOL, EOL2; or EOF at the start of line). Except in the case of EOF, the line delimiter is included in the buffer returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</dd> 
<dt>•</dt> 
<dd>Line editing is enabled (ERASE, KILL; and if the <b>IEXTEN</b> flag is set: WERASE, REPRINT, LNEXT). A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns at most one line of input; if the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) requested fewer bytes than are available in the current line of input, then only as many bytes as requested are read, and the remaining characters will be available for a future <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</dd> 
<dt>•</dt> 
<dd>The maximum line length is 4096 chars (including the terminating newline character); lines longer than 4096 chars are truncated. After 4095 characters, input processing (e.g., <b>ISIG</b> and <b>ECHO*</b> processing) continues, but any input data after 4095 characters up to (but not including) any terminating newline is discarded. This ensures that the terminal can always receive more input until at least one line can be read.</dd>
</dl>
<p>In noncanonical mode input is available immediately (without the user having to type a line-delimiter character), no input processing is performed, and line editing is disabled. The read buffer will only accept 4095 chars; this provides the necessary space for a newline char if the input mode is switched to canonical. The settings of MIN (<i>.c_cc[VMIN]</i>) and TIME (<i>.c_cc[VTIME]</i>) determine the circumstances in which a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) completes; there are four distinct cases:</p>
<dl> 
<dt>MIN == 0, TIME == 0 (polling read)</dt> 
<dd>If data is available, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns immediately, with the lesser of the number of bytes available, or the number of bytes requested. If no data is available, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 0.</dd> 
<dt>MIN &gt; 0, TIME == 0 (blocking read)</dt> 
<dd><b><a href="/docs/linux/man/2-read/">read</a></b>(2) blocks until MIN bytes are available, and returns up to the number of bytes requested.</dd> 
<dt>MIN == 0, TIME &gt; 0 (read with timeout)</dt> 
<dd>TIME specifies the limit for a timer in tenths of a second. The timer is started when <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is called. <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns either when at least one byte of data is available, or when the timer expires. If the timer expires without any input becoming available, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 0. If data is already available at the time of the call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), the call behaves as though the data was received immediately after the call.</dd> 
<dt>MIN &gt; 0, TIME &gt; 0 (read with interbyte timeout)</dt> 
<dd>TIME specifies the limit for a timer in tenths of a second. Once an initial byte of input becomes available, the timer is restarted after each further byte is received. <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns when any of the following conditions is met:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>MIN bytes have been received.</dd> 
<dt>•</dt> 
<dd>The interbyte timer expires.</dd> 
<dt>•</dt> 
<dd>The number of bytes requested by <b><a href="/docs/linux/man/2-read/">read</a></b>(2) has been received. (POSIX does not specify this termination condition, and on some other implementations <b><a href="/docs/linux/man/2-read/">read</a></b>(2) does not return in this case.)</dd>
<dd>Because the timer is started only after the initial byte becomes available, at least one byte will be read. If data is already available at the time of the call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), the call behaves as though the data was received immediately after the call.</dd></dl>
<p>POSIX does not specify whether the setting of the <b>O_NONBLOCK</b> file status flag takes precedence over the MIN and TIME settings. If <b>O_NONBLOCK</b> is set, a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) in noncanonical mode may return immediately, regardless of the setting of MIN or TIME. Furthermore, if no data is available, POSIX permits a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) in noncanonical mode to return either 0, or -1 with <i>errno</i> set to <b>EAGAIN</b>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p>On the Alpha architecture before Linux 4.16 (and glibc before glibc 2.28), the <b>XTABS</b> value was different from <b>TAB3</b> and it was ignored by the <b>N_TTY</b> line discipline code of the terminal driver as a result (because as it wasn't part of the <b>TABDLY</b> mask).</p> <h2>SEE ALSO</h2>
<p><b>cc_t</b>(3type), <b>tcflag_t</b>(3type), <b>termios</b>(7)</p>
