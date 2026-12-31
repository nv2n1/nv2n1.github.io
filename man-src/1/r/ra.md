---

title: "ra(1)"
name: "ra"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ra/"
description: "ra – read argus(8) data."
---

<p><b>ra</b> - read <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p> <h2>SYNOPSIS</h2>
<pre><code>ra [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ra</b> reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from either <i>stdin</i>, an <i>argus-file</i>, or from a remote data source, which can either be an <i>argus-server</i>, or a netflow data server, filters the records it encounters based on an optional <i>filter-expression</i> and either prints the contents of the <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> records that it encounters to <b>stdout</b> or appends them into an <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> datafile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Print aggregate statistics for the input stream on termination.</dd> 
<dt><b>-b</b></dt> 
<dd>Dump the compiled transaction-matching code to standard output and stop. This is useful for debugging filter expressions.</dd> 
<dt><b>-c &lt;char&gt;</b></dt> 
<dd>Specify a delimiter character for output columns (default is ' ').</dd> 
<dt><b>-C &lt;[host]:portnum&gt; (deprecated)</b></dt> 
<dd>Specify a source of Netflow data. The optional host is the local interface address where Netflow Cisco records are going to be read. If absent, then it is implied that the interface address is AF_ANY. This option is deprecated and the '-S cisco://address:port' is now the recommended option.</dd> 
<dt><b>-D &lt;level&gt;</b></dt> 
<dd>Print debug information corresponding to <b>&lt;level&gt;</b> to stderr, if program compiled to support debug printing. As the level increases, so does the amount of debug information <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> will print. Values range from 1-8.</dd> 
<dt><b>-d</b></dt> 
<dd>Toggle whether to run this program as a daemon.</dd> 
<dt><b>-e &lt;regex&gt;</b></dt> 
<dd>Match regular expression in flow user data fields. Prepend the regex with either &quot;s:&quot; or &quot;d:&quot; to limit the match to either the source or destination user data fields. At this time null bytes in the user data buffer terminate search. Examples include: <pre>   &quot;^SSH-&quot;           - Look for ssh connections on any port.
   &quot;s:^GET&quot;          - Look for HTTP GET requests in the source buffer.
   &quot;d:^HTTP.*Unauth&quot; - Find unauthorized http response.</pre> <p>Depending on the regular expression library that the system supports, you will be able to match many types of binary, octal and hex expressions. See regex.3, pcre.3 and the web for examples.</p>  </dd> 
<dt><b>-E &lt;file&gt;</b></dt> 
<dd>When using a filter expression at the end of the command, this option will cause <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> to append the records that are rejected by the filter into <b>&lt;file&gt;</b></dd> 
<dt><b>-F &lt;conffile&gt;</b></dt> 
<dd>Use <b>&lt;conffile&gt;</b> as a source of configuration information. The format of this file is identical to <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5)</b>. The data read from <b>&lt;conffile&gt;</b> overrides any prior configuration information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print an explanation of all the arguments.</dd> 
<dt><b>-H</b></dt> 
<dd>Abbreviate numeric metrics, to make reading large values easier. Use the <b>-p &lt;num&gt;</b> option to specify the precision right of the decimal.  </dd> 
<dt><b>-L &lt;n&gt;</b></dt> 
<dd>Specify how <b>ra</b> will print header labels for the output. <pre>   Supported values are:
      -1  Don't print header labels.
       0  Print the header labels only once, as the beginning of output.
     &gt; 0  Print the header labels every <i>n</i> lines of output.
    </pre> </dd> 
<dt><b>-M &lt;mode [mode ...]&gt;</b></dt> 
<dd> <pre>Provide addition mode operators.  These are generally specific to the
individual ra* program, or a specific function. Available modes for ra()
are:

   disa             - interpret DSCodepoints using the US DISA encodings
   dsrs=dsrlist     - process these dsrs
      Where a dsrlist has the format:
         [+/-]dsr[,[+/-]dsr]
 
         Supported dsrs are:
           trans    transport information, such as source id and seq number.
           flow     flow key data (proto, saddr, sport, dir, daddr, dport)
           time     time stamp fields (stime, ltime).
           metric   basic ([s|d]bytes, [s|d]pkts, [s|d]rate, [s|d]load)
           agr      aggregation stats (trans, avgdur, mindur, maxdur, stdev).
           net      network objects (tcp, esp, rtp, icmp data).
           vlan     VLAN tag data
           mpls     MPLS label data
           jitter   Jitter data ([s|d]jit, [s|d]intpkt)
           ipattr   IP attributes ([s|d]ipid, [s|d]tos, [s|d]dsb, [s|d]ttl)
           psize    packet size information
           mac      MAC addresses (smac, dmac, smacclass, dmacclass)
           icmp     ICMP specific data (icmpmap, inode)
           encaps   Flow encapsulation type indications
           behavior Behavioral metrics and data
           local    Locality data
           tadj     Time adjustment data
           cor      Multi-probe correlation data
           cocode   Country Codes
           asn      Autonomous System Number data
           suser    src user captured data bytes (suser)
           duser    dst captured user data bytes (duser)
           score    scoring data
 
      Examples are:
         -M dsrs=time,flow,metric
         -M dsrs=-suser,-duser
   eframe=&lt;int&gt;     - set ethernet framing adjust for packet byte count.
   json             - print output in json format
   label=&quot;regex&quot;    - match flow label with regex(3) regular expression.
   lock[=nonblock]  - aquire an exclusive record lock on output file(s).
   man              - print management records
   noman            - do not print management records
   oui              - print oui labels in mac addresses
   printer=&quot;format&quot; - specify printer formats for printing user data.
      Supported formats are:
           ascii      print user buffer as ascii string. use '.' for unprintable chars.
           obfuscate  ascii printer with password obfuscation.
           hex        print hex dump of user buffer on separate lines.
           encode32   print user buffer as 32-bit chars.
           encode64   print user buffer using 64-bit chars.
   poll             - successfully attach to remote data source and then exit
   rmon             - modify data to support unidiretional RMON stat reporting
   rtime:factor     - read data from a file, clocking records in as if they
                      being read in realtime.  Factor provides an opportunity
                      to specify a multiplication factor, enabling you to
                      read records in a fraction of real time, slowing down
                      reading considerably, or a factor of time, enabling
                      controlled speedup of the reading rate.
   saslmech=&quot;mech&quot;  - specify a mandatory SASL mech
   sql=&quot;select&quot;     - use &quot;select&quot; as select clause in mysql calls when supported.
   TZ=&quot;tzset&quot;       - specify a tzset(3) time zone specification
   uni              - generate unidirectional flow data
   xml              - print output in xml format.
   zero             - print blank port fields as zero, rather that space.
    </pre> Illegal modes are not detectable by the standard library, and so unexpected results in command line parsing may occur if care is not taken with use of this option.</dd> 
