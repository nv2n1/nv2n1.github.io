---

title: "wireshark(1)"
name: "wireshark"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wireshark/"
description: "wireshark – Interactively dump and analyze network traffic"
---

<p>wireshark – Interactively dump and analyze network traffic</p> <h2>SYNOPSIS</h2>
<p>wireshark [ -i &lt;capture interface&gt;|- ] [ -f &lt;capture filter&gt; ] [ -Y &lt;display filter&gt; ] [ -w &lt;outfile&gt; ] [ options ] [ &lt;infile&gt; ]</p><p>wireshark -h|--help</p><p>wireshark -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Wireshark</b> is a GUI network protocol analyzer. It lets you interactively browse packet data from a live network or from a previously saved capture file. <b>Wireshark</b>'s native capture file formats are <b>pcapng</b> format and <b>pcap</b> format; it can read and write both formats.. <b>pcap</b> format is also the format used by <b>tcpdump</b> and various other tools; <b>tcpdump</b>, when using newer versions of the <b>libpcap</b> library, can also read some pcapng files, and, on newer versions of macOS, can read all pcapng files and can write them as well.</p>
<p><b>Wireshark</b> can also read / import the following file formats:</p>

<p>•Oracle (previously Sun) <b>snoop</b> and <b>atmsnoop</b> captures</p>

<p>•Finisar (previously Shomiti) <b>Surveyor</b> captures</p>

<p>•Microsoft <b>Network Monitor</b> captures</p>

<p>•Novell <b>LANalyzer</b> captures</p>

<p>•AIX’s <b>iptrace</b> captures</p>

<p>•Cinco Networks <b>NetXRay</b> captures</p>

<p>•NETSCOUT (previously Network Associates/Network General) Windows-based <b>Sniffer</b> captures</p>

<p>•Network General/Network Associates DOS-based <b>Sniffer</b> captures (compressed or uncompressed)</p>

<p>•LiveAction (previously WildPackets/Savvius) <b>*Peek</b>/<b>EtherHelp</b>/<b>PacketGrabber</b> captures</p>

<p>•<b>RADCOM</b>'s WAN/LAN analyzer captures</p>

<p>•Viavi (previously Network Instruments) <b>Observer</b> captures</p>

<p>•<b>Lucent/Ascend</b> router debug output</p>

<p>•captures from HP-UX <b>nettl</b></p>

<p>•<b>Toshiba’s</b> ISDN routers dump output</p>

<p>•the output from <b>i4btrace</b> from the ISDN4BSD project</p>

<p>•traces from the <b>EyeSDN</b> USB S0</p>

<p>•the <b>IPLog</b> format output from the Cisco Secure Intrusion Detection System</p>

<p>•<b>pppd logs</b> (pppdump format)</p>

<p>•the output from VMS’s <b>TCPIPtrace</b>/<b>TCPtrace</b>/<b>UCX$TRACE</b> utilities</p>

<p>•the text output from the <b>DBS Etherwatch</b> VMS utility</p>

<p>•Visual Networks' <b>Visual UpTime</b> traffic capture</p>

<p>•the output from <b>CoSine</b> L2 debug</p>

<p>•the output from InfoVista (previously Accellent) <b>5View</b> LAN agents</p>

<p>•Endace Measurement Systems' ERF format captures</p>

<p>•Linux Bluez Bluetooth stack <b>hcidump -w</b> traces</p>

<p>•Catapult DCT2000 .out files</p>

<p>•Gammu generated text output from Nokia DCT3 phones in Netmonitor mode</p>

<p>•IBM Series (OS/400) Comm traces (ASCII &amp; UNICODE)</p>

<p>•Juniper Netscreen snoop files</p>

<p>•Symbian OS btsnoop files</p>

<p>•TamoSoft CommView files</p>

<p>•Tektronix K12xx 32bit .rf5 format files</p>

<p>•Tektronix K12 text file format captures</p>

<p>•Apple PacketLogger files</p>

<p>•Captures from Aethra Telecommunications' PC108 software for their test instruments</p>

<p>•Citrix NetScaler Trace files</p>

<p>•Android Logcat binary and text format logs</p>

<p>•Colasoft Capsa and PacketBuilder captures</p>

<p>•Micropross mplog files</p>

<p>•Unigraf DPA-400 DisplayPort AUX channel monitor traces</p>

<p>•802.15.4 traces from Daintree’s Sensor Network Analyzer</p>

<p>•MPEG-2 Transport Streams as defined in ISO/IEC 13818-1</p>

<p>•Log files from the <i>candump</i> utility</p>

<p>•Logs from the BUSMASTER tool</p>

<p>•Ixia IxVeriWave raw captures</p>

<p>•Rabbit Labs CAM Inspector files</p>

<p>•<i>systemd</i> journal files</p>

