---
title: "termios(4)"
name: "termios"
section: "4"
letter: "t"
url: "/docs/linux/man/4-termios/"
description: "termios – general terminal line discipline"
---

<p><code>termios</code> – general terminal line discipline</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This describes a general terminal line discipline that is supported on tty asynchronous communication ports.</p> <h3>Opening a Terminal Device File</h3>
<p>When a terminal file is opened, it normally causes the process to wait until a connection is established. For most hardware, the presence of a connection is indicated by the assertion of the hardware <code>CARRIER</code> line. If the termios structure associated with the terminal file has the <code>CLOCAL</code> flag set in the cflag, or if the <code>O_NONBLOCK</code> flag is set in the <a href="/docs/linux/man/2-open/">open</a>(2) call, then the open will succeed even without a connection being present. In practice, applications seldom open these files; they are opened by special programs, such as <a href="/docs/linux/man/8-getty/">getty</a>(8), and become an application's standard input, output, and error files.</p> <h3>Job Control in a Nutshell</h3>
<p>Every process is associated with a particular process group and session. The grouping is hierarchical: every member of a particular process group is a member of the same session. This structuring is used in managing groups of related processes for purposes of <i>job control</i>; that is, the ability from the keyboard (or from program control) to simultaneously stop or restart a complex command (a command composed of one or more related processes). The grouping into process groups allows delivering of signals that stop or start the group as a whole, along with arbitrating which process group has access to the single controlling terminal. The grouping at a higher layer into sessions is to restrict the job control related signals and system calls to within processes resulting from a particular instance of a “login”. Typically, a session is created when a user logs in, and the login terminal is setup to be the controlling terminal; all processes spawned from that login shell are in the same session, and inherit the controlling terminal.</p>
<p>A job control shell operating interactively (that is, reading commands from a terminal) normally groups related processes together by placing them into the same process group. A set of processes in the same process group is collectively referred to as a “job”. When the foreground process group of the terminal is the same as the process group of a particular job, that job is said to be in the “foreground”. When the process group of the terminal is different from the process group of a job (but is still the controlling terminal), that job is said to be in the “background”. Normally the shell reads a command and starts the job that implements that command. If the command is to be started in the foreground (typical), it sets the process group of the terminal to the process group of the started job, waits for the job to complete, and then sets the process group of the terminal back to its own process group (it puts itself into the foreground). If the job is to be started in the background (as denoted by the shell operator &quot;&amp;&quot;), it never changes the process group of the terminal and does not wait for the job to complete (that is, it immediately attempts to read the next command). If the job is started in the foreground, the user may type a key (usually ‘<code>^Z</code>’) which generates the terminal stop signal (<code>SIGTSTP</code>) and has the effect of stopping the entire job. The shell will notice that the job stopped, and will resume running after placing itself in the foreground. The shell also has commands for placing stopped jobs in the background, and for placing stopped or background jobs into the foreground.</p> <h3>Orphaned Process Groups</h3>
<p>An orphaned process group is a process group that has no process whose parent is in a different process group, yet is in the same session. Conceptually it means a process group that does not have a parent that could do anything if it were to be stopped. For example, the initial login shell is typically in an orphaned process group. Orphaned process groups are immune to keyboard generated stop signals and job control signals resulting from reads or writes to the controlling terminal.</p> <h3>The Controlling Terminal</h3>
<p>A terminal may belong to a process as its controlling terminal. Each process of a session that has a controlling terminal has the same controlling terminal. A terminal may be the controlling terminal for at most one session. The controlling terminal for a session is allocated by the session leader by issuing the <code>TIOCSCTTY</code> ioctl. A controlling terminal is never acquired by merely opening a terminal device file. When a controlling terminal becomes associated with a session, its foreground process group is set to the process group of the session leader.</p>
<p>The controlling terminal is inherited by a child process during a <a href="/docs/linux/man/2-fork/">fork</a>(2) function call. A process relinquishes its controlling terminal when it creates a new session with the <a href="/docs/linux/man/2-setsid/">setsid</a>(2) function; other processes remaining in the old session that had this terminal as their controlling terminal continue to have it. A process does not relinquish its controlling terminal simply by closing all of its file descriptors associated with the controlling terminal if other processes continue to have it open.</p>
<p>When a controlling process terminates, the controlling terminal is disassociated from the current session, allowing it to be acquired by a new session leader. Subsequent access to the terminal by other processes in the earlier session will be denied, with attempts to access the terminal treated as if modem disconnect had been sensed.</p> <h3>Terminal Access Control</h3>
<p>If a process is in the foreground process group of its controlling terminal, read operations are allowed. Any attempts by a process in a background process group to read from its controlling terminal causes a <code>SIGTTIN</code> signal to be sent to the process's group unless one of the following special cases apply: if the reading process is ignoring or blocking the <code>SIGTTIN</code> signal, or if the process group of the reading process is orphaned, the <a href="/docs/linux/man/2-read/">read</a>(2) returns -1 with <var>errno</var> set to <code>EIO</code> and no signal is sent. The default action of the <code>SIGTTIN</code> signal is to stop the process to which it is sent.</p>
<p>If a process is in the foreground process group of its controlling terminal, write operations are allowed. Attempts by a process in a background process group to write to its controlling terminal will cause the process group to be sent a <code>SIGTTOU</code> signal unless one of the following special cases apply: if <code>TOSTOP</code> is not set, or if <code>TOSTOP</code> is set and the process is ignoring or blocking the <code>SIGTTOU</code> signal, the process is allowed to write to the terminal and the <code>SIGTTOU</code> signal is not sent. If <code>TOSTOP</code> is set, and the process group of the writing process is orphaned, and the writing process is not ignoring or blocking <code>SIGTTOU</code>, the <a href="/docs/linux/man/2-write/">write</a>(2) returns -1 with errno set to <code>EIO</code> and no signal is sent.</p>
<p>Certain calls that set terminal parameters are treated in the same fashion as write, except that <code>TOSTOP</code> is ignored; that is, the effect is identical to that of terminal writes when <code>TOSTOP</code> is set.</p> <h3>Input Processing and Reading Data</h3>
<p>A terminal device associated with a terminal device file may operate in full-duplex mode, so that data may arrive even while output is occurring. Each terminal device file has associated with it an input queue, into which incoming data is stored by the system before being read by a process. The system imposes a limit, {<code>MAX_INPUT</code>}, on the number of bytes that may be stored in the input queue. The behavior of the system when this limit is exceeded depends on the setting of the <code>IMAXBEL</code> flag in the termios <var>c_iflag</var>. If this flag is set, the terminal is sent an ASCII <code>BEL</code> character each time a character is received while the input queue is full. Otherwise, the input queue is flushed upon receiving the character.</p>
<p>Two general kinds of input processing are available, determined by whether the terminal device file is in canonical mode or noncanonical mode. Additionally, input characters are processed according to the <var>c_iflag</var> and <var>c_lflag</var> fields. Such processing can include echoing, which in general means transmitting input characters immediately back to the terminal when they are received from the terminal. This is useful for terminals that can operate in full-duplex mode.</p>
<p>The manner in which data is provided to a process reading from a terminal device file is dependent on whether the terminal device file is in canonical or noncanonical mode.</p>
<p>Another dependency is whether the <code>O_NONBLOCK</code> flag is set by <a href="/docs/linux/man/2-open/">open</a>(2) or <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2). If the <code>O_NONBLOCK</code> flag is clear, then the read request is blocked until data is available or a signal has been received. If the <code>O_NONBLOCK</code> flag is set, then the read request is completed, without blocking, in one of three ways:</p>
<ol> <li>If there is enough data available to satisfy the entire request, and the read completes successfully the number of bytes read is returned.</li> <li>If there is not enough data available to satisfy the entire request, and the read completes successfully, having read as much data as possible, the number of bytes read is returned.</li> <li>If there is no data available, the read returns -1, with errno set to <code>EAGAIN</code>.</li>
</ol>
<p>When data is available depends on whether the input processing mode is canonical or noncanonical.</p> <h3>Canonical Mode Input Processing</h3>
<p>In canonical mode input processing, terminal input is processed in units of lines. A line is delimited by a newline ‘<code>\n</code>’ character, an end-of-file (<code>EOF</code>) character, or an end-of-line (<code>EOL</code>) character. See the Special Characters section for more information on <code>EOF</code> and <code>EOL</code>. This means that a read request will not return until an entire line has been typed, or a signal has been received. Also, no matter how many bytes are requested in the read call, at most one line is returned. It is not, however, necessary to read a whole line at once; any number of bytes, even one, may be requested in a read without losing information.</p>
<p>{<code>MAX_CANON</code>} is a limit on the number of bytes in a line. The behavior of the system when this limit is exceeded is the same as when the input queue limit {<code>MAX_INPUT</code>}, is exceeded.</p>
<p>Erase and kill processing occur when either of two special characters, the <code>ERASE</code> and <code>KILL</code> characters (see the Special Characters section), is received. This processing affects data in the input queue that has not yet been delimited by a newline <code>NL</code>, <code>EOF</code>, or <code>EOL</code> character. This un-delimited data makes up the current line. The <code>ERASE</code> character deletes the last character in the current line, if there is any. The <code>KILL</code> character deletes all data in the current line, if there is any. The <code>ERASE</code> and <code>KILL</code> characters have no effect if there is no data in the current line. The <code>ERASE</code> and <code>KILL</code> characters themselves are not placed in the input queue.</p> <h3>Noncanonical Mode Input Processing</h3>
<p>In noncanonical mode input processing, input bytes are not assembled into lines, and erase and kill processing does not occur. The values of the <code>VMIN</code> and <code>VTIME</code> members of the <var>c_cc</var> array are used to determine how to process the bytes received.</p>
<p><code>MIN</code> represents the minimum number of bytes that should be received when the <a href="/docs/linux/man/2-read/">read</a>(2) function successfully returns. <code>TIME</code> is a timer of 0.1 second granularity that is used to time out bursty and short term data transmissions. If <code>MIN</code> is greater than <code>{</code> <code>MAX_INPUT</code>}, the response to the request is undefined. The four possible values for <code>MIN</code> and <code>TIME</code> and their interactions are described below.</p> <h3>Case A: MIN &gt; 0, TIME &gt; 0</h3>
<p>In this case <code>TIME</code> serves as an inter-byte timer and is activated after the first byte is received. Since it is an inter-byte timer, it is reset after a byte is received. The interaction between <code>MIN</code> and <code>TIME</code> is as follows: as soon as one byte is received, the inter-byte timer is started. If <code>MIN</code> bytes are received before the inter-byte timer expires (remember that the timer is reset upon receipt of each byte), the read is satisfied. If the timer expires before <code>MIN</code> bytes are received, the characters received to that point are returned to the user. Note that if <code>TIME</code> expires at least one byte is returned because the timer would not have been enabled unless a byte was received. In this case (<code>MIN</code> &gt; 0, <code>TIME</code> &gt; 0) the read blocks until the <code>MIN</code> and <code>TIME</code> mechanisms are activated by the receipt of the first byte, or a signal is received. If data is in the buffer at the time of the <code>read</code>(), the result is as if data had been received immediately after the <code>read</code>().</p> <h3>Case B: MIN &gt; 0, TIME = 0</h3>
<p>In this case, since the value of <code>TIME</code> is zero, the timer plays no role and only <code>MIN</code> is significant. A pending read is not satisfied until <code>MIN</code> bytes are received (i.e., the pending read blocks until <code>MIN</code> bytes are received), or a signal is received. A program that uses this case to read record-based terminal <code>I/O</code> may block indefinitely in the read operation.</p> <h3>Case C: MIN = 0, TIME &gt; 0</h3>
<p>In this case, since <code>MIN</code> = 0, <code>TIME</code> no longer represents an inter-byte timer. It now serves as a read timer that is activated as soon as the read function is processed. A read is satisfied as soon as a single byte is received or the read timer expires. Note that in this case if the timer expires, no bytes are returned. If the timer does not expire, the only way the read can be satisfied is if a byte is received. In this case the read will not block indefinitely waiting for a byte; if no byte is received within <code>TIME</code>*0.1 seconds after the read is initiated, the read returns a value of zero, having read no data. If data is in the buffer at the time of the read, the timer is started as if data had been received immediately after the read.</p> <h3>Case D: MIN = 0, TIME = 0</h3>
<p>The minimum of either the number of bytes requested or the number of bytes currently available is returned without waiting for more bytes to be input. If no characters are available, read returns a value of zero, having read no data.</p> <h3>Writing Data and Output Processing</h3>
<p>When a process writes one or more bytes to a terminal device file, they are processed according to the <var>c_oflag</var> field (see the Output Modes section). The implementation may provide a buffering mechanism; as such, when a call to <code>write</code>() completes, all of the bytes written have been scheduled for transmission to the device, but the transmission will not necessarily have been completed.</p> <h3>Special Characters</h3>
<p>Certain characters have special functions on input or output or both. These functions are summarized as follows:</p>
<dl> 
<dt><code>INTR</code></dt> 
<dd>Special character on input and is recognized if the <code>ISIG</code> flag (see the Local Modes section) is enabled. Generates a <code>SIGINT</code> signal which is sent to all processes in the foreground process group for which the terminal is the controlling terminal. If <code>ISIG</code> is set, the <code>INTR</code> character is discarded when processed.</dd> 
<dt><code>QUIT</code></dt> 
<dd>Special character on input and is recognized if the <code>ISIG</code> flag is enabled. Generates a <code>SIGQUIT</code> signal which is sent to all processes in the foreground process group for which the terminal is the controlling terminal. If <code>ISIG</code> is set, the <code>QUIT</code> character is discarded when processed.</dd> 
<dt><code>ERASE</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Erases the last character in the current line; see Canonical Mode Input Processing. It does not erase beyond the start of a line, as delimited by an <code>NL</code>, <code>EOF</code>, or <code>EOL</code> character. If <code>ICANON</code> is set, the <code>ERASE</code> character is discarded when processed.</dd> 
<dt><code>KILL</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Deletes the entire line, as delimited by a <code>NL</code>, <code>EOF</code>, or <code>EOL</code> character. If <code>ICANON</code> is set, the <code>KILL</code> character is discarded when processed.</dd> 
<dt><code>EOF</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. When received, all the bytes waiting to be read are immediately passed to the process, without waiting for a newline, and the <code>EOF</code> is discarded. Thus, if there are no bytes waiting (that is, the <code>EOF</code> occurred at the beginning of a line), a byte count of zero is returned from the <code>read</code>(), representing an end-of-file indication. If <code>ICANON</code> is set, the <code>EOF</code> character is discarded when processed.</dd> 
<dt><code>NL</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. It is the line delimiter ‘<code>\n</code>’.</dd> 
<dt><code>EOL</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Is an additional line delimiter, like <code>NL</code>.</dd> 
<dt><code>SUSP</code></dt> 
<dd>If the <code>ISIG</code> flag is enabled, receipt of the <code>SUSP</code> character causes a <code>SIGTSTP</code> signal to be sent to all processes in the foreground process group for which the terminal is the controlling terminal, and the <code>SUSP</code> character is discarded when processed.</dd> 
<dt><code>STOP</code></dt> 
<dd>Special character on both input and output and is recognized if the <code>IXON</code> (output control) or <code>IXOFF</code> (input control) flag is set. Can be used to temporarily suspend output. It is useful with fast terminals to prevent output from disappearing before it can be read. If <code>IXON</code> is set, the <code>STOP</code> character is discarded when processed.</dd> 
<dt><code>START</code></dt> 
<dd>Special character on both input and output and is recognized if the <code>IXON</code> (output control) or <code>IXOFF</code> (input control) flag is set. Can be used to resume output that has been suspended by a <code>STOP</code> character. If <code>IXON</code> is set, the <code>START</code> character is discarded when processed.</dd> 
<dt><code>CR</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set; it is the ‘<code>\r</code>’, as denoted in the C Standard {2}. When <code>ICANON</code> and <code>ICRNL</code> are set and <code>IGNCR</code> is not set, this character is translated into a <code>NL</code>, and has the same effect as a <code>NL</code> character.</dd>
</dl>
<p>The following special characters are extensions defined by this system and are not a part of IEEE Std 1003.1 (“POSIX.1”) termios.</p>
<dl> 
<dt><code>EOL2</code></dt> 
<dd>Secondary <code>EOL</code> character. Same function as <code>EOL</code>.</dd> 
<dt><code>WERASE</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Erases the last word in the current line according to one of two algorithms. If the <code>ALTWERASE</code> flag is not set, first any preceding whitespace is erased, and then the maximal sequence of non-whitespace characters. If <code>ALTWERASE</code> is set, first any preceding whitespace is erased, and then the maximal sequence of alphabetic/underscores or non alphabetic/underscores. As a special case in this second algorithm, the first previous non-whitespace character is skipped in determining whether the preceding word is a sequence of alphabetic/underscores. This sounds confusing but turns out to be quite practical.</dd> 
<dt><code>REPRINT</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Causes the current input edit line to be retyped.</dd> 
<dt><code>DSUSP</code></dt> 
<dd>Has similar actions to the <code>SUSP</code> character, except that the <code>SIGTSTP</code> signal is delivered when one of the processes in the foreground process group issues a <code>read</code>() to the controlling terminal.</dd> 
<dt><code>LNEXT</code></dt> 
<dd>Special character on input and is recognized if the <code>IEXTEN</code> flag is set. Receipt of this character causes the next character to be taken literally.</dd> 
<dt><code>DISCARD</code></dt> 
<dd>Special character on input and is recognized if the <code>IEXTEN</code> flag is set. Receipt of this character toggles the flushing of terminal output.</dd> 
<dt><code>STATUS</code></dt> 
<dd>Special character on input and is recognized if the <code>ICANON</code> flag is set. Receipt of this character causes a <code>SIGINFO</code> signal to be sent to the foreground process group of the terminal. Also, if the <code>NOKERNINFO</code> flag is not set, it causes the kernel to write a status message to the terminal that displays the current load average, the name of the command in the foreground, its process ID, the symbolic wait channel, the number of user and system seconds used, the percentage of cpu the process is getting, and the resident set size of the process.</dd>
</dl>
<p>The <code>NL</code> and <code>CR</code> characters cannot be changed. The values for all the remaining characters can be set and are described later in the document under Special Control Characters.</p>
<p>Special character functions associated with changeable special control characters can be disabled individually by setting their value to <code>{_POSIX_VDISABLE}</code>; see Special Control Characters.</p>
<p>If two or more special characters have the same value, the function performed when that character is received is undefined.</p> <h3>Modem Disconnect</h3>
<p>If a modem disconnect is detected by the terminal interface for a controlling terminal, and if <code>CLOCAL</code> is not set in the <var>c_cflag</var> field for the terminal, the <code>SIGHUP</code> signal is sent to the controlling process associated with the terminal. Unless other arrangements have been made, this causes the controlling process to terminate. Any subsequent call to the <code>read</code>() function returns the value zero, indicating end of file. Thus, processes that read a terminal file and test for end-of-file can terminate appropriately after a disconnect. Any subsequent <code>write</code>() to the terminal device returns -1, with <var>errno</var> set to <code>EIO</code>, until the device is closed.</p> <h2>General Terminal Interface</h2> <h3>Closing a Terminal Device File</h3>
<p>The last process to close a terminal device file causes any output to be sent to the device and any input to be discarded. Then, if <code>HUPCL</code> is set in the control modes, and the communications port supports a disconnect function, the terminal device performs a disconnect.</p> <h3>Parameters That Can Be Set</h3>
<p>Routines that need to control certain terminal I/O characteristics do so by using the termios structure as defined in the header <code>&lt;termios.h&gt;</code>. This structure contains minimally four scalar elements of bit flags and one array of special characters. The scalar flag elements are named: <var>c_iflag</var>, <var>c_oflag</var>, <var>c_cflag</var>, and <var>c_lflag</var>. The character array is named <var>c_cc</var>, and its maximum index is <code>NCCS</code>.</p> <h3>Input Modes</h3>
<p>Values of the <var>c_iflag</var> field describe the basic terminal input control, and are composed of following masks:</p>
 <dl> 