<dt><b>-n</b></dt> 
<dd>Modify number to name converstion. This flag supports 4 states, specified by the modulus of the number of -n flags set. By default ra* programs do not provide hostname lookups, but they do lookup port and protocol names. The first <b>-n</b> will suppress port number to service conversion, <b>-nn</b> will suppress translation of protocol numbers to names (no lookups). <b>-nnn</b> will return you to full conversion, translating hostnames, port and protocol names, and <b>-nnnn</b> will return you to the default behavior. Because this indicator can be set in the .rarc file, multiple <b>-n</b> flags progress through the cycle.</dd> 
<dt><b>-N [io]&lt;num&gt;, [io]&lt;start-end&gt;, [io]&lt;start+num&gt;</b></dt> 
<dd>Process the first <b>&lt;num&gt;</b> records, the inclusive range <b>&lt;start - end&gt;</b>, or process &lt;num + 1&gt; records starting at index number <b>&lt;start&gt;</b>. The optional 1st character indicates whether the specification is applied to the input or the output stream of records, the default is input. If applied to the input, these are the range of records that match the input filter.</dd> 
<dt><b>-o option</b></dt> 
<dd>Can be used to give options in the format used in the configuration file. This is useful for specifying options for which there is no separate command-line flag. For list of options, and their possible values, see <a href="/docs/linux/man/5-rarc/">rarc</a>(5).</dd> 
<dt><b>-p &lt;digits&gt;</b></dt> 
<dd>Print <b>&lt;digits&gt;</b> number of units of precision for floating point values.</dd> 
<dt><b>-q</b></dt> 
<dd>Run in quiet mode. Configure Ra to not print out the contents of records. This can be used for a number of maintenance tasks, where you would be interested in the outcome of a program, or its progress, say with the -D option, without printing each input record.</dd> 
<dt><b>-r [- | &lt;[type:]file[::soffset[:eoffset]] ...&gt;]</b></dt> 
<dd>Read <b>&lt;type&gt;</b> data from <b>&lt;files&gt;</b> in the order presented on the commandline. '<b>-</b>' denotes stdin. Ra supports reading <b>argus</b> type data (default), <b>cisco</b> and <b>ft</b>, flow-tools type data. If you want to read a set of files and then, when done, read stdin, use multiple occurences of the <i>-r</i> option. Ra can read <b><a href="/docs/linux/man/1-gzip/">gzip</a>(1)</b>, <b><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1)</b>, <b><a href="/docs/linux/man/1-xz/">xz</a>(1)</b> and <b><a href="/docs/linux/man/1-compress/">compress</a>(1)</b> compressed data files. Byte offset values allow the specification of a range of records within an uncompressed file. Byte offsets must be aligned to record boundaries. Valid record offsets can be obtained using +offset as an output field even from compressed files. <p>Examples are:</p> <pre>   -r file1 file2              read argus records from file1, then file2.
   -r file::34876              read argus records starting at byte offset 34876 
   -r file::34876:35846        read argus records starting at byte offset 34876 and ending at 35846 
   -r cisco:file               read cisco netflow records from file
   -r ft:file                  read flow-tools based records</pre>  </dd> 
