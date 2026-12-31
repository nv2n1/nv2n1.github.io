---

title: "gpsfake(1)"
name: "gpsfake"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsfake/"
description: "gpsfake – test harness for gpsd, simulating a GNSS receiver"
---

<p>gpsfake – test harness for gpsd, simulating a GNSS receiver</p> <h2>SYNOPSIS</h2>
<p>gpsfake [OPTIONS] infile</p><p>gpsfake -h</p><p>gpsfake -V</p><h2>DESCRIPTION</h2>
<p><b>gpsfake</b> is a test harness for <b>gpsd</b> and its clients. It opens a pty (pseudo-TTY), launches a <b>gpsd</b> instance that thinks the slave side of the pty is its GNSS device, and repeatedly feeds the contents of one or more test logfiles through the master side to the GNSS receiver. If there are multiple logfiles, sentences from them are interleaved in the order the files are specified.</p>
<p><b>gpsfake</b> does not require root privileges, but will run fine as root. It can be run concurrently with a production <b>gpsd</b> instance without causing problems, as long as you use the <b>-P</b> option. Running under sudo will cause minor loss of functionality.</p>
<p>The logfiles may contain packets in any supported format, including in particular NMEA, SiRF, TSIP, or Zodiac. Leading lines beginning with # will be treated as comments and ignored, except in the following special cases.</p>
<p>These are interpreted directly by <b>gpsfake</b>:</p>

<p>•a comment of the form <b>#Serial: [0-9] [78][NOE][12]</b> may be used to set serial parameters for the log - baud rate, word length, stop bits.</p>

<p>•a comment of the form <b>#Transport: UDP</b> may be used to fake a UDP source rather than the normal pty.</p>

<p>•a comment of the form <b>#Transport: TCP</b> may be used to fake a TCP source rather than the normal pty.</p>
<p>These are interpreted directly by <b>gpsd</b>:</p>

<p>•a comment of the form <b># Date: yyyy-mm-dd</b> (ISO8601 date format) may be used to set the initial date for the log.</p>
<p>The <b>gpsd</b> instance is run in foreground. The thread sending fake GNSS data to the daemon is run in background.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-1</b>, <b>--singleshot</b></p>
<p>The logfile is interpreted once only rather than repeatedly. This option is intended to facilitate regression testing.</p>
<p><b>-b</b>, <b>--baton</b></p>
<p>Enable a twirling-baton progress indicator on standard error. At termination, it reports elapsed time.</p>
<p><b>-c COUNT</b>, <b>--cycle COUNT</b></p>
<p>Sets the delay between sentences in seconds. Fractional values of seconds are legal. The default is zero (no delay).</p>
<p><b>-d LVL</b>, <b>--debug LVL</b></p>
<p>Pass a <b>-D</b> option to the daemon: thus <b>-D</b> <b>4</b> is shorthand for <b>-o=&quot;-D 4&quot;</b>.</p>
<p><b>-g</b>, <b>-G</b>, <b>--gdb</b>, <b>--lldb</b></p>
<p>Use the monitor facility to run the <b>gpsd</b> instance within <b>gpsfake</b> under control of <b>gdb</b> or <b>lldb</b>, respectively. They also disable the timeout on daemon inactivity, to allow for breakpointing. If necessary, the timeout can be reenabled by a subsequent <b>-W</b> or <b>--wait</b> . If <b>xterm</b> and $DISPLAY are available, these options launch the debugger in a separate <b>xterm</b> window, to separate the debugger dialog from the program output, but otherwise run it directly. In the <b>gdb</b> case, <b>-tui</b> is used with <b>xterm</b> but not otherwise, since curses and program output don’t play nicely together. Although <b>lldb</b> lacks an equivalent option, some versions have a 'gui' command.</p>
<p><b>-i</b>, <b>--promptme</b></p>
<p>Single-step through logfiles. It dumps the line or packet number (and the sentence if the protocol is textual) followed by &quot;? &quot;. Only when the user keys Enter is the line actually fed to <b>gpsd</b>.</p>
<p><b>-l</b>, <b>--linedump</b></p>
<p>Print a line or packet number just before each sentence is fed to the daemon. If the sentence is textual (e.g. NMEA), the text is printed as well. If not, the packet will be printed in hexadecimal (except for RTCM packets, which aren’t dumped at all). This option is useful for checking that <b>gpsfake</b> is getting packet boundaries right.</p>
<p><b>-m PROG</b>, <b>--monitor PROG</b></p>
<p>Specify a monitor program (PROG) inside which the daemon should be run. This option is intended to be used with <b><a href="/docs/linux/man/1-valgrind/">valgrind</a></b>(1) , <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) and similar programs.</p>
<p><b>-n</b>, <b>--nowait</b></p>
<p>Pass <b>-n</b> to the daemon to start the daemon reading the GNSS receiver without waiting for a client (equivalent to <b>-o=&quot;-n&quot;</b>).</p>
<p><b>-o=&quot;OPTS&quot;</b>, <b>--option=&quot;OPTS&quot;</b></p>
<p>Specify options to pass to the daemon. The equal sign (=) and quotes are required so that <b>gpsd</b> options are not confused with <b>gpsfake</b> options. To start the daemon reading the GNSS receiver without waiting for a client use <b>-o=&quot;-n&quot;</b> (equivalent to the <b>-n</b>) which passes <b>-n</b> to the <b>gpsd</b> daemon. The option <b>-o=&quot;-D 4&quot;</b> passes a <b>-D 4</b> to the daemon, equivalent to the using <b>-D 4</b>.</p>
<p><b>-p</b>, <b>--pipe</b></p>
<p>Sets watcher mode and dump the NMEA and GPSD notifications generated by the log to standard output. This is useful for regression testing.</p>
<p><b>-P PORT</b>, <b>--port PORT</b></p>
<p>Sets the daemon’s listening port to PORT.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Tell <b>gpsfake</b> to suppress normal progress output and thus act in a quiet manner.</p>
<p><b>-r STR</b>, <b>--clientinit STR</b></p>
<p>Specify an initialization command to use in pipe mode. The default is <b>?WATCH={&quot;enable&quot;:true,&quot;json&quot;:true}</b>.</p>
<p><b>-s SPEED</b>, <b>--speed SPEED</b></p>
<p>Sets the baud rate for the slave tty. The default is 4800.</p>
<p><b>-S</b>, <b>--slow</b></p>
<p>Tells <b>gpsfake</b> to insert realistic delays in the test input rather than trying to stuff it through the daemon as fast as possible. This will make the test(s) run much slower, but avoids flaky failures due to machine load and possible race conditions in the pty layer.</p>
<p><b>-t</b>, <b>--tcp</b></p>
<p>Forces the test framework to use TCP rather than pty devices. Besides being a test of TCP source handling, this may be useful for testing from within chroot jails where access to pty devices is locked out.</p>
<p><b>-T</b>, <b>--sysinfo</b></p>
<p>Makes <b>gpsfake</b> print some system information and then exit.</p>
<p><b>-u</b>, <b>--udp</b></p>
<p>Forces the test framework to use UDP rather than pty devices. Besides being a test of UDP source handling, this may be useful for testing from within chroot jails where access to pty devices is locked out.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose progress reports to stderr. Use multiple times to increase verbosity. It is mainly useful for debugging <b>gpsfake</b> itself.</p>
<p><b>-w SEC</b>, <b>--wait SEC</b></p>
<p>Set the timeout on daemon inactivity, in seconds. The default timeout is 60 seconds, and a value of 0 suppresses the timeout altogether. Note that the actual timeout is longer due to internal delays, typically by about 20 seconds.</p>
<p><b>-x</b>, <b>--predump</b></p>
<p>Dump packets as <b>gpsfake</b> gathers them. It is mainly useful for debugging <b>gpsfake</b> itself.</p>
<p>The last argument(s) must be the name of a file or files containing the data to be cycled at the device. <b>gpsfake</b> will print a notification each time it cycles.</p>
<p>Normally, <b>gpsfake</b> creates a pty for each logfile and passes the slave side of the device to the daemon. If the header comment in the logfile contains the string &quot;UDP&quot;, packets are instead shipped via UDP port 5000 to the address 192.168.0.1.255. You can monitor the packet with <b>tcpdump</b> this way:</p>
 <pre>tcpdump -s0 -n -A -i lo udp and port 5000</pre> <h2>MAGIC COMMENTS</h2>
