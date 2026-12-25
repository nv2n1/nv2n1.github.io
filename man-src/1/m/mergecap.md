---

title: "mergecap(1)"
name: "mergecap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mergecap/"
description: "mergecap – Merges two or more capture files into one"
---

<p>mergecap – Merges two or more capture files into one</p> <h2>SYNOPSIS</h2>
<p>mergecap [ -a ] [ -F &lt;file format&gt; ] [ -I &lt;IDB merge mode&gt; ] [ -s &lt;snaplen&gt; ] [ -V ] -w &lt;outfile&gt;|- &lt;infile&gt; [&lt;infile&gt; ...]</p><p>mergecap -h|--help</p><p>mergecap -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Mergecap</b> is a program that combines multiple saved capture files into a single output file specified by the <b>-w</b> argument. <b>Mergecap</b> knows how to read <b>pcap</b> and <b>pcapng</b> capture files, including those of <b>tcpdump</b>, <b>Wireshark</b> and other tools that write captures in those formats.</p>
<p>By default, <b>Mergecap</b> writes the capture file in <b>pcapng</b> format, and writes all of the packets from the input capture files to the output file.</p>
<p><b>Mergecap</b> is able to detect, read and write the same capture files that are supported by <b>Wireshark</b>. The input files don’t need a specific filename extension; the file format and an optional gzip, zstd or lz4 compression will be automatically detected. Near the beginning of the DESCRIPTION section of <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1) or <i></i> &lt;https://www.wireshark.org/docs/man-pages/wireshark.html&gt; is a detailed description of the way <b>Wireshark</b> handles this, which is the same way <b>Mergecap</b> handles this.</p>
<p><b>Mergecap</b> can write the file in several output formats. The <b>-F</b> flag can be used to specify the format in which to write the capture file, <b>mergecap -F</b> provides a list of the available output formats.</p>
<p>Packets from the input files are merged in chronological order based on each frame’s timestamp, unless the <b>-a</b> flag is specified. <b>Mergecap</b> assumes that frames within a single capture file are already stored in chronological order. When the <b>-a</b> flag is specified, packets are copied directly from each input file to the output file, independent of each frame’s timestamp.</p>
<p>The output file frame encapsulation type is set to the type of the input files if all input files have the same type. If not all of the input files have the same frame encapsulation type, the output file type is set to WTAP_ENCAP_PER_PACKET. Note that some capture file formats, most notably <b>pcap</b>, do not currently support WTAP_ENCAP_PER_PACKET. This combination will cause the output file creation to fail.</p> <h2>OPTIONS</h2>
<p>-a</p> <p>Causes the frame timestamps to be ignored, writing all packets from the first input file followed by all packets from the second input file. By default, when <b>-a</b> is not specified, the contents of the input files are merged in chronological order based on each frame’s timestamp.</p>
<p>Note: when merging, <b>mergecap</b> assumes that packets within a capture file are already in chronological order.</p> <p>-F &lt;file format&gt;</p> <p>Sets the file format of the output capture file. <b>Mergecap</b> can write the file in several formats; <b>mergecap -F</b> provides a list of the available output formats. By default this is the <b>pcapng</b> format.</p> <p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-I &lt;IDB merge mode&gt;</p> <p>Sets the Interface Description Block (IDB) merge mode to use during merging. <b>mergecap -I</b> provides a list of the available IDB merge modes.</p>
<p>Every input file has one or more IDBs, which describe the interface(s) the capture was performed on originally. This includes encapsulation type, interface name, etc. When mergecap merges multiple input files, it has to merge these IDBs somehow for the new merged output file. This flag controls how that is accomplished. The currently available modes are:</p>
<p><b>none</b>: No merging of IDBs is performed, and instead all IDBs are copied to the merged output file.</p>
<p><b>all</b>: IDBs are merged only if all input files have the same number of IDBs, and each IDB matches their respective entry in the other files. (Only the IDBs that occur at the beginning of the files, before any packet blocks, are compared. IDBs that occur later in the files are merged with duplicates iff the initial IDBs were merged.) This is the default mode.</p>
<p><b>any</b>: Any and all duplicate IDBs are merged into one IDB, regardless of what file they are in.</p>
<p>Note that an IDB is only considered a matching duplicate if it has the same encapsulation type, name, speed, time precision, comments, description, etc.</p> <p>-s &lt;snaplen&gt;</p> <p>Sets the snapshot length to use when writing the data. If the <b>-s</b> flag is used to specify a snapshot length, frames in the input file with more captured data than the specified snapshot length will have only the amount of data specified by the snapshot length written to the output file. This may be useful if the program that is to read the output file cannot handle packets larger than a certain size (for example, the versions of snoop in Solaris 2.5.1 and Solaris 2.6 appear to reject Ethernet frames larger than the standard Ethernet MTU, making them incapable of handling gigabit Ethernet captures if jumbo frames were used).</p> <p>-v|--version</p>
<p>Print the full version information and exit.</p>
<p>-V</p>
<p>Causes <b>mergecap</b> to print a number of messages while it’s working.</p>
<p>-w &lt;outfile&gt;|-</p>
<p>Sets the output filename. If the name is '<b>-</b>', stdout will be used. If the <b>--compress</b> option is not given, then the filename extension is used to deduce the desired compression method, if any; e.g., if the name has the extension '.gz', then the output file is compressed to a gzip archive. This setting is mandatory.</p>
<p>--compress &lt;type&gt;</p> <p>Compress the output file using the type compression format. <b>--compress</b> with no argument provides a list of the compression formats supported for writing. The type given takes precedence over the extension of <i>outfile</i>.</p> <h2>DIAGNOSTIC OPTIONS</h2>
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
<p>Write log messages and stderr output to the specified file.</p> <h2>EXAMPLES</h2>
<p>To merge two capture files together into a third capture file, in which the last packet of one file arrives 100 seconds before the first packet of another file, use the following sequence of commands.</p>
<p>First, use:</p>
 <pre>capinfos -aeS a.pcap b.pcap</pre> <p>to determine the start and end times of the two capture files, as seconds since January 1, 1970, 00:00:00 UTC.</p>
<p>If a.pcap starts at 1009932757 and b.pcap ends at 873660281, then the time adjustment to b.pcap that would make it end 100 seconds before a.pcap begins would be 1009932757 - 873660281 - 100 = 136272376 seconds.</p>
<p>Thus, the next step would be to use:</p>
 <pre>editcap -t 136272376 b.pcap b-shifted.pcap</pre> <p>to generate a version of b.pcap with its time stamps shifted 136272376 ahead.</p>
<p>Then the final step would be to use :</p>
 <pre>mergecap -w compare.pcap a.pcap b-shifted.pcap</pre> <p>to merge a.pcap and the shifted b.pcap into compare.pcap.</p> <h2>SEE ALSO</h2>
<p>pcap(3), <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), <a href="/docs/linux/man/1-text2pcap/">text2pcap</a>(1), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p><b>Mergecap</b> is based heavily upon <b>editcap</b> by Richard Sharpe &lt;sharpe[AT]ns.aus.com&gt; and Guy Harris &lt;guy[AT]alum.mit.edu&gt;.</p>
<p>This is the manual page for <b>Mergecap</b> 4.6.6. <b>Mergecap</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Scott Renfro &lt;scott[AT]renfro.org&gt;</p>
<p><b>Contributors</b> <br/> Bill Guyton &lt;guyton[AT]bguyton.com&gt;</p>