<dt><b>-R &lt;dir dir ...&gt;</b></dt> 
<dd>Recursively decend the directory and process all the regular files that are encountered. The function does not decend to links, or directories that begin with '.'. The feature, like the -r command, does not do any file type checking.</dd> 
<dt><b>-s &lt;[-][[+[#]]field[:len[:format]] ...&gt;</b></dt> 
<dd>Specify the <b>fields</b> to print. <b>ra.1</b> gets the field print list either from its rarc configuration files or from the command-line. In the case where there is no configuration given <b>ra.1</b> uses a default printing field list, with default field lengths. By specifying a space separated list of fields, this option provides a means to completely redefine the list from the command line. Using the optional '-' and '+[#]' prepended to the field list, you can add or subtract fields from the configured list. Field lengths are hard constraints, and field output that exceeds the field length will be truncated, and a '*' will be inserted as the last character. When you see this, add more to the length specification for that specific field. Field lengths (len) less than 1, are not permitted and will generate an error. The optional 'format' specification, uses <b>sprintf.1</b> syntax to format the value. The available fields to print are:  </dd>
</dl> <dl> 
<dt><b>srcid</b></dt> 
<dd>Argus source identifier. In V3 records this is a 32-bit integer, IP address, or 4byte ascii string. In V5 records, the srcid is composed of the 128-bit 'sid' or source id, and an optional 4-char 'inf' or interface identifier, separated by a '/'. You can print out the 'sid' and 'inf' components separately.</dd> 
<dt><b>sid</b></dt> 
<dd>Argus source identifier. Introduced in V5 records. The 'sid' is a maximu</dd> 
<dt><b>inf</b></dt> 
<dd>Optional 4-char string interface identifier for this flow data.</dd> 
<dt><b>rank</b></dt> 
<dd>Ordinal value of this output flow record i.e. sequence number.</dd> 
<dt><b>stime</b></dt> 
<dd>record start time</dd> 
<dt><b>ltime</b></dt> 
<dd>record last time.</dd> 
<dt><b>trans</b></dt> 
<dd>aggregation record count.</dd> 
<dt><b>flgs</b></dt> 
<dd>flow state flags seen in transaction.</dd> 
<dt><b>seq</b></dt> 
<dd>argus sequence number.</dd> 
<dt><b>dur</b></dt> 
<dd>record total duration.</dd> 
<dt><b>runtime</b></dt> 
<dd>total active flow run time. This value is generated through aggregation, and is the sum of the records duration.</dd> 
<dt><b>idle</b></dt> 
<dd>time since the last packet activity. This value is useful in real-time processing, and is the current time - last time.</dd> 
<dt><b>mean</b></dt> 
<dd>average duration of aggregated records.</dd> 
<dt><b>stddev</b></dt> 
<dd>standard deviation of aggregated duration times.</dd> 
<dt><b>sum</b></dt> 
<dd>total accumulated durations of aggregated records.</dd> 
<dt><b>min</b></dt> 
<dd>minimum duration of aggregated records.</dd> 
<dt><b>max</b></dt> 
<dd>maximum duration of aggregated records.</dd> 
<dt><b>smac</b></dt> 
<dd>source MAC addr.</dd> 
<dt><b>dmac</b></dt> 
<dd>destination MAC addr.</dd> 
<dt><b>soui</b></dt> 
<dd>oui portion of the source MAC addr.</dd> 
<dt><b>doui</b></dt> 
<dd>oui portion of the destination MAC addr.</dd> 
<dt><b>smacclass</b></dt> 
<dd>class of the source MAC addr. (UAA, LAA, ELI, SAI, AAI, RES, LM)</dd> 
<dt><b>dmacclass</b></dt> 
<dd>class of the destination MAC addr. (UAA, LAA, ELI, SAI, AAI, RES, LM)</dd> 
<dt><b>senc</b></dt> 
<dd>source encapsulations processed.</dd> 
<dt><b>denc</b></dt> 
<dd>destination encapsulations processed.</dd> 
<dt><b>saddr</b></dt> 
<dd>source IP addr.</dd> 
<dt><b>daddr</b></dt> 
<dd>destination IP addr.</dd> 
<dt><b>proto</b></dt> 
<dd>transaction protocol.</dd> 
<dt><b>sport</b></dt> 
<dd>source port number.</dd> 
<dt><b>dport</b></dt> 
<dd>destination port number.</dd> 
<dt><b>stos</b></dt> 
<dd>source TOS byte value.</dd> 
<dt><b>dtos</b></dt> 
<dd>destination TOS byte value.</dd> 
<dt><b>sdsb</b></dt> 
<dd>source diff serve byte value.</dd> 
<dt><b>ddsb</b></dt> 
<dd>destination diff serve byte value.</dd> 
<dt><b>sco</b></dt> 
<dd>source IP address country code.</dd> 
<dt><b>dco</b></dt> 
<dd>destination IP address country code.</dd> 
<dt><b>sttl</b></dt> 
<dd>src -&gt; dst TTL value.</dd> 
<dt><b>dttl</b></dt> 
<dd>dst -&gt; src TTL value.</dd> 
<dt><b>shops</b></dt> 
<dd>estimate of number of IP hops from src to this point.</dd> 
<dt><b>dhops</b></dt> 
<dd>estimate of number of IP hops from dst to this point.</dd> 
<dt><b>sipid</b></dt> 
<dd>source IP identifier.</dd> 
<dt><b>dipid</b></dt> 
<dd>destination IP identifier.</dd> 
<dt><b>smpls</b></dt> 
<dd>source MPLS identifier.</dd> 
<dt><b>dmpls</b></dt> 
<dd>destination MPLS identifier.</dd> 
<dt><b>sgreaddr</b></dt> 
<dd>source GRE tunnel address.</dd> 
<dt><b>dgreaddr</b></dt> 
<dd>destination GRE tunnel address.</dd> 
<dt><b>greproto</b></dt> 
<dd>Next layer GRE tunnel protocol.</dd> 
<dt><b>autoid</b></dt> 
<dd>Auto generated identifier (mysql).</dd> 
<dt><b>sas</b></dt> 
<dd>Src origin AS</dd> 
<dt><b>das</b></dt> 
<dd>Dst origin AS</dd> 
<dt><b>ias</b></dt> 
<dd>Intermediate origin AS, AS of ICMP generator</dd> 
<dt><b>cause</b></dt> 
<dd>Argus record cause code. Valid values are Start, Status, Stop, Close, Error</dd> 
<dt><b>nstroke</b></dt> 
<dd>Number of observed keystrokes.</dd> 
<dt><b>snstroke</b></dt> 
<dd>Number of observed keystrokes from initiator (src) to target (dst).</dd> 
<dt><b>dnstroke</b></dt> 
<dd>Number of observed keystrokes from target (dst) to initiator (src).</dd> 
<dt><b>pkts</b></dt> 
<dd>total transaction packet count.</dd> 
<dt><b>spkts</b></dt> 
<dd>src -&gt; dst packet count.</dd> 
<dt><b>dpkts</b></dt> 
<dd>dst -&gt; src packet count.</dd> 
<dt><b>bytes</b></dt> 
<dd>total transaction bytes.</dd> 
<dt><b>sbytes</b></dt> 
<dd>src -&gt; dst transaction bytes.</dd> 
<dt><b>dbytes</b></dt> 
<dd>dst -&gt; src transaction bytes.</dd> 
<dt><b>appbytes</b></dt> 
<dd>total application bytes.</dd> 
<dt><b>sappbytes</b></dt> 
<dd>src -&gt; dst application bytes.</dd> 
<dt><b>dappbytes</b></dt> 
<dd>dst -&gt; src application bytes.</dd> 
<dt><b>pcr</b></dt> 
<dd>producer consumer ratio.</dd> 
<dt><b>load</b></dt> 
<dd>bits per second.</dd> 
<dt><b>sload</b></dt> 
<dd>source bits per second.</dd> 
<dt><b>dload</b></dt> 
<dd>destination bits per second.</dd> 
<dt><b>loss</b></dt> 
<dd>pkts retransmitted or dropped.</dd> 
<dt><b>sloss</b></dt> 
<dd>source pkts retransmitted or dropped.</dd> 
<dt><b>dloss</b></dt> 
<dd>destination pkts retransmitted or dropped.</dd> 
<dt><b>ploss</b></dt> 
<dd>percent pkts retransmitted or dropped.</dd> 
<dt><b>psloss</b></dt> 
<dd>percent source pkts retransmitted or dropped.</dd> 
<dt><b>pdloss</b></dt> 
<dd>percent destination pkts retransmitted or dropped.</dd> 
<dt><b>retrans</b></dt> 
<dd>pkts retransmitted.</dd> 
<dt><b>sretrans</b></dt> 
<dd>source pkts retransmitted.</dd> 
<dt><b>dretrans</b></dt> 
<dd>destination pkts retransmitted.</dd> 
<dt><b>pretrans</b></dt> 
<dd>percent pkts retransmitted.</dd> 
<dt><b>psretrans</b></dt> 
<dd>percent source pkts retransmitted.</dd> 
<dt><b>pdretrans</b></dt> 
<dd>percent destination pkts retransmitted.</dd> 
<dt><b>sgap</b></dt> 
<dd>source bytes missing in the data stream. Available after argus-3.0.4</dd> 
<dt><b>dgap</b></dt> 
<dd>destination bytes missing in the data stream. Available after argus-3.0.4</dd> 
<dt><b>rate</b></dt> 
<dd>pkts per second.</dd> 
<dt><b>srate</b></dt> 
<dd>source pkts per second.</dd> 
<dt><b>drate</b></dt> 
<dd>destination pkts per second.</dd> 
<dt><b>dir</b></dt> 
<dd>direction of transaction</dd> 
<dt><b>sintpkt</b></dt> 
<dd>source interpacket arrival time (mSec)</dd> 
<dt><b>sintdist</b></dt> 
<dd>source interpacket arrival time distribution</dd> 
<dt><b>sintpktact</b></dt> 
<dd>source active interpacket arrival time (mSec)</dd> 
<dt><b>sintdistact</b></dt> 
<dd>source active interpacket arrival time distribution</dd> 
<dt><b>sintpktidl</b></dt> 
<dd>source idle interpacket arrival time (mSec)</dd> 
<dt><b>sintdistidl</b></dt> 
<dd>source idle interpacket arrival time distribution</dd> 
<dt><b>dintpkt</b></dt> 
<dd>destination interpacket arrival time (mSec)</dd> 
<dt><b>dintdist</b></dt> 
<dd>destination interpacket arrival time distribution</dd> 
<dt><b>dintpktact</b></dt> 
<dd>destination active interpacket arrival time (mSec)</dd> 
<dt><b>dintdistact</b></dt> 
<dd>destination active interpacket arrival time distribution (mSec)</dd> 
<dt><b>dintpktidl</b></dt> 
<dd>destination idle interpacket arrival time (mSec)</dd> 
<dt><b>dintdistidl</b></dt> 
<dd>destination idle interpacket arrival time distribution</dd> 
<dt><b>sjit</b></dt> 
<dd>source jitter (mSec).</dd> 
<dt><b>sjitact</b></dt> 
<dd>source active jitter (mSec).</dd> 
<dt><b>sjitidle</b></dt> 
<dd>source idle jitter (mSec).</dd> 
<dt><b>djit</b></dt> 
<dd>destination jitter (mSec).</dd> 
<dt><b>djitact</b></dt> 
<dd>destination active jitter (mSec).</dd> 
<dt><b>djitidle</b></dt> 
<dd>destination idle jitter (mSec).</dd> 
<dt><b>state</b></dt> 
<dd>transaction state</dd> 
<dt><b>label</b></dt> 
<dd>Metadata label.</dd> 
<dt><b>suser</b></dt> 
<dd>source user data buffer.</dd> 
<dt><b>duser</b></dt> 
<dd>destination user data buffer.</dd> 
<dt><b>swin</b></dt> 
<dd>source TCP window advertisement.</dd> 
<dt><b>dwin</b></dt> 
<dd>destination TCP window advertisement.</dd> 
<dt><b>svlan</b></dt> 
<dd>source VLAN identifier.</dd> 
<dt><b>dvlan</b></dt> 
<dd>destination VLAN identifier.</dd> 
<dt><b>svid</b></dt> 
<dd>source VLAN identifier.</dd> 
<dt><b>dvid</b></dt> 
<dd>destination VLAN identifier.</dd> 
<dt><b>svpri</b></dt> 
<dd>source VLAN priority.</dd> 
<dt><b>dvpri</b></dt> 
<dd>destination VLAN priority.</dd> 
<dt><b>srng</b></dt> 
<dd>start time for the filter timerange.</dd> 
<dt><b>erng</b></dt> 
<dd>end time for the filter timerange.</dd> 
<dt><b>stcpb</b></dt> 
<dd>source TCP base sequence number</dd> 
<dt><b>dtcpb</b></dt> 
<dd>destination TCP base sequence number</dd> 
<dt><b>smss</b></dt> 
<dd>source TCP maximum segment size</dd> 
<dt><b>dmss</b></dt> 
<dd>destination TCP maximum segment size</dd> 
<dt><b>tcprtt</b></dt> 
<dd>TCP connection setup round-trip time, the sum of 'synack' and 'ackdat'.</dd> 
<dt><b>synack</b></dt> 
<dd>TCP connection setup time, the time between the SYN and the SYN_ACK packets.</dd> 
<dt><b>ackdat</b></dt> 
<dd>TCP connection setup time, the time between the SYN_ACK and the ACK packets.</dd> 
<dt><b>tcpopt</b></dt> 
<dd>The TCP connection options seen at initiation. The <i>tcpopt</i> indicator consists of a fixed length field, that reports presence of any of the TCP options that argus tracks The format is: <pre> M            -  Maxiumum Segment Size
  w           -  Window Scale 
   s          -  Selective ACK OK
    S         -  Selective ACK
     e        -  TCP Echo
      E       -  TCP Echo Reply
       T      -  TCP Timestamp
        c     -  TCP CC
         N    -  TCP CC New
          O   -  TCP CC Echo 
           S  -  Source Explicit Congestion Notification
            D -  Destination Explicit Congestion Notification
    </pre> </dd> 
<dt><b>inode</b></dt> 
<dd> <pre>ICMP intermediate node.</pre> </dd> 
<dt><b>offset</b></dt> 
<dd> <pre>record byte offset in file or stream.</pre> </dd> 
<dt><b>smeansz</b></dt> 
<dd> <pre>Mean of the flow packet size transmitted by the src (initiator).</pre> </dd> 
<dt><b>dmeansz</b></dt> 
<dd> <pre>Mean of the flow packet size transmitted by the dst (target).</pre> </dd> 
<dt><b>spktsz</b></dt> 
<dd> <pre>histogram for the src packet size distribution</pre> </dd> 
<dt><b>smaxsz</b></dt> 
<dd> <pre>maximum packet size for traffic transmitted by the src.</pre> </dd> 
<dt><b>dpktsz</b></dt> 
<dd> <pre>histogram for the dst packet size distribution</pre> </dd> 
<dt><b>dmaxsz</b></dt> 
<dd> <pre>maximum packet size for traffic transmitted by the dst.</pre> </dd> 
<dt><b>sminsz</b></dt> 
<dd> <pre>minimum packet size for traffic transmitted by the src.</pre> </dd> 
<dt><b>dminsz</b></dt> 
<dd> <pre>minimum packet size for traffic transmitted by the dst.
    </pre> </dd>
</dl> <pre>Examles are:

   -s saddr      print only the source address.
   -s -bytes     removes the bytes field from list.
   -s +2srcid    adds the source identifier after the 2nd field.
   -s spkts:18   prints src pkt count with a column width of 18.
   -s smpls      print the local mpls label in the flow.
   -s sgreaddr   print the src address of the GRE tunnel in the flow.</pre> <dl> 
<dt><b>-S &lt;[URI://][user[:pass]@]host[:portnum]&gt;</b></dt> 
<dd>Specify a remote source of flow data. Read flow data from various data format and transport strategies, using the URI format to indicate the type of flow data record of interest (argus-tcp, argus-udp, cisco, jflow, sflow) and the source, as a name or an addresss, providing an option user and password for protected access. Use the optional ':portnum' to specify a port number other than the default; 561. <p>Examles are:</p> <pre>   -S localhost                 request remote argus records from localhost, using default methods.
   -S user@localhost            request argus records from localhost, as 'user'.
   -S user:pass@localhost       request argus records from localhost, as 'user', with 'pass' password.
   -S 192.168.0.4:12345         request via TCP argus records from 192.168.0.4, port 12345.
   -S argus://user@anubis       request argus records from anubis, via TCP port 561, as 'user'.
   -S argus-tcp://thoth:12345   request argus records via TCP from thoth, port 12345.
   -S argus-udp://set:12345     request argus records via UDP from set, port 12345.
   -S cisco://any:9996          read cisco netflow records from AF_ANY, on port 9996.
   -S jflow://10.0.0.2:9898     read jflow records sent to 10.0.0.2, on port 9898.
   -S sflow://localhost:6343    read sflow records sent to localhost interface, port 6343.</pre>  </dd> 
<dt><b>-t &lt;timerange&gt;</b></dt> 
<dd>Specify the <b>&lt;time range&gt;</b> for matching <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> records. This option supports a high degree of flexibility in specifing explicit and relative time ranges with support for time field wildcarding. <p>The syntax for the <b>&lt;time range&gt;</b> is:</p> <pre>[timeComparisonInd]timeSpecification[-timeSpecification]
   timeComparisonInd: [x]i | n | c    (default = i)
     x  negation   reverses the result of the time comparison
     i  intersects match records that were active during this time period
     n  includes   match records that start before and end after the period
     c  contained  match records that start and end during the period
   timeSpecification: [[[yyyy/]mm/]dd.]HH[:MM[:SS]]
                        [yyyy/]mm/dd
                        yyyy
                        %d{ymdHMS}
                        seconds
                        { + | - }%d{ymdHMS}
   where '*' can be used as a wildcard.
    </pre> Examples are: <pre>   -t 14              specify the time range 2pm-3pm for today
   -t 15-23           specify the time range 3pm-11pm for today
   -t 2011            all records in the year 2011
   -t 2011/08         all records in Aug of the year 2011
   -t 2011/08-2011/10 all records in Aug, Sept, and Oct of the year 2011
   -t **.14           specify 2pm-3pm, every day this month
   -t 1270616652+2s   all records that span 10/04/07.01:04:12 EDT.
   -t 1999y1m23d10h   matches 10-11am on Jan, 23, 1999
   -t 10d*h*m15s      matches records that intersect the 15 sec,
                      any minute, any hour, on the 10th of this month
   -t ****/11/23      all records in Nov 23rd, any year
   -t 23.11:10-14     11:10:00 - 2pm on the 23rd of this month
   -t -10m            matches 10 minutes before, to the present
   -t -1M+1d          matches the first day of the this month.
   -t -2h5m+5m        matches records that start before and end
                      after the range starting 2 hours 5 minutes
                      prior to the present, and lasting 5 minutes.
    </pre> Time is compared using basic intersection operations. A record <b>iPntersects a specified time range if there is any intersection</b> <b>between the time range of the record and the comparison time range.</b> <b>This is the default behavior. A record </b><b>i</b><b>ncludes the comparison</b> <b>time range if the intersection of the two ranges equals the</b> <b>comparison time, and a record is </b><b>c</b><b>ontained when the intersection</b> <b>equals the duration of the record. The comparison indicator is the</b> <b>first character of the range specification, without spaces.</b> <p>Examples are:</p> <pre>   -t n14:10:15-14:10:19  records include these 4s.
   -t c14:10-14:10:10     record starts and ends within these 10s.
   -t xi-5s+25s           record starts or ends 5 seconds earlier and
                          20 seconds after 'now'.</pre>  </dd> 
<dt><b>-T &lt;secs&gt;</b></dt> 
<dd>Read <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> from remote server for <b>&lt;secs&gt;</b> of time.</dd> 
<dt><b>-u</b></dt> 
<dd>Print time values using Unix time format (seconds from the Epoch).</dd> 
<dt><b>-w &lt;file&gt; [filter-expression]</b></dt> 
<dd>Append matching data to <b>&lt;file&gt;</b>, in <b>argus</b> file format. An <i>output-file</i> of '-' directs <b>ra</b> to write the <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> records to stdout, allowing for &quot;chaining&quot; <b>ra*</b> style commands together. The optional filter-expression can be used to select specific output.</dd> 
<dt><b>-X</b></dt> 
<dd>Resets all options to their default values and overrides the rarc file contents (Use as the first option.)</dd> 
<dt><b>-z</b></dt> 
<dd>Modify status field to represent TCP state changes. The values of the status field when this is enabled are: <pre>  's' - Syn Transmitted
  'S' - Syn Acknowledged
  'E' - TCP Established
  'f' - Fin Transmitted  (FIN Wait State 1)
  'F' - Fin Acknowledged (FIN Wait State 2)
  'R' - TCP Reset</pre> </dd> 
<dt><b>-Z &lt;s|d|b&gt;</b></dt> 
<dd>Modify status field to reprsent actual TCP flag values. &lt;'s'rc | 'd'st | 'b'oth&gt;. The characters that can be present in the status field when this is enabled are:  <pre>  'F' - Fin
  'S' - Syn
  'R' - Reset
  'P' - Push
  'A' - Ack
  'U' - Urgent Pointer
  '7' - Undefined 7th bit set
  '8' - Undefined 8th bit set</pre> </dd> 
<dt><b>-3</b></dt> 
<dd>Generate Argus V3 (open source) formatted data when writing flow records to a file.  </dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>ra</b> exits with one of the following values:</p>
<pre>   0  Records matched condition, considering the options provided.  
   1  No records matched the condition, or the source was not an argus stream.
 &gt; 1  An error occurred.</pre>
 <h2>FILTER EXPRESSION</h2>
<p>If arguments remain after option processing, the collection is interpreted as a single filter <b>expression</b>. In order to indicate the end of arguments, a '--' (double dash) is required before the filter expression is added to the command line. Historically, a '-' (single dash) was used to separate the filter <b>expression</b> from the command line options, but newer versions of <b>getopt.1</b> now require the '--' (double dash).</p>

<p>The filter expression specifies which <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> records will be selected for processing. If no <i>expression</i> is given, all records are selected, otherwise, only those records for which <i>expression</i> is `true' will be printed.</p>
<p>The syntax is very similar to the expression syntax for <b>tcpdump(1)</b>, as the tcpdump compiler was a starting point for the <b><a href="/docs/linux/man/5-argus/">argus</a>(5)</b> filter expression compiler. However, the semantics for <b>tcpdump(1)'s</b> packet filter expressions are different when applied to transaction record filtering, so there are some major differences.</p>
<p>When attached to a remote argus, <b>ra</b> will send the filter to the argus process, which compiles the filter, and uses it to select which argus records will be transmitted to the <b>ra</b> application. If you do not want to send a filter to the remote argus, prepend the filter with the keyword &quot;local&quot;, to indicate that the filtering will be done within the local <b>ra</b> process.</p>

<p>The <i>expression</i> consists of one or more <i>primitives.</i> Primitives usually consist of an <i>id</i> (name or number) preceded by one or more qualifiers. There are three different kinds of qualifier:</p>
<dl> 
<dt><i>type</i></dt> 
<dd>qualifiers say what kind of thing the id name or number refers to. Possible types are <b>srcid,</b> <b>encaps,</b> <b>ether,</b> <b>host,</b> <b>net,</b> <b>co,</b> <b>port,</b> <b>tos,</b> <b>ttl,</b> <b>ptks,</b> <b>bytes,</b> <b>appbytes,</b> <b>pcr,</b> <b>data,</b> <b>rate,</b> <b>load,</b> <b>loss,</b> <b>ploss,</b> <b>vid,</b> <b>vpri,</b> and <b>mid.</b> <p>E.g., `srcid isis`, `encaps gre', `host sphynx', `net 192.168.0.0/16', `port domain', `ttl 1', 'ptks gt 2', 'ploss lt 5'. If there is no type qualifier, <b>host</b> is assumed.</p> </dd> 
<dt><i>dir</i></dt> 
<dd>qualifiers specify a particular transfer direction to and/or from <i>an id.</i> Possible directions are <b>src</b>, <b>dst</b>, <b>src or dst</b> and <b>src and dst</b>. E.g., `src sphynx', `dst net 192.168.0.0/24', `src or dst port ftp', `src and dst tos 0x0a', `src or dst vid 0x12`, `dst vpri 0x02` . If there is no dir qualifier, <b>src or dst</b> is assumed.</dd> 
<dt><i>proto</i></dt> 
<dd>qualifiers restrict the match to a particular protocol. Possible values are those specified in the <b>/etc/protocols</b> system file and a small number of extensions, (that should be defined but aren't). Specific extended values are <b>'ipv4'</b>, (to specify just ip version 4), in contrast to the defined proto <b>'ipv6'</b>. The defined proto <b>'ip'</b> reduces to the filter 'ipv4 or ipv6'. <p>When preceeded by <i>ether</i>, the protocol names and numbers that are valid are specified in ./include/ethernames.h.</p> </dd>
</dl>
<p>In addition to the above, there are some special `primitive' keywords that don't follow the pattern: <b>gateway</b>, <b>multicast</b>, and <b>broadcast</b>. All of these are described below.</p>
<p>More complex filter expressions are built up by using the words <b>and</b>, <b>or</b> and <b>not</b> to combine primitives. E.g., `host foo and not port ftp and not port ftp-data'. To save typing, identical qualifier lists can be omitted. E.g., `tcp dst port ftp or ftp-data or domain' is exactly the same as `tcp dst port ftp or tcp dst port ftp-data or tcp dst port domain'.</p>
<p>Allowable primitives are:</p>
<dl> 
<dt><b>srcid </b><i>argusid</i></dt> 
<dd>True if the argus identifier field in the Argus record is <i>srcid</i>, which may be an IP address, a name or a decimal/hexidecimal number.</dd> 
<dt><b>seq [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the transport sequence number in the Argus record matches the <i>sequence number expression</i>.</dd> 
<dt><b>encaps </b><i>type</i></dt> 
<dd>True if the encapsulation used by the flow in the Argus record includes the <i>type</i>. The list of valid encapsulation types is: <pre> mpls, eth, 802q, llc, pppoe, vxlan, isl, gre, geneve, ah, ipnip, ipnip6, chdlc</pre> </dd> 
<dt><b>dst host </b><i>host</i></dt> 
<dd> <pre>True if the IP destination field in the Argus record is <i>host</i>,
which may be either an address or a name.</pre> </dd> 
<dt><b>src host </b><i>host</i></dt> 
<dd> <pre>True if the IP source field in the Argus record is <i>host</i>.</pre> </dd> 
<dt><b>host </b><i>host</i><b></b></dt> 
<dd> <pre>True if either the IP source or destination in the Argus record is <i>host</i>.
Any of the above host expressions can be prepended with the keywords
<b>ip</b>, <b>arp</b>, or <b>rarp</b> as in:

<b>ip</b> host <i>host</i></pre> which is equivalent to: <br/> <pre><b>ether proto </b><b>ip</b><b> and host </b><i>host</i></pre> If <i>host</i> is a name with multiple IP addresses, each address will be checked for a match.</dd> 
<dt><b>ether dst </b><i>ehost</i><b></b></dt> 
<dd>True if the ethernet destination address is <i>ehost</i>. <i>Ehost</i> may be either a name from /etc/ethers or a number (see <i>ethers</i>(3N) for numeric format).</dd> 
<dt><b>ether src </b><i>ehost</i><b></b></dt> 
<dd>True if the ethernet source address is <i>ehost</i>.</dd> 
<dt><b>ether host </b><i>ehost</i><b></b></dt> 
<dd>True if either the ethernet source or destination address is <i>ehost</i>.</dd> 
<dt><b>gateway</b> <i>host</i></dt> 
<dd>True if the transaction used <i>host</i> as a gateway. I.e., the ethernet source or destination address was <i>host</i> but neither the IP source nor the IP destination was <i>host</i>. <i>Host</i> must be a name and must be found in both /etc/hosts and /etc/ethers. (An equivalent expression is <br/> <pre><b>ether host </b><i>ehost </i><b>and not host </b><i>host</i></pre> which can be used with either names or numbers for <i>host / ehost</i>.)</dd> 
<dt><b>dst net </b><i>cidr</i></dt> 
<dd>True if the IP destination address in the Argus record matches the <i>cidr</i> address.</dd> 
<dt><b>src net </b><i>cidr</i></dt> 
<dd>True if the IP source address in the Argus record matches the <i>cidr</i> address.</dd> 
<dt><b>net </b><i>cidr</i></dt> 
<dd>True if either the IP source or destination address in the Argus record matches <i>cidr</i> address.</dd> 
<dt><b>dst port </b><i>port</i></dt> 
<dd>True if the network transaction is IP based, using either the TCP or UDP transport protocols, and a destination port value of <i>port</i>. The <i>port</i> can be a number or a name as configured in the /etc/services file.(see <i>tcp</i>(4P) and <i>udp</i>(4P)). If a name is used, both the protocol number and port number, are checked. If a number or ambiguous name is used, the port number is checked for both UDP and TCP protocols (e.g., <b>dst port 513</b> will print both tcp/login traffic and udp/who traffic, and <b>port domain</b> will match both tcp/domain and udp/domain traffic). Port ranges can be specified using numeric values, such as <b>port 53-215</b>.  </dd> 
<dt><b>src port </b><i>port</i></dt> 
<dd>True if the network transaction has a source port value of <i>port</i>.</dd> 
<dt><b>port </b><i>port</i></dt> 
<dd>True if either the source or destination port in the Argus record is <i>port</i>. Any of the above port expressions can be prepended with the keywords, <b>tcp</b> or <b>udp</b>, as in: <br/> <pre><b>tcp src port </b><i>port</i></pre> which matches only tcp connections.</dd> 
<dt><b>ip proto </b><i>protocol</i></dt> 
<dd>True if the Argus record is an ip transaction (see <i>ip</i>(4P)) of protocol type <i>protocol</i>. <i>Protocol</i> can be a number or any of the string values found in <i>/etc/protocols</i>.</dd> 
<dt><b>multicast</b></dt> 
<dd>True if the network transaction involved an ip multicast address. By specifing ether multicast, you can select argus records that involve an ethernet multicast address.</dd> 
<dt><b>broadcast</b></dt> 
<dd>True if the network transaction involved an ip broadcast address. By specifing ether broadcast, you can select argus records that involve an ethernet broadcast address.</dd> 
<dt><b>ether proto </b><i>protocol</i></dt> 
<dd>True if the Argus record is of ether type <i>protocol</i>. <i>Protocol</i> can be a number or a name like <i>ip</i>, <i>arp</i>, or <i>rarp</i>.  </dd> 
<dt><b>[src | dst] loc [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the Locality value for addresses in the Argus record compares to <i>number</i>.  </dd> 
<dt><b>[src | dst] ttl [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the TTL in the Argus record compares to <i>number</i>.</dd> 
<dt><b>[src | dst] tos [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the TOS in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] vid [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if th VLAN id in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] vpri [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the VLAN priority in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] mid [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the MPLS Label in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] pkts [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the packet count in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] bytes [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the byte count in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] appbytes [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the application byte count in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] rate [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the rate in the Argus record (default) compares to <i>number</i>.</dd> 
<dt><b>[src | dst] load [gt | gte | lt | lte | eq] </b><i>number</i></dt> 
<dd>True if the load in the Argus record (default) compares to <i>number</i>.  </dd>
</dl>
<p>Ra filter expressions support primitives that are specific to flow states and can be used to select flow records that were in these states at the time they were generated. <i>normal</i>, <i>wait</i>, <i>timeout</i>, <i>est</i> or <i>con</i></p>
<p>Primitives that select flows that experienced fragmentation. <i>frag</i> and <i>fragonly</i></p>
<p>Support for selecting flows that used multiple pairs of MAC addresses during their lifetime. <i>multipath</i></p>

<p>Primitives specific to TCP flows are supported. <i>syn</i>, <i>synack</i>, <i>ecn</i>, <i>fin</i>, <i>finack</i>, <i>reset</i>, <i>reuse</i>, <i>retrans</i>, <i>outoforder</i> and <i>winshut</i></p>
<p>Primitives specific to TCP options are supported. <i>tcpopt</i>, <i>mss</i>, <i>wscale</i>, <i>selackok</i>, <i>selack</i>, <i>tcpecho</i>, <i>tcpechoreply</i>, <i>tcptimestamp</i>, <i>tcpcc</i>, <i>tcpccnew</i>, <i>tcpccecho</i>, <i>secn</i> and <i>decn</i></p>

<p>Primitives specific to TCP metrics are supported. <i>maxseg</i></p>
<p>Primitives specific to ICMP flows are supported. <i>echo</i>, <i>redirect</i>, <i>timexed</i> and <i>unreach</i>, which can be further specified using the keywords <i>unrnet</i>, <i>unrhost</i>, <i>unrproto</i>, <i>unrport</i>, <i>unrfrag</i>, <i>unrsrcfail</i>, <i>unrnetunk</i>, <i>unrhostunk</i>, <i>unriso</i>, <i>unrnetpro</i>, <i>unrhostpro</i>, <i>unrnettos</i>, <i>unrhosttos</i>, <i>unrfilter</i>, <i>unrhostpre</i>, and <i>unrprecut</i>, that each correspond to the unreachable icmp codes.</p>

<p>For some primitives, a direction qualifier is appropriate. These are <i>frag</i>, <i>reset</i>, <i>retrans</i>, <i>outoforder</i> and <i>winshut</i></p>

<p>Primitives may be combined using:</p>
<dl> 
 
<dd>A parenthesized group of primitives and operators (parentheses are special to the Shell and must be escaped).</dd> 
 
<dd>Negation (`<b>!</b>' or `<b>not</b>').</dd> 
 
<dd>Concatenation (`<b>and</b>').</dd> 
 
<dd>Alternation (`<b>or</b>').</dd>
</dl>
<p>Negation has highest precedence. Alternation and concatenation have equal precedence and associate left to right. Note that explicit <b>and</b> tokens, not juxtaposition, are now required for concatenation.</p>
<p>If an identifier is given without a keyword, the most recent keyword is assumed. For example, <br/>
</p>
<pre><b>not host sphynx and anubis</b></pre><p><br/>
is short for
</p><pre><b>not host sphynx and host anubis</b></pre><p><br/>
which should not be confused with
</p><pre><b>not ( host sphynx or anubis )</b></pre><p>Expression arguments can be passed to <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> as either a single argument or as multiple arguments, whichever is more convenient. Generally, if the expression contains Shell metacharacters, it is easier to pass it as a single, quoted argument. Multiple arguments are concatenated with spaces before being parsed.</p>
 <h3>Startup Processing</h3>
<p><b>Ra</b> begins by searching for the configuration file <b>.rarc</b> first in the directory, <b>$ARGUSHOME</b> and then <b>$HOME</b>. If a <b>.rarc</b> is found, all variables specified in the file are set.</p>
<p><b>Ra</b> then parses its command line options and set its internal variables accordingly.</p>
<p>If a configuration file is specified on the command-line, using the &quot;-f &lt;confile&gt;&quot; option, the values in this .rarc formatted file superceed all other values.</p>

 <h2>EXAMPLES</h2>
<p>To report all TCP transactions from and to host 'narly.wave.com', reading transaction data from <i>argus-file</i> argus.data:</p> <pre><b>ra -r argus.data - tcp and host narly.wave.com</b></pre> <p>To report all UDP based DNS traffic, reading transaction data from the remote <i>argus.server</i>:</p> <pre><b>ra -S argus.server - udp port domain</b></pre> <p>To report all UDP transactions seen by the remote <i>argus.server</i> on the port range 53-256, but not sending the filter to the remote argus process:</p> <pre><b>ra -S argus.server - local udp port 53-256</b></pre> <p>Create the <i>argus-file</i> icmp.log with all ICMP events involving the host nimrod, using data from <i>argus-file</i>, but reading the transaction data from <i>stdin</i>:</p> <pre><b>cat </b><i>argus-file</i><b> | ra -r - -w icmp.log - icmp and host nimrod</b><i></i></pre> <p>Read an <i>argus-file</i> at twice normal speed.</p> <pre><b>ra -r argus.file -M rtime:2</b></pre> <p>Write <b>ra</b> output in standard formats other than space separated columns.</p> <pre><b>ra -r argus.file -M json</b>
<b>ra -r argus.file -M xml</b></pre> <h2>OUTPUT FORMAT</h2>
<p>The following is a brief description of the default output of .B ra. While this is by no means the 'preferred' set of data that one should generate, it represents a starting point for using flow data in general. This also looks pretty good on 80 column terminals. The standard 5-tuple flow format is: <br/>
</p> <pre><i>  time flgs proto saddr.sport dir daddr.dport pkts bytes state</i>

</pre> <dl> 
<dt><b>time</b></dt> 
<dd>The format of the <i>time</i> field is specified by the .rarc file, using syntax supported by the routine <b>strftime(3V).</b> The default is '%T'. <b>Argus</b> transactional data contains both starting and ending transaction times, with precision down to the nanosecond. However, <b>ra</b> by default prints out the 'stime' field, the records starting time.</dd> 
<dt><b>flgs</b></dt> 
<dd>The <i>flgs</i> indicator consists of a fixed length field. That reports various flow record and protocol identifiers, states and attributes. The format is: <pre> T        -  Time Corrected/Adjusted
 N        -  Netflow Originated Data
  *       -  Multiple sub-IP encapsulations
  e       -  Ethernet encapsulated flow
  M       -  Multiple mac addresses seen
  m       -  MPLS encapsulated flow
  l       -  LLC encapsulated flow
  v       -  802.1Q encapsulations/tags
  w       -  802.11 wireless encapsulation
  p       -  PPP over Enternet encapsulated flow
  i       -  ISL encapsulated flow
  x       -  VXLAN encapsulation
  G       -  GRE encapsulation
  a       -  AH encapsulation
  P       -  IP tunnel encapsulation
  6       -  IPv6 tunnel encapsulation
  H       -  HDLC encapsulation
  C       -  Cisco HDLC encapsulation
  A       -  ATM encapsulation
  S       -  SLL encapsulation
  F       -  FDDI encapsulation
  s       -  SLIP encapsulation
  R       -  ARCNET encapsulation
   I      -  ICMP events mapped to this flow
   U      -  ICMP Unreachable event mapped to this flow
   R      -  ICMP Redirect event mapped to this flow
   T      -  ICMP Time Exceeded mapped to this flow
    R     -  TCP port reuse seen
    *     -  Both Src and Dst loss/retransmission
    s     -  Src loss/retransmissions
    d     -  Dst loss/retransmissions
    g     -  Gaps in sequence numbers were observed
    &amp;     -  Both Src and Dst packet out of order
    i     -  Src packets out of order
    r     -  Dst packets out of order
     @    -  Both Src and Dst Window Closure
     S    -  Src TCP Window Closure
     D    -  Dst TCP Window Closure
     *    -  Silence suppression used by both src and dst (RTP)
     s    -  Silence suppression used by src
     d    -  Silence suppression used by dst
      E   -  Both Src and Dst ECN
      x   -  Src Explicit Congestion Notification
      t   -  Dst ECN
       V  -  Fragment overlap seen (if fragments seen)
       f  -  Partial Fragment (if fragments seen)
       F  -  Fragments seen
        O  -  multiple IP options set
        S  -  IP option Strict Source Route
        L  -  IP option Loose Source Route
        T  -  IP option Time Stamp
        +  -  IP option Security
        R  -  IP option Record Route
        A  -  IP option Router Alert
        U  -  unknown IP options set</pre>  </dd> 
<dt><b>proto</b></dt> 
<dd>The proto field indicates the upper protocol used in the transaction. This field will contain the first 4 characters of the official name for the protocol used, as defined in RFC-1700, and configured using the /etc/protocols file. Argus attempts to discovery the Realtime Transport Protocol (rtp), when it is being used. When it encounters rtp, it will indicate its use in this field, with the string 'rtp'. Use of the <b>-n</b> option, twice (-nn), will cause the actual protocol number to be displayed.</dd> 
<dt><b>shost</b></dt> 
<dd>The <i>shost</i> field is meant to convey the originator of the data in the flow. This field is protocol dependent, and for IP protocols will contain the src IP address/name. For TCP and UDP, the field will also contain the port number/name, separated by a period. <p>The 'src' is generally the entity that first transmits a packet that is a part of a flow. However, the assignment of 'src' and 'dst' semantics is somewhat complicated by the notion of loss, or half-duplex monitoring, especially when connection-oriented protocol , such as TCP, are reported. In this case the 'src' is the entity that initiated the flow.</p> </dd> 
<dt><b>dir</b></dt> 
<dd>The <i>dir</i> field will have the direction of the transaction, as can be best determined from the datum, and is used to indicate which hosts are transmitting. For TCP, the dir field indicates the actual source of the TCP connection, and the center character indicating the state of the transaction.</dd>
</dl> <pre>     -  - transaction was NORMAL
     |  - transaction was RESET
     o  - transaction TIMED OUT.
     ?  - direction of transaction is unknown.</pre> <dl> 
<dt><b>daddr</b></dt> 
<dd>The <i>daddr</i> field is meant to convey the recipient of the data in the flow. Like the shost field, this field is protocol dependent, and for IP protocols will contain the dst IP address/name, and optionally the DSAP.  </dd> 
<dt><b>metrics</b></dt> 
<dd><i>metrics</i> represent the general sets of fields that reflect the activity of the flow. In the default output, there are 4 fields. The first 2 are the packet counts and the last 2 are the byte counts for the specific transaction. The fields are paired with the previous host fields, and represent the packets transmitted by the respective host.</dd> 
<dt><b>state</b></dt> 
<dd>The <i>state</i> field indicates the principle state for the transaction report, and is protocol dependent. For all the protocols, except ICMP, this field reports on the basic state of a transaction.</dd> 
<dt> <br/> <b>REQ|INT (requested|initial)</b></dt> 
<dd>This indicates that this is the <i>initial</i> state report for a transaction and is seen only when the <i>argus-server</i> is in DETAIL mode. For TCP connections this is <b>REQ</b>, indicating that a connection is being requested. For the connectionless protocols, such as UDP, this is <b>INT</b>.</dd> 
<dt> <br/> <b>ACC (accepted)</b></dt> 
<dd>This indicates that a request/response condition has occurred, and that a transaction has been detected between two hosts. For TCP, this indicates that a connection request has been answered, and the connection will be accepted. This is only seen when the <i>argus-server</i> is in DETAIL mode. For the connectionless protocols, this state indicates that there has been a single packet exchange between two hosts, and could qualify as a request/response transaction.</dd> 
<dt> <br/> <b>EST|CON (established|connected)</b></dt> 
<dd>This record type indicates that the reported transaction is active, and has been established or is continuing. This should be interpreted as a state report of a currently active transaction. For TCP, the EST state is only seen in DETAIL mode, and indicates that the three way handshake has been completed for a connection.</dd> 
<dt> <br/> <b>CLO (closed)</b></dt> 
<dd>TCP specific, this record type indicates that the TCP connection has closed normally.</dd> 
<dt> <br/> <b>TIM (timeout)</b></dt> 
<dd>Activity was not seen relating to this transaction, during the <b>argus</b> server's timeout period for this protocol. This state is seen only when there were packets recorded since the last report for this transaction.  </dd>
</dl>
<p>For the ICMP and ICMPv6 protocols, the <i>state</i> field displays specific aspects of the ICMP type. ICMP state can have the values:</p>
<pre><b>ECO</b>     Echo Request
<b>ECR</b>     Echo Reply
<b>SRC</b>     Source Quench
<b>RED</b>     Redirect
<b>RTA</b>     Router Advertisement
<b>RTS</b>     Router Solicitation
<b>TXD</b>     Time Exceeded
<b>PAR</b>     Parameter Problem
<b>TST</b>     Time Stamp Request
<b>TSR</b>     Time Stamp Reply
<b>IRQ</b>     Information Request
<b>IRR</b>     Information Reply
<b>MAS</b>     Mask Request
<b>MSR</b>     Mask Reply
<b>URN</b>     Unreachable network
<b>URH</b>     Unreachable host
<b>URP</b>     Unreachable port
<b>URF</b>     Unreachable need fragmentation
<b>URS</b>     Unreachable source failed
<b>URNU</b>    Unreachable dst network unknown
<b>URHU</b>    Unreachable dst host unknown
<b>URISO</b>   Unreachable source host isolated
<b>URNPRO</b>  Unreachable network administrative prohibited
<b>URHPRO</b>  Unreachable host administrative prohibited
<b>URNTOS</b>  Unreachable network TOS prohibited
<b>URHTOS</b>  Unreachable host TOS prohibited
<b>URFIL</b>   Unreachable administrative filter
<b>URPRE</b>   Unreachable precedence violation
<b>URCUT</b>   Unreachable precedence cutoff
<b>MRQ</b>     Membership Query
<b>MHR</b>     Membership Report
<b>NRS</b>     Neighbor Discovery Router Solicit
<b>NRA</b>     Neighbor Discovery Router Advertisement
<b>NNS</b>     Neighbor Discovery Neighbor Solicit
<b>NNA</b>     Neighbor Discovery Neighbor Advertisement
<b>PTB</b>     Packet Too Big</pre>

 <h2>OUTPUT EXAMPLES</h2>
<p>These examples show typical <b>ra</b> output, and demonstrates a number of variations seen in <b>argus</b> data. This <b>ra</b> output was generated using the <b>-n</b> option to suppress number translation.</p>

<pre>Thu 12/29 06:40:32   S tcp  132.3.31.15.6439   -&gt; 12.23.14.77.23   CLO</pre><p><br/>
This is a normal tcp transaction to the telnet port on host 12.23.14.77. The IP Option strict source route was seen.</p>
<pre>Thu 12/29 06:40:32     tcp  132.3.31.15.6200  &lt;|  12.23.14.77.25   RST</pre><p><br/>
This tcp transaction from the smtp port of host 12.23.14.77 was <b>RESET</b>. In many cases this indicates that the transaction was rejected, however some os's will use RST to close an active TCP. Use either the -z or -Zb options to specify exactly what conditions existed during the connection.</p>
<pre>Thu 12/29 03:39:05  M  igmp 12.88.14.10       &lt;-&gt; 128.2.2.10       CON</pre><p><br/>
This is an igmp transaction state report, usually seen with MBONE traffic. There was more than one source and destination MAC address pair used to support the transaction, suggesting a possible routing loop.</p>
<pre>Thu 12/29 06:40:05 *   tcp  12.23.14.23.1043  &lt;-&gt; 12.23.14.27.6000 TIM</pre><p><br/>
<br/>
This is an X-windows transaction, that has <b>TIMEDOUT</b>. Packets were retransmitted during the connection.</p>
<pre>Thu 12/29 07:42:09     udp   12.9.1.115.2262   -&gt; 28.12.141.6.139  INT</pre><p><br/>
This is an initial netbios UDP transaction state report, indicating that this is the first datagram encountered for this transaction.</p>
<pre>Thu 12/29 06:42:09     icmp  12.9.1.115       &lt;-&gt; 12.68.5.127      ECO</pre><p><br/>
This example represents a &quot;ping&quot; of host 12.9.1.115, and its response.
</p><p>This next example shows the <b>ra</b> output of a complete TCP transaction, with the preceeding Arp and DNS requests, while reading from a remote <i>argus-server</i>. The '*' in the CLO report indicates that at least one TCP packet was retransmitted during the transaction. The hostnames in this example are ficticious.</p>

<pre>% ra -S argus-tcp://<i>argus-server</i> and host i.qosient.com
ra: Trying argus-server port 561
ra: connected Argus Version 3.0
Sat 12/03 15:29:38     arp  i.qosient.com     who-has  dsn.qosient.com  INT
Sat 12/03 15:29:39     udp  i.qosient.com.1542  &lt;-&gt;    dns.qosient.53   INT
Sat 12/03 15:29:39     arp  i.qosient.com     who-has  qosient.com      INT
Sat 12/03 15:29:39 *   tcp  i.qosient.com.1543   -&gt;    qosient.com.smtp CLO</pre><h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre> <h2>FILES</h2>
<p><b>/etc/ra.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-rarc/">rarc</a></b>(5) <b><a href="/docs/linux/man/8-argus/">argus</a></b>(8)</p>
<p>Postel, Jon, <i>Internet Protocol</i>, <small>RFC</small> 791, Network Information Center, <small>SRI</small> International, Menlo Park, Calif., May 1981.</p>
<p>Postel, Jon, <i>Internet Control Message Protocol</i>, <small>RFC</small> 792, Network Information Center, SRI International, Menlo Park, Calif., May 1981.</p>
<p>Postel, Jon, <i>Transmission Control Protocol</i>, <small>RFC</small> 793, Network Information Center, SRI International, Menlo Park, Calif., May 1981.</p>
<p>Postel, Jon, <i>User Datagram Protocol</i>, <small>RFC</small> 768, Network Information Center, SRI International, Menlo Park, Calif., May 1980.</p>
<p>McCanne, Steven, and Van Jacobson, <i>The BSD Packet Filter: A New Architecture for User-level Capture</i>, Lawrwnce Berkeley Laboratory, One Cyclotron Road, Berkeley, Calif., 94720, December 1992.</p>