<dt><code>IGNBRK</code></dt> 
<dd>/* ignore BREAK condition */</dd> 
<dt><code>BRKINT</code></dt> 
<dd>/* map BREAK to SIGINTR */</dd> 
<dt><code>IGNPAR</code></dt> 
<dd>/* ignore (discard) parity errors */</dd> 
<dt><code>PARMRK</code></dt> 
<dd>/* mark parity and framing errors */</dd> 
<dt><code>INPCK</code></dt> 
<dd>/* enable checking of parity errors */</dd> 
<dt><code>ISTRIP</code></dt> 
<dd>/* strip 8th bit off chars */</dd> 
<dt><code>INLCR</code></dt> 
<dd>/* map NL into CR */</dd> 
<dt><code>IGNCR</code></dt> 
<dd>/* ignore CR */</dd> 
<dt><code>ICRNL</code></dt> 
<dd>/* map CR to NL (ala CRMOD) */</dd> 
<dt><code>IXON</code></dt> 
<dd>/* enable output flow control */</dd> 
<dt><code>IXOFF</code></dt> 
<dd>/* enable input flow control */</dd> 
<dt><code>IXANY</code></dt> 
<dd>/* any char will restart after stop */</dd> 
<dt><code>IMAXBEL</code></dt> 
<dd>/* ring bell on input queue full */</dd>
</dl> <p>In the context of asynchronous serial data transmission, a break condition is defined as a sequence of zero-valued bits that continues for more than the time to send one byte. The entire sequence of zero-valued bits is interpreted as a single break condition, even if it continues for a time equivalent to more than one byte. In contexts other than asynchronous serial data transmission the definition of a break condition is implementation defined.</p>
<p>If <code>IGNBRK</code> is set, a break condition detected on input is ignored, that is, not put on the input queue and therefore not read by any process. If <code>IGNBRK</code> is not set and <code>BRKINT</code> is set, the break condition flushes the input and output queues and if the terminal is the controlling terminal of a foreground process group, the break condition generates a single <code>SIGINT</code> signal to that foreground process group. If neither <code>IGNBRK</code> nor <code>BRKINT</code> is set, a break condition is read as a single ‘<code>\0</code>’, or if <code>PARMRK</code> is set, as ‘<code>\377</code>’, ‘<code>\0</code>’, ‘<code>\0</code>’.</p>
<p>If <code>IGNPAR</code> is set, a byte with a framing or parity error (other than break) is ignored.</p>
<p>If <code>PARMRK</code> is set, and <code>IGNPAR</code> is not set, a byte with a framing or parity error (other than break) is given to the application as the three-character sequence ‘<code>\377</code>’, ‘<code>\0</code>’, X, where ‘<code>\377</code>’, ‘<code>\0</code>’ is a two-character flag preceding each sequence and X is the data of the character received in error. To avoid ambiguity in this case, if <code>ISTRIP</code> is not set, a valid character of ‘<code>\377</code>’ is given to the application as ‘<code>\377</code>’, ‘<code>\377</code>’. If neither <code>PARMRK</code> nor <code>IGNPAR</code> is set, a framing or parity error (other than break) is given to the application as a single character ‘<code>\0</code>’.</p>
<p>If <code>INPCK</code> is set, input parity checking is enabled. If <code>INPCK</code> is not set, input parity checking is disabled, allowing output parity generation without input parity errors. Note that whether input parity checking is enabled or disabled is independent of whether parity detection is enabled or disabled (see Control Modes). If parity detection is enabled but input parity checking is disabled, the hardware to which the terminal is connected recognizes the parity bit, but the terminal special file does not check whether this bit is set correctly or not.</p>
<p>If <code>ISTRIP</code> is set, valid input bytes are first stripped to seven bits, otherwise all eight bits are processed.</p>
<p>If <code>INLCR</code> is set, a received <code>NL</code> character is translated into a <code>CR</code> character. If <code>IGNCR</code> is set, a received <code>CR</code> character is ignored (not read). If <code>IGNCR</code> is not set and <code>ICRNL</code> is set, a received <code>CR</code> character is translated into a <code>NL</code> character.</p>
<p>If <code>IXON</code> is set, start/stop output control is enabled. A received <code>STOP</code> character suspends output and a received <code>START</code> character restarts output. If <code>IXANY</code> is also set, then any character may restart output. When <code>IXON</code> is set, <code>START</code> and <code>STOP</code> characters are not read, but merely perform flow control functions. When <code>IXON</code> is not set, the <code>START</code> and <code>STOP</code> characters are read.</p>
<p>If <code>IXOFF</code> is set, start/stop input control is enabled. The system shall transmit one or more <code>STOP</code> characters, which are intended to cause the terminal device to stop transmitting data, as needed to prevent the input queue from overflowing and causing the undefined behavior described in Input Processing and Reading Data, and shall transmit one or more <code>START</code> characters, which are intended to cause the terminal device to resume transmitting data, as soon as the device can continue transmitting data without risk of overflowing the input queue. The precise conditions under which <code>STOP</code> and <code>START</code> characters are transmitted are implementation defined.</p>
<p>If <code>IMAXBEL</code> is set and the input queue is full, subsequent input shall cause an ASCII <code>BEL</code> character to be transmitted to the output queue.</p>
<p>The initial input control value after <code>open</code>() is implementation defined.</p> <h3>Output Modes</h3>
<p>Values of the <var>c_oflag</var> field describe the basic terminal output control, and are composed of the following masks:</p>
 <dl> 