<p>•3GPP TS 32.423 trace files</p>
<p>There is no need to tell <b>Wireshark</b> what type of file you are reading; it will determine the file type by itself. <b>Wireshark</b> is also capable of reading any of these file formats if they are compressed using gzip, LZ4, or Zstandard, if compiled with the appropriate support. <b>Wireshark</b> recognizes this directly from the file; the '.gz' or other extension is not required for this purpose.</p>
<p>Like other protocol analyzers, <b>Wireshark</b>'s main window shows 3 views of a packet. It shows a summary line, briefly describing what the packet is. A packet details display is shown, allowing you to drill down to exact protocol or field that you interested in. Finally, a hex dump shows you exactly what the packet looks like when it goes over the wire.</p>
<p>In addition, <b>Wireshark</b> has some features that make it unique. It can assemble all the packets in a TCP conversation and show you the ASCII (or EBCDIC, or hex) data in that conversation. Display filters in <b>Wireshark</b> are very powerful; more fields are filterable in <b>Wireshark</b> than in other protocol analyzers, and the syntax you can use to create your filters is richer. As <b>Wireshark</b> progresses, expect more and more protocol fields to be allowed in display filters.</p>
<p>Packet capturing is performed with the pcap library. The capture filter syntax follows the rules of the pcap library. This syntax is different from the display filter syntax.</p>
<p>Compressed file support uses (and therefore requires) the zlib library. If the zlib library is not present, <b>Wireshark</b> will compile, but will be unable to read compressed files.</p>
<p>The pathname of a capture file to be read can be specified with the <b>-r</b> option or can be specified as a command-line argument.</p> <h2>OPTIONS</h2>
<p><b>Wireshark</b> supports a wide variety of command line options. Most users will want to start it without any options and configure it from the application menus instead. Those users may wish to skip this section.</p>
<p>-a|--autostop &lt;capture autostop condition&gt;</p> <p>Specify a criterion that specifies when <b>Wireshark</b> is to stop writing to a capture file. The criterion is of the form <i>test:value</i>, where <i>test</i> is one of:</p>
<p><b>duration</b>:<i>value</i> Stop writing to a capture file after <i>value</i> seconds have elapsed. Floating point values (e.g. 0.5) are allowed.</p>
<p><b>files</b>:<i>value</i> Stop writing to capture files after <i>value</i> number of files were written.</p>
<p><b>filesize</b>:<i>value</i> Stop writing to a capture file after it reaches a size of <i>value</i> kB. If this option is used together with the -b option, Wireshark will stop writing to the current capture file and switch to the next one if filesize is reached. Note that the filesize is limited to a maximum value of 2 TB, although you might have problems viewing the file in the GUI before then if the number of packets exceeds 231 (2147483648).</p>
<p><b>packets</b>:<i>value</i> Stop writing to a capture file after it contains <i>value</i> packets. Acts the same as <b>-c</b>&lt;capture packet count&gt;.</p> <p>-b|--ring-buffer &lt;capture ring buffer option&gt;</p> <p>Cause <b>Wireshark</b> to run in &quot;multiple files&quot; mode. In &quot;multiple files&quot; mode, <b>Wireshark</b> will write to several capture files. When the first capture file fills up, <b>Wireshark</b> will switch writing to the next file and so on.</p>
<p>The created filenames are based on the filename given with the <b>-w</b> flag, the number of the file and on the creation date and time, e.g. outfile_00001_20260714120117.pcap, outfile_00002_20260714120523.pcap, ...</p>
<p>With the <i>files</i> option it’s also possible to form a &quot;ring buffer&quot;. This will fill up new files until the number of files specified, at which point <b>Wireshark</b> will discard the data in the first file and start writing to that file and so on. If the <i>files</i> option is not set, new files filled up until one of the capture stop conditions match (or until the disk is full).</p>
<p>The criterion is of the form <i>key:value</i>, where <i>key</i> is one of:</p>
<p><b>duration</b>:<i>value</i> switch to the next file after <i>value</i> seconds have elapsed, even if the current file is not completely filled up. Floating point values (e.g. 0.5) are allowed.</p>
<p><b>files</b>:<i>value</i> begin again with the first file after <i>value</i> number of files were written (form a ring buffer). This value must be less than 100000. Caution should be used when using large numbers of files: some filesystems do not handle many files in a single directory well. The <b>files</b> criterion requires one of the other criteria to be specified to control when to go to the next file. It should be noted that each <b>-b</b> parameter takes exactly one criterion; to specify two criteria, each must be preceded by the <b>-b</b> option.</p>
<p><b>filesize</b>:<i>value</i> switch to the next file after it reaches a size of <i>value</i> kB. Note that the filesize is limited to a maximum value of 2 TB, although you might have problems viewing the file in the GUI before then if the number of packets exceeds 231 (2147483648).</p>
<p><b>interval</b>:<i>value</i> switch to the next file when the time is an exact multiple of <i>value</i> seconds.</p>
<p><b>packets</b>:<i>value</i> switch to the next file after it contains <i>value</i> packets.</p>
<p>Example: <b>-b filesize:1000 -b files:5</b> results in a ring buffer of five files of size one megabyte each.</p> <p>-B|--buffer-size &lt;capture buffer size&gt;</p> <p>Set capture buffer size (in MiB, default is 2 MiB). This is used by the capture driver to buffer packet data until that data can be written to disk. If you encounter packet drops while capturing, try to increase this size. Note that, while <b>Wireshark</b> attempts to set the buffer size to 2 MiB by default, and can be told to set it to a larger value, the system or interface on which you’re capturing might silently limit the capture buffer size to a lower value or raise it to a higher value.</p>
<p>This is available on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, with libpcap 1.0.0 or later, and on Windows. It is not available on UNIX-compatible systems with earlier versions of libpcap.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture buffer size. If used after an <b>-i</b> option, it sets the capture buffer size for the interface specified by the last <b>-i</b> option occurring before this option. If the capture buffer size is not set specifically, the default capture buffer size is used instead.</p> <p>-c &lt;capture packet count&gt;</p> <p>Set the maximum number of packets to read when capturing live data. Acts the same as <b>-a packets:</b>&lt;capture packet count&gt;.</p> <p>-C &lt;configuration profile&gt;</p> <p>Start with the given configuration profile.</p> <p>--capture-comment &lt;comment&gt;</p> <p>When performing a capture file from the command line, with the <b>-k</b> flag, add a capture comment to the output file, if supported by the capture format.</p>
<p>This option may be specified multiple times. Note that Wireshark currently only displays the first comment of a capture file.</p> <p>-D|--list-interfaces</p> <p>Print a list of the interfaces on which <b>Wireshark</b> can capture, and exit. For each network interface, a number and an interface name, possibly followed by a text description of the interface, is printed. The interface name or the number can be supplied to the <b>-i</b> flag to specify an interface on which to capture. The number can be useful on Windows systems, where the interfaces have long names that usually contain a GUID.</p> <p>--display &lt;X display to use&gt;</p> <p>Specifies the X display to use. A hostname and screen (otherhost:0.0) or just a screen (:0.0) can be specified. This option is not available under macOS or Windows.</p> <p>-f &lt;capture filter&gt;</p> <p>Set the capture filter expression.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture filter expression. If used after an <b>-i</b> option, it sets the capture filter expression for the interface specified by the last <b>-i</b> option occurring before this option. If the capture filter expression is not set specifically, the default capture filter expression is used if provided.</p>
<p>Pre-defined capture filter names, as shown in the GUI menu item Capture→Capture Filters, can be used by prefixing the argument with &quot;predef:&quot;. Example: <b>-f &quot;predef:MyPredefinedHostOnlyFilter&quot;</b></p> <p>-F &lt;file format&gt;</p>
<p>When performing a capture file from the command line, with the <b>-k</b> option, set the file format of the output capture file written using the <b>-w</b> option. In situations that require the <b>pcapng</b> format, such as capturing from multiple interfaces, this option will be overridden. The option <b>-F</b> without a value will list the available formats. The default is the <b>pcapng</b> format (unless the default has been changed in preferences.)</p>
<p>This does not support every format to which Wireshark can convert a file; this is intentional for security reasons. Capture in a supported format and then save the file in a different format if so desired.</p>
<p>--fullscreen</p> <p>Start Wireshark in full screen mode (kiosk mode). To exit from fullscreen mode, open the View menu and select the Full Screen option. Alternatively, press the F11 key (or Ctrl + Cmd + F for macOS).</p> <p>-g &lt;packet number&gt;</p>
<p>After reading in a capture file using the <b>-r</b> flag, go to the given <i>packet number</i>.</p>
<p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-H</p>
<p>Hide the capture info dialog during live packet capture.</p>
<p>-i|--interface &lt;capture interface&gt;|-</p> <p>Set the name of the network interface or pipe to use for live packet capture.</p>
<p>Network interface names should match one of the names listed in &quot;<b>wireshark</b> <b>-D</b>&quot; (described above); a number, as reported by &quot;<b>tshark -D</b>&quot;, can also be used.</p>
<p>If no interface is specified, <b>Wireshark</b> searches the list of interfaces, choosing the first non-loopback interface if there are any non-loopback interfaces, and choosing the first loopback interface if there are no non-loopback interfaces. If there are no interfaces at all, <b>Wireshark</b> reports an error and doesn’t start the capture.</p>
<p>Pipe names should be either the name of a FIFO (named pipe) or &quot;-&quot; to read data from the standard input. On Windows systems, pipe names must be of the form &quot;\\.\pipe\<b>pipename</b>&quot;. Data read from pipes must be in standard pcapng or pcap format. Pcapng data must have the same endianness as the capturing host.</p>
<p>&quot;TCP@&lt;host&gt;:&lt;port&gt;&quot; causes <b>Wireshark</b> to attempt to connect to the specified port on the specified host and read pcapng or pcap data.</p>
<p>This option can occur multiple times. When capturing from multiple interfaces, the capture file will be saved in pcapng format.</p> <p>-I|--monitor-mode</p> <p>Put the interface in &quot;monitor mode&quot;; this is supported only on IEEE 802.11 Wi-Fi interfaces, and supported only on some operating systems.</p>
<p>Note that in monitor mode the adapter might disassociate from the network with which it’s associated, so that you will not be able to use any wireless networks with that adapter. This could prevent accessing files on a network server, or resolving host names or network addresses, if you are capturing in monitor mode and are not connected to another network with another adapter.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it enables the monitor mode for all interfaces. If used after an <b>-i</b> option, it enables the monitor mode for the interface specified by the last <b>-i</b> option occurring before this option.</p> <p>-j</p>
<p>Use after <b>-J</b> to change the behavior when no exact match is found for the filter. With this option select the first packet before.</p>
<p>-J &lt;jump filter&gt;</p> <p>After reading in a capture file using the <b>-r</b> flag, jump to the packet matching the filter (display filter syntax). If no exact match is found the first packet after that is selected.</p> <p>-k</p> <p>Start the capture session immediately. If the <b>-i</b> flag was specified, the capture uses the specified interface. Otherwise, <b>Wireshark</b> searches the list of interfaces, choosing the first non-loopback interface if there are any non-loopback interfaces, and choosing the first loopback interface if there are no non-loopback interfaces; if there are no interfaces, <b>Wireshark</b> reports an error and doesn’t start the capture.</p> <p>-l</p>
<p>Turn on automatic scrolling if the packet display is being updated automatically as packets arrive during a capture (as specified by the <b>-S</b> flag).</p>
<p>-L|--list-data-link-types</p>
<p>List the data link types supported by the interface and exit.</p>
<p>--list-time-stamp-types</p>
<p>List time stamp types supported for the interface. If no time stamp type can be set, no time stamp types are listed.</p>
<p>-o &lt;preference/recent setting&gt;</p> <p>Set a preference or recent value, overriding the default value and any value read from a preference/recent file. The argument to the flag is a string of the form <i>prefname:value</i>, where <i>prefname</i> is the name of the preference/recent value (which is the same name that would appear in the preference/recent file), and <i>value</i> is the value to which it should be set. Since <b>Ethereal</b> 0.10.12, the recent settings replaces the formerly used -B, -P and -T flags to manipulate the GUI dimensions.</p>
<p>If <i>prefname</i> is &quot;uat&quot;, you can override settings in various user access tables using the form &quot;uat:<i>uat filename</i>:<i>uat record</i>&quot;. <i>uat filename</i> must be the name of a UAT file, e.g. <i>user_dlts</i>. <i>uat_record</i> must be in the form of a valid record for that file, including quotes. For instance, to specify a user DLT from the command line, you would use</p>
 <pre>-o &quot;uat:user_dlts:\&quot;User 0 (DLT=147)\&quot;,\&quot;cops\&quot;,\&quot;0\&quot;,\&quot;\&quot;,\&quot;0\&quot;,\&quot;\&quot;&quot;</pre> <p>-p|--no-promiscuous-mode</p> <p><i>Don’t</i> put the interface into promiscuous mode. Note that the interface might be in promiscuous mode for some other reason; hence, <b>-p</b> cannot be used to ensure that the only traffic that is captured is traffic sent to or from the machine on which <b>Wireshark</b> is running, broadcast traffic, and multicast traffic to addresses received by that machine.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, no interface will be put into the promiscuous mode. If used after an <b>-i</b> option, the interface specified by the last <b>-i</b> option occurring before this option will not be put into the promiscuous mode.</p> <p>-P &lt;path setting&gt;</p> <p>Special path settings usually detected automatically. This is used for special cases, e.g. starting Wireshark from a known location on an USB stick.</p>