<p>Certain magic comments in test load headers can change the conditions of the test. These are:</p>
<p><b>Serial</b></p>
<p>May contain a serial-port setting such as 4800 7N2 - baud rate followed by 7 or 8 for byte length, N or O or E for parity and 1 or 2 for stop bits. The test is run with those settings on the slave port that the daemon sees.</p>
<p><b>Transport</b></p>
<p>Values 'TCP' and 'UDP' force the use of TCP and UDP feeds respectively (the default is a pty).</p>
<p><b>Delay-Cookie</b></p>
<p>Must be followed by two whitespace-separated fields, a delimiter character and a numeric delay in seconds. Instead of being broken up by packet boundaries, the test load is split on the delimiters. The delay is performed after each feed. Can be useful for imposing write boundaries in the middle of packets.</p> <h2>CUSTOM TESTS</h2>
<p><b>gpsfake</b> is a trivial wrapper around a Python module, also named <b>gpsfake</b>, that can be used to fully script sessions involving a <b>gpsd</b> instance, any number of client sessions, and any number of fake GPSes feeding the daemon instance with data from specified sentence logs.</p>
<p>Source and embedded documentation for this module is shipped with the <b>gpsd</b> development tools. You can use it to torture test either <b>gpsd</b> itself or any <b>gpsd</b>-aware client application.</p>
<p>Logfiles for the use with <b>gpsfake</b> can be retrieved using <b>gpspipe</b>, <b>gpscat</b>, or <b>cgps</b> from the <b>gpsd</b> distribution, or any other application which is able to create a compatible output.</p> <h2>ENVIRONMENT</h2> <h3>WRITE_PAD</h3>
<p>For unknown reasons <b>gpsfake</b> may sometimes time out and fail. Set the WRITE_PAD environment value to a larger value to avoid this issue. A starting point might be &quot;WRITE_PAD = 0.005&quot;. Values as large os 0.200 may be required.</p> <h3>GPSD_HOME</h3>
<p>If <b>gpsfake</b> exits with &quot;Cannot execute gpsd: executable not found.&quot; the environment variable GPSD_HOME can be set to the path where <b>gpsd</b> can be found. (instead of adding that folder to the PATH environment variable</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), <b><a href="/docs/linux/man/1-gpscat/">gpscat</a></b>(1), <b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1), <b>tcpdump</b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/1-lldb/">lldb</a></b>(1), <b><a href="/docs/linux/man/1-valgrind/">valgrind</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
