---
title: "tcpick(8)"
name: "tcpick"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpick/"
description: "tcpick – tcp stream sniffer and connection tracker"
---

<p>tcpick – tcp stream sniffer and connection tracker</p> <h2>SYNOPSIS</h2>
<pre><code>tcpick [ -a ] [ -n ] [ -C ]
[ -e count ]
[ -i interface | -r file ]
[ -X timeout ]
[ -D ] [ -F1 | -F2 ]
[ -yH | -yP | -yR | -yU | -yx | -yX ]
[ -bH | -bP | -bR | -bU | -bx | -bX ]
[ -wH[ub] | -wP[ub] | -wR[ub] | -wU[ub] ]
[ -v [ verbosity ]] [ -S ] [ -h ]
[ --separator ]
[ -T | -Tf [ number ]]
[ -E | -Ef [ number ]]
[ -Pc | -Ps ]
[ "filter" ]
[ --help ] [ --version ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpick</b> is a textmode sniffer libpcap-based that can track tcp streams and saves the data captured in different files, each for every connection, or displays them in the terminal in different formats (hexdump, printable characters, raw...) Useful for picking files in a passive way. It is useful to keep track of what users of a network are doing, and is usable with textmode tools like grep, sed, awk. Happy data hunting :-)</p>
 <h2>BASE OPTIONS</h2>
