---

title: "rawshark(1)"
name: "rawshark"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rawshark/"
description: "rawshark – Dump and analyze raw pcap data"
---

<p>rawshark – Dump and analyze raw pcap data</p> <h2>SYNOPSIS</h2>
<p>rawshark [ -d &lt;encap:linktype&gt;|&lt;proto:protoname&gt; ] [ -F &lt;field to display&gt; ] [ -l ] [ -m &lt;bytes&gt; ] [ -o &lt;preference setting&gt; ] ... [ -p ] [ -r &lt;pipe&gt;|- ] [ -R &lt;read (display) filter&gt; ] [ -s ] [ -S &lt;field format&gt; ] [ options ]</p><p>rawshark -h|--help</p><p>rawshark -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Rawshark</b> reads a stream of packets from a file or pipe, and prints a line describing its output, followed by a set of matching fields for each packet on stdout.</p> <h2>INPUT</h2>
<p>Unlike <b>TShark</b>, <b>Rawshark</b> makes no assumptions about encapsulation or input. The <b>-d</b> and <b>-r</b> flags must be specified in order for it to run. One or more <b>-F</b> flags should be specified in order for the output to be useful. The other flags listed above follow the same conventions as <b>Wireshark</b> and <b>TShark</b>.</p>
<p><b>Rawshark</b> expects input records with the following format by default. This matches the format of the packet header and packet data in a pcap-formatted file on disk.</p>
 <pre>struct rawshark_rec_s {
    uint32_t ts_sec;      /* Time stamp (seconds) */
    uint32_t ts_usec;     /* Time stamp (microseconds) */
    uint32_t caplen;      /* Length of the packet buffer */
    uint32_t len;         /* &quot;On the wire&quot; length of the packet */
    uint8_t data[caplen]; /* Packet data */
};</pre> <p>If <b>-p</b> is supplied <b>rawshark</b> expects the following format. This matches the <i>struct pcap_pkthdr</i> structure and packet data used in libpcap or Npcap. This structure’s format is platform-dependent; the size of the <i>tv_sec</i> field in the <i>struct timeval</i> structure could be 32 bits or 64 bits. For <b>rawshark</b> to work, the layout of the structure in the input must match the layout of the structure in <b>rawshark</b>. Note that this format will probably be the same as the previous format if <b>rawshark</b> is a 32-bit program, but will not necessarily be the same if <b>rawshark</b> is a 64-bit program.</p>
 <pre>struct rawshark_rec_s {
    struct timeval ts;    /* Time stamp */
    uint32_t caplen;      /* Length of the packet buffer */
    uint32_t len;         /* &quot;On the wire&quot; length of the packet */
    uint8_t data[caplen]; /* Packet data */
};</pre> <p>In either case, the endianness (byte ordering) of each integer must match the system on which <b>rawshark</b> is running.</p> <h2>OUTPUT</h2>
<p>If one or more fields are specified via the <b>-F</b> flag, <b>Rawshark</b> prints the number, field type, and display format for each field on the first line as &quot;packet number&quot; 0. For each record, the packet number, matching fields, and a &quot;1&quot; or &quot;0&quot; are printed to indicate if the field matched any supplied display filter. A &quot;-&quot; is used to signal the end of a field description and at the end of each packet line. For example, the flags <b>-F ip.src -F</b> <b>dns.qry.type</b> might generate the following output:</p>
 <pre>0 FT_IPv4 BASE_NONE - 1 FT_UINT16 BASE_HEX -
1 1=&quot;1&quot; 0=&quot;192.168.77.10&quot; 1 -
2 1=&quot;1&quot; 0=&quot;192.168.77.250&quot; 1 -
3 0=&quot;192.168.77.10&quot; 1 -
4 0=&quot;74.125.19.104&quot; 1 -</pre> <p>Note that packets 1 and 2 are DNS queries, and 3 and 4 are not. Adding <b>-R &quot;not dns&quot;</b> still prints each line, but there’s an indication that packets 1 and 2 didn’t pass the filter:</p>
 <pre>0 FT_IPv4 BASE_NONE - 1 FT_UINT16 BASE_HEX -