<dt><code>OPOST</code></dt> 
<dd>/* enable following output processing */</dd> 
<dt><code>ONLCR</code></dt> 
<dd>/* map NL to CR-NL (ala <code>CRMOD</code>) */</dd> 
<dt><code>OCRNL</code></dt> 
<dd>/* map CR to NL */</dd> 
<dt><code>TABDLY</code></dt> 
<dd>/* tab delay mask */</dd> 
<dt><code>TAB0</code></dt> 
<dd>/* no tab delay and expansion */</dd> 
<dt><code>TAB3</code></dt> 
<dd>/* expand tabs to spaces */</dd> 
<dt><code>ONOEOT</code></dt> 
<dd>/* discard <code>EOT</code>'s ‘<code>^D</code>’ on output) */</dd> 
<dt><code>ONOCR</code></dt> 
<dd>/* do not transmit CRs on column 0 */</dd> 
<dt><code>ONLRET</code></dt> 
<dd>/* on the terminal NL performs the CR function */</dd>
</dl> <p>If <code>OPOST</code> is set, the remaining flag masks are interpreted as follows; otherwise characters are transmitted without change.</p>
<p>If <code>ONLCR</code> is set, newlines are translated to carriage return, linefeeds.</p>
<p>If <code>OCRNL</code> is set, carriage returns are translated to newlines.</p>
<p>The <code>TABDLY</code> bits specify the tab delay. The <var>c_oflag</var> is masked with <code>TABDLY</code> and compared with the values <code>TAB0</code> or <code>TAB3</code>. If <code>TAB3</code> is set, tabs are expanded to the appropriate number of spaces (assuming 8 column tab stops).</p>
<p>If <code>ONOEOT</code> is set, ASCII <code>EOT</code>'s are discarded on output.</p>
<p>If <code>ONOCR</code> is set, no CR character is transmitted when at column 0 (first position).</p>
<p>If <code>ONLRET</code> is set, the NL character is assumed to do the carriage-return function; the column pointer will be set to 0.</p> <h3>Control Modes</h3>
<p>Values of the <var>c_cflag</var> field describe the basic terminal hardware control, and are composed of the following masks. Not all values specified are supported by all hardware.</p>
 <dl> 