<dl> 
<dt><b>-i --interface <i>interface</i></b></dt> 
<dd>listen on selected interface, (i.e. <i>ppp0</i> or <i>eth0</i>). If option <b>-i</b> is omitted, tcpick is able to select the first open interface (usually a ethernet card).</dd> 
<dt><b>-r --readfile</b></dt> 
<dd>reads raw packets from a file written with <b>tcpdump -w</b> instead of using a network device.</dd> 
<dt><b> &quot;filter&quot; </b></dt> 
<dd>This is the filter for the capturer engine. You can set it in the same way of setting the <b>tcpdump(1)</b> filter. Read tcpdump(1) manpage for other explanations.</dd> 
<dt><b>-a</b></dt> 
<dd>Displays host names instead of ip addresses. Warning: for every new ip grabbed a dns query will be generated! Use it carefully on high-traffic network devices!</dd> 
<dt><b>-C --colors</b></dt> 
<dd>Uses terminal colors: very nice! It should help you to read the output of tcpick</dd> 
<dt><b>-D <i>number</i> <b>--dirs</b> <i>number</i></b></dt> 
<dd>Create directories to store sniffed sessions. When a directory contains <i>number</i> sessions, a new one will be created.</dd> 
<dt><b>-e <i>count</i></b></dt> 
<dd>Exits when <i>count</i> packets have been sniffed</dd> 
<dt><b>-E <i>number</i></b></dt> 
<dd>Exit when <i>number</i> sniffed connections are detected as &quot;CLOSED&quot;</dd> 
<dt><b>-Ef <i>number</i></b></dt> 
<dd>Exit when <b>the first</b> <i>number</i> connections are detected as &quot;CLOSED&quot;</dd> 
<dt><b>-F1 -F2 --filenaming 1|2</b></dt> 
<dd>Choose the filenaming system. <br/> <b> -F1 </b>: tcpick_<b>clientip</b>_<b>serverip</b>.<b>side</b>.dat <br/> (side means <b>clnt</b>, <b>serv</b> or <b>both</b>) <br/> <b> -F2 </b>: tcpick_<b>connectionnumber</b>_<b>clientip</b>_<b>serverip</b>.<b>side</b>.dat</dd> 
<dt><b>-h</b></dt> 
<dd>Shows source and destination ip and port; shows tcp flags as letters.</dd> 
<dt><b>--help</b></dt> 
<dd>Displays a short help summary</dd> 
<dt><b>-p</b></dt> 
<dd><i>Don't</i> put the network interface in promiscuous mode. Note that the interface might be in promiscuous mode for some other reason.</dd> 
<dt><b>-S</b></dt> 
<dd>Suppresses the &quot;status of the connection&quot; banner.</dd> 
<dt><b>--separator</b></dt> 
<dd>Add a separator for the payloads displayed.</dd> 
<dt><b>-t</b></dt> 
<dd>Adds timestamp in <b>hour:minutes:seconds:microseconds</b> format</dd> 
<dt><b>-td</b></dt> 
<dd>Like <b>-t with date timestamp in </b><b>day-month-year</b><b> format</b>  </dd> 
<dt><b>-T <i>number</i><i></i></b></dt> 
<dd>Track <i>number</i> connections. It could be very useful on a high-traffic network device. If <i>number</i> is not specified, it will be set to <b>1</b>.</dd> 
<dt><b>-Tf <i>number</i></b></dt> 
<dd>Track <b>only the first</b> <i>number</i> connections; the following will be discarded. If <i>number</i> is not specified, it will be set to <b>1</b>.</dd> 
<dt><b>-v <i>verbosity</i></b></dt> 
<dd>Quite useless, yet. Set verbosity level. Actually there are not really many extra messages to display, this means it is enabled by default (<b>-v1</b>). Set verbosity level to <b>0</b> to suppress extra messages (<b>-v0</b>) except error messages. Set verbosity level to <b>5</b> to display debug messages (<b>-v5</b>). There are not other verbosity levels.</dd> 
<dt><b>-X <i>timeout</i><i></i></b></dt> 
<dd>Connections are considered <b>EXPIRED</b> when there is no traffic for at least <i>timeout</i> seconds. Default is 600.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays the tcpick version  </dd>
</dl> <h2>DISPLAY THE DATA IN THE TCP PACKETS</h2>
<p>These options are prefixed by <b>-y</b> and are useful to display in various ways the content of the packet sniffed (the data, called payload), once it arrives at the listening interface. In that way the tcp duplicates will be not discarded and the packets will not be reordered, but displayed &quot;as is&quot;. If you want a fully acknowledged stream, see the <b>-w</b> and <b>-b</b> set of options.</p>
<dl> 
<dt><b>-yH</b></dt> 
<dd>View data in hexadecimal-spaced mode (for the hexdump see <b>-yx</b> and <b>-yX</b> options.</dd> 
<dt><b>-yP</b></dt> 
<dd>Shows data contained in the tcp packets. Non-printable characters are transformed in dots: &quot;<b>.</b>&quot;. Newline character is preserved. This is the best way, in my opinion to show data like HTTP requests, IRC communication, SMTP stuff and so on.</dd> 
<dt><b>-yR</b></dt> 
<dd>Displays all kind of characters, printable and non printable. If something binary is transmitted, the effect will probably be like watching with &quot;<b>cat</b>&quot; at a gzipped file.</dd> 
<dt><b>-yx</b></dt> 
<dd>Shows all data after the header in hexadecimal dump of 16 bytes per line.</dd> 
<dt><b>-yX</b></dt> 
<dd>Shows all data after the header in hexadecimal and ascii dump with 16 bytes per line.</dd> 
<dt><b>-yU</b></dt> 
<dd>Shows all data after the header, but <b>U</b>nprintable characters are displayed as hexadecimal values between a &quot;&lt;&quot; and a &quot;&gt;&quot; symbol.  </dd>
</dl> <h2>REBUILD AND WRITE THE TCP STREAM TO FILE</h2>
<p>The prefix for these options is <b>-w</b>. The TCP stream that has been sniffed with these options will be written to file named: <br/> <i>client_&lt;ip_client&gt;_&lt;ip_server&gt;_&lt;port_server&gt;.tcpick</i> and <br/> <i>server_&lt;ip_client&gt;_&lt;ip_server&gt;_&lt;port_server&gt;.tcpick</i> <br/> With the <b>u</b> flag of the <b>-w</b> option (i.e. <b>-wRu</b>) both client and server data will be written to a unique file named in that way: <br/> <i>&lt;ip_client&gt;_&lt;ip_server&gt;_&lt;port_server&gt;.tcpick</i> <br/> If you use the additional flag <b>b</b> of the <b>-w</b> option (i.e. <b>-wPub</b>), in the file will be written this banner:</p>
<p><b>[client|server] offset before:offset after (length of rebuilded</b> <b>segment)</b></p>
<p>to distinguish between client and server data. <br/> The flow is rebuilded, reordered and the duplicates are dropped. In that way it is possible to sniff entire files transmitted via ftp without data corruption (you can see this with md5sum). If no argument is given to <b>-w</b> the data will be written like <b>-wR</b> You can decide to write only client or server data by setting the flag <br/> <b>C</b> (output only client data) and <b>S</b> (output only server data) to the <b>-w</b> set.</p>

<dl> 
<dt><b>-wR</b></dt> 
<dd>This is the preferred option: data will be written without any changes. Useful for sniffing binary or compressed files. <br/> (<b>-wRC</b> only the client, <b>-wRS</b> only the server)</dd> 
<dt><b>-wP</b></dt> 
<dd>Unprintable characters are written like dots. <br/> (<b>-wPC</b> only the client, <b>-wPS</b> only the server)</dd> 
<dt><b>-wU</b></dt> 
<dd><b>U</b>nprintable characters are displayed as hexadecimal values between a &quot;&lt;&quot; and a &quot;&gt;&quot; symbol. <br/> (<b>-wPC</b> only the client, <b>-wPS</b> only the server)</dd> 
<dt><b>-wH</b></dt> 
<dd>The flow is written in hexadecimal-spaced mode. <br/> (<b>-wHC</b> only the client, <b>-wHS</b> only the server)  </dd>
</dl> <h2>DISPLAY THE REBUILDED TCP STREAM</h2>
<p>The prefix for these options is <b>-b</b>. This set of options is very useful if you want to redirect the sniffed flow to anoter program with a pipe, and there should be no data corruption. Of course the most useful is <b>-bR</b> to show the data as they are (raw). A very useful feature is the flag <b>C</b> (output only client data) and <b>S</b> (output only server data). I.e.: <b>-bRC</b> will display only the data from the client in raw mode; in that way you can put them in a file with a pipe redirection.</p>
<p>The sub-options are quite the same of the <b>-y</b> set, so you have:</p>
<dl> 
<dt><b> -bH </b> hex-spaced</dt> 
<dd>(<b>-bHC</b> only the client, <b>-bHS</b> only the server)</dd> 
<dt><b> -bP </b> unprintable displayed as dots</dt> 
<dd>(<b>-bPC</b> only the client, <b>-bPS</b> only the server)</dd> 
<dt><b> -bR </b> raw mode</dt> 
<dd>(<b>-bRC</b> only the client, <b>-bRS</b> only the server)</dd> 
<dt><b> -bU </b> unprintable as &lt;hex&gt;.</dt> 
<dd>(<b>-bUC</b> only the client, <b>-bUS</b> only the server)</dd> 
<dt><b> -bx </b> hexdump</dt> 
<dd>(<b>-bxC</b> only the client, <b>-bxS</b> only the server)</dd> 
<dt><b> -bU </b> hexdump + ascii</dt> 
<dd>(<b>-bXC</b> only the client, <b>-bXS</b> only the server)</dd> 
<dt><b> -PC --pipe client </b></dt> 
<dd>This is an alias for <b>-bRC -S -v0 -Tf1 -Ef1</b>. With this option you are able to track only the first connection (<b>-T1</b>) matched by tcpick and data are displayed as raw. Only data from the client are put on stdout. All messages and banners are suppressed, except error messages (<b>-S -v0</b>), so this option is particularly useful to download an entire fully rebuilded and acknowledged connection.</dd> 
<dt><b> -PS --pipe server </b></dt> 
<dd>This is an alias for <b>-bRS -S -v0 -Tf1 -Ef1</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>how to display the connection status:</dt> 
<dd><b> # tcpick -i eth0 -C</b>  </dd> 
<dt>display the payload and packet headers:</dt> 
<dd><b> # tcpick -i eth0 -C -yP -h -a</b>  </dd> 
<dt>display client data only of the first smtp connection:</dt> 
<dd><b> # tcpick -i eth0 -C -bCU -T1 &quot;port 25&quot;</b>  </dd> 
<dt>download a file passively:</dt> 
<dd><b> # tcpick -i eth0 -wR &quot;port ftp-data&quot;</b>  </dd> 
<dt>log http data in unique files (client and server mixed together):</dt> 
<dd><b> # tcpick -i eth0 &quot;port 80&quot; -wRub</b>  </dd> 
<dt>redirect the first connection to a software:</dt> 
<dd><b> # tcpick -i eth0 --pipe client &quot;port 80&quot; | gzip &gt; http_response.gz</b> <br/> <b> # tcpick -i eth0 --pipe server &quot;port 25&quot; | nc foobar.net 25</b>  </dd>
</dl> <h2>MAILING-LIST</h2>
<p>Address: <i>&lt;tcpick-project[a]lists.sourceforge.net&gt;</i> <br/> Archive: <i>http://sourceforge.net/mailarchive/forum.php?forum=tcpick-project</i> <br/> Subscribe: <i>http://lists.sourceforge.net/lists/listinfo/tcpick-project</i> <br/> If you have new ideas, patches, feature requests or simply need help, don't wait! I will be grateful if you send a message to the mailing list (even if you want to say what you liked most on tcpick).</p>
 <h2>TCPICK WEBSITE</h2>
<p>The tcpick website is at <i>http://tcpick.sf.net</i>. <br/> You can find the project page here: <i>http://sourceforge.net/projects/tcpick</i> kindly hosted by the sourceforge team.</p>
 <h2>AUTHORS</h2>
<p>Please check <b>AUTHORS</b> file.</p>
 <h2>BUGS</h2>
<p>Tcpick is an experimental software, and maybe some bugs are described in the <b>KNOWN-BUGS</b> file. <br/> On some versions of MacOSX Segmentation Fault happens and connections aren't tracked properly. <br/> If you find any other bug, please write to the tcpick mailing list.</p>
 <h2>SEE ALSO</h2>
<p>Other nice packet/data sniffers: <br/> tcpdump, ngrep, tcptrack, ettercap, ethereal, snort</p>
 <h2>LICENSE</h2>
<p>This program is <b>free software</b>; you can redistribute it and/or modify it under the terms of the <b>GNU General Public License</b> as published by the Free Software Foundation; either version 2 of the License, or (at you option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but <b> WITHOUT ANY WARRANTY</b>; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111, USA.</p>
