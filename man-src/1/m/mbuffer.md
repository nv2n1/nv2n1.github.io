---

title: "mbuffer(1)"
name: "mbuffer"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbuffer/"
description: "mbuffer – measuring buffer"
---

<p>mbuffer – measuring buffer</p> <h2>SYNTAX</h2>
<p>mbuffer [<i>options</i>]</p> <h2>DESCRIPTION</h2>
<p>mbuffer buffers I/O operations and displays the throughput rate. It is multi-threaded, supports network connections, multiple output targets, and many more options than the standard buffer command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> &lt;<i>num</i>&gt;</dt> 
<dd>Use <i>num</i> blocks for buffer (default is determined on startup).</dd> 
<dt><b>-s</b> &lt;<i>size</i>&gt;</dt> 
<dd>Use blocks of <i>size</i> bytes for buffer (default is determined on startup).</dd> 
<dt><b>-m</b> &lt;<i>size</i>&gt;</dt> 
<dd>Use a total of <i>size</i> bytes for buffer (default 2% of available memory) - size can be set with a trailing character (b and B for Byte, k for kByte, M for MByte, G for Gigabyte, and with % for a percentage of total physical memory).</dd> 
<dt><b>-L</b></dt> 
<dd>Lock buffer in memory - this option is not available for file-based buffers and requires mbuffer to be set-UID root (use with care).</dd> 
<dt><b>-d</b></dt> 
<dd>Use block-size of device for output (needed for some devices, slows output down).</dd> 
<dt><b>-D</b> &lt;<i>size</i>&gt;</dt> 
<dd>Assume an output volume of <i>size</i> bytes (default infinite) after which a volume change will be initiated. Small values are useful for the timely testing of multi-volume runs; accurate values if your device doesn't properly signal end of media. Size can be set with a trailing character (b and B for Byte, k for kByte, M for MByte, or G for Gigabyte).</dd> 
<dt><b>-P</b> &lt;<i>num</i>&gt;</dt> 
<dd>Start writing after the buffer has been filled to <i>num</i>% (default 0 - start at once).</dd> 
<dt><b>-p</b> &lt;<i>num</i>&gt;</dt> 
<dd>Start reading after the buffer has dropped below fill-ratio of <i>num</i>% (default 100 - start at once).</dd> 
<dt><b>-i</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Use <i>filename</i> as input instead of the standard input (needs to be given for multi volume support). If <i>filename</i> is -, input is read from standard input.</dd> 
<dt><b>-o</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Use <i>filename</i> as output instead of the standard output (needs to be given for multi volume support, will enable use of sendfile if available). If <i>filename</i> is -, output is written to standard output. The option -o can be passed multiple times to specify multiple outputs.</dd> 
<dt><b>--append</b></dt> 
<dd>Open next output file given via option -o in append mode.</dd> 
<dt><b>--truncate</b></dt> 
<dd>Truncate next output file given via option -o when opening it.</dd> 
<dt><b>-I</b> &lt;<i>[hostname:]port[@interface]</i>&gt;</dt> 
<dd>Use network port <i>port</i> as input instead of the standard input. If given a hostname and a port in the form <i>hostname:port</i>, only the given host is allowed to connect. If <i>interface</i> is specified, connections are only accepted on the specified interface.</dd> 
<dt><b>-O</b> &lt;<i>hostname:port</i>&gt;</dt> 
<dd>Write output to <i>hostname:port</i> instead of the standard output (will enable use of sendfile if available). This option can be used multiple times to send data to multiple machines.</dd> 
<dt><b>-n</b> &lt;<i>num</i>&gt;</dt> 
<dd><i>num</i> volumes in input device (requires use of option -i for input device specification, pass 0 as argument if mbuffer should prompt for every new volume).</dd> 
<dt><b>-t</b></dt> 
<dd>Use a memory-mapped temporary file as buffer (use with huge buffers).</dd> 
<dt><b>-T</b> &lt;<i>file</i>&gt;</dt> 
<dd>As -t but use <i>file</i> as buffer.</dd> 
<dt><b>-l</b> &lt;<i>file</i>&gt;</dt> 
<dd>Log messages to <i>file</i> instead of standard error output.</dd> 
<dt><b>-u</b> &lt;<i>num</i>&gt;</dt> 
<dd>Pause <i>num</i> microseconds after each write - might increase performance on some drives with very low performance (&lt; 1 MB/sec).</dd> 
<dt><b>-r</b> &lt;<i>rate</i>&gt;</dt> 
<dd>Set the maximum read rate to <i>rate</i>. <i>rate</i> can be given in either Bytes, kBytes, MBytes, or GBytes per second. To do so, use an appropriate suffix (i.e. k,M,G). This option is useful if you have a tape that is capable of transferring data faster than the host can handle it. In this case you can use this option to limit the transfer rate and keep the tape running. Be aware that this is both good for your tape drive, and enhances overall performance, by avoiding tape screwing.</dd> 
<dt><b>-R</b> &lt;<i>rate</i>&gt;</dt> 
<dd>Same as above only for setting the transfer limit for the writer.</dd> 
<dt><b>-M</b> &lt;<i>rate</i>&gt;</dt> 
<dd>Set minimum rate for dynamic transfer rate limitation. The data rate is adjusted dynamically, between the high- and low-watermark values (-p and -P), which must also be provided. <p>When used in input mode, data rate starts with the -r rate and declines to the -M rate based on the fill level of the buffer.</p> <p>When used in output mode, the data rate is adjusted similarly, but starting with the minimum rate and increasing to the -R rate for the output.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Overwrite output file if it exists already.</dd> 
<dt><b>-a</b> &lt;<i>time</i>&gt;</dt> 
<dd>The device used is an autoloader which takes <i>time</i> seconds to load a new tape.</dd> 
<dt><b>-A</b> &lt;<i>cmd</i>&gt;</dt> 
<dd>The device used is an autoloader which uses <i>cmd</i> to load the next volume. Pass &lt;<i>/bin/false</i>&gt; as an autoload command to suppress the warning message that appears when run without controlling terminal (e.g. via cron). Like this the autoload will fail and mbuffer will terminate with an error message when reaching the end of the tape.</dd> 
<dt><b>-v</b> &lt;<i>level</i>&gt;</dt> 
<dd>Set verbose level to <i>num</i>. Valid values are 0..6 (0 = none, 1 = errors, 2 = warnings, 4 = information messages, 5 = debugging messages, 6 = I/O debugging). Higher values include lower values messages.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet - do not display the status on the standard error output.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quiet - do not log the status in the log file.</dd> 
<dt><b>-c</b></dt> 
<dd>Write with synchronous data integrity support - This option forces all writes to complete before continuing. This enables errors to be reported earlier and more precisely, but might decrease performance. Especially systems with high level of data integrity support suffer a huge performance hit. Others might seem to be unaffected, but just neglect support for full synchronous data integrity.</dd> 
<dt><b>-e</b></dt> 
<dd>Stop processing on any kind of error.</dd> 
<dt><b>-H, --md5</b></dt> 
<dd>Generate a MD5 hash of transferred data.</dd> 
<dt><b>--hash</b> &lt;<i>alg</i>&gt;</dt> 
<dd>Use algorithm <i>alg</i>, if <i>alg</i> is 'list' possible algorithms are listed.</dd> 
<dt><b>--pid</b></dt> 
<dd>Print PID of this instance. This option can help you to figure out which instance of mbuffer to kill, if multiple are running and one is hanging due to a network issue. Printing of the PID can also be triggered by adding &quot;printpid = 1&quot; to your .mbuffer.rc file.</dd> 
<dt><b>-W</b> &lt;<i>timeout</i>&gt;</dt> 
<dd>Activates a watchdog that gets triggered every <i>timeout</i> seconds and checks whether I/O activity has stalled. If either channel has stalled for a complete period, the watchdog writes an error message and terminates mbuffer via SIGINT. Be aware that the watchdog is unaware of tape-change activities. So choose the watchdog timeout greater that the worst-case tape-change time. The watchdog is activated with parsing option -W or after parsing all options. To avoid that the watchdog will trigger during network initialization, put the option -W after -I and -O.</dd> 
<dt><b>-4</b></dt> 
<dd>Force IPv4 mode for the following network I/O options on command line.</dd> 
<dt><b>-6</b></dt> 
<dd>Force IPv6 mode for the following network I/O options on command line.</dd> 
<dt><b>-0</b></dt> 
<dd>Choose IPv4/IPv6 mode on demand.</dd> 
<dt><b>--no-direct</b></dt> 
<dd>Omit use of O_DIRECT - e.g. to enable compression on btrfs.</dd> 
<dt><b>--tcpbuffer</b></dt> 
<dd>Size for TCP buffer in bytes. Size can be set with a trailing character (b and B for Byte, k for kByte, M for MByte, or G for Gigabyte).</dd> 
<dt><b>--tcptimeo</b> &lt;<i>time</i>&gt;</dt> 
<dd>Set the TCP timeout threshold. The default value is 10s. Arguments without dimension are interpreted as usec. Argument dimensions can be us, ms, s or sec, m or min, h.</dd> 
<dt><b>--tapeaware</b></dt> 
<dd>Keep writing to the very end of the tape. LTO drives tell the OS as they approach the end of the tape, which Linux passes on to userspace by returning a 'no space left' error on every second write operation. Normally the first of these errors is treated as the end of the tape and the next volume will be called for, however with this option, writes will continue until two in a row fail with 'no space left', indicating the real end of the tape. This will allow a little extra data to fit on each tape.</dd> 
<dt><b>--direct</b></dt> 
<dd>Use direct I/O for temporary file buffer.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>DEFAULT VALUES</h2>
<p>The default values for most options can be set as <i>key = value</i> pairs in one or more configuration files. See the sample <i>mbuffer.rc</i> files for available options and their default values. Configuration files are read in following sequence listed below:</p>
<p>- <i>/etc/mbuffer.rc</i> <br/> - <b>$PREFIX</b><i>/etc/mbuffer.rc</i> <br/> - <b>$HOME</b><i>/.mbuffer.rc</i> <br/> - <b>$MBUFFERRC</b> <br/>
</p>
<p>The default values given in the files above are overridden by options passed on the command-line.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>If <b>TMPDIR</b> is set, mbuffer allocates storage for file-based buffers in this directory. If TMPDIR is unset, <i>/var/tmp</i> will be used. <br/> <b>MBUFFERRC</b> can be used to set a custom mbuffer.rc config file. <br/> <b>MBUFFER_VOL</b> volume id info (set for autoloader command). <br/> <b>MBUFFER_NUMIN</b> number of bytes read (set for autoloader command). <br/> <b>MBUFFER_NUMOUT</b> number of bytes written (set for autoloader command).</p>
 <h2>FILES</h2>