<p>The criterion is of the form <i>key:path</i>, where <i>key</i> is one of:</p>
<p><b>persconf</b>:<i>path</i> path of personal configuration files, like the preferences files.</p>
<p><b>persdata</b>:<i>path</i> path of personal data files, it’s the folder initially opened. After the very first initialization, the recent file will keep the folder last used.</p> <p>-r|--read-file &lt;infile&gt;</p> <p>Read packet data from <i>infile</i>, can be any supported capture file format (including compressed files). It’s not possible to use named pipes or stdin here, unlike <b>TShark</b>! To capture from a pipe or from stdin use <b>-i -</b>.</p> <p>-R|--read-filter &lt;read (display) filter&gt;</p> <p>When reading a capture file specified with the <b>-r</b> flag, causes the specified filter (which uses the syntax of display filters, rather than that of capture filters) to be applied to all packets read from the capture file; packets not matching the filter are discarded.</p> <p>-s|--snapshot-length &lt;capture snaplen&gt;</p> <p>Set the default snapshot length to use when capturing live data. No more than <i>snaplen</i> bytes of each network packet will be read into memory, or saved to disk. A value of 0 specifies a snapshot length of 262144, so that the full packet is captured; this is the default.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default snapshot length. If used after an <b>-i</b> option, it sets the snapshot length for the interface specified by the last <b>-i</b> option occurring before this option. If the snapshot length is not set specifically, the default snapshot length is used if provided.</p> <p>-S</p>
<p>Automatically update the packet display as packets are coming in.</p>
<p>--temp-dir &lt;directory&gt;</p> <p>Specifies the directory into which temporary files (including capture files) are to be written. The default behavior on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, is to use the environment variable <i>$TMPDIR</i> if set, and the system default, typically <i>/tmp</i>, if it is not. On Windows, the <i>%TEMP%</i> environment variable is used, which typically defaults to <i>%USERPROFILE%\AppData\Local\Temp</i>.</p> <p>--time-stamp-type &lt;type&gt;</p>
<p>Change the interface’s timestamp method. See --list-time-stamp-types.</p>
<p>--update-interval &lt;interval&gt;</p>
<p>Set the length of time in milliseconds between new packet reports during a capture. Also sets the granularity of file duration conditions. The default value is 100ms.</p>
<p>-v|--version</p>
<p>Print the full version information and exit.</p>
<p>-w &lt;outfile&gt;</p>
<p>Set the default capture file name, or '-' for standard output.</p>
<p>-X &lt;eXtension options&gt;</p> <p>Specify an option to be passed to an <b>Wireshark</b> module. The eXtension option is in the form <i>extension_key:value</i>, where <i>extension_key</i> can be:</p>
<p><b>lua_script</b>:<i>lua_script_filename</i> tells <b>Wireshark</b> to load the given script in addition to the default Lua scripts.</p>
<p><b>lua_script</b><i>num</i>:<i>argument</i> tells <b>Wireshark</b> to pass the given argument to the lua script identified by 'num', which is the number indexed order of the 'lua_script' command. For example, if only one script was loaded with '-X lua_script:my.lua', then '-X lua_script1:foo' will pass the string 'foo' to the 'my.lua' script. If two scripts were loaded, such as '-X lua_script:my.lua' and '-X lua_script:other.lua' in that order, then a '-X lua_script2:bar' would pass the string 'bar' to the second lua script, namely 'other.lua'.</p>
<p><b>read_format</b>:<i>file_format</i> tells <b>Wireshark</b> to use the given file format to read in the file (the file given in the <b>-r</b> command option).</p>
<p><b>stdin_descr</b>:<i>description</i> tells <b>Wireshark</b> to use the given description when capturing from standard input (<b>-i -</b>).</p> <p>-y|--linktype &lt;capture link type&gt;</p> <p>If a capture is started from the command line with <b>-k</b>, set the data link type to use while capturing packets. The values reported by <b>-L</b> are the values that can be used.</p>
<p>This option can occur multiple times. If used before the first occurrence of the <b>-i</b> option, it sets the default capture link type. If used after an <b>-i</b> option, it sets the capture link type for the interface specified by the last <b>-i</b> option occurring before this option. If the capture link type is not set specifically, the default capture link type is used if provided.</p> <p>-Y|--display-filter &lt;displaY filter&gt;</p>
<p>Start with the given display filter.</p>
<p>-z &lt;statistics&gt;</p> <p>Get <b>Wireshark</b> to collect various types of statistics and display the result in a window that updates in semi-real time.</p>
<p>Some of the currently implemented statistics are:</p> <p><b>-z help</b></p>
<p>Display all possible values for <b>-z</b>.</p>
<p><b>-z</b> afp,srt[,<i>filter</i>]</p> <p>Show Apple Filing Protocol service response time statistics.</p> <p><b>-z</b> conv,<i>type</i>[,<i>filter</i>]</p> <p>Create a table that lists all conversations that could be seen in the capture. <i>type</i> specifies the conversation endpoint types for which we want to generate the statistics; currently the supported ones are:</p>
 <pre>&quot;eth&quot;   Ethernet addresses
