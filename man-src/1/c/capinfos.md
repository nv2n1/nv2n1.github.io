---

title: "capinfos(1)"
name: "capinfos"
section: "1"
letter: "c"
url: "/docs/linux/man/1-capinfos/"
description: "capinfos – Prints information about capture files"
---

<p>capinfos – Prints information about capture files</p> <h2>SYNOPSIS</h2>
<p>capinfos [ -a ] [ -A ] [ -b ] [ -B ] [ -c ] [ -C ] [ -d ] [ -D ] [ -e ] [ -E ] [ -F ] [ -h ] [ -H ] [ -i ] [ -I ] [ -k ] [ -K ] [ -l ] [ -L ] [ -m ] [ -M ] [ -n ] [ -N ] [ -o ] [ -p ] [ -P ] [ -q ] [ -Q ] [ -r ] [ -R ] [ -s ] [ -S ] [ -t ] [ -T ] [ -u ] [ -v ] [ -x ] [ -y ] [ -z ] &lt;infile&gt; ...</p><p>capinfos -h|--help</p><p>capinfos -v|--version</p><h2>DESCRIPTION</h2>
<p><b>Capinfos</b> is a program that reads one or more capture files and returns some or all available statistics (infos) of each &lt;<i>infile</i>&gt; in one of two types of output formats: long or table.</p>
<p>The long output is suitable for a human to read. The table output is useful for generating a report that can be easily imported into a spreadsheet or database.</p>
<p>The user specifies what type of output (long or table) and which statistics to display by specifying flags (options) that corresponding to the report type and desired infos. If no options are specified, <b>Capinfos</b> will report all statistics available in &quot;long&quot; format.</p>
<p>Options are processed from left to right order with later options superseding or adding to earlier options.</p>
<p><b>Capinfos</b> is able to detect and read the same capture files that are supported by <b>Wireshark</b>. The input files don’t need a specific filename extension; the file format and an optional gzip, zstd or lz4 compression will be automatically detected. Near the beginning of the DESCRIPTION section of <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1) or <i></i> &lt;https://www.wireshark.org/docs/man-pages/wireshark.html&gt; is a detailed description of the way <b>Wireshark</b> handles this, which is the same way <b>Capinfos</b> handles this.</p> <h2>OPTIONS</h2>
<p>-a</p>
<p>Displays the timestamp of the earliest packet in the capture. The earliest packet in the capture is not necessarily the first packet in the capture - if packets exist &quot;out-of-order&quot;, time-wise, in the capture, <b>Capinfos</b> detects this.</p>
<p>-A</p>
<p>Generate all infos. By default <b>Capinfos</b> will display all infos values for each input file, but enabling any of the individual display infos options will disable the generate all option.</p>
<p>-b</p> <p>Separate infos with ASCII SPACE (0x20) characters. This option is only useful when generating a table style report (-T). The various info values will be separated (delimited) from one another with a single ASCII SPACE character.</p>

<p><br/>
<b>Note</b></p><p>Since some of the header labels as well as some <br/> of the value fields contain SPACE characters. This option is of limited value unless one of the quoting options (-q or -Q) is also specified.</p>
 <p>-B</p>