1 1=&quot;1&quot; 0=&quot;192.168.77.10&quot; 0 -
2 1=&quot;1&quot; 0=&quot;192.168.77.250&quot; 0 -
3 0=&quot;192.168.77.10&quot; 1 -
4 0=&quot;74.125.19.104&quot; 1 -</pre> <p>Also note that the output may be in any order, and that multiple matching fields might be displayed.</p> <h2>OPTIONS</h2>
<p>-d &lt;encapsulation&gt;</p> <p>Specify how the packet data should be dissected. The encapsulation is of the form <i>type:value</i>, where <i>type</i> is one of:</p>
<p><b>encap</b>:<i>name</i> Packet data should be dissected using the libpcap/Npcap data link type (DLT) <i>name</i>, e.g. <b>encap:EN10MB</b> for Ethernet. Names are converted using pcap_datalink_name_to_val(). A complete list of DLTs can be found at <i></i> &lt;https://www.tcpdump.org/linktypes.html&gt;.</p>
<p><b>encap</b>:<i>number</i> Packet data should be dissected using the libpcap/Npcap LINKTYPE_ <i>number</i>, e.g. <b>encap:105</b> for raw IEEE 802.11 or <b>encap:101</b> for raw IP.</p>
<p><b>proto</b>:<i>protocol</i> Packet data should be passed to the specified Wireshark protocol dissector, e.g. <b>proto:http</b> for HTTP data.</p> <p>-F &lt;field to display&gt;</p> <p>Add the matching field to the output. Fields are any valid display filter field. More than one <b>-F</b> flag may be specified, and each field can match multiple times in a given packet. A single field may be specified per <b>-F</b> flag. If you want to apply a display filter, use the <b>-R</b> flag.</p> <p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-l</p> <p>Flush the standard output after the information for each packet is printed. (This is not, strictly speaking, line-buffered if <b>-V</b> was specified; however, it is the same as line-buffered if <b>-V</b> wasn’t specified, as only one line is printed for each packet, and, as <b>-l</b> is normally used when piping a live capture to a program or script, so that output for a packet shows up as soon as the packet is seen and dissected, it should work just as well as true line-buffering. We do this as a workaround for a deficiency in the Microsoft Visual C++ C library.)</p>
<p>This may be useful when piping the output of <b>TShark</b> to another program, as it means that the program to which the output is piped will see the dissected data for a packet as soon as <b>TShark</b> sees the packet and generates that output, rather than seeing it only when the standard output buffer containing that data fills up.</p> <p>-m &lt;memory limit bytes&gt;</p>
<p>Limit rawshark’s memory usage to the specified number of bytes. POSIX (non-Windows) only.</p>
<p>-o &lt;preference&gt;:&lt;value&gt;</p> <p>Set a preference value, overriding the default value and any value read from a preference file. The argument to the option is a string of the form <i>prefname:value</i>, where <i>prefname</i> is the name of the preference (which is the same name that would appear in the preference file), and <i>value</i> is the value to which it should be set.</p> <p>-p</p> <p>Assume that packet data is preceded by a pcap_pkthdr struct as defined in pcap.h. On some systems the size of the timestamp data will be different from the data written to disk. On other systems they are identical and this flag has no effect.</p> <p>-r &lt;pipe&gt;|-</p> <p>Read packet data from <i>input source</i>. It can be either the name of a FIFO (named pipe) or ``-'' to read data from the standard input, and must have the record format specified above.</p>
<p>If you are sending data to rawshark from a parent process on Windows you should not close rawshark’s standard input handle prematurely, otherwise the C runtime might trigger an exception.</p> <p>-R|--read-filter &lt;read (display) filter&gt;</p> <p>Cause the specified filter (which uses the syntax of read/display filters, rather than that of capture filters) to be applied before printing the output. Read filters and display filters are synonymous in <b>rawshark</b>.</p> <p>-s</p>
<p>Allows standard pcap files to be used as input, by skipping over the 24 byte pcap file header.</p>
<p>-S</p> <p>Use the specified format string to print each field. The following formats are supported:</p>
<p><b>%D</b> Field name or description, e.g. &quot;Type&quot; for dns.qry.type</p>
<p><b>%N</b> Base 10 numeric value of the field.</p>
<p><b>%S</b> String value of the field.</p>
<p>For something similar to Wireshark’s standard display (&quot;Type: A (1)&quot;) you could use <b>%D: %S (%N)</b>.</p> <p>-v|--version</p>
<p>Print the full version information and exit.</p>
<p>-Y|--display-filter &lt;read (display) filter&gt;</p> <p>Cause the specified filter (which uses the syntax of read/display filters, rather than that of capture filters) to be applied before printing the output. Read filters and display filters are synonymous in <b>rawshark</b>.</p> <h2>DISSECTION OPTIONS</h2>
<p>--disable-all-protocols</p>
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
<p>Write log messages and stderr output to the specified file.</p> <h2>READ FILTER SYNTAX</h2>
<p>For a complete table of protocol and protocol fields that are filterable in <b>Rawshark</b> see the <a href="/docs/linux/man/4-wireshark-filter/">wireshark-filter</a>(4) manual page.</p> <h2>FILES</h2>
<p>These files contain various <b>Wireshark</b> configuration settings.</p>
<p>Preferences</p> <p>The <i>preferences</i> files contain global (system-wide) and personal preference settings. If the system-wide preference file exists, it is read first, overriding the default settings. If the personal preferences file exists, it is read next, overriding any previous values. Note: If the command line flag <b>-o</b> is used (possibly more than once), it will in turn override values from the preferences files.</p>
<p>The preferences settings are in the form <i>prefname:value</i>, one per line, where <i>prefname</i> is the name of the preference and <i>value</i> is the value to which it should be set; white space is allowed between <b>:</b> and <i>value</i>. A preference setting can be continued on subsequent lines by indenting the continuation lines with white space. A <b>#</b> character starts a comment that runs to the end of the line:</p>
 <pre># Vertical scrollbars should be on right side?