&quot;fc&quot;    Fibre Channel addresses
&quot;fddi&quot;  FDDI addresses
&quot;ip&quot;    IPv4 addresses
&quot;ipv6&quot;  IPv6 addresses
&quot;ipx&quot;   IPX addresses
&quot;tcp&quot;   TCP/IP socket pairs   Both IPv4 and IPv6 are supported
&quot;tr&quot;    Token Ring addresses
&quot;udp&quot;   UDP/IP socket pairs   Both IPv4 and IPv6 are supported</pre> <p>If the optional <i>filter</i> is specified, only those packets that match the filter will be used in the calculations.</p>
<p>The table is presented with one line for each conversation and displays the number of packets/bytes in each direction as well as the total number of packets/bytes. By default, the table is sorted according to the total number of packets.</p>
<p>These tables can also be generated at runtime by selecting the appropriate conversation type from the menu &quot;Tools/Statistics/Conversation List/&quot;.</p> <p><b>-z</b> dcerpc,srt,<i>name-or-uuid</i>,<i>major</i>.<i>minor</i>[,<i>filter</i>]</p> <p>Collect call/reply SRT (Service Response Time) data for DCERPC interface <i>name</i> or <i>uuid</i>, version <i>major</i>.<i>minor</i>. Data collected is the number of calls for each procedure, MinSRT, MaxSRT and AvgSRT. Interface <i>name</i> and <i>uuid</i> are case-insensitive.</p>
<p>Example: <b>-z dcerpc,srt,12345778-1234-abcd-ef00-0123456789ac,1.0</b> will collect data for the CIFS SAMR Interface.</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z dcerpc,srt,12345778-1234-abcd-ef00-0123456789ac,1.0,ip.addr==1.2.3.4</b> will collect SAMR SRT statistics for a specific host.</p> <p><b>-z</b> dhcp,stat[,<i>filter</i>]</p>
<p>Show DHCP (BOOTP) statistics.</p>
<p><b>-z</b> expert</p>
<p>Show expert information.</p>
<p><b>-z</b> fc,srt[,<i>filter</i>]</p> <p>Collect call/reply SRT (Service Response Time) data for FC. Data collected is the number of calls for each Fibre Channel command, MinSRT, MaxSRT and AvgSRT.</p>
<p>Example: <b>-z fc,srt</b> will calculate the Service Response Time as the time delta between the First packet of the exchange and the Last packet of the exchange.</p>
<p>The data will be presented as separate tables for all normal FC commands, Only those commands that are seen in the capture will have its stats displayed.</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;fc,srt,fc.id==01.02.03&quot;</b> will collect stats only for FC packets exchanged by the host at FC address 01.02.03 .</p> <p><b>-z</b> h225,counter[<i>,filter</i>]</p> <p>Count ITU-T H.225 messages and their reasons. In the first column you get a list of H.225 messages and H.225 message reasons which occur in the current capture file. The number of occurrences of each message or reason is displayed in the second column.</p>
<p>Example: <b>-z h225,counter</b></p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;h225,counter,ip.addr==1.2.3.4&quot;</b> will collect stats only for H.225 packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> h225,srt[<i>,filter</i>]</p> <p>Collect request/response SRT (Service Response Time) data for ITU-T H.225 RAS. Data collected is the number of calls of each ITU-T H.225 RAS Message Type, Minimum SRT, Maximum SRT, Average SRT, Minimum in Packet, and Maximum in Packet. You will also get the number of Open Requests (Unresponded Requests), Discarded Responses (Responses without matching request) and Duplicate Messages.</p>
<p>Example: <b>-z h225,srt</b></p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;h225,srt,ip.addr==1.2.3.4&quot;</b> will collect stats only for ITU-T H.225 RAS packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> io,stat</p> <p>Collect packet/bytes statistics for the capture in intervals of 1 second. This option will open a window with up to 5 color-coded graphs where number-of-packets-per-second or number-of-bytes-per-second statistics can be calculated and displayed.</p>
<p>This option can be used multiple times on the command line.</p>
<p>This graph window can also be opened from the Analyze:Statistics:Traffic:IO-Stat menu item.</p> <p><b>-z</b> ldap,srt[,<i>filter</i>]</p> <p>Collect call/reply SRT (Service Response Time) data for LDAP. Data collected is the number of calls for each implemented LDAP command, MinSRT, MaxSRT and AvgSRT.</p>
<p>Example: <b>-z ldap,srt</b> will calculate the Service Response Time as the time delta between the Request and the Response.</p>
<p>The data will be presented as separate tables for all implemented LDAP commands, Only those commands that are seen in the capture will have its stats displayed.</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: use <b>-z &quot;ldap,srt,ip.addr==10.1.1.1&quot;</b> will collect stats only for LDAP packets exchanged by the host at IP address 10.1.1.1 .</p>
<p>The only LDAP commands that are currently implemented and for which the stats will be available are: BIND SEARCH MODIFY ADD DELETE MODRDN COMPARE EXTENDED</p> <p><b>-z</b> megaco,srt[<i>,filter</i>]</p> <p>Collect request/response SRT (Service Response Time) data for MEGACO. (This is similar to <b>-z smb,srt</b>). Data collected is the number of calls for each known MEGACO Command, Minimum SRT, Maximum SRT and Average SRT.</p>
<p>Example: <b>-z megaco,srt</b></p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;megaco,srt,ip.addr==1.2.3.4&quot;</b> will collect stats only for MEGACO packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> mgcp,srt[<i>,filter</i>]</p> <p>Collect request/response SRT (Service Response Time) data for MGCP. (This is similar to <b>-z smb,srt</b>). Data collected is the number of calls for each known MGCP Type, Minimum SRT, Maximum SRT and Average SRT.</p>
<p>Example: <b>-z mgcp,srt</b></p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;mgcp,srt,ip.addr==1.2.3.4&quot;</b> will collect stats only for MGCP packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> mtp3,msus[,&lt;filter&gt;]</p>
<p>Show MTP3 MSU statistics.</p>
<p><b>-z</b> multicast,stat[,&lt;filter&gt;]</p>
<p>Show UDP multicast stream statistics.</p>
<p><b>-z</b> rpc,programs</p> <p>Collect call/reply SRT data for all known ONC-RPC programs/versions. Data collected is the number of calls for each protocol/version, MinSRT, MaxSRT and AvgSRT.</p> <p><b>-z</b> rpc,srt,<i>name-or-number</i>,<i>version</i>[,&lt;filter&gt;]</p> <p>Collect call/reply SRT (Service Response Time) data for program <i>name</i>/<i>version</i> or <i>number</i>/<i>version</i>. Data collected is the number of calls for each procedure, MinSRT, MaxSRT and AvgSRT. Program <i>name</i> is case-insensitive.</p>
<p>Example: <b>-z rpc,srt,100003,3</b> will collect data for NFS v3.</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z rpc,srt,nfs,3,nfs.fh.hash==0x12345678</b> will collect NFS v3 SRT statistics for a specific file.</p> <p><b>-z</b> scsi,srt,<i>cmdset</i>[,&lt;filter&gt;]</p> <p>Collect call/reply SRT (Service Response Time) data for SCSI commandset &lt;cmdset&gt;.</p>
<p>Commandsets are 0:SBC 1:SSC 5:MMC</p>
<p>Data collected is the number of calls for each procedure, MinSRT, MaxSRT and AvgSRT.</p>
<p>Example: <b>-z scsi,srt,0</b> will collect data for SCSI BLOCK COMMANDS (SBC).</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z scsi,srt,0,ip.addr==1.2.3.4</b> will collect SCSI SBC SRT statistics for a specific iscsi/ifcp/fcip host.</p> <p><b>-z</b> sip,stat[<i>,filter</i>]</p> <p>This option will activate a counter for SIP messages. You will get the number of occurrences of each SIP Method and of each SIP Status-Code. Additionally you also get the number of resent SIP Messages (only for SIP over UDP).</p>
<p>Example: <b>-z sip,stat</b></p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;sip,stat,ip.addr==1.2.3.4&quot;</b> will collect stats only for SIP packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> smb,srt[,<i>filter</i>]</p> <p>Collect call/reply SRT (Service Response Time) data for SMB. Data collected is the number of calls for each SMB command, MinSRT, MaxSRT and AvgSRT.</p>
<p>Example: <b>-z smb,srt</b></p>
<p>The data will be presented as separate tables for all normal SMB commands, all Transaction2 commands and all NT Transaction commands. Only those commands that are seen in the capture will have their stats displayed. Only the first command in a xAndX command chain will be used in the calculation. So for common SessionSetupAndX + TreeConnectAndX chains, only the SessionSetupAndX call will be used in the statistics. This is a flaw that might be fixed in the future.</p>
<p>This option can be used multiple times on the command line.</p>
<p>If the optional <i>filter</i> is provided, the stats will only be calculated on those calls that match that filter.</p>
<p>Example: <b>-z &quot;smb,srt,ip.addr==1.2.3.4&quot;</b> will collect stats only for SMB packets exchanged by the host at IP address 1.2.3.4 .</p> <p><b>-z</b> voip,calls</p> <p>This option will show a window that shows VoIP calls found in the capture file. This is the same window shown as when you go to the Statistics Menu and choose VoIP Calls.</p>
<p>Example: <b>-z voip,calls</b></p> <p><b>-z</b> wlan,stat[,&lt;filter&gt;]</p>
<p>Show IEEE 802.11 network and station statistics.</p>
<p><b>-z</b> wsp,stat[,&lt;filter&gt;]</p>
<p>Show WSP packet counters.</p> <h2>DISSECTION OPTIONS</h2>
<p>-d &lt;layer type&gt;==&lt;selector&gt;,&lt;decode-as protocol&gt;</p> <p>Like Wireshark’s <b>Decode As...</b> feature, this lets you specify how a layer type should be dissected. If the layer type in question (for example, <b>tcp.port</b> or <b>udp.port</b> for a TCP or UDP port number) has the specified selector value, packets should be dissected as the specified protocol.</p>
<p><b>Example 1. Decode As Port</b> <br/>
</p> <p><b>-d tcp.port==8888,http</b> will decode any traffic running over TCP port 8888 as HTTP.</p> <p>See the <a href="/docs/linux/man/1-tshark/">tshark</a>(1) manual page for more examples.</p> <p>--disable-all-protocols</p>
<p>Disable dissection of all protocols.</p>
<p>--disable-protocol &lt;proto_name&gt;[,&lt;proto_name&gt;,...]</p>
<p>Disable dissection of proto_name. Use a proto_name of <b>ALL</b> to override your chosen profile’s default enabled protocol list and temporarily disable all protocols.</p>
<p>--disable-heuristic &lt;short_name&gt;</p>
<p>Disable dissection of heuristic protocol.</p>
<p>--enable-protocol &lt;proto_name&gt;[,&lt;proto_name&gt;,...]</p> <p>Enable dissection of proto_name. Use a proto_name of <b>ALL</b> to override your chosen profile’s default disabled protocol list and temporarily enable all protocols which are enabled by default.</p>
<p>If a protocol is implicated in both <b>--disable-protocol</b> and <b>--enable-protocol</b>, the protocol is enabled. This allows you to temporarily disable all protocols but a list of exceptions. Example: <b>--disable-protocol ALL --enable-protocol eth,ip</b></p> <p>--enable-heuristic &lt;short_name&gt;</p>
<p>Enable dissection of heuristic protocol.</p>
<p>-K &lt;keytab&gt;</p> <p>Load kerberos crypto keys from the specified keytab file. This option can be used multiple times to load keys from several files.</p>
<p>Example: <b>-K krb5.keytab</b></p> <p>-n</p>
<p>Disable network object name resolution (such as hostname, TCP and UDP port names); the <b>-N</b> option might override this one.</p>
<p>-N &lt;name resolving flags&gt;</p> <p>Turn on name resolving only for particular types of addresses and port numbers, with name resolving for other types of addresses and port numbers turned off. This option (along with <b>-n</b>) can be specified multiple times; the last value given overrides earlier ones. This option and <b>-n</b> override the options from the preferences, including preferences set via the <b>-o</b> option. If both <b>-N</b> and <b>-n</b> options are not present, the values from the preferences are used, which default to <b>-N dmN</b>.</p>
<p>The argument is a string that may contain the letters:</p>
<p><b>d</b> to enable resolution from captured DNS packets</p>
<p><b>g</b> to enable IP address geolocation information lookup from configured MaxMind databases</p>
<p><b>m</b> to enable MAC address resolution</p>
<p><b>n</b> to enable network address resolution</p>
<p><b>N</b> to enable using external resolvers (e.g., DNS) for network address resolution; no effect without <b>n</b> also enabled.</p>
<p><b>s</b> to enable address resolution using SNI information found in captured handshake packets</p>
<p><b>t</b> to enable transport-layer port number resolution</p>
<p><b>v</b> to enable VLAN IDs to names resolution</p> <p>--only-protocols &lt;protocols&gt;</p>
<p>Only enable dissection of these protocols, comma separated. Disable everything else.</p>
<p>-t (a|ad|adoy|d|dd|e|r|u|ud|udoy)[.[N]]|.[N]</p> <p>Set the format of the packet timestamp displayed in the default time column. The format can be one of:</p>
<p><b>a</b> absolute: The absolute time, as local time in your time zone, is the actual time the packet was captured, with no date displayed</p>
<p><b>ad</b> absolute with date: The absolute date, displayed as YYYY-MM-DD, and time, as local time in your time zone, is the actual time and date the packet was captured</p>
<p><b>adoy</b> absolute with date using day of year: The absolute date, displayed as YYYY/DOY, and time, as local time in your time zone, is the actual time and date the packet was captured</p>
<p><b>d</b> delta: The delta time is the time since the previous packet was captured</p>
<p><b>dd</b> delta_displayed: The delta_displayed time is the time since the previous displayed packet was captured</p>
<p><b>e</b> epoch: The time in seconds since epoch (Jan 1, 1970 00:00:00)</p>
<p><b>r</b> relative: The relative time is the time elapsed between the first packet and the current packet</p>
<p><b>u</b> UTC: The absolute time, as UTC with a &quot;Z&quot; suffix, is the actual time the packet was captured, with no date displayed</p>
<p><b>ud</b> UTC with date: The absolute date, displayed as YYYY-MM-DD, and time, as UTC with a &quot;Z&quot; suffix, is the actual time and date the packet was captured</p>
<p><b>udoy</b> UTC with date using day of year: The absolute date, displayed as YYYY/DOY, and time, as UTC with a &quot;Z&quot; suffix, is the actual time and date the packet was captured</p>
<p><b>.[N]</b> Set the precision: N is the number of decimals (0 through 9). If using &quot;.&quot; without N, automatically determine precision from trace.</p>
<p>The default format is relative with precision based on capture format.</p> <p>-u &lt;s|hms&gt;</p> <p>Specifies how packet timestamp formats in <b>-t</b> which are relative times (i.e. relative, delta, and delta_displayed) are displayed. Valid choices are:</p>
<p><b>s</b> for seconds</p>
<p><b>hms</b> for hours, minutes, and seconds</p>
<p>The default format is seconds.</p> <h2>DIAGNOSTIC OPTIONS</h2>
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
<p>Write log messages and stderr output to the specified file.</p> <h2>INTERFACE</h2>
<p>The <i>Wireshark User’s Guide</i> &lt;https://www.wireshark.org/docs/wsug_html_chunked/&gt; contains a description of the user interface. It also may be installed locally along with Wireshark. Pressing the F1 key will attempt to open the guide locally if present, falling back to the online guide if not.</p> <h2>CAPTURE FILTER SYNTAX</h2>
<p>See the manual page of <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or, if that doesn’t exist, <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), or, if that doesn’t exist, <i></i> &lt;https://wiki.wireshark.org/CaptureFilters&gt;.</p> <h2>DISPLAY FILTER SYNTAX</h2>
<p>For a complete table of protocol and protocol fields that are filterable in <b>Wireshark</b> see the <a href="/docs/linux/man/4-wireshark-filter/">wireshark-filter</a>(4) manual page.</p> <h2>FILES</h2>
<p>These files contain various <b>Wireshark</b> configuration settings.</p>
<p>Preferences</p> <p>The <i>preferences</i> files contain global (system-wide) and personal preference settings. If the system-wide preference file exists, it is read first, overriding the default settings. If the personal preferences file exists, it is read next, overriding any previous values. Note: If the command line flag <b>-o</b> is used (possibly more than once), it will in turn override values from the preferences files.</p>
<p>The preferences settings are in the form <i>prefname:value</i>, one per line, where <i>prefname</i> is the name of the preference and <i>value</i> is the value to which it should be set; white space is allowed between <b>:</b> and <i>value</i>. A preference setting can be continued on subsequent lines by indenting the continuation lines with white space. A <b>#</b> character starts a comment that runs to the end of the line:</p>
 <pre># Vertical scrollbars should be on right side?
