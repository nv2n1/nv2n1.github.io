---

title: "tcpflow(1)"
name: "tcpflow"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpflow/"
description: "tcpflow – TCP flow recorder"
---

<p>tcpflow – TCP flow recorder</p> <h2>SYNOPSIS</h2>
<pre><code>tcpflow [-aBcCDIpsZ] [-b max_bytes] [-d debug_level] [-[eE] scanner] [-f max_fds] [-F[ctTXMkmg]] [-h|--help] [-i iface] [-l file1.pcap file2.pcap...] [-L semlock] [-m min_bytes] [-o outdir] [-r file1.pcap] [-R file0.pcap] [-S name=value] [-T[filename template]] [-U|--relinquish-privileges username] [-v|--verbose] [-V|--version] [-w file] [-x scanner] [-X file.xml] [-z|--chroot directory] [expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpflow</b> is a program that captures data transmitted as part of TCP connections (flows), and stores the data in a way that is convenient for protocol analysis or debugging. Rather than showing packet-by-packet information, <b>tcpflow</b> reconstructs the actual data streams and stores each flow in a separate file for later analysis. <b>tcpflow</b> understands TCP sequence numbers and will correctly reconstruct data streams regardless of retransmissions or out-of-order delivery. <b>tcpflow</b> provides control over filenames for automatic binning of connections by protocol, IP address or connection number, and has a sophisticated plug-in system for decompressing compressed HTTP connections, undoing MIME encoding, or calling user-provided programs for post-processing.</p>
<p>By default <b>tcpflow</b> stores all captured data in files that have names of the form: <br/>
</p>
<pre><b>192.168.101.102.02345-010.011.012.013.45103</b>
</pre><p><br/>
...where the contents of the above file would be data transmitted from host 192.168.101.102 port 2345, to host 10.11.12.13 port 45103.</p><p>If you want to simply process a few hundred thousand packets and see what you have, try this: <br/>
</p>
<pre><b>tcpflow -a -o outdir -Fk -r packets.pcap</b>
</pre><p><br/>
This will cause <b>tcpflow</b> to perform (-a) all processing, store the output in a directory called <b>outdir,</b> bin the output in directories of 1000 connections each, and read its input from the file <b>packets.pcap</b>. More sophisticated processing is possible, of course.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Enable all processing. Same as <b>-e all.</b></dd> 
<dt><b>-B</b></dt> 
<dd>Force binary output even when printing to console with <b>-C</b> or <b>-c.</b></dd> 
<dt><b>-b <i>max_bytes</i></b></dt> 
<dd>Specifies the maximum size of a captured flow. Any bytes beyond <i>max_bytes</i> from the first byte captured will be discarded. The default is to store an unlimited number of bytes per flow. <b>Note:</b> before version 1.4, <b>tcpflow</b> could only store a maximum of 4GiB per flow.</dd> 
<dt><b>-c</b></dt> 
<dd>Console print. Print the contents of packets to stdout as they are received, without storing any captured data to files (implies <b>-s</b>).</dd> 
<dt><b>-C</b></dt> 
<dd>Console print without the packet source and destination details being printed. Print the contents of packets to stdout as they are received, without storing any captured data to files (implies <b>-s</b>).</dd> 
<dt><b>-D</b></dt> 
<dd>Console output should be in hex.</dd> 
<dt><b>-d</b></dt> 
<dd>Debug level. Set the level of debugging messages printed to stderr to <i>debug_level</i>. Higher numbers produce more messages. <b>-d 0</b> causes completely silent operation. <b>-d 1</b> , the default, produces minimal status messages. <b>-d 10</b> produces verbose output equivalent to <b>-v .</b> Numbers higher than 10 can produce a large amount of debugging information useful only to developers.</dd> 
<dt><b>-E name</b></dt> 
<dd>Disable all scanners and then enable scanner <b>name</b></dd> 
<dt><b>-e name</b></dt> 
<dd>Enable scanner <b>name.</b></dd> 
<dt><b>-e all</b></dt> 
<dd>Enables all scanners. Same as <b>-a</b></dd> 
<dt><b>-e http</b></dt> 
<dd>Perform HTTP post-processing (&quot;After&quot; processing). If the output file is <br/> <pre><b>208.111.153.175.00080-192.168.001.064.37314,</b>
    </pre> Then the post-processing will create the files: <br/> <pre><b>208.111.153.175.00080-192.168.001.064.37314-HTTP</b>
<b>208.111.153.175.00080-192.168.001.064.37314-HTTPBODY</b>
    </pre> If the HTTPBODY was compressed with GZIP, you may get a third file as well: <br/> <pre><b>208.111.153.175.00080-192.168.001.064.37314-HTTPBODY-GZIP</b>
    </pre> Additional information about these streams, such as their MD5 hash value, is also written to the <b>DFXML report</b> file.</dd> 
<dt><b>-e python -S py_path=path -S py_module=module -S py_function=foo</b></dt> 
<dd>Post-process TCP payload by an external python function.</dd>
</dl> <p>The python function must take a single string parameter. The python function can return a string (else the function does must not return). The returned string (if any) is written in the <b>DFXML report</b> file inside the XML tag <b>&lt;scan_python_result&gt;...&lt;/scan_python_result&gt;</b>. A sample python script is available within the tcpflow source code in directory <b>python/plugins</b>.</p>
<p>Example:</p>

<pre>    <b>tcpflow -r my.cap -e python -S py_path=python/plugins -S py_module=samplePlugin -S py_function=sampleFunction</b></pre> <dl> 
<dt><b>-F[format]</b></dt> 
<dd>Specifies format for output filenames.</dd>
</dl> <dl> 
<dt>Format specifiers:</dt> 
 
<dt><b>c</b></dt> 
<dd>Appends the connection counter to ALL filenames.</dd> 
<dt><b>t</b></dt> 
<dd>Prepends each filename with a Unix timestamp (seconds since epoch).</dd> 
<dt><b>T</b></dt> 
<dd>Prepends each filename with an ISO-8601 timestamp.</dd> 
<dt><b>X</b></dt> 
<dd>Do not output any files (other than the <b>DFXML report</b> file).</dd>
</dl> <dl> 
<dt><b>-FM</b></dt> 
<dd>Include MD5 of each flow in the <b>DFXML report</b> file.</dd> 
<dt><b>-FX</b></dt> 
<dd>Suppresses file output entirely, <b>DFXML report</b> file is still produced.</dd> 
<dt><b>-Fk</b></dt> 
<dd>bin output in 1K directories</dd> 
<dt><b>-Fm</b></dt> 
<dd>bin output in 1M directories (2 levels)</dd> 
<dt><b>-Fg</b></dt> 
<dd>bin output in 1G directories (3 levels)</dd> 
<dt><b>-f<i>max_fds</i></b></dt> 
<dd>Max file descriptors used. Limit the number of file descriptors used by <b>tcpflow</b> to <i>max_fds</i>. Higher numbers use more system resources, but usually perform better. If the underlying operating system supports the <b>setrlimit()</b> system call, the OS will be asked to enforce the requested limit. The default is for <b>tcpflow</b> to use the maximum number of file descriptors allowed by the OS. The <b>-v</b> option will report how many file descriptors <b>tcpflow</b> is using.</dd> 
<dt><b>-g</b></dt> 
<dd>Output flow information to console in multiple colors. (Blue for client to server flows, red for server to client flows, green for undecided flows.) Note: This option was different from <b>tcpflow</b> 1.3 (-e) and 1.4.4 (-J).</dd> 
<dt><b>-h --help</b></dt> 
<dd>Help. Print usage information and exit.</dd> 
<dt><b>-hh</b></dt> 
<dd>More help. Print more usage information and exit.</dd> 
<dt><b>-i <i>iface</i></b></dt> 
<dd>Interface name. Capture packets from the network interface named <i>iface</i>. If no interface is specified with <b>-i</b> , a reasonable default will be used by libpcap automatically.</dd> 
<dt><b>-I</b></dt> 
<dd>Store the reception timestamps (of TCP packets) in a companion file <b>*.findx</b>. Therefore each flow will have two files: (1) the usual file containing payload bytes and (2) the text file containing the corresponding timestamps. This last file <b>*.findx</b> has three columns using the pipe <b>'|'</b> as separator: <pre>    <b>byte-index|timestamp|length</b>
    </pre> The <b>byte-index</b> column is the postion within the file containing the payload bytes. The <b>timestamp</b> column represents the number of seconds since epoch as a floating point number. The precision is the microsecond but may also be the nanosecond in a future <b>tcpflow</b> version. The <b>length</b> column is the number of successive bytes concerned by <b>timestamp</b> and can include several TCP frames (TCP packets). The extension <b>findx</b> may become from the fact that the timestamps are <b>frame indexed</b>.</dd> 
<dt><b>-L <i>semlock_name</i></b></dt> 
<dd>Specifies that <i>semlock_name</i> should be used as a Unix semaphore to prevent two different copies of <b>tcpflow</b> running in two different processes but outputting to the same standard output from printing on top of each other. This is an application of Unix named semaphores; bet you have never seen one before.</dd> 
<dt><b>-l</b></dt> 
<dd>Treat the following arguments as filenames with an assumed <b>-r</b> command before each one. This allows you to read a lot of files at once with shell globbing. For example, to process all of the pcap files in the current directory, use this: <br/> <pre><b>tcpflow -o out -a -l *.pcap</b>
    </pre> </dd> 
<dt><b>-m <i>min_size</i></b></dt> 
<dd>Forces a new connection output file when there is a skip in the TCP session of <i>min_size</i> bytes or more.</dd> 
<dt><b>-o <i>outdir</i></b></dt> 
<dd>Specifies the output directory where the transcript files will be written.</dd> 
<dt><b>-P</b></dt> 
<dd>No purge. Normally <b>tcpflow</b> removes connections from the hash table after the connection is closed with a FIN. This conserves memory but takes additional CPU time. Selecting this option causes the std::tr1:unordered_map to grow without bounds, as <b>tcpflow</b> did prior to version 1.1. That makes <b>tcpflow</b> run faster if there are less than 10 million connections, but can lead to out-of-memory errors.</dd> 
<dt><b>-p</b></dt> 
<dd>No promiscuous mode. Normally, <b>tcpflow</b> attempts to put the network interface into promiscuous mode before capturing packets. The <b>-p</b> option tells <b>tcpflow</b> <i>not</i> to put the interface into promiscuous mode. Note that it might already be in promiscuous mode for some other reason.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode --- don't print warnings. Currently the only warning that <b>tcpflow</b> prints is a warning when more than 10,000 files are created that the user should have provided the <b>-Fk</b>, <b>-Fm</b>, or <b>-Fg</b> options. We might have other warnings in the future.</dd> 
<dt><b>--relinquish-privileges<b>=</b><i>username</i><b></b></b></dt> 
<dd>When <b>tcpflow</b> is run as root, this option changes the user ID and group ID to write files owned by <i>username</i>. The group ID is the first one from the <i>username</i> groups list. This operation is performed just after opening the capture device or just after opening the first input PCAP file. This option does not support multi root-only readable input files as the root privileges are dropped after opening the first file (e.g. <b>-r <i>root-only-access.pcap</i></b> <b>-R <i>root-only.pcap</i></b> <b>-l <i>root-only*.pcap</i></b>). This option has the same behaviour as the <i>tcpdump</i>(1) option having the same name <b>--relinquish-privileges<b></b></b></dd> 
<dt><b>-r</b></dt> 
<dd>Read from file. Read packets from <i>file</i>, which was created using the <b>-w</b> option of <i>tcpdump</i>(1). This option may be repeated any number of times. Standard input is used if <i>file</i> is &quot;-&quot;. Note that for this option to be useful, tcpdump's <b>-s</b> option should be used to set the snaplen to the MTU of the interface (e.g., 1500) while capturing packets.</dd> 
<dt><b>-R</b></dt> 
<dd>Read from a file, but only to complete TCP flows. This option is used when <i>tcpflow</i> is used to process a series of files that are captured over time. For each time period <i>n,</i> file <i>file(n).pcap</i> should be processed with <b>-R </b><i>file(n).pcap</i><b>,</b> <b>while </b><i>file(n-1).pcap</i><b> should be processed with </b><i>-r file(n-1).pcap.</i><b></b></dd> 
<dt><b>-S<i>name</i><b>=</b><i>value</i><b></b></b></dt> 
<dd>Sets a <i>name</i> parameter to be equal to <i>value</i> for a plug-in. Use <b>-hh</b> to find out all of the settable parameters.</dd> 
<dt><b>-s</b></dt> 
<dd>Strip non-printables. Convert all non-printable characters to the &quot;.&quot; character before printing packets to the console or storing them to a file.</dd> 
<dt><b>-T[format]</b></dt> 
<dd>Specifies an arbitrary template for filenames.</dd>
</dl> <dl> 
<dt><b>%A</b></dt> 
<dd>expands to source IP address.</dd> 
<dt><b>%a</b></dt> 
<dd>expands to source IP port.</dd> 
<dt><b>%B</b></dt> 
<dd>expands to destination IP address.</dd> 
<dt><b>%b</b></dt> 
<dd>expands to destination IP port.</dd> 
<dt><b>%T</b></dt> 
<dd>expands to timestamp in ISO8601 format.</dd> 
<dt><b>%t</b></dt> 
<dd>expands to timestamp in Unix time_t format.</dd> 
<dt><b>%V</b></dt> 
<dd>expands to &quot;--&quot; if a VLAN is present.</dd> 
<dt><b>%v</b></dt> 
<dd>expands to the VLAN number if a VLAN is present.</dd> 
<dt><b>%C</b></dt> 
<dd>expands to &quot;c&quot; if the connection count&gt;0.</dd> 
<dt><b>%c</b></dt> 
<dd>expands to the connection count if the connection count&gt;0.</dd> 
<dt><b>%#</b></dt> 
<dd>always expands to the connection count.</dd> 
<dt><b>%N</b></dt> 
<dd>(connection_number ) % 1000</dd> 
<dt><b>%K</b></dt> 
<dd>(connection_number / 1000) % 1000</dd> 
<dt><b>%M</b></dt> 
<dd>(connection_number / 1000000) % 1000</dd> 
<dt><b>%G</b></dt> 
<dd>(connection_number / 1000000000) % 1000</dd> 
<dt><b>%%</b></dt> 
<dd>prints a &quot;%&quot;.</dd>
</dl> <p>When the option <b>-T</b> is used, <b>tcpflow</b> ignores options <b>-Fk</b>, <b>-Fm</b> and <b>-Fg</b>. However, the option <b>-T</b> handles <b>'/'</b> within the filename template patern to create sub-directories. For example the following line will create a directory tree <b>out/IP-src/port-src/IP-dst/port-dst</b>.</p>
<pre>    <b>tcpflow -r packets.pcap -o out -T %A/%a/%B/%b/%c%N.flow</b></pre>
<dl> 
<dt><b>-V --version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Verbose operation. Verbosely describe <b>tcpflow</b>'s operation. Equivalent to <b> -d 10</b>.</dd> 
<dt><b>-w <i>filename.pcap</i></b></dt> 
<dd>Write packets that were not processed to <i>filename.pcap</i>. Typically this will be UDP packets.</dd> 
<dt><b>-X <i>filename.xml</i></b></dt> 
<dd>Write a <b>DFXML report</b> to <i>filename.xml</i>. The file contains a record of every tcp connection, how the <b>tcpflow</b> program was compiled, and the computer on which <b>tcpflow</b> was run. By default <b>tcpflow</b> writes the <b>DFXML report</b> in file <i>report.xml</i>.</dd> 
<dt><b>-Z</b></dt> 
<dd>Don't decompress gzip-compressed streams. <b>-K</b> Retain per flow isolated pcap structure.</dd> 
<dt><i>expression</i></dt> 
<dd>selects which packets will be captured. If no <i>expression</i> is given, all packets on the net will be captured. Otherwise, only packets for which <i>expression</i> is `true' will be captured.</dd>
<dd>For the <i>expression</i> syntax, see <b><a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a></b>(7).</dd> 
 
<dd>The <i>expression</i> argument can be passed to <i>tcpflow</i> as either a single Shell argument, or as multiple Shell arguments, whichever is more convenient. Generally, if the expression contains Shell metacharacters, such as backslashes used to escape protocol names, it is easier to pass it as a single, quoted argument rather than to escape the Shell metacharacters. Multiple arguments are concatenated with spaces before being parsed.  </dd></dl> <h2>DFXML report</h2>
<p>The <b>DFXML report</b> is the XML file written by <b>tcpflow</b> to provide <b>tcpflow</b> build details, command line arguments and information about processed flows.</p>
<p>By default the <b>DFXML file</b> is named <i>report.xml</i>. But this filename can be changed using command line option <b>-X</b>.</p>
<p><b>DFXML file</b> respects the <b>DFXML schema</b> defined by project <i>https://github.com/dfxml-working-group/dfxml_schema</i>. <br/> Moreover <b>tcpflow</b> adds two extra XML tags, as illustrated by the following example:</p> <pre><b></b>
<b>&lt;tcpflow startime='2017-07-22T00:12:21.962782Z' endtime='2017-07-22T00:12:22.097591Z'</b>
<b>         family='2' mac_daddr='40:3d:78:57:ed:d4' mac_saddr='00:c5:42:d2:cb:f2'</b>
<b>         src_ipn='141.134.34.12' dst_ipn='192.168.0.40' srcport='80' dstport='38797'</b>
<b>         packets='4' len='677' caplen='611' /&gt;</b>
<b>&lt;tcpflow:result scanner=&quot;python&quot; path=&quot;python/plugins&quot; module=&quot;samplePlugin&quot;</b>
<b>                function=&quot;sampleFunction&quot;&gt;bla bla bla&lt;/tcpflow:result&gt;</b>
<b></b></pre> <p>The first XML tag <b>&lt;tcpflow&gt;</b> provide information about the captured flow. This tag should be renamed <b>&lt;tcpflow:cap&gt;</b> in a future version in order to conform better to <b>DFXML schema</b>.</p>
<p>The second XML tag <b>&lt;tcpflow:result&gt;</b> collects processing results. For the moment, only the scanner <i>python</i> uses this feature.</p>
<p>The XML attributes of <b>&lt;tcpflow&gt;</b> are:</p>
<ul> <li><b>startime</b> Reception time of first packet</li> <li><b>endtime</b> Reception time of last packet</li> <li><b>family</b></li> <li><b>mac_daddr</b> Destination MAC address of first packet (printed if any)</li> <li><b>mac_saddr</b> Source MAC address of first packet (printed if any)</li> <li><b>src_ipn</b> IP source</li> <li><b>dst_ipn</b> IP destination</li> <li><b>srcport</b> TCP port source</li> <li><b>dstport</b> TCP port destination</li> <li><b>packets</b> Nummber of packets</li> <li><b>out_of_order_count</b> Number of times <b>tcpflow</b> has replaced missing payload by zeros in the flow file, for example when capture does not contain the TCP session begin (printed if any)</li> <li><b>violations</b> Number of protocol violations (printed if any)</li> <li><b>len</b> Sum of un-truncated length of all packet data (including headers, see https://stackoverflow.com/q/1491660)</li> <li><b>caplen</b> Sum of captured bytes of all packet data (including headers, printed if different from <b>len</b>)</li>
</ul>
<p>The XML attributes of <b>&lt;tcpflow:result&gt;</b> are:</p>
<ul> <li><b>scanner</b> Name of the scanner</li> <li><b>path</b> Directory of the scanner module (printed if relevant)</li> <li><b>module</b> Module name (printed if relevant, used to indicate the python script)</li> <li><b>function</b> Function name (printed if relevant, used to indicate the function within the python module)</li>
</ul> <h2>EXAMPLES</h2>
<p>To record all packets arriving at or departing from <i>sundown</i> and extract all of the HTTP attachments:</p> <pre><b>tcpflow -e http -o outdir host sundown</b></pre> <p>To record traffic between <i>helios</i> and either <i>hot</i> or <i>ace</i> and bin the results into 1000 files per directory and calculate the MD5 of each flow:</p> <pre><b>tcpflow -X report.xml -e md5 -o outdir -Fk host helios and \( hot or ace \)</b></pre> <h2>BUGS</h2>
<p>Please send bug reports to simsong@acm.org.</p>
<p><b>tcpflow</b> currently does not understand IP fragments. Flows containing IP fragments will not be recorded correctly.</p> <h2>AUTHORS</h2>
<p>Originally by Jeremy Elson &lt;jelson@circlemud.org&gt;. Substantially modified and maintained by Simson L. Garfinkel &lt;simsong@acm.org&gt;. Network visualization code by Michael Shick &lt;mike@shick.in&gt;</p>
<p>The current version of this software is available at</p>
<p><i>http://digitalcorpora.org/downloads/tcpflow/</i></p>
<p>An announcement mailing list for this program is at:</p>
<p><i>http://groups.google.com/group/tcpflow-users</i></p> <h2>SEE ALSO</h2>
<p>tcpdump(1), nit(4P), bpf(4), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), <a href="/docs/linux/man/5-pcap-savefile/">pcap-savefile</a>(5), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7)</p>
