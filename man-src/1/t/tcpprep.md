---
title: "tcpprep(1)"
name: "tcpprep"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpprep/"
description: "tcpprep – Create a tcpreplay cache cache file from a pcap file."
---

<p><b>tcpprep</b> - Create a tcpreplay cache cache file from a pcap file.</p> <h2>SYNOPSIS</h2>
<p>tcpprep [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><p>tcpprep is a pcap(3) file pre-processor which creates a cache file which provides "rules" for tcprewrite(1) and tcpreplay(1) on how to process and send packets.</p><h2>DESCRIPTION</h2>
<p>The basic operation of tcpreplay is to resend all packets from the input file(s) out a single file. Tcpprep processes a pcap file and applies a set of user-specified rules to create a cache file which tells tcpreplay whether or not to send each packet and which interface the packet should be sent out of.</p>
<p>For more details, please see the Tcpreplay Manual at: http://tcpreplay.appneta.com</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>number</i>, <b>--dbug</b>=<i>number</i></dt> 
<dd>Enable debugging output. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 5</pre> The default <i>number</i> for this option is: <br/> 0 <p>If configured with --enable-debug, then you can specify a verbosity level for debugging output. Higher numbers increase verbosity.</p> </dd> 
<dt><b>-a</b> <i>string</i>, <b>--auto</b>=<i>string</i></dt> 
<dd>Auto-split mode. This option may appear up to 1 times. This option must not appear in combination with any of the following options: cidr, port, regex, mac. <p>Tcpprep will try to automatically determine the primary function of hosts based on the traffic captured and classify each host as client or server. In order to do so, you must provide a hint to tcpprep as to how to search for clients and servers. Valid hints are:</p>  <p><b>bridge</b> Bridge mode processes each packet to try to determine if the sender is a client or server. Once all the packets are processed, the results are weighed according to the server/client ratio (<b>--ratio</b>) and systems are assigned an interface. If tcpprep is unable to determine what role a system plays, tcpprep will abort.</p> <p><b>router</b> Router mode works just like bridge mode, except that after weighing is done, systems which are undetermined are considered a server if they fall inside a network known to contain other servers. Router has a greater chance of successfully splitting clients and servers but is not 100% foolproof.</p> <p><b>client</b> Client mode works just like bridge mode, except that unclassified systems are treated as clients. Client mode should always complete successfully.</p> <p><b>server</b> Server mode works just like bridge mode, except that unclassified systems are treated as servers. Server mode should always complete successfully.</p> <p><b>first</b> First mode works by looking at the first time each IP is seen in the SRC and DST fields in the IP header. If the host is first seen in the SRC field, it is a client and if it's first seen in the DST field, it is marked as a server. This effectively replicates the processing of the tomahawk test tool. First mode should always complete successfully.</p> </dd> 
<dt><b>-c</b> <i>string</i>, <b>--cidr</b>=<i>string</i></dt> 
<dd>CIDR-split mode. This option may appear up to 1 times. This option must not appear in combination with any of the following options: auto, port, regex, mac. <p>Specify a comma delimited list of CIDR netblocks to match against the source IP of each packet. Packets matching any of the CIDR's are classified as servers.</p> <p>IPv4 Example:</p> <pre>    --cidr=192.168.0.0/16,172.16.0.0/12,10.0.0.0/8</pre> IPv6 Example: <pre>    --cidr=[::ffff:0:0/96],[fe80::/16]</pre> </dd> 
<dt><b>-r</b> <i>string</i>, <b>--regex</b>=<i>string</i></dt> 
<dd>Regex-split mode. This option may appear up to 1 times. This option must not appear in combination with any of the following options: auto, port, cidr, mac. <p>Specify a regular expression to match against the source IP of each packet. Packets matching the regex are classified as servers.</p> </dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>Port-split mode. This option may appear up to 1 times. This option must not appear in combination with any of the following options: auto, regex, cidr, mac. <p>Specifies that TCP and UDP traffic over IPv4 and IPv6 should be classified as client or server based upon the destination port of the header.</p> </dd> 
<dt><b>-e</b> <i>string</i>, <b>--mac</b>=<i>string</i></dt> 
<dd>Source MAC split mode. This option may appear up to 1 times. This option must not appear in combination with any of the following options: auto, regex, cidr, port. <p>Specify a list of MAC addresses to match against the source MAC of each packet. Packets matching one of the values are classified as servers.</p> </dd> 
<dt><b>--reverse</b></dt> 
<dd>Matches to be client instead of server. This option may appear up to 1 times. <p>Normally the <b>--mac</b>, <b>--regex</b> and <b>--cidr</b> flags specify are used to specify the servers and non-IP packets are classified as clients. By using <b>--reverse</b>, these features are reversed so that the flags specify clients and non-IP packets are classified as servers.</p> </dd> 
<dt><b>-C</b> <i>string</i>, <b>--comment</b>=<i>string</i></dt> 
<dd>Embedded cache file comment. This option may appear up to 1 times. <p>Specify a comment to be imbedded within the output cache file and later viewed.</p> </dd> 
<dt><b>--no-arg-comment</b></dt> 
<dd>Do not embed any cache file comment. This option may appear up to 1 times. <p>By default, tcpprep includes the arguments passed on the command line in the cache file comment (in addition to any user specified --comment). If for some reason you do not wish to include this, specify this option.</p> </dd> 
<dt><b>-x</b> <i>string</i>, <b>--include</b>=<i>string</i></dt> 
<dd>Include only packets matching rule. This option may appear up to 1 times. This option must not appear in combination with any of the following options: exclude. <p>Override default of processing all packets stored in the capture file and only send/edit packets which match the provided rule. Rules can be one of:</p>  <p><i>S:&lt;CIDR1&gt;,...</i> - Source IP must match specified IPv4/v6 CIDR(s)</p> <p><i>D:&lt;CIDR1&gt;,...</i> - Destination IP must match specified IPv4/v6 CIDR(s)</p> <p><i>B:&lt;CIDR1&gt;,...</i> - Both source and destination IP must match specified IPv4/v6 CIDR(s)</p> <p><i>E:&lt;CIDR1&gt;,...</i> - Either IP must match specified IPv4/v6 CIDR(s)</p> <p><i>P:&lt;LIST&gt;</i> - Must be one of the listed packets where the list corresponds to the packet number in the capture file.</p> <pre>    -x P:1-5,9,15,72-</pre> would process packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file <p><i>F:'&lt;bpf&gt;'</i> - BPF filter. See the <i><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</i> man page for syntax.</p> </dd> 
<dt><b>-X</b> <i>string</i>, <b>--exclude</b>=<i>string</i></dt> 
<dd>Exclude any packet matching this rule. This option may appear up to 1 times. This option must not appear in combination with any of the following options: include. <p>Override default of processing all packets stored in the capture file and only send/edit packets which do NOT match the provided rule. Rules can be one of:</p>  <p><i>S:&lt;CIDR1&gt;,...</i> - Source IP must not match specified IPv4/v6 CIDR(s)</p> <p><i>D:&lt;CIDR1&gt;,...</i> - Destination IP must not match specified IPv4/v6 CIDR(s)</p> <p><i>B:&lt;CIDR1&gt;,...</i> - Both source and destination IP must not match specified IPv4/v6 CIDR(s)</p> <p><i>E:&lt;CIDR1&gt;,...</i> - Either IP must not match specified IPv4/v6 CIDR(s)</p> <p><i>P:&lt;LIST&gt;</i> - Must not be one of the listed packets where the list corresponds to the packet number in the capture file.</p> <pre>    -x P:1-5,9,15,72-</pre> would skip packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>-o</b> <i>string</i>, <b>--cachefile</b>=<i>string</i></dt> 
<dd>Output cache file. This option may appear up to 1 times.  </dd> 
<dt><b>-i</b> <i>string</i>, <b>--pcap</b>=<i>string</i></dt> 
<dd>Input pcap file to process. This option may appear up to 1 times.  </dd> 
<dt><b>-P</b> <i>string</i>, <b>--print-comment</b>=<i>string</i></dt> 
<dd>Print embedded comment in the specified cache file. This option may appear up to 1 times.  </dd> 
<dt><b>-I</b> <i>string</i>, <b>--print-info</b>=<i>string</i></dt> 
<dd>Print basic info from the specified cache file. This option may appear up to 1 times.  </dd> 
<dt><b>-S</b> <i>string</i>, <b>--print-stats</b>=<i>string</i></dt> 
<dd>Print statistical information about the specified cache file. This option may appear up to 1 times.  </dd> 
<dt><b>-s</b> <i>string</i>, <b>--services</b>=<i>string</i></dt> 
<dd>Load services file for server ports. This option may appear up to 1 times. This option must appear in combination with the following options: port. <p>Uses a list of ports used by servers in the same format as of /etc/services: &lt;service_name&gt; &lt;port&gt;/&lt;protocol&gt; # comment</p> <p>Example: http 80/tcp</p> </dd> 
<dt><b>-N</b>, <b>--nonip</b></dt> 
<dd>Send non-IP traffic out server interface. This option may appear up to 1 times. <p>By default, non-IP traffic which can not be classified as client or server is classified as &quot;client&quot;. Specifying <b>--nonip</b> will reclassify non-IP traffic as &quot;server&quot;. Note that the meaning of this flag is reversed if <b>--reverse</b> is used.</p> </dd> 
<dt><b>-R</b> <i>string</i>, <b>--ratio</b>=<i>string</i></dt> 
<dd>Ratio of client to server packets. This option may appear up to 1 times. This option must appear in combination with the following options: auto. The default <i>string</i> for this option is: <br/> 2.0 <p>Since a given host may have both client and server traffic being sent to/from it, tcpprep uses a ratio to weigh these packets. If you would like to override the default of 2:1 server to client packets required for a host to be classified as a server, specify it as a floating point value.</p> </dd> 
<dt><b>-m</b> <i>number</i>, <b>--minmask</b>=<i>number</i></dt> 
<dd>Minimum network mask length in auto mode. This option may appear up to 1 times. This option must appear in combination with the following options: auto. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 32</pre> The default <i>number</i> for this option is: <br/> 30 <p>By default, auto modes use a minimum network mask length of 30 bits to build networks containing clients and servers. This allows you to override this value. Larger values will increase performance but may provide inaccurate results.</p> </dd> 
<dt><b>-M</b> <i>number</i>, <b>--maxmask</b>=<i>number</i></dt> 
<dd>Maximum network mask length in auto mode. This option may appear up to 1 times. This option must appear in combination with the following options: auto. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 32</pre> The default <i>number</i> for this option is: <br/> 8 <p>By default, auto modes use a maximum network mask length of 8 bits to build networks containing clients and servers. This allows you to override this value. Larger values will decrease performance and accuracy but will provide greater chance of success.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print decoded packets via tcpdump to STDOUT. This option may appear up to 1 times.  </dd> 
<dt><b>-A</b> <i>string</i>, <b>--decode</b>=<i>string</i></dt> 
<dd>Arguments passed to tcpdump decoder. This option may appear up to 1 times. This option must appear in combination with the following options: verbose. <p>When enabling verbose mode (<b>-v</b>) you may also specify one or more additional arguments to pass to <b>tcpdump</b> to modify the way packets are decoded. By default, -n and -l are used. Be sure to quote the arguments so that they are not interpreted by tcprewrite. The following arguments are valid: <br/> [ -aAeNqRStuvxX ] <br/> [ -E spi@ipaddr algo:secret,... ] <br/> [ -s snaplen ]</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-h</b>, <b>--less-help</b></dt> 
<dd>Display less usage information and exit. <p>This option has not been fully documented.</p> </dd> 
<dt><b>-w</b>, <b>--suppress-warnings</b></dt> 
<dd>suppress printing warning messages.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>$$/</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.tcppreprc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2013-2026 Fred Klassen - AppNeta Copyright 2000-2012 Aaron Turner For support please use the tcpreplay-users@lists.sourceforge.net mailing list. The latest version of this software is always available from: http://tcpreplay.appneta.com/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2026 Aaron Turner and Fred Klassen all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please send bug reports to: tcpreplay-users@lists.sourceforge.net</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpprep</b> option definitions.</p>