# TRUE or FALSE (case-insensitive).
gui.scrollbar_on_right: TRUE</pre> <p>The global preferences file is looked for in the <i>wireshark</i> directory under the <i>share</i> subdirectory of the main installation directory. On macOS, this would typically be <i>/Application/Wireshark.app/Contents/Resources/share</i>; on other UNIX-compatible systems, such as Linux, \*BSD, Solaris, and AIX, this would typically be <i>/usr/share/wireshark/preferences</i> for system-installed packages and <i>/usr/local/share/wireshark/preferences</i> for locally-installed packages; on Windows, this would typically be <i>C:\Program Files\Wireshark\preferences</i>.</p>
<p>On UNIX-compatible systems, the personal preferences file is looked for in <i>$XDG_CONFIG_HOME/wireshark/preferences</i>, (or, if <i>$XDG_CONFIG_HOME/wireshark</i> does not exist while <i>$HOME/.wireshark</i> does exist, <i>$HOME/.wireshark/preferences</i>); this is typically <i>$HOME/.config/wireshark/preferences</i>. On Windows, the personal preferences file is looked for in <i>%APPDATA%\Wireshark\preferences</i> (or, if %APPDATA% isn’t defined, <i>%USERPROFILE%\Application Data\Wireshark\preferences</i>).</p>
<p>Note: Whenever the preferences are saved by using the <i>Save</i> button in the <i>Edit:Preferences</i> dialog box, your personal preferences file will be overwritten with the new settings, destroying any comments and unknown/obsolete settings that were in the file.</p> <p>Recent</p> <p>The <i>recent</i> file contains personal settings (mostly GUI related) such as the current <b>Wireshark</b> window size. The file is saved at program exit and read in at program start automatically. Note: The command line flag <b>-o</b> may be used to override settings from this file.</p>
<p>The settings in this file have the same format as in the <i>preferences</i> files, and the same directory as for the personal preferences file is used.</p>
<p>Note: Whenever Wireshark is closed, your recent file will be overwritten with the new settings, destroying any comments and unknown/obsolete settings that were in the file.</p> <p>Disabled (Enabled) Protocols</p> <p>The <i>disabled_protos</i> files contain system-wide and personal lists of protocols that have been disabled, so that their dissectors are never called. The files contain protocol names, one per line, where the protocol name is the same name that would be used in a display filter for the protocol:</p>
 <pre>http