<p><i>$PREFIX/bin/mbuffer</i> <br/> <i>/var/tmp/mbuffer-*</i> <br/> <i>~/.mbuffer.rc</i></p> <h2>EXAMPLES</h2>
<p>To run this program with the default options just type:</p>
<p>mbuffer</p>
<p>Using mbuffer to do a backup with tar to the default tape device. Options for this example: memory-mapped temporary file with a size of 10 Megabytes, start after 80% of the buffer have been filled.</p>
<p>tar cf - mydirectory | gzip | mbuffer -t -m 10M -P 80 -f -o $TAPE</p>
<p>Using mbuffer with 3 tapes for input and extracting the contents in the current work directory:</p>
<p>mbuffer -n 3 -i $TAPE | gzip -dc | tar xf -</p>
<p>Using mbuffer to write to multiple tape volumes:</p>
<p>tar cf - /usr | mbuffer -f -o $TAPE</p>
<p>Write to multiple tapes and erase every tape before writing:</p>
<p>tar cf - /usr | mbuffer -A &quot;echo next tape; read a &lt; /dev/tty; mt erase $TAPE&quot; -f -o $TAPE</p>
<p>Making a backup via network:</p>
<p><i>tape server: </i>mbuffer -I 8000 -f -o $TAPE</p>
<p><i>backup client: </i>tar zcf - /home | mbuffer -O tapeserver:8000</p>
<p>Distributing a directory tree to multiple machines:</p>
<p><i>master: </i>tar cf - /tree_to_clone | mbuffer -O clone0:8000 -O clone1:8000</p>
<p><i>clones: </i>mbuffer -I master:8000 | tar xf -</p>
<p>Operating a drive tape with dynamic speed scaling:</p>
<p>tar cf - / | mbuffer -o /dev/tape -p20% -p80% -M 50M -R 120M</p>
<p>mbuffer -i /dev/tape -p20% -p80% -M 50M -r 120M | tar xf -</p> <h2>EXITCODE</h2>
<p>mbuffer returns 0 upon success. Any kind of failure will yield a non-zero exit code.</p> <h2>AUTHORS</h2>
<p>Thomas Maier-Komor &lt;thomas@maier-komor.de&gt;</p> <h2>DONATIONS</h2>
<p>If you like this software, and use it for production purposes in your company, please consider making a donation to support this work. You can donate directly via PayPal to the author's e-mail address (thomas@maier-komor.de).</p> <h2>HOMEPAGE</h2>
<p>http://www.maier-komor.de/mbuffer.html</p> <h2>LICENSE</h2>
<p>This software is published under GNU General Public License V3. See file LICENSE for details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-buffer/">buffer</a>(1)</p>