<dt><code>CSIZE</code></dt> 
<dd>/* character size mask */</dd> 
<dt><code>CS5</code></dt> 
<dd>/* 5 bits (pseudo) */</dd> 
<dt><code>CS6</code></dt> 
<dd>/* 6 bits */</dd> 
<dt><code>CS7</code></dt> 
<dd>/* 7 bits */</dd> 
<dt><code>CS8</code></dt> 
<dd>/* 8 bits */</dd> 
<dt><code>CSTOPB</code></dt> 
<dd>/* send 2 stop bits */</dd> 
<dt><code>CREAD</code></dt> 
<dd>/* enable receiver */</dd> 
<dt><code>PARENB</code></dt> 
<dd>/* parity enable */</dd> 
<dt><code>PARODD</code></dt> 
<dd>/* odd parity, else even */</dd> 
<dt><code>HUPCL</code></dt> 
<dd>/* hang up on last close */</dd> 
<dt><code>CLOCAL</code></dt> 
<dd>/* ignore modem status lines */</dd> 
<dt><code>CCTS_OFLOW</code></dt> 
<dd>/* <code>CTS</code> flow control of output */</dd> 
<dt><code>CRTSCTS</code></dt> 
<dd>/* same as <code>CCTS_OFLOW</code> */</dd> 
<dt><code>CRTS_IFLOW</code></dt> 
<dd>/* RTS flow control of input */</dd> 
<dt><code>MDMBUF</code></dt> 
<dd>/* flow control output via Carrier */</dd>
</dl> <p>The <code>CSIZE</code> bits specify the byte size in bits for both transmission and reception. The <var>c_cflag</var> is masked with <code>CSIZE</code> and compared with the values <code>CS5</code>, <code>CS6</code>, <code>CS7</code>, or <code>CS8</code>. This size does not include the parity bit, if any. If <code>CSTOPB</code> is set, two stop bits are used, otherwise one stop bit. For example, at 110 baud, two stop bits are normally used.</p>
<p>If <code>CREAD</code> is set, the receiver is enabled. Otherwise, no character is received. Not all hardware supports this bit. In fact, this flag is pretty silly and if it were not part of the <code>termios</code> specification it would be omitted.</p>
<p>If <code>PARENB</code> is set, parity generation and detection are enabled and a parity bit is added to each character. If parity is enabled, <code>PARODD</code> specifies odd parity if set, otherwise even parity is used.</p>
<p>If <code>HUPCL</code> is set, the modem control lines for the port are lowered when the last process with the port open closes the port or the process terminates. The modem connection is broken.</p>
<p>If <code>CLOCAL</code> is set, a connection does not depend on the state of the modem status lines. If <code>CLOCAL</code> is clear, the modem status lines are monitored.</p>
<p>Under normal circumstances, a call to the <code>open</code>() function waits for the modem connection to complete. However, if the <code>O_NONBLOCK</code> flag is set or if <code>CLOCAL</code> has been set, the <code>open</code>() function returns immediately without waiting for the connection.</p>
<p>The <code>CCTS_OFLOW</code> (<code>CRTSCTS</code>) flag is currently unused.</p>
<p>If <code>MDMBUF</code> is set then output flow control is controlled by the state of Carrier Detect.</p>
<p>If the object for which the control modes are set is not an asynchronous serial connection, some of the modes may be ignored; for example, if an attempt is made to set the baud rate on a network connection to a terminal on another host, the baud rate may or may not be set on the connection between that terminal and the machine it is directly connected to.</p> <h3>Local Modes</h3>
<p>Values of the <var>c_lflag</var> field describe the control of various functions, and are composed of the following masks.</p>
 <dl> 