tcp     # a comment</pre> <p>If a protocol is listed in the global <i>disabled_protos</i> file it cannot be enabled by the user. Thus it is not displayed in the <i>Analyze::Enabled Protocols</i> dialog box.</p>
<p>The global <i>disabled_protos</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>disabled_protos</i> file uses the same directory as the personal preferences file.</p>
<p>The <i>disabled_protos</i> files list only protocols that are enabled by default but have been disabled; protocols that are disabled by default (such as some postdissectors) are not listed. There are analogous <i>enabled_protos</i> files for protocols that are disabled by default but have been enabled.</p>
<p>Note: Whenever the disabled protocols list is saved by using the <i>Save</i> button in the <i>Analyze:Enabled Protocols</i> dialog box, your personal disabled protocols file will be overwritten with the new settings, destroying any comments that were in the file.</p> <p>Heuristic Dissectors</p> <p>The <i>heuristic_protos</i> files contain system-wide and personal lists of heuristic dissectors and indicate whether they are enabled or disabled. The files contain heuristic dissector unique short names, one per line, followed by a comma and 0 for disabled and 1 for enabled:</p>
 <pre>quic,1
rtcp_stun,1
rtcp_udp,1
rtp_stun,0
rtp_udp,0
tls_tcp,1</pre> <p>The global <i>heuristic_protos</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>heuristic_protos</i> file uses the same directory as the personal preferences file.</p> <p>Name Resolution (hosts)</p> <p>Entries in <i>hosts</i> files in the global and personal preferences directory are used to resolve IPv4 and IPv6 addresses before any other attempts are made to resolve them. The file has the standard <i>hosts</i> file syntax; each line contains one IP address and name, separated by whitespace. The personal <i>hosts</i> file, if present, overrides the one in the global directory.</p>
<p>Capture filter name resolution is handled by libpcap on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, and Npcap on Windows. As such the Wireshark personal <i>hosts</i> file will not be consulted for capture filter name resolution.</p> <p>Name Resolution (subnets)</p> <p>If an IPv4 address cannot be translated via name resolution (no exact match is found) then a partial match is attempted via the <i>subnets</i> file. Both the global <i>subnets</i> file and personal <i>subnets</i> files are used if they exist.</p>
<p>Each line of this file consists of an IPv4 address, a subnet mask length separated only by a / and a name separated by whitespace. While the address must be a full IPv4 address, any values beyond the mask length are subsequently ignored.</p>
<p>An example is:</p>
<p># Comments must be prepended by the # sign! 192.168.0.0/24 ws_test_network</p>
<p>A partially matched name will be printed as &quot;subnet-name.remaining-address&quot;. For example, &quot;192.168.0.1&quot; under the subnet above would be printed as &quot;ws_test_network.1&quot;; if the mask length above had been 16 rather than 24, the printed address would be &quot;ws_test_network.0.1&quot;.</p> <p>Name Resolution (ethers)</p> <p>The <i>ethers</i> files are consulted to correlate 6-byte EUI-48 and 8-byte EUI-64 hardware addresses to names. First the personal <i>ethers</i> file is tried and if an address is not found there the global <i>ethers</i> file is tried next.</p>
<p>The file has a similar format to that defined by <a href="/docs/linux/man/5-ethers/">ethers</a>(5) on some UNIX-like systems. Each line contains one hardware address and name, separated by whitespace (tabs or spaces). The hexadecimal digits of the hardware address are separated by colons (:), dashes (-) or periods (.). The same separator character must be used consistently in an address. A # indicates a comment that extends to the rest of the line. Both 6-byte MAC and 8-byte EUI-64 addresses are supported. The following four lines are valid lines of an <i>ethers</i> file:</p>
 <pre>ff:ff:ff:ff:ff:ff          Broadcast
