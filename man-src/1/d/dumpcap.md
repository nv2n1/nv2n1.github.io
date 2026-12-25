---

title: "dumpcap(1)"
name: "dumpcap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpcap/"
description: "dumpcap – Dump network traffic"
---

<p>dumpcap – Dump network traffic</p> <h2>SYNOPSIS</h2>
<p>dumpcap [ -a|--autostop &lt;capture autostop condition&gt; ] ... [ -b|--ring-buffer &lt;capture ring buffer option&gt; ] ... [ -B|--buffer-size &lt;capture buffer size&gt; ] [ -c &lt;capture packet count&gt; ] [ -C &lt;byte limit&gt; ] [ -d ] [ -D|--list-interfaces ] [ -f &lt;capture filter&gt; ] [ -F &lt;file format&gt; ] [ -g ] [ -i|--interface &lt;capture interface&gt;|rpcap://&lt;host&gt;:&lt;port&gt;/&lt;capture interface&gt;|TCP@&lt;host&gt;:&lt;port&gt;|- ] [ -I|--monitor-mode ] [ -k &lt;freq&gt;,[&lt;type&gt;],[&lt;center_freq1&gt;],[&lt;center_freq2&gt;] ] [ -L|--list-data-link-types ] [ -M ] [ -n ] [ -N &lt;packet limit&gt; ] [ -p|--no-promiscuous-mode ] [ --ifdescr &lt;description&gt; ] [ --ifname &lt;name&gt; ] [ -P ] [ -q ] [ -Q ] [ -s|--snapshot-length &lt;capture snaplen&gt; ] [ -S ] [ -t ] [ --temp-dir &lt;directory&gt; ] [ -w &lt;outfile&gt; ] [ -y|--linktype &lt;capture link type&gt; ] [ --application-flavor [wireshark|stratoshark] ] [ --capture-comment &lt;comment&gt; ] [ --list-time-stamp-types ] [ --time-stamp-type &lt;type&gt; ] [ --update-interval &lt;interval&gt; ]</p><p>dumpcap -h|--help</p><p>dumpcap -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Dumpcap</b> is a network traffic dump tool. It lets you capture packet data from a live network and write the packets to a file. <b>Dumpcap</b>'s default capture file format is <b>pcapng</b> format. The <b>-F</b> option can be specified to write the output file in the <b>pcap</b> format instead.</p>
<p>Without any options set it will use the libpcap or Npcap library to capture traffic from the first available network interface and writes the received raw packet data, along with the packets' time stamps into a capture file.</p>
<p>If the <b>-w</b> option is not specified, <b>Dumpcap</b> writes to a newly created capture file with a randomly chosen name. If the <b>-w</b> option is specified, <b>Dumpcap</b> writes to the file specified by that option.</p>
<p>Packet capturing is performed with the pcap library. The capture filter syntax follows the rules of the pcap library.</p> <h2>OPTIONS</h2>
<p>-a|--autostop &lt;capture autostop condition&gt;</p> <p>Specify a criterion that specifies when <b>Dumpcap</b> is to stop writing to a capture file. The criterion is of the form <i>test:value</i>, where <i>test</i> is one of:</p>
<p><b>duration</b>:<i>value</i> Stop writing to a capture file after <i>value</i> seconds have elapsed. Floating point values (e.g. 0.5) are allowed.</p>
<p><b>files</b>:<i>value</i> Stop writing to capture files after <i>value</i> number of files were written.</p>
<p><b>filesize</b>:<i>value</i> Stop writing to a capture file after it reaches a size of <i>value</i> kB. If this option is used together with the -b option, dumpcap will stop writing to the current capture file and switch to the next one if filesize is reached. Note that the filesize is limited to a maximum value of 2 TB.</p>
<p><b>packets</b>:<i>value</i> Stop writing to a capture file after <i>value</i> packets have been written. Acts the same as <b>-c</b> &lt;capture packet count&gt;.</p> <p>-b|--ring-buffer &lt;capture ring buffer option&gt;</p> <p>Cause <b>Dumpcap</b> to run in &quot;multiple files&quot; mode. In &quot;multiple files&quot; mode, <b>Dumpcap</b> will write to several capture files. When the first capture file fills up, <b>Dumpcap</b> will switch writing to the next file and so on.</p>
<p>The created filenames are based on the filename given with the <b>-w</b> option, the number of the file and on the creation date and time, e.g. outfile_00001_20260714120117.pcapng, outfile_00002_20260714120523.pcapng, ...</p>
<p>With the <i>files</i> option it’s also possible to form a &quot;ring buffer&quot;. This will fill up new files until the number of files specified, at which point <b>Dumpcap</b> will discard the data in the first file and start writing to that file and so on. If the <i>files</i> option is not set, new files filled up until one of the capture stop conditions match (or until the disk is full).</p>
<p>The criterion is of the form <i>key:value</i>, where <i>key</i> is one of:</p>
<p><b>duration</b>:<i>value</i> switch to the next file after <i>value</i> seconds have elapsed, even if the current file is not completely filled up. Floating point values (e.g. 0.5) are allowed.</p>
<p><b>files</b>:<i>value</i> begin again with the first file after <i>value</i> number of files were written (form a ring buffer). This value must be less than 100000. Caution should be used when using large numbers of files: some filesystems do not handle many files in a single directory well. The <b>files</b> criterion requires either <b>duration</b>, <b>interval</b> or <b>filesize</b> to be specified to control when to go to the next file. It should be noted that each <b>-b</b> parameter takes exactly one criterion; to specify two criterion, each must be preceded by the <b>-b</b> option.</p>
<p><b>filesize</b>:<i>value</i> switch to the next file after it reaches a size of <i>value</i> kB. Note that the filesize is limited to a maximum value of 2 TB.</p>
<p><b>interval</b>:<i>value</i> switch to the next file when the time is an exact multiple of <i>value</i> seconds. For example, use 3600 to switch to a new file every hour on the hour.</p>
<p><b>packets</b>:<i>value</i> switch to the next file after it contains <i>value</i> packets.</p>
<p><b>printname</b>:<i>filename</i> print the name of the most recently written file to <i>filename</i> after the file is closed. <i>filename</i> can be stdout or - for standard output, or stderr for standard error.</p>
<p>Example: <b>-b filesize:1000 -b files:5</b> results in a ring buffer of five files of size one megabyte each.</p> <p>-B|--buffer-size &lt;capture buffer size&gt;</p> <p>Set capture buffer size (in MiB, default is 2 MiB). This is used by the capture driver to buffer packet data until that data can be written to disk. If you encounter packet drops while capturing, try to increase this size. Note that, while <b>Dumpcap</b> attempts to set the buffer size to 2 MiB by default, and can be told to set it to a larger value, the system or interface on which you’re capturing might silently limit the capture buffer size to a lower value or raise it to a higher value.</p>
<p>This is available on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, with libpcap 1.0.0 or later, and on Windows. It is not available on UNIX-compatible systems with earlier versions of libpcap.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture buffer size. If used after an <b>-i</b> option, it sets the capture buffer size for the interface specified by the last <b>-i</b> option occurring before this option. If the capture buffer size is not set specifically, the default capture buffer size is used instead.</p> <p>-c &lt;capture packet count&gt;</p>
<p>Set the maximum number of packets to read when capturing live data. Acts the same as <b>-a packets:</b>&lt;capture packet count&gt;.</p>
<p>-C &lt;byte limit&gt;</p>
<p>Limit the amount of memory in bytes used for storing captured packets in memory while processing it. If used in combination with the <b>-N</b> option, both limits will apply. Setting this limit will enable the usage of the separate thread per interface.</p>
<p>-d</p>
<p>Dump the code generated for the capture filter in a human-readable form, and exit.</p>
<p>-D|--list-interfaces</p>
<p>Print a list of the interfaces on which <b>Dumpcap</b> can capture, and exit. For each network interface, a number and an interface name, possibly followed by a text description of the interface, is printed. The interface name or the number can be supplied to the <b>-i</b> flag to specify an interface on which to capture. The number can be useful on Windows systems, where the interfaces have long names that usually contain a GUID.</p>
<p>-f &lt;capture filter&gt;</p> <p>Set the capture filter expression.</p>
<p>The entire filter expression must be specified as a single argument (which means that if it contains spaces, it must be quoted).</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture filter expression. If used after an <b>-i</b> option, it sets the capture filter expression for the interface specified by the last <b>-i</b> option occurring before this option. If the capture filter expression is not set specifically, the default capture filter expression is used if provided.</p> <p>-F &lt;file format&gt;</p>
<p>Set the file format of the output capture file written using the <b>-w</b> option. In situations that require the <b>pcapng</b> format, such as capturing from multiple interfaces, this option will be overridden. The option <b>-F</b> without a value will list the available formats. The default is the <b>pcapng</b> format.</p>
<p>Fewer formats are supported than by <a href="/docs/linux/man/1-tshark/">tshark</a>(1); this is intentional for security reasons. Use <b>tshark</b> or capture and then convert the file with <a href="/docs/linux/man/1-editcap/">editcap</a>(1) if another format is needed.</p>
<p>-g</p>
<p>This option causes the output file(s) to be created with group-read permission (meaning that the output file(s) can be read by other members of the calling user’s group).</p>
<p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-i|--interface &lt;capture interface&gt;|rpcap://&lt;host&gt;:&lt;port&gt;/&lt;capture interface&gt;|TCP@&lt;host&gt;:&lt;port&gt;|-</p> <p>Set the name of the network interface or pipe to use for live packet capture.</p>
<p>Network interface names should match one of the names listed in &quot;<b>tshark</b> <b>-D</b>&quot; (described above); a number, as reported by &quot;<b>dumpcap -D</b>&quot;, can also be used.</p>
<p>If no interface is specified, <b>Dumpcap</b> searches the list of interfaces, choosing the first non-loopback interface if there are any non-loopback interfaces, and choosing the first loopback interface if there are no non-loopback interfaces. If there are no interfaces at all, <b>Dumpcap</b> reports an error and doesn’t start the capture.</p>
<p>Pipe names should be either the name of a FIFO (named pipe) or &quot;-&quot; to read data from the standard input. On Windows systems, pipe names must be of the form &quot;\\.\pipe\<b>pipename</b>&quot;. Data read from pipes must be in standard pcapng or pcap format. Pcapng data must have the same endianness as the capturing host.</p>
<p>&quot;TCP@&lt;host&gt;:&lt;port&gt;&quot; causes <b>Dumpcap</b> to attempt to connect to the specified port on the specified host and read pcapng or pcap data.</p>
<p>This option can occur multiple times. When capturing from multiple interfaces, the capture file will be saved in pcapng format, even if <b>-P</b> is specified.</p> <p>--ifdescr &lt;description&gt;</p>
<p>Use <i>description</i> as the description in the capture file for the interface or pipe specified before it with <b>-i</b>.</p>
<p>--ifname &lt;name&gt;</p>
<p>Use <i>name</i> as the name in the capture file for the interface or pipe specified before it with <b>-i</b>.</p>
<p>-I|--monitor-mode</p> <p>Put the interface in &quot;monitor mode&quot;; this is supported only on IEEE 802.11 Wi-Fi interfaces, and supported only on some operating systems.</p>
<p>Note that in monitor mode the adapter might disassociate from the network with which it’s associated, so that you will not be able to use any wireless networks with that adapter. This could prevent accessing files on a network server, or resolving host names or network addresses, if you are capturing in monitor mode and are not connected to another network with another adapter.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it enables the monitor mode for all interfaces. If used after an <b>-i</b> option, it enables the monitor mode for the interface specified by the last <b>-i</b> option occurring before this option.</p> <p>-k &lt;freq&gt;,[&lt;type&gt;],[&lt;center_freq1&gt;],[&lt;center_freq2&gt;&gt;</p> <p>Set the channel on the interface; this is supported only on IEEE 802.11 Wi-Fi interfaces, and supported only on some operating systems.</p>
<p><i>freq</i> is the frequency of the channel. <i>type</i> is the type of the channel for 802.11n and later. The values for <i>type</i> are</p> <p>NOHT</p>
<p>Used for 802.11b/g channels</p>
<p>HT20</p>
<p>20 MHz channel</p>
<p>HT40-</p>
<p>40 MHz primary channel and a lower secondary channel</p>
<p>HT40+</p>
<p>40 MHz primary channel and a higher secondary channel</p>
<p>HE40</p>
<p>40 MHz channel, with <i>centerfreq1</i> as its center frequency</p>
<p>HT80</p>
<p>80 MHz channel, with <i>centerfreq1</i> as its center frequency</p>
<p>VHT80+80</p>
<p>Two 80 MHz channels combined, with <i>centerfreq1</i> and <i>centerfreq2</i> as the center frequencies of the two channels</p>
<p>VHT160</p>
<p>160 MHz channel, with <i>centerfreq1</i> as its center frequency</p>
<p>EHT320</p>
<p>320 MHz channel, with <i>centerfreq1</i> as its center frequency</p>
<p>-L|--list-data-link-types</p>
<p>List the data link types supported by the interface and exit. The reported link types can be used for the <b>-y</b> option.</p>
<p>-M</p> <p>When used with <b>-D</b>, <b>-L</b>, <b>-S</b> or <b>--list-time-stamp-types</b> print machine-readable output. The machine-readable output is intended to be read by <b>Wireshark</b> and <b>TShark</b>; its format is subject to change from release to release.</p> <p>-n</p>
<p>Save files as pcapng. This is the default. This option is deprecated and may be removed.</p>
<p>-N &lt;packet limit&gt;</p> <p>Limit the number of packets used for storing captured packets in memory while processing it. If used in combination with the <b>-C</b> option, both limits will apply. Setting this limit will enable the usage of the separate thread per interface.</p> <p>-p|--no-promiscuous-mode</p> <p><i>Don’t</i> put the interface into promiscuous mode. Note that the interface might be in promiscuous mode for some other reason; hence, <b>-p</b> cannot be used to ensure that the only traffic that is captured is traffic sent to or from the machine on which <b>Dumpcap</b> is running, broadcast traffic, and multicast traffic to addresses received by that machine.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, no interface will be put into the promiscuous mode. If used after an <b>-i</b> option, the interface specified by the last <b>-i</b> option occurring before this option will not be put into the promiscuous mode.</p> <p>-P</p>
<p>Save files as pcap instead of the default pcapng. In situations that require pcapng, such as capturing from multiple interfaces, this option will be overridden. This option is deprecated in favor of the <b>-F</b> option and may be removed.</p>
<p>-q</p> <p>When capturing packets, don’t display the continuous count of packets captured that is normally shown when saving a capture to a file; instead, just display, at the end of the capture, a count of packets captured. On systems that support the SIGINFO signal, such as various BSDs, you can cause the current count to be displayed by typing your &quot;status&quot; character (typically control-T, although it might be set to &quot;disabled&quot; by default on at least some BSDs, so you’d have to explicitly set it to use it).</p> <p>-Q</p> <p>When capturing packets, don’t display, on the standard error, the initial message indicating on what interfaces the capture is being done, the messages indicating to what file a capture is being written, the continuous count of packets captured that is normally shown when saving a capture to a file, and the message at the end of the capture giving a count of packets captured. This outputs less than the <b>-q</b> option; only true errors are displayed on the standard error.</p>
<p>On systems that support the SIGINFO signal, such as various BSDs, you can cause the current count to be displayed by typing your &quot;status&quot; character (typically control-T, although it might be set to &quot;disabled&quot; by default on at least some BSDs, so you’d have to explicitly set it to use it).</p> <p>-s|--snapshot-length &lt;capture snaplen&gt;</p> <p>Set the default snapshot length to use when capturing live data. No more than <i>snaplen</i> bytes of each network packet will be read into memory, or saved to disk. A value of 0 specifies a snapshot length of 262144, so that the full packet is captured; this is the default.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default snapshot length. If used after an <b>-i</b> option, it sets the snapshot length for the interface specified by the last <b>-i</b> option occurring before this option. If the snapshot length is not set specifically, the default snapshot length is used if provided.</p> <p>-S</p>
<p>Print statistics for each interface once every second.</p>
<p>-t</p>
<p>Use a separate thread per interface.</p>
<p>--temp-dir &lt;directory&gt;</p> <p>Specifies the directory into which temporary files (including capture files) are to be written. The default behavior on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, is to use the environment variable <i>$TMPDIR</i> if set, and the system default, typically <i>/tmp</i>, if it is not. On Windows, the <i>%TEMP%</i> environment variable is used, which typically defaults to <i>%USERPROFILE%\AppData\Local\Temp</i>.</p> <p>-v|--version</p>
<p>Print the full version information and exit.</p>
<p>-w &lt;outfile&gt;</p>
<p>Write raw packet data to <i>outfile</i>. Use &quot;-&quot; for stdout.</p>
<p>-y|--linktype &lt;capture link type&gt;</p> <p>Set the data link type to use while capturing packets. The values reported by <b>-L</b> are the values that can be used.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture link type. If used after an <b>-i</b> option, it sets the capture link type for the interface specified by the last <b>-i</b> option occurring before this option. If the capture link type is not set specifically, the default capture link type is used if provided.</p> <p>--application-flavor [wireshark|stratoshark]</p>
<p>Set the application flavor. Make the <b>-D</b> option output and other behavior suitable for packet capture or system call and log capture. The default flavor is &quot;wireshark&quot;.</p>
<p>--capture-comment &lt;comment&gt;</p> <p>Add a capture comment to the output file, if supported by the output file format.</p>
<p>This option is only available if we output the captured packets to a single file.</p>
<p>This option may be specified multiple times. Note that Wireshark currently only displays the first comment of a capture file.</p> <p>--list-time-stamp-types</p>
<p>List time stamp types supported for the interface. If no time stamp type can be set, no time stamp types are listed.</p>
<p>--time-stamp-type &lt;type&gt;</p>
<p>Change the interface’s timestamp method.</p>
<p>--update-interval &lt;interval&gt;</p>
<p>Set the length of time in milliseconds between new packet reports during a capture. Also sets the granularity of file duration conditions. The default value is 100ms.</p> <h2>DIAGNOSTIC OPTIONS</h2>
<p>--log-level &lt;level&gt;</p>
<p>Set the active log level. Supported levels in lowest to highest order are &quot;noisy&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;message&quot;, &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot;. Messages at each level and higher will be printed, for example &quot;warning&quot; prints &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot; messages and &quot;noisy&quot; prints all messages. Levels are case insensitive.</p>
<p>--log-fatal &lt;level&gt;</p>
<p>Abort the program if any messages are logged at the specified level or higher. For example, &quot;warning&quot; aborts on any &quot;warning&quot;, &quot;critical&quot;, or &quot;error&quot; messages.</p>
<p>--log-domains &lt;list&gt;</p>
<p>Only print messages for the specified log domains, e.g. &quot;GUI,Epan,sshdump&quot;. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-debug &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;debug&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-noisy &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;noisy&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-fatal-domains &lt;list&gt;</p>
<p>Abort the program if any messages are logged for the specified log domains. List of domains must be comma-separated.</p>
<p>--log-file &lt;path&gt;</p>
<p>Write log messages and stderr output to the specified file.</p> <h2>CAPTURE FILTER SYNTAX</h2>
<p>See the manual page of <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or, if that doesn’t exist, <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), or, if that doesn’t exist, <i></i> &lt;https://gitlab.com/wireshark/wireshark/-/wikis/CaptureFilters&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), <a href="/docs/linux/man/1-mergecap/">mergecap</a>(1), <a href="/docs/linux/man/1-capinfos/">capinfos</a>(1), pcap(3), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p>This is the manual page for <b>Dumpcap</b> 4.6.6. <b>Dumpcap</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Dumpcap</b> is derived from the <b>Wireshark</b> capturing engine code; see the list of authors in the <b>Wireshark</b> man page for a list of authors of that code.</p>