<dt><code>ECHOKE</code></dt> 
<dd>/* visual erase for line kill */</dd> 
<dt><code>ECHOE</code></dt> 
<dd>/* visually erase chars */</dd> 
<dt><code>ECHO</code></dt> 
<dd>/* enable echoing */</dd> 
<dt><code>ECHONL</code></dt> 
<dd>/* echo <code>NL</code> even if <code>ECHO</code> is off */</dd> 
<dt><code>ECHOPRT</code></dt> 
<dd>/* visual erase mode for hardcopy */</dd> 
<dt><code>ECHOCTL</code></dt> 
<dd>/* echo control chars as ^(Char) */</dd> 
<dt><code>ISIG</code></dt> 
<dd>/* enable signals <code>INTR</code>, <code>QUIT</code>, <code>[D]SUSP</code> */</dd> 
<dt><code>ICANON</code></dt> 
<dd>/* canonicalize input lines */</dd> 
<dt><code>ALTWERASE</code></dt> 
<dd>/* use alternate <code>WERASE</code> algorithm */</dd> 
<dt><code>IEXTEN</code></dt> 
<dd>/* enable <code>DISCARD</code> and <code>LNEXT</code> */</dd> 
<dt><code>EXTPROC</code></dt> 
<dd>/* external processing */</dd> 
<dt><code>TOSTOP</code></dt> 
<dd>/* stop background jobs from output */</dd> 
<dt><code>FLUSHO</code></dt> 
<dd>/* output being flushed (state) */</dd> 
<dt><code>NOKERNINFO</code></dt> 
<dd>/* no kernel output from <code>VSTATUS</code> */</dd> 
<dt><code>PENDIN</code></dt> 
<dd>/* XXX retype pending input (state) */</dd> 
<dt><code>NOFLSH</code></dt> 
<dd>/* don't flush after interrupt */</dd>
</dl> <p>If <code>ECHO</code> is set, input characters are echoed back to the terminal. If <code>ECHO</code> is not set, input characters are not echoed.</p>
<p>If <code>ECHOE</code> and <code>ICANON</code> are set, the <code>ERASE</code> character causes the terminal to erase the last character in the current line from the display, if possible. If there is no character to erase, an implementation may echo an indication that this was the case or do nothing.</p>
<p>If <code>ECHOK</code> and <code>ICANON</code> are set, the <code>KILL</code> character causes the current line to be discarded and the system echoes the ‘<code>\n</code>’ character after the <code>KILL</code> character.</p>
<p>If <code>ECHOKE</code> and <code>ICANON</code> are set, the <code>KILL</code> character causes the current line to be discarded and the system causes the terminal to erase the line from the display.</p>
<p>If <code>ECHOPRT</code> and <code>ICANON</code> are set, the system assumes that the display is a printing device and prints a backslash and the erased characters when processing <code>ERASE</code> characters, followed by a forward slash.</p>
<p>If <code>ECHOCTL</code> is set, the system echoes control characters in a visible fashion using a caret followed by the control character.</p>
<p>If <code>ALTWERASE</code> is set, the system uses an alternative algorithm for determining what constitutes a word when processing <code>WERASE</code> characters (see <code>WERASE</code>).</p>
<p>If <code>ECHONL</code> and <code>ICANON</code> are set, the ‘<code>\n</code>’ character echoes even if <code>ECHO</code> is not set.</p>
<p>If <code>ICANON</code> is set, canonical processing is enabled. This enables the erase and kill edit functions, and the assembly of input characters into lines delimited by <code>NL</code>, <code>EOF</code>, and <code>EOL</code>, as described in Canonical Mode Input Processing.</p>
<p>If <code>ICANON</code> is not set, read requests are satisfied directly from the input queue. A read is not satisfied until at least <code>MIN</code> bytes have been received or the timeout value <code>TIME</code> expired between bytes. The time value represents tenths of seconds. See Noncanonical Mode Input Processing for more details.</p>
<p>If <code>ISIG</code> is set, each input character is checked against the special control characters <code>INTR</code>, <code>QUIT</code>, and <code>SUSP</code> (job control only). If an input character matches one of these control characters, the function associated with that character is performed. If <code>ISIG</code> is not set, no checking is done. Thus these special input functions are possible only if <code>ISIG</code> is set.</p>
<p>If <code>IEXTEN</code> is set, implementation-defined functions are recognized from the input data. How <code>IEXTEN</code> being set interacts with <code>ICANON</code>, <code>ISIG</code>, <code>IXON</code>, or <code>IXOFF</code> is implementation defined. If <code>IEXTEN</code> is not set, then implementation-defined functions are not recognized, and the corresponding input characters are not processed as described for <code>ICANON</code>, <code>ISIG</code>, <code>IXON</code>, and <code>IXOFF</code>.</p>
<p>If <code>NOFLSH</code> is set, the normal flush of the input and output queues associated with the <code>INTR</code>, <code>QUIT</code>, and <code>SUSP</code> characters are not be done.</p>
<p>If <code>TOSTOP</code> is set, the signal <code>SIGTTOU</code> is sent to the process group of a process that tries to write to its controlling terminal if it is not in the foreground process group for that terminal. This signal, by default, stops the members of the process group. Otherwise, the output generated by that process is output to the current output stream. Processes that are blocking or ignoring <code>SIGTTOU</code> signals are excepted and allowed to produce output and the <code>SIGTTOU</code> signal is not sent.</p>
<p>If <code>NOKERNINFO</code> is set, the kernel does not produce a status message when processing <code>STATUS</code> characters (see <code>STATUS</code>).</p> <h3>Special Control Characters</h3>
<p>The special control characters values are defined by the array <var>c_cc</var>. This table lists the array index, the corresponding special character, and the system default value. For an accurate list of the system defaults, consult the header file <code>&lt;sys/ttydefaults.h&gt;</code>.</p>