c0-00-ff-ff-ff-ff          TR_broadcast
00.00.00.00.00.00          Zero_broadcast
00:00:00:00:00:00:00:00    EUI64_zero_broadcast</pre> <p>Note that this accepts a greater variety of formats than the file defined by <a href="/docs/linux/man/5-ethers/">ethers</a>(5) on most UN*X systems.</p>
<p>The global <i>ethers</i> file is looked for in the <i>/etc</i> directory on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, and in the main installation directory (for example, <i>C:\Program</i> <i>Files\Wireshark</i>) on Windows systems.</p>
<p>The personal <i>ethers</i> file is looked for in the same directory as the personal preferences file.</p>
<p>Capture filter name resolution is handled by libpcap on UNIX-compatible systems and Npcap on Windows. As such the Wireshark personal <i>ethers</i> file will not be consulted for capture filter name resolution.</p> <p>Name Resolution (manuf)</p> <p>The <i>manuf</i> file is used to match the 3-byte vendor portion of a 6-byte hardware address with the manufacturer’s name; it can also contain well-known MAC addresses and address ranges specified with a netmask. The format of the file is similar the <i>ethers</i> files, except that entries such as:</p>
 <pre>00:00:0C      Cisco     Cisco Systems, Inc</pre> <p>can be provided, with the 3-byte OUI and both an abbreviated and long name for a vendor, and entries such as:</p>
 <pre>00-00-0C-07-AC/40     All-HSRP-routers</pre> <p>can be specified, with a MAC address and a mask indicating how many bits of the address must match. The above entry, for example, has 40 significant bits, or 5 bytes, and would match addresses from 00-00-0C-07-AC-00 through 00-00-0C-07-AC-FF. The mask need not be a multiple of 8.</p>
<p>A global <i>manuf</i> file is looked for in the same directory as the global preferences file, and a personal <i>manuf</i> file is looked for in the same directory as the personal preferences file.</p>
<p>In earlier versions of Wireshark, official information from the IEEE Registration Authority was distributed in this format as the global <i>manuf</i> file. This information is now compiled in to speed program startup, but the internal information can be written out in this format with <b>tshark -G manuf</b>.</p>
<p>In addition to the <i>manuf</i> file, another file with the same format, <i>wka</i>, is looked for in the global directory. This file is distributed with Wireshark, and contains data about well-known MAC adddresses and address ranges assembled from various non IEEE but respected sources.</p> <p>Name Resolution (services)</p> <p>The <i>services</i> file is used to translate port numbers into names. Both the global <i>services</i> file and personal <i>services</i> files are used if they exist.</p>
<p>The file has the standard <i>services</i> file syntax; each line contains one (service) name and one transport identifier separated by white space. The transport identifier includes one port number and one transport protocol name (typically tcp, udp, or sctp) separated by a /.</p>
<p>An example is:</p>
<p>mydns 5045/udp # My own Domain Name Server mydns 5045/tcp # My own Domain Name Server</p>
<p>In earlier versions of Wireshark, official information from the IANA Registry was distributed in this format as the global <i>services</i> file. This information is now compiled in to speed program startup, but the internal information can be written out in this format with <b>tshark -G services</b>.</p> <p>Name Resolution (ipxnets)</p> <p>The <i>ipxnets</i> files are used to correlate 4-byte IPX network numbers to names. First the global <i>ipxnets</i> file is tried and if that address is not found there the personal one is tried next.</p>
<p>The format is the same as the <i>ethers</i> file, except that each address is four bytes instead of six. Additionally, the address can be represented as a single hexadecimal number, as is more common in the IPX world, rather than four hex octets. For example, these four lines are valid lines of an <i>ipxnets</i> file:</p>
 <pre>C0.A8.2C.00              HR
c0-a8-1c-00              CEO
00:00:BE:EF              IT_Server1
110f                     FileServer3</pre> <p>The global <i>ipxnets</i> file is looked for in the <i>/etc</i> directory on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, and in the main installation directory (for example, <i>C:\Program</i> <i>Files\Wireshark</i>) on Windows systems.</p>
<p>The personal <i>ipxnets</i> file is looked for in the same directory as the personal preferences file.</p> <p>Name Resolution (ss7pcs)</p> <p>The <i>ss7pcs</i> file is used to translate SS7 point codes to names. It is read from the personal configuration directory.</p>
<p>Each line in this file consists of one network indicator followed by a dash followed by a point code in decimal and a node name separated by whitespace. An example is:</p>
 <pre>2-1234 MyPointCode1</pre> <p>Name Resolution (vlans)</p> <p>The <i>vlans</i> file is used to translate VLAN tag IDs into names. It is read from the personal configuration directory.</p>
<p>Each line in this file consists of one VLAN tag ID separated by whitespace from a name. An example is:</p>
 <pre>123    Server-Lan
2049   HR-Client-LAN</pre> <p>Capture Filters</p> <p>The <i>cfilters</i> files contain system-wide and personal capture filters. Each line contains one filter, starting with the string displayed in the dialog box in quotation marks, followed by the filter string itself:</p>
 <pre>&quot;HTTP&quot; port 80
&quot;DCERPC&quot; port 135</pre> <p>The global <i>cfilters</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>cfilters</i> file uses the same directory as the personal preferences file. It is written through the Capture:Capture Filters dialog.</p>
<p>If the global <i>cfilters</i> file exists, it is used only if the personal <i>cfilters</i> file does not exist; global and personal capture filters are not merged.</p> <p>Display Filters</p> <p>The <i>dfilters</i> files contain system-wide and personal display filters. Each line contains one filter, starting with the string displayed in the dialog box in quotation marks, followed by the filter string itself:</p>
 <pre>&quot;HTTP&quot; http
&quot;DCERPC&quot; dcerpc</pre> <p>The global <i>dfilters</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>dfilters</i> file uses the same directory as the personal preferences file. It is written through the Analyze:Display Filters dialog.</p>
<p>If the global <i>dfilters</i> file exists, it is used only if the personal <i>dfilters</i> file does not exist; global and personal display filters are not merged.</p> <p>Display Filter Macros</p> <p>The <i>dmacros</i> files contain system-wide and personal display filter macros. Each line contains one filter, starting with the string displayed in the dialog box in quotation marks, followed by the macro expression itself:</p>
 <pre>&quot;private_ipv6&quot; ipv6 &amp;&amp; $1 == fc00::/7
&quot;private_ethernet&quot; $1[0] &amp; 0x0F == 2
&quot;private_ipv4&quot; $1 == 192.168.0.0/16 or $1 == 172.16.0.0/12 or $1 == 10.0.0.0/8</pre> <p>The global <i>dmacros</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>dmacros</i> file uses the same directory as the personal preferences file. It is written through the Analyze:Display Filter Macros dialog.</p>
<p>If the global <i>dmacros</i> file exists, it is used only if the personal <i>dmacros</i> file does not exist; global and personal display filters are not merged.</p>
<p>Prior to Wireshark 4.4, a <i>dfilter_macros</i> file with a somewhat different syntax was used. That file is looked for at startup if a <i>dmacros</i> file is not found and used to migrate to the new format.</p> <p>Color Filters (Coloring Rules)</p> <p>The <i>colorfilters</i> files contain system-wide and personal color filters. Each line contains one filter, starting with the string displayed in the dialog box, followed by the corresponding display filter. Then the background and foreground colors are appended:</p>
 <pre># a comment