<p>Separate the infos with ASCII TAB characters. This option is only useful when generating a table style report (-T). The various info values will be separated (delimited) from one another with a single ASCII TAB character. The TAB character is the default delimiter when -T style report is enabled.</p>
<p>-c</p>
<p>Displays the number of packets in the capture file.</p>
<p>-C</p> <p>Cancel processing any additional files if and when <b>Capinfos</b> fails to open an input file or gets an error reading an input file. By default <b>Capinfos</b> will continue processing files even if it gets an error opening or reading a file.</p>
<p>Note: An error message will be written to stderr whenever <b>Capinfos</b> fails to open a file or gets an error reading from a file regardless whether the -C option is specified or not. Upon exit, <b>Capinfos</b> will return an error status if any errors occurred during processing.</p> <p>-d</p>
<p>Displays the total length of all packets in the file, in bytes. This counts the size of the packets as they appeared in their original form, not as they appear in this file. For example, if a packet was originally 1514 bytes and only 256 of those bytes were saved to the capture file (if packets were captured with a snaplen or other slicing option), <b>Capinfos</b> will consider the packet to have been 1514 bytes.</p>
<p>-D</p>
<p>Displays a count of the number of decryption secrets in the file. This information is not available in table format.</p>
<p>-e</p>
<p>Displays the timestamp of the latest packet in the capture. The latest packet in the capture is not necessarily the last packet in the capture</p>
<p>•if packets exist &quot;out-of-order&quot;, time-wise, in the capture, <b>Capinfos</b> detects this.</p> <p>-E</p>
<p>Displays the per-file encapsulation of the capture file.</p>
<p>-F</p>
<p>Displays additional capture file information.</p>
<p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-H</p>
<p>Displays the SHA256 and SHA1 hashes for the file. SHA1 output may be removed in the future.</p>
<p>-i</p>
<p>Displays the average data rate, in bits/sec</p>
<p>-I</p>
<p>Displays detailed capture file interface information. This information is not available in table format.</p>
<p>-k</p>
<p>Displays the capture comment. For pcapng files, this is the comment from the section header block.</p>
<p>-K</p>
<p>Use this option to suppress printing capture comments. By default capture comments are enabled. Capture comments are relatively freeform and might contain embedded new-line characters and/or other delimiting characters making it harder for a human or machine to easily parse the <b>Capinfos</b> output. Excluding capture comments can aid in post-processing of output.</p>
<p>-l</p>
<p>Display the snaplen (if any) for a file. snaplen (if available) is determined from the capture file header and by looking for truncated records in the capture file.</p>
<p>-L</p>
<p>Generate long report. <b>Capinfos</b> can generate two different styles of reports. The &quot;long&quot; report is the default style of output and is suitable for a human to use.</p>
<p>-m</p>
<p>Separate the infos with comma (,) characters. This option is only useful when generating a table style report (-T). The various info values will be separated (delimited) from one another with a single comma &quot;,&quot; character.</p>
<p>-M</p>
<p>Print raw (machine readable) values in long reports. By default <b>Capinfos</b> prints numeric values with human-readable SI suffixes, and shows human-readable file type and encapsulation. Table reports (-T) always print raw values.</p>
<p>-n</p>
<p>Displays a count of the number of resolved IPv4 addresses and a count of the number of resolved IPv6 addresses in the file. This information is not available in table format.</p>
<p>-N</p>
<p>Do not quote the infos. This option is only useful when generating a table style report (-T). Excluding any quoting characters around the various values and using a TAB delimiter produces a very &quot;clean&quot; table report that is easily parsed with CLI tools. By default infos are <b>NOT</b> quoted.</p>
<p>-o</p>
<p>Displays &quot;True&quot; if packets exist in strict chronological order or &quot;False&quot; if one or more packets in the capture exists &quot;out-of-order&quot; time-wise.</p>
<p>-p</p>
<p>Display individual packet comments. It is recommended to print raw values (-M) when using this option as packet comments may include newlines and other special characters.</p>
<p>-P</p>
<p>Disable displaying individual packet comments.</p>
<p>-q</p>
<p>Quote infos with single quotes ('). This option is only useful when generating a table style report (-T). When this option is enabled, each value will be encapsulated within a pair of single quote (') characters. This option (when used with the -m option) is useful for generating one type of CSV style file report.</p>
<p>-Q</p>
<p>Quote infos with double quotes (&quot;). This option is only useful when generating a table style report (-T). When this option is enabled, each value will be encapsulated within a pair of double quote (&quot;) characters. This option (when used with the -m option) is useful for generating the most common type of CSV style file report.</p>
<p>-r</p>
<p>Do not generate header record. This option is only useful when generating a table style report (-T). If this option is specified then <b>no</b> header record will be generated within the table report.</p>
<p>-R</p>
<p>Generate header record. This option is only useful when generating a table style report (-T). A header is generated by default. A header record (if generated) is the first line of data reported and includes labels for all the columns included within the table report.</p>
<p>-s</p>
<p>Displays the size of the file, in bytes. This reports the size of the capture file itself.</p>
<p>-S</p>
<p>Display the earliest and latest packet timestamps as seconds since January 1, 1970. Handy for synchronizing dumps using <b>editcap -t</b>.</p>
<p>-t</p>
<p>Displays the capture type of the capture file.</p>
<p>-T</p>
<p>Generate a table report. A table report is a text file that is suitable for importing into a spreadsheet or database. <b>Capinfos</b> can build a tab delimited text file (the default) or several variations on Comma-separated values (CSV) files.</p>
<p>-u</p>
<p>Displays the capture duration, in seconds. This is the difference in time between the earliest packet seen and latest packet seen.</p>
<p>-v|--version</p>
<p>Print the full version information and exit.</p>
<p>-x</p>
<p>Displays the average packet rate, in packets/sec</p>
<p>-y</p>
<p>Displays the average data rate, in bytes/sec</p>
<p>-z</p>
<p>Displays the average packet size, in bytes</p> <h2>DIAGNOSTIC OPTIONS</h2>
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
<p>To see a description of the options use:</p>
 <pre>capinfos -h</pre> <p>To generate a long form report for the capture file mycapture.pcap use:</p>
 <pre>capinfos mycapture.pcap</pre> <p>To generate a TAB delimited table form report for the capture file mycapture.pcap use:</p>
 <pre>capinfos -T mycapture.pcap</pre> <p>To generate a CSV style table form report for the capture file mycapture.pcap use:</p>
 <pre>capinfos -T -m -Q mycapture.pcap</pre> <p>or</p>
 <pre>capinfos -TmQ mycapture.pcap</pre> <p>To generate a TAB delimited table style report with just the filenames, capture type, capture encapsulation type and packet count for all the pcap files in the current directory use:</p>
 <pre>capinfos -T -t -E -c *.pcap</pre> <p>or</p>
 <pre>capinfos -TtEc *.pcap</pre> <p>Note: The ability to use of filename globbing characters are a feature of *nix style command shells.</p>
<p>To generate a CSV delimited table style report of all infos for all pcap files in the current directory and write it to a text file called mycaptures.csv use:</p>
 <pre>capinfos -TmQ *.pcap &gt;mycaptures.csv</pre> <p>The resulting mycaptures.csv file can be easily imported into spreadsheet applications.</p> <h2>SEE ALSO</h2>
<p>pcap(3), <a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-mergecap/">mergecap</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), captype(1), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p> <h2>NOTES</h2>
<p>This is the manual page for <b>Capinfos</b> 4.6.6. <b>Capinfos</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Ian Schorr &lt;ian[AT]ianschorr.com&gt;</p>
<p><b>Contributors</b> <br/> Gerald Combs &lt;gerald[AT]wireshark.org&gt; <br/> Jim Young &lt;jyoung[AT]gsu.edu&gt;</p>