# TRUE or FALSE (case-insensitive).
gui.scrollbar_on_right: TRUE</pre> <p>The global preferences file is looked for in the <i>wireshark</i> directory under the <i>share</i> subdirectory of the main installation directory. On macOS, this would typically be <i>/Application/Wireshark.app/Contents/Resources/share</i>; on other UNIX-compatible systems, such as Linux, \*BSD, Solaris, and AIX, this would typically be <i>/usr/share/wireshark/preferences</i> for system-installed packages and <i>/usr/local/share/wireshark/preferences</i> for locally-installed packages; on Windows, this would typically be <i>C:\Program Files\Wireshark\preferences</i>.</p>
<p>On UNIX-compatible systems, the personal preferences file is looked for in <i>$XDG_CONFIG_HOME/wireshark/preferences</i>, (or, if <i>$XDG_CONFIG_HOME/wireshark</i> does not exist while <i>$HOME/.wireshark</i> does exist, <i>$HOME/.wireshark/preferences</i>); this is typically <i>$HOME/.config/wireshark/preferences</i>. On Windows, the personal preferences file is looked for in <i>%APPDATA%\Wireshark\preferences</i> (or, if %APPDATA% isn’t defined, <i>%USERPROFILE%\Application Data\Wireshark\preferences</i>).</p> <p>Disabled (Enabled) Protocols</p> <p>The <i>disabled_protos</i> files contain system-wide and personal lists of protocols that have been disabled, so that their dissectors are never called. The files contain protocol names, one per line, where the protocol name is the same name that would be used in a display filter for the protocol:</p>
 <pre>http