@tcp@tcp@[59345,58980,65534][0,0,0]
@udp@udp@[28834,57427,65533][0,0,0]</pre> <p>The global <i>colorfilters</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>colorfilters</i> file uses the same directory as the personal preferences file. It is written through the View:Coloring Rules dialog.</p>
<p>If the global <i>colorfilters</i> file exists, it is used only if the personal <i>colorfilters</i> file does not exist; global and personal color filters are not merged.</p> <p>Plugins</p> <p>Wireshark looks for plugins in both a personal plugin folder and a global plugin folder.</p>
<p>On UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, the global plugin directory is <i>lib/wireshark/plugins/</i> (on some systems substitute <i>lib64</i> for <i>lib</i>) under the main installation directory (for example, <i>/usr/local/lib/wireshark/plugins/</i>). The personal plugin directory is <i>$HOME/.local/lib/wireshark/plugins</i>.</p>
<p>On macOS, if Wireshark is installed as an application bundle, the global plugin folder is instead <i>%APPDIR%/Contents/PlugIns/wireshark</i>.</p>
<p>On Windows, the global plugin folder is <i>plugins/</i> under the main installation directory (for example, <i>C:\Program Files\Wireshark\plugins\</i>). The personal plugin folder is <i>%APPDATA%\Wireshark\plugins</i> (or, if %APPDATA% isn’t defined, <i>%USERPROFILE%\Application Data\Wireshark\plugins</i>).</p>
<p>Lua plugins are stored in the plugin folders; compiled plugins are stored in subfolders of the plugin folders, with the subfolder name being the Wireshark minor version number (X.Y). There is another hierarchical level for each Wireshark plugin type (libwireshark, libwiretap and codecs). For example, the location for a libwireshark plugin <i>foo.so</i> (<i>foo.dll</i> on Windows) would be <i>PLUGINDIR/X.Y/epan</i> (libwireshark used to be called libepan; the other folder names are <i>codecs</i> and <i>wiretap</i>).</p>

<p><br/>
<b>Note</b></p><p>On UNIX-compatible systems, Lua plugins (but not binary plugins) may also <br/> be placed in <i>$XDG_CONFIG_HOME/wireshark/plugins</i>, (or, if <i>$XDG_CONFIG_HOME/wireshark</i> does not exist while <i>$HOME/.wireshark</i> does exist, <i>$HOME/.wireshark/plugins</i>.)</p>
 <p>Note that a dissector plugin module may support more than one protocol; there is not necessarily a one-to-one correspondence between dissector plugin modules and protocols. Protocols supported by a dissector plugin module are enabled and disabled in the same way as protocols built into Wireshark.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>WIRESHARK_CONFIG_DIR</p> <p>This environment variable overrides the location of personal configuration files. On UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, it defaults to <i>$XDG_CONFIG_HOME/wireshark</i> (or, if that directory doesn’t exist but <i>$HOME/.wireshark</i> does exist, <i>$HOME/.wireshark</i>); this is typically <i>$HOME/.config/wireshark</i>. On Windows, it defaults to <i>%APPDATA%\Wireshark</i> (or, if %APPDATA% isn’t defined, <i>%USERPROFILE%\Application Data\Wireshark</i>). Available since Wireshark 3.0.</p> <p>WIRESHARK_DEBUG_WMEM_OVERRIDE</p>
<p>Setting this environment variable forces the wmem framework to use the specified allocator backend for <b>all</b> allocations, regardless of which backend is normally specified by the code. This is mainly useful to developers when testing or debugging. See <i>README.wmem</i> in the source distribution for details.</p>
<p>WIRESHARK_RUN_FROM_BUILD_DIRECTORY</p>
<p>This environment variable causes the plugins and other data files to be loaded from the build directory (where the program was compiled) rather than from the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX.</p>
<p>WIRESHARK_DATA_DIR</p>
<p>This environment variable causes the various data files to be loaded from a directory other than the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems.</p>
<p>WIRESHARK_EXTCAP_DIR</p>
<p>This environment variable causes the various extcap programs and scripts to be run from a directory other than the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems.</p>
<p>WIRESHARK_PLUGIN_DIR</p>
<p>This environment variable causes the various plugins to be loaded from a directory other than the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems.</p>
<p>ERF_RECORDS_TO_CHECK</p>
<p>This environment variable controls the number of ERF records checked when deciding if a file really is in the ERF format. Setting this environment variable a number higher than the default (20) would make false positives less likely.</p>
<p>IPFIX_RECORDS_TO_CHECK</p>
<p>This environment variable controls the number of IPFIX records checked when deciding if a file really is in the IPFIX format. Setting this environment variable a number higher than the default (20) would make false positives less likely.</p>
<p>WIRESHARK_ABORT_ON_DISSECTOR_BUG</p>
<p>If this environment variable is set, <b>Wireshark</b> will call <a href="/docs/linux/man/3-abort/">abort</a>(3) when a dissector bug is encountered. <a href="/docs/linux/man/3-abort/">abort</a>(3) will cause the program to exit abnormally; if you are running <b>Wireshark</b> in a debugger, it should halt in the debugger and allow inspection of the process, and, if you are not running it in a debugger, it will, on some OSes, assuming your environment is configured correctly, generate a core dump file. This can be useful to developers attempting to troubleshoot a problem with a protocol dissector.</p>
<p>WIRESHARK_ABORT_ON_TOO_MANY_ITEMS</p>
<p>If this environment variable is set, <b>Wireshark</b> will call <a href="/docs/linux/man/3-abort/">abort</a>(3) if a dissector tries to add too many items to a tree (generally this is an indication of the dissector not breaking out of a loop soon enough). <a href="/docs/linux/man/3-abort/">abort</a>(3) will cause the program to exit abnormally; if you are running <b>Wireshark</b> in a debugger, it should halt in the debugger and allow inspection of the process, and, if you are not running it in a debugger, it will, on some OSes, assuming your environment is configured correctly, generate a core dump file. This can be useful to developers attempting to troubleshoot a problem with a protocol dissector.</p>
<p>WIRESHARK_QUIT_AFTER_CAPTURE</p>
<p>Cause <b>Wireshark</b> to exit after the end of the capture session. This doesn’t automatically start a capture; you must still use <b>-k</b> to do that. You must also specify an autostop condition, e.g. <b>-c</b> or <b>-a</b> <b>duration:...</b>. This means that you will not be able to see the results of the capture after it stops; it’s primarily useful for testing.</p>
<p>WIRESHARK_LOG_LEVEL</p>
<p>This environment variable controls the verbosity of diagnostic messages to the console. From less verbose to most verbose levels can be critical, warning, message, info, debug or noisy. Levels above the current level are also active. Levels critical and error are always active.</p>
<p>WIRESHARK_LOG_FATAL</p>
<p>Sets the fatal log level. Fatal log levels cause the program to abort. This level can be set to Error, critical or warning. Error is always fatal and is the default.</p>
<p>WIRESHARK_LOG_DOMAINS</p>
<p>This environment variable selects which log domains are active. The filter is given as a case-insensitive comma separated list. If set only the included domains will be enabled. The default domain is always considered to be enabled. Domain filter lists can be preceded by '!' to invert the sense of the match.</p>
<p>WIRESHARK_LOG_DEBUG</p>
<p>List of domains with debug log level. This sets the level of the provided log domains and takes precedence over the active domains filter. If preceded by '!' this disables the debug level instead.</p>
<p>WIRESHARK_LOG_NOISY</p>
<p>Same as above but for noisy log level instead.</p> <h2>AUTHORS</h2>
<p>Wireshark would not be the powerful, featureful application it is without the generous contributions of hundreds of developers.</p>
<p>A complete list of authors can be found in the AUTHORS file in Wireshark’s source code repository.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-wireshark-filter/">wireshark-filter</a>(4), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), <a href="/docs/linux/man/1-mergecap/">mergecap</a>(1), <a href="/docs/linux/man/1-text2pcap/">text2pcap</a>(1), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p>This is the manual page for <b>Wireshark</b> 4.6.6. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org/&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages/&gt;.</p>
<p>The Wireshark’s User Guide is available at <i></i> &lt;https://www.wireshark.org/docs/wsug_html_chunked/&gt;.</p>
