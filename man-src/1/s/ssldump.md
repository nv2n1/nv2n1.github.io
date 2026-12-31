---

title: "ssldump(1)"
name: "ssldump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssldump/"
description: "ssldump – dump SSL traffic on a network"
---

<p>ssldump – dump SSL traffic on a network</p> <h2>SYNOPSIS</h2>
<pre><code>ssldump [ -aAdeFHjnNPqtTvxXyz ] [ -i interface ]
[ -k keyfile ] [ -l sslkeylogfile ] [ -p password ] [ -r dumpfile ] [ -w outputpcap ]
[ -S [crypto|d|ht|H|nroff] ] [ expression ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ssldump</i> is an SSL/TLS network protocol analyzer. It identifies TCP connections on the chosen network interface and attempts to interpret them as SSL/TLS traffic. When it identifies SSL/TLS traffic, it decodes the records and displays them in a textual form to stdout. If provided with the appropriate keying material, it will also decrypt the connections and display the application data traffic. It supports various version of SSL/TLS up to TLS version 1.3. It also includes support for JSON output or JA3 support.</p>
<p><i>ssldump</i> has been originally tested on FreeBSD, Linux, Solaris, and HP/UX. <i>ssldump</i> has mainly a new build process and it's mainly tested on different Linux flavors. Since it's based on PCAP, it should work on most platforms. However, unlike tcpdump, <i>ssldump</i> needs to be able to see both sides of the data transmission so you may have trouble using it with network taps such as SunOS nit that don't permit you to see transmitted data. <b>Under SunOS with nit or bpf:</b> To run <i>ssldump</i> you must have read access to <i>/dev/nit</i> or <i>/dev/bpf*</i>. <b>Under Solaris with dlpi:</b> You must have read access to the network pseudo device, e.g. <i>/dev/le</i>. <b>Under HP-UX with dlpi:</b> You must be root or it must be installed setuid to root. <b>Under IRIX with snoop:</b> You must be root or it must be installed setuid to root. <b>Under Linux:</b> You must be root or it must be installed setuid to root. <b>Under Ultrix and Digital UNIX:</b> Once the super-user has enabled promiscuous-mode operation using <i>pfconfig</i>(8), any user may run <i>ssldump</i> <b>Under BSD:</b> You must have read access to <i>/dev/bpf*</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Print bare TCP ACKs (useful for observing Nagle behavior).</dd> 
<dt><b>-A</b></dt> 
<dd>Print all record fields (by default <i>ssldump</i> chooses the most interesting fields).</dd> 
<dt><b>-d</b></dt> 
<dd>Display the application data traffic. This usually means decrypting it, but when -d is used <i>ssldump</i> will also decode application data traffic <i>before</i> the SSL session initiates. This allows you to see HTTPS CONNECT behavior as well as SMTP STARTTLS. As a side effect, since <i>ssldump</i> can't tell whether plaintext is traffic before the initiation of an SSL connection or just a regular TCP connection, this allows you to use <i>ssldump</i> to sniff any TCP connection. <i>ssldump</i> will automatically detect ASCII data and display it directly to the screen. non-ASCII data is displayed as hex dumps. See also -X.</dd> 
<dt><b>-e</b></dt> 
<dd>Print absolute timestamps instead of relative timestamps.</dd> 
<dt><b>-F</b></dt> 
<dd>Specify the number of packets after which a connection pool cleaning is performed (in packets, default: 100).</dd> 
<dt><b>-H</b></dt> 
<dd>Print the full SSL packet header.</dd> 
<dt><b>-i</b><i> interface</i></dt> 
<dd>Use <i>interface</i> as the network interface on which to sniff SSL/TLS traffic.</dd> 
<dt><b>-j</b></dt> 
<dd>Switch output format to JSON. Only stdout is affected by this toggle.</dd> 
<dt><b>-k</b><i> keyfile</i></dt> 
<dd>Use <i>keyfile</i> as the location of the SSL keyfile (OpenSSL format) Previous versions of <i>ssldump</i> automatically looked in ./server.pem. Now you must specify your keyfile every time.</dd> 
<dt><b>-l</b><i> sslkeylogfile</i></dt> 
<dd>Use <i>sslkeylogfile</i> as the location of the SSLKEYLOGFILE (https://developer.mozilla.org/en-US/docs/Mozilla/Projects/NSS/Key_Log_Format).</dd> 
<dt><b>-n</b></dt> 
<dd>Don't try to resolve host names from IP addresses.</dd> 
<dt><b>-N</b></dt> 
<dd>Attempt to parse ASN.1 when it appears, such as in certificates and DNs.</dd> 
<dt><b>-p</b><i> password</i></dt> 
<dd>Use <i>password</i> as the SSL keyfile password.</dd> 
<dt><b>-P</b></dt> 
<dd>Don't put the interface into promiscuous mode.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't decode any record fields beyond a single summary line. (quiet mode).</dd> 
<dt><b>-r</b><i> file</i></dt> 
<dd>Read data from <i>file</i> instead of from the network. The old -f option still works but is deprecated and will probably be removed with the next version.</dd> 
<dt><b>-S</b><i> [ </i><b>crypto</b><i> | </i><b>d</b><i> | </i><b>ht</b><i> | </i><b>H</b><i> ]</i></dt> 
<dd>Specify SSL flags to <i>ssldump</i>. These flags include:</dd>
</dl> <dl> 
<dt><i>crypto</i></dt> 
<dd>Print cryptographic information.</dd> 
<dt><i>d</i></dt> 
<dd>Print fields as decoded.</dd> 
<dt><i>ht</i></dt> 
<dd>Print the handshake type.</dd> 
<dt><i>H</i></dt> 
<dd>Print handshake type and highlights.</dd>
</dl> <dl> 
<dt><b>-t</b></dt> 
<dd>Specify the TTL for inactive connections referenced in the connection pool (in seconds, default: 100).</dd> 
<dt><b>-T</b></dt> 
<dd>Print the TCP headers.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version and copyright information.</dd> 
<dt><b>-w</b><i> outputpcap</i></dt> 
<dd>Use <i>outputpcap</i> as the destination for decrypted packets.</dd> 
<dt><b>-x</b></dt> 
<dd>Print each record in hex, as well as decoding it.</dd> 
<dt><b>-X</b></dt> 
<dd>When the -d option is used, binary data is automatically printed in two columns with a hex dump on the left and the printable characters on the right. -X suppresses the display of the printable characters, thus making it easier to cut and paste the hex data into some other program.</dd> 
<dt><b>-y</b></dt> 
<dd>Decorate the output for processing with nroff/troff. Not very useful for the average user.</dd> 
<dt><b>-z</b></dt> 
<dd>Add timestamp in front of TCP packet description (-T)</dd> 
<dt><i>expression</i></dt> 

</dl>
<p>Selects what packets <i>ssldump</i> will examine. Technically speaking, <i>ssldump</i> supports the full expression syntax from PCAP and tcpdump. In fact, the description here is cribbed from the tcpdump man page. However, since <i>ssldump</i> needs to examine full TCP streams, most of the tcpdump expressions will select traffic mixes that <i>ssldump</i> will simply ignore. Only the expressions which don't result in incomplete TCP streams are listed here.</p><p>The <i>expression</i> consists of one or more <i>primitives</i>. Primitives usually consist of an <i>id</i> (name or number) preceded by one or more qualifiers. There are three different kinds of qualifier:</p>
<dl> 
<dt><i>type</i></dt> 
<dd>qualifiers say what kind of thing the id name or number refers to. Possible types are <b>host</b>, <b>net</b> and <b>port</b>. E.g., `host foo', `net 128.3', `port 20'. If there is no type qualifier, <b>host</b> is assumed.</dd> 
<dt><i>dir</i></dt> 
<dd>qualifiers specify a particular transfer direction to and/or from <i>id.</i> Possible directions are <b>src</b>, <b>dst</b>, <b>src or dst</b> and <b>src and</b> <b>dst</b>. E.g., `src foo', `dst net 128.3', `src or dst port ftp-data'. If there is no dir qualifier, <b>src or dst</b> is assumed. For `null' link layers (i.e. point to point protocols such as slip) the <b>inbound</b> and <b>outbound</b> qualifiers can be used to specify a desired direction.</dd>
</dl>
<p>More complex filter expressions are built up by using the words <b>and</b>, <b>or</b> and <b>not</b> to combine primitives. E.g., `host foo and not port ftp and not port ftp-data'. To save typing, identical qualifier lists can be omitted. E.g., `tcp dst port ftp or ftp-data or domain' is exactly the same as `tcp dst port ftp or tcp dst port ftp-data or tcp dst port domain'.</p>
<p>Allowable primitives are:</p>
<dl> 
<dt><b>dst host </b><i>host</i></dt> 
<dd>True if the IPv4/v6 destination field of the packet is <i>host</i>, which may be either an address or a name.</dd> 
<dt><b>src host </b><i>host</i></dt> 
<dd>True if the IPv4/v6 source field of the packet is <i>host</i>.</dd> 
<dt><b>host </b><i>host</i><b></b></dt> 
<dd>True if either the IPv4/v6 source or destination of the packet is <i>host</i>. Any of the above host expressions can be prepended with the keywords, <b>ip</b>, <b>arp</b>, <b>rarp</b>, or <b>ip6</b> as in: <br/> <pre><b>ip host </b><i>host</i></pre> which is equivalent to: <br/> <pre><b>ether proto </b><i>\ip</i><b> and host </b><i>host</i></pre> If <i>host</i> is a name with multiple IP addresses, each address will be checked for a match.</dd> 
<dt><b>ether dst </b><i>ehost</i><b></b></dt> 
<dd>True if the ethernet destination address is <i>ehost</i>. <i>Ehost</i> may be either a name from /etc/ethers or a number (see <i>ethers</i>(3N) for numeric format).</dd> 
<dt><b>ether src </b><i>ehost</i><b></b></dt> 
<dd>True if the ethernet source address is <i>ehost</i>.</dd> 
<dt><b>ether host </b><i>ehost</i><b></b></dt> 
<dd>True if either the ethernet source or destination address is <i>ehost</i>.</dd> 
<dt><b>gateway</b> <i>host</i></dt> 
<dd>True if the packet used <i>host</i> as a gateway. I.e., the ethernet source or destination address was <i>host</i> but neither the IP source nor the IP destination was <i>host</i>. <i>Host</i> must be a name and must be found in both /etc/hosts and /etc/ethers. (An equivalent expression is <br/> <pre><b>ether host </b><i>ehost </i><b>and not host </b><i>host</i></pre> which can be used with either names or numbers for <i>host / ehost</i>.) This syntax does not work in IPv6-enabled configuration at this moment.</dd> 
<dt><b>dst net </b><i>net</i></dt> 
<dd>True if the IPv4/v6 destination address of the packet has a network number of <i>net</i>. <i>Net</i> may be either a name from /etc/networks or a network number (see <i>networks(4)</i> for details).</dd> 
<dt><b>src net </b><i>net</i></dt> 
<dd>True if the IPv4/v6 source address of the packet has a network number of <i>net</i>.</dd> 
<dt><b>net </b><i>net</i></dt> 
<dd>True if either the IPv4/v6 source or destination address of the packet has a network number of <i>net</i>.</dd> 
<dt><b>net </b><i>net</i> <b>mask </b><i>mask</i></dt> 
<dd>True if the IP address matches <i>net</i> with the specific netmask. May be qualified with <b>src</b> or <b>dst</b>. Note that this syntax is not valid for IPv6 <i>net</i>.</dd> 
<dt><b>net </b><i>net</i>/<i>len</i></dt> 
<dd>True if the IPv4/v6 address matches <i>net</i> a netmask <i>len</i> bits wide. May be qualified with <b>src</b> or <b>dst</b>.</dd> 
<dt><b>dst port </b><i>port</i></dt> 
<dd>True if the packet is ip/tcp, ip/udp, ip6/tcp or ip6/udp and has a destination port value of <i>port</i>. The <i>port</i> can be a number or a name used in /etc/services (see <i>tcp</i>(4P) and <i>udp</i>(4P)). If a name is used, both the port number and protocol are checked. If a number or ambiguous name is used, only the port number is checked (e.g., <b>dst port 513</b> will print both tcp/login traffic and udp/who traffic, and <b>port domain</b> will print both tcp/domain and udp/domain traffic).</dd> 
<dt><b>src port </b><i>port</i></dt> 
<dd>True if the packet has a source port value of <i>port</i>.</dd> 
<dt><b>port </b><i>port</i></dt> 
<dd>True if either the source or destination port of the packet is <i>port</i>. Any of the above port expressions can be prepended with the keywords, <b>tcp</b> or <b>udp</b>, as in: <br/> <pre><b>tcp src port </b><i>port</i></pre> which matches only tcp packets whose source port is <i>port</i>.</dd>
</dl>
<p>Primitives may be combined using:</p>
<dl> 
 
<dd>A parenthesized group of primitives and operators (parentheses are special to the Shell and must be escaped).</dd> 
 
<dd>Negation (`<b>!</b>' or `<b>not</b>').</dd> 
 
<dd>Concatenation (`<b>&amp;&amp;</b>' or `<b>and</b>').</dd> 
 
<dd>Alternation (`<b>||</b>' or `<b>or</b>').</dd>
</dl>
<p>Negation has highest precedence. Alternation and concatenation have equal precedence and associate left to right. Note that explicit <b>and</b> tokens, not juxtaposition, are now required for concatenation.</p>
<p>If an identifier is given without a keyword, the most recent keyword is assumed. For example, <br/>
</p>
<pre><b>not host vs and ace</b></pre><p><br/>
is short for
</p><pre><b>not host vs and host ace</b></pre><p><br/>
which should not be confused with
</p><pre><b>not ( host vs or ace )</b></pre><p>Expression arguments can be passed to <i>ssldump</i> as either a single argument or as multiple arguments, whichever is more convenient. Generally, if the expression contains Shell metacharacters, it is easier to pass it as a single, quoted argument. Multiple arguments are concatenated with spaces before being parsed.</p> <h2>EXAMPLES</h2>
<p>To listen to traffic on interface <i>le0</i> port <i>443</i>:</p> <pre><b>ssldump -i le0 port 443</b></pre> <p>To listen to traffic to the server <i>romeo</i> on port <i>443</i>:</p> <pre><b>ssldump -i le0 port 443 and host romeo</b>:</pre> <p>To switch output format to JSON:</p> <pre><b>ssldump -ANH -j -i le0 port 443 and host romeo</b></pre> <p>To decrypt traffic to host <i>romeo</i> <i>server.pem</i> and the password <i>foobar</i>:</p> <pre><b>ssldump -Ad -k ~/server.pem -p foobar -i le0 host romeo</b></pre> <h2>OUTPUT FORMAT</h2>
<p>All output is printed to standard out.</p>
<p><i>ssldump</i> prints an indication of every new TCP connection using a line like the following</p>
<pre><b>New TCP connection #2: iromeo.rtfm.com(2302) &lt;-&gt; sr1.rtfm.com(4433)</b></pre>
<p>The host which send the first SYN is printed on the left and the host which responded is printed on the right. Ordinarily, this means that the SSL client will be printed on the left with the SSL server on the right. In this case we have a connection from <i>iromeo.rtfm.com</i> (port <i>2303</i>) to <i>sr1.rtfm.com</i> (port <i>4433</i>). To allow the user to disentangle traffic from different connections, each connection is numbered. This is connection <i>2</i>.</p><p>The printout of each SSL record begins with a record line. This line contains the connection and record number, a timestamp, and the record type, as in the following:</p>

<pre><b>2 3  0.2001 (0.0749)  S&gt;C  Handshake      Certificate</b></pre>
<p>This is record <i>3</i> on connection <i>2</i>. The first timestamp is the time since the beginning of the connection. The second is the time since the previous record. Both are in seconds.</p>
<p>The next field in the record line is the direction that the record was going. <i>C&gt;S</i> indicates records transmitted from client to server and <i>S&gt;C</i> indicates records transmitted from server to client. <i>ssldump</i> assumes that the host to transmit the first SYN is the SSL client (this is nearly always correct).</p>
<p>The next field is the record type, one of <i>Handshake</i>, <i>IAlert</i>, <i>ChangeCipherSpec</i>, or <i>application_data</i>. Finally, <i>ssldump</i> may print record-specific data on the rest of the line. For <i>Handshake</i> records, it prints the handshake message. Thus, this record is a <i>Certificate</i> message.</p>
<p><i>ssldump</i> chooses certain record types for further decoding. These are the ones that have proven to be most useful for debugging:</p>

<pre><i>ClientHello</i> - version, offered cipher suites, session id
                     if provided)
<i>ServerHello</i> - version, session_id, chosen cipher suite,
		     compression method
<i>Alert</i> - type and level (if obtainable)</pre>
<p>Fuller decoding of the various records can be obtained by using the <b>-A</b> , <b>-d</b> , <b>-k</b> and <b>-p</b> flags.</p> <h2>SIGNALS</h2>
<p>When it receives SIGUSR1, <b>ssldump</b> prints the list of currently tracked connection on stderr.</p>
<p>With SIGUSR2, <b>ssldump</b> purges its internal connection tracking data structures.</p> <h2>DECRYPTION</h2>
<p><i>ssldump</i> can decrypt traffic between two hosts if the following two conditions are met:</p> <pre>1. <i>ssldump</i> has the keys.
2. Static RSA was used.</pre><p>In any other case, once encryption starts, <i>ssldump</i> will only be able to determine the record type. Consider the following section of a trace.</p>
<pre><b>1 5  0.4129 (0.1983)  C&gt;S  Handshake      ClientKeyExchange</b>
<b>1 6  0.4129 (0.0000)  C&gt;S  ChangeCipherSpec</b>
<b>1 7  0.4129 (0.0000)  C&gt;S  Handshake</b>
<b>1 8  0.5585 (0.1456)  S&gt;C  ChangeCipherSpec</b>
<b>1 9  0.6135 (0.0550)  S&gt;C  Handshake</b>
<b>1 10 2.3121 (1.6986)  C&gt;S  application_data</b>
<b>1 11 2.5336 (0.2214)  C&gt;S  application_data</b>
<b>1 12 2.5545 (0.0209)  S&gt;C  application_data</b>
<b>1 13 2.5592 (0.0046)  S&gt;C  application_data</b>
<b>1 14 2.5592 (0.0000)  S&gt;C  Alert</b></pre>
<p>Note that the <i>ClientKeyExchange</i> message type is printed but the rest of the <i>Handshake</i> messages do not have types. These are the <i>Finished</i> messages, but because they are encrypted <i>ssldump</i> only knows that they are of type <i>Handshake</i>. Similarly, had the <i>Alert</i> in record 14 happened during the handshake, it's type and level would have been printed. However, since it is encrypted we can only tell that it is an alert.</p> <h2>BUGS</h2>
<p>Please send bug reports to https://github.com/adulau/ssldump</p>
<p>The TCP reassembler is not perfect. No attempt is made to reassemble IP fragments and the 3-way handshake and close handshake are imperfectly implemented. In practice, this turns out not to be much of a problem.</p>
<p>Support is provided for only for Ethernet and loopback interfaces because that's all that I have. If you have another kind of network you will need to modify pcap_cb in base/pcap-snoop.c. If you have direct experience with <i>ssldump</i> on other networks, please send me patches.</p>
<p><i>ssldump</i> doesn't implement session caching and therefore can't decrypt resumed sessions.</p> <h2>SEE ALSO</h2>
<p><b>tcpdump</b>(1)</p> <h2>AUTHOR</h2>
<p><i>ssldump</i> was originally written by Eric Rescorla &lt;ekr@rtfm.com&gt;. Maintained by a bunch of volunteers, see https://github.com/adulau/ssldump/blob/master/CREDITS - Copyright (C) 2015-2023 the aforementioned volunteers</p>