<table> <tr> <td><i>Index Name</i></td> <td>Special Character</td> <td>Default Value</td> </tr> <tr> <td><code>VEOF</code></td> <td>EOF</td> <td>^D</td> </tr> <tr> <td><code>VEOL</code></td> <td>EOL</td> <td>_POSIX_VDISABLE</td> </tr> <tr> <td><code>VEOL2</code></td> <td>EOL2</td> <td>_POSIX_VDISABLE</td> </tr> <tr> <td><code>VERASE</code></td> <td>ERASE</td> <td>^? ‘<code>\177</code>’</td> </tr> <tr> <td><code>VWERASE</code></td> <td>WERASE</td> <td>^W</td> </tr> <tr> <td><code>VKILL</code></td> <td>KILL</td> <td>^U</td> </tr> <tr> <td><code>VREPRINT</code></td> <td>REPRINT</td> <td>^R</td> </tr> <tr> <td><code>VINTR</code></td> <td>INTR</td> <td>^C</td> </tr> <tr> <td><code>VQUIT</code></td> <td>QUIT</td> <td>^\\ ‘<code>\34</code>’</td> </tr> <tr> <td><code>VSUSP</code></td> <td>SUSP</td> <td>^Z</td> </tr> <tr> <td><code>VDSUSP</code></td> <td>DSUSP</td> <td>^Y</td> </tr> <tr> <td><code>VSTART</code></td> <td>START</td> <td>^Q</td> </tr> <tr> <td><code>VSTOP</code></td> <td>STOP</td> <td>^S</td> </tr> <tr> <td><code>VLNEXT</code></td> <td>LNEXT</td> <td>^V</td> </tr> <tr> <td><code>VDISCARD</code></td> <td>DISCARD</td> <td>^O</td> </tr> <tr> <td><code>VMIN</code></td> <td>---</td> <td>1</td> </tr> <tr> <td><code>VTIME</code></td> <td>---</td> <td>0</td> </tr> <tr> <td><code>VSTATUS</code></td> <td>STATUS</td> <td>^T</td> </tr>
</table>
<p>If the value of one of the changeable special control characters (see Special Characters) is <code>{_POSIX_VDISABLE}</code>, that function is disabled; that is, no input data is recognized as the disabled special character. If <code>ICANON</code> is not set, the value of <code>{_POSIX_VDISABLE}</code> has no special meaning for the <code>VMIN</code> and <code>VTIME</code> entries of the <var>c_cc</var> array.</p>
<p>The initial values of the flags and control characters after <code>open</code>() is set according to the values in the header <code>&lt;sys/ttydefaults.h&gt;</code>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-stty/">stty</a>(1), <a href="/docs/linux/man/3-tcgetsid/">tcgetsid</a>(3), <a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a>(3), <a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a>(3), tcsetsid(3), <a href="/docs/linux/man/4-tty/">tty</a>(4)</p>