tcp     # a comment</pre> <p>If a protocol is listed in the global <i>disabled_protos</i> file it cannot be enabled by the user.</p>
<p>The global <i>disabled_protos</i> file uses the same directory as the global preferences file.</p>
<p>The personal <i>disabled_protos</i> file uses the same directory as the personal preferences file.</p>
<p>The <i>disabled_protos</i> files list only protocols that are enabled by default but have been disabled; protocols that are disabled by default (such as some postdissectors) are not listed. There are analogous <i>enabled_protos</i> files for protocols that are disabled by default but have been enabled.</p> <p>Heuristic Dissectors</p> <p>The <i>heuristic_protos</i> files contain system-wide and personal lists of heuristic dissectors and indicate whether they are enabled or disabled. The files contain heuristic dissector unique short names, one per line, followed by a comma and 0 for disabled and 1 for enabled:</p>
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
2049   HR-Client-LAN</pre> <p>Color Filters (Coloring Rules)</p> <p>The <i>colorfilters</i> files contain system-wide and personal color filters. Each line contains one filter, starting with the string displayed in the dialog box, followed by the corresponding display filter. Then the background and foreground colors are appended:</p>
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
<p>WIRESHARK_CONFIG_DIR</p> <p>This environment variable overrides the location of personal configuration files. On UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX, it defaults to <i>$XDG_CONFIG_HOME/wireshark</i> (or, if that directory doesn’t exist but <i>$HOME/.wireshark</i> does exist, <i>$HOME/.wireshark</i>); this is typically <i>$HOME/.config/wireshark</i>. On Windows, it defaults to <i>%APPDATA%\Wireshark</i> (or, if %APPDATA% isn’t defined, <i>%USERPROFILE%\Application Data\Wireshark</i>). Available since Wireshark 3.0.</p> <p>WIRESHARK_DEBUG_WMEM_OVERRIDE</p> <p>Setting this environment variable forces the wmem framework to use the specified allocator backend for <b>all</b> allocations, regardless of which backend is normally specified by the code. This is mainly useful to developers when testing or debugging. See <i>README.wmem</i> in the source distribution for details.</p> <p>WIRESHARK_RUN_FROM_BUILD_DIRECTORY</p> <p>This environment variable causes the plugins and other data files to be loaded from the build directory (where the program was compiled) rather than from the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems, such as Linux, macOS, \*BSD, Solaris, and AIX.</p> <p>WIRESHARK_DATA_DIR</p> <p>This environment variable causes the various data files to be loaded from a directory other than the standard locations. It has no effect when the program in question is running with root (or setuid) permissions on UNIX-compatible systems.</p> <p>ERF_RECORDS_TO_CHECK</p> <p>This environment variable controls the number of ERF records checked when deciding if a file really is in the ERF format. Setting this environment variable a number higher than the default (20) would make false positives less likely.</p> <p>IPFIX_RECORDS_TO_CHECK</p> <p>This environment variable controls the number of IPFIX records checked when deciding if a file really is in the IPFIX format. Setting this environment variable a number higher than the default (20) would make false positives less likely.</p> <p>WIRESHARK_ABORT_ON_DISSECTOR_BUG</p> <p>If this environment variable is set, <b>Rawshark</b> will call <a href="/docs/linux/man/3-abort/">abort</a>(3) when a dissector bug is encountered. <a href="/docs/linux/man/3-abort/">abort</a>(3) will cause the program to exit abnormally; if you are running <b>Rawshark</b> in a debugger, it should halt in the debugger and allow inspection of the process, and, if you are not running it in a debugger, it will, on some OSes, assuming your environment is configured correctly, generate a core dump file. This can be useful to developers attempting to troubleshoot a problem with a protocol dissector.</p> <p>WIRESHARK_ABORT_ON_TOO_MANY_ITEMS</p> <p>If this environment variable is set, <b>Rawshark</b> will call <a href="/docs/linux/man/3-abort/">abort</a>(3) if a dissector tries to add too many items to a tree (generally this is an indication of the dissector not breaking out of a loop soon enough). <a href="/docs/linux/man/3-abort/">abort</a>(3) will cause the program to exit abnormally; if you are running <b>Rawshark</b> in a debugger, it should halt in the debugger and allow inspection of the process, and, if you are not running it in a debugger, it will, on some OSes, assuming your environment is configured correctly, generate a core dump file. This can be useful to developers attempting to troubleshoot a problem with a protocol dissector.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-wireshark-filter/">wireshark-filter</a>(4), <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), pcap(3), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), <a href="/docs/linux/man/1-text2pcap/">text2pcap</a>(1), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p>This is the manual page for <b>Rawshark</b> 4.6.6. <b>Rawshark</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Rawshark</b> uses the same packet dissection code that <b>Wireshark</b> does, as well as using many other modules from <b>Wireshark</b>; see the list of authors in the <b>Wireshark</b> man page for a list of authors of that code.</p>
