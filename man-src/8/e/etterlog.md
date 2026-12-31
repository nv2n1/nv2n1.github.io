---
title: "etterlog(8)"
name: "etterlog"
section: "8"
letter: "e"
url: "/docs/linux/man/8-etterlog/"
description: "etterlog – Log analyzer for ettercap log files"
---

<p>etterlog – Log analyzer for ettercap log files</p>
 <h2>SYNOPSIS</h2>
<pre><code>etterlog [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Etterlog is the log analyzer for logfiles created by ettercap. It can handle both compressed (created with -Lc) or uncompressed logfiles. With this tool you can manipulate binary files as you like and you can print data in different ways all the times you want (in contrast with the previous logging system which was used to dump in a single static manner). <br/> You will be able to dump traffic from only one connection of your choice, from only one or more hosts, print data in hex, ascii, binary etc...</p>
<p>TIP: All non-useful messages are printed to stderr, so you can save the output from etterlog with the following command:</p>
<dl> 
<dt><i>etterlog [options] logfile &gt; outfile</i></dt> 
<dd> <p>Thus you can dump for example a binary file from an ftp connection if you print the data in binary mode, without headers and selecting only the ftp server as the source of the communication.</p>  </dd> 
<dt><b>GENERAL OPTIONS</b></dt> 
 
<dt><b>-a</b>, <b>--analyze</b></dt> 
<dd>Analyze a log file and display some interesting statistics.  </dd> 
<dt><b>-c</b>, <b>--connections</b></dt> 
<dd>Parse the log file and print a table of unique connections (port to port). This option can be used only on LOG_PACKET logfiles. On LOG_INFO logfiles it is useless. <p>TIP: you can search for a particular host by using the following command:</p> <p>etterlog -c logfile.ecp | grep 10.0.0.1</p>  </dd> 
<dt><b>-f</b>, <b>--filter &lt;TARGET&gt;</b></dt> 
<dd>Print only packets coming from or going to TARGET. The TARGET specification is the same as in ettercap. <br/> <i>TARGET</i> is in the form <i>MAC/IPs/PORTs</i>. With IPv6 support enabled, <i>TARGET</i> is in the form <i>MAC/IPs/IPv6/PORTs</i>. Omitting one or more of its parts will be equivalent to set them to ANY. IPs and IPv6 will be treated as one part so that it's only set to ANY if both IPs and IPv6 is omitted. This concludes in a result most users would expect.  <p>If the log type is LOG_INFO the target is used to display hosts matching the mac, ip and having the specified port(s) open. For example the target //80 will display only information about hosts with a running web server.</p>  </dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse the matching in the TARGET selection. It means not(TARGET). All but the selected TARGET.  </dd> 
<dt><b>-t</b>, <b>--proto &lt;PROTO&gt;</b></dt> 
<dd>Sniff only PROTO packets (default is TCP + UDP). This option is only useful in &quot;simple&quot; mode. If you start ettercap in interactive mode both TCP and UDP are sniffed. <br/> PROTO can be &quot;tcp&quot;, &quot;udp&quot; or &quot;all&quot; for both.   </dd> 
<dt><b>-F</b>, <b>--filcon &lt;CONNECTION&gt;</b></dt> 
<dd>Print packets belonging only to this CONNECTION. <br/> CONNECTION is in the form PROTO:SOURCE:DEST. SOURCE and DEST are in the form IP:PORT. <p>example:</p> <p>etterlog -F TCP:10.0.0.23:3318:198.182.196.56:80</p>  </dd> 
<dt><b>-s</b>, <b>--only-source</b></dt> 
<dd>Display only packets that are sent by the source of the selected CONNECTION. This option makes sense only in conjunction with the -F option. <p>TIP: if you want to save a file transferred in an HTTP or FTP connection, you can use the following command:</p> <p>etterlog -B -s -n -F TCP:10.0.0.1:20:10.0.0.2:35426 logfile.ecp &gt; example.tar.gz</p>  </dd> 
<dt><b>-d</b>, <b>--only-dest</b></dt> 
<dd>Same as --only-source but it filters on the destination host.   </dd> 
<dt><b>-n</b>, <b>--no-headers</b></dt> 
<dd>Do not print the header of each packet. This option is useful if you want to save a file in binary format (-B option). Without the headers you can redirect the output to a file and you will get the original stream. <p>NOTE: the time stamp in the header is in the form: Thu Mar 27 23:03:31 2003 [169396], the value in the square brackets is expressed in microseconds</p>  </dd> 
<dt><b>-m</b>, <b>--show-mac</b></dt> 
<dd>In the headers show also the mac addresses corresponding to the ip addresses.  </dd> 
<dt><b>-k</b>, <b>--color</b></dt> 
<dd>If used in conjunction with -F it displays the source and dest of the connection using different colors. If used with a LOG_INFO file it prints LAN hosts in green, REMOTE hosts in blue and GATEWAYS in red.  </dd> 
<dt><b>-l</b>, <b>--only-local</b></dt> 
<dd>Used displaying an INFO file, it displays information only about local hosts.  </dd> 
<dt><b>-L</b>, <b>--only-remote</b></dt> 
<dd>Used displaying an INFO file, it displays information only about remote hosts.   </dd> 
<dt><b>SEARCH OPTIONS</b></dt> 
 
<dt><b>-e</b>, <b>--regex &lt;REGEX&gt;</b></dt> 
<dd>Display only packets matching the regex &lt;REGEX&gt;. <br/> If this option is used against a LOG_PACKET logfile, the regex is executed on the payload of the packet. If the type is LOG_INFO, the regex is executed on all the fields of the host profile (OS, banners, service and ethernet adapter). <br/> NOTE: the regex is compiled with the REG_ICASE flag (case insensitive).  </dd> 
<dt><b>-u</b>, <b>--user &lt;USER&gt;</b></dt> 
<dd>Display information about this user. The search is performed over all the user/pass couples collected across all hosts.  </dd> 
<dt><b>-p</b>, <b>--passwords</b></dt> 
<dd>Print only the collected account information for each host. This prevents the huge profile output. It can be used in conjunction with the -u option to filter the users. An asterisk '*' used in front of an account represents a failed login attempt.  </dd> 
<dt><b>-i</b>, <b>--show-client</b></dt> 
<dd>Show the client ip address when displaying the collected users and passwords. It may be useful when ACLs are in place.  </dd> 
<dt><b>-I</b>, <b>--client &lt;IP&gt;</b></dt> 
<dd>Show passwords only coming from a specific &lt;IP&gt;. This is useful to view all the usernames and passwords of a client.    </dd> 
<dt><b>EDITING OPTIONS</b></dt> 
 
<dt><b>-C</b>, <b>--concat</b></dt> 
<dd>Use this option to concatenate two (or more) files into one single file. This is useful if you have collected ettercap log files from multiple sources and want to have an unified report. The output file must be specified with the -o option and the input files are listed as normal arguments. <p>example: <br/> etterlog -C -o outfile input1 input2 input3</p>  </dd> 
<dt><b>-o</b>, <b>--outfile &lt;FILE&gt;</b></dt> 
<dd>specifies the output file for a concatenation.    </dd> 
<dt><b>VISUALIZATION METHOD</b></dt> 
 
<dt><b>-B</b>, <b>--binary</b></dt> 
<dd>Print data as they are, in binary form. Useful to dump binary data to a file (as described above).  </dd> 
<dt><b>-X</b>, <b>--hex</b></dt> 
<dd>Print the packets in hex format. <p>example:</p> <p>the string &quot;HTTP/1.1 304 Not Modified&quot; becomes:</p> <p>0000: 4854 5450 2f31 2e31 2033 3034 204e 6f74 HTTP/1.1 304 Not <br/> 0010: 204d 6f64 6966 6965 64 Modified</p>   </dd> 
<dt><b>-A</b>, <b>--ascii</b></dt> 
<dd>Print only &quot;printable&quot; characters, the others are displayed as dots '.'  </dd> 
<dt><b>-T</b>, <b>--text</b></dt> 
<dd>Print only the &quot;printable&quot; characters and skip the others.  </dd> 
<dt><b>-E</b>, <b>--ebcdic</b></dt> 
<dd>Convert an EBCDIC text to ASCII.  </dd> 
<dt><b>-H</b>, <b>--html</b></dt> 
<dd>Strip all html tags from the text. A tag is every string between '&lt;' and '&gt;'. <p>example:</p> <p>&lt;title&gt;This is the title&lt;/title&gt;, but the following &lt;string&gt; will not be displayed.</p> <p>This is the title, but the following will not be displayed.</p>  </dd> 
<dt><b>-U</b>, <b>--utf8 &lt;encoding&gt;</b></dt> 
<dd>Print the packets in UTF-8 format. The &lt;encoding&gt; parameter specifies the encoding to be used while performing the conversion. Use the `iconv --list` command to obtain a list of all supported encodings.  </dd> 
<dt><b>-Z</b>, <b>--zero</b></dt> 
<dd>Print always the void string. i.e. print only header information and no packet content will be printed.  </dd> 
<dt><b>-x</b>, <b>--xml</b></dt> 
<dd>Print the host information in xml form, so you can parse it with your favourite program. <p>The DTD associated with the xml output is in share/etterlog.dtd</p>  </dd> 
<dt><b>STANDARD OPTIONS</b></dt> 
 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version and exit.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the help screen with a short summary of the available options.    </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some examples of using etterlog.</p>
<dl> 
<dt><b>etterlog -k -l dump.eci</b></dt> 
<dd> <p>Displays information about local hosts in different colors.</p>  </dd> 
<dt><b>etterlog -X dump.ecp</b></dt> 
<dd> <p>Prints packets in HEX mode with full headers.</p>  </dd> 
<dt><b>etterlog -c dump.ecp</b></dt> 
<dd> <p>Displays the list of connections logged in the file.</p>  </dd> 
<dt><b>etterlog -Akn -F TCP:10.0.0.1:13423:213.203.143.52:6666 dump.ecp</b></dt> 
<dd> <p>Displays the IRC traffic made by 10.0.0.1 in ASCII mode, without headers information and in colored mode.</p>  </dd> 
<dt><b>etterlog -H -t tcp -f //80 dump.ecp</b></dt> 
<dd> <p>Dumps all HTTP traffic and strips html tags.</p>  </dd> 
<dt><b>etterlog -Z -r -f /10.0.0.2/22 dump.ecp</b></dt> 
<dd> <p>Displays only the headers of all connections except ssh on host 10.0.0.2</p>  </dd> 
<dt><b>etterlog -A -e 'user' -f //110 dump.ecp</b></dt> 
<dd> <p>Displays only POP packets containing the 'user' regexp (case insensitive).</p>  </dd> 
<dt><b>etterlog -u root dump.eci</b></dt> 
<dd> <p>Displays information about all the accounts of the user 'root'.</p>  </dd> 
<dt><b>etterlog -e Apache dump.eci</b></dt> 
<dd> <p>Displays information about all the hosts running 'Apache'.</p>  </dd> 
<dt><b>etterlog -e Linux dump.eci</b></dt> 
<dd> <p>Displays information about all the hosts with the 'Linux' operating system.</p>  </dd> 
<dt><b>etterlog -t tcp -f //110 dump.eci</b></dt> 
<dd> <p>Displays information about all the hosts with the tcp port 110 open.</p>  </dd> 
<dt><b>etterlog -t udp dump.eci</b></dt> 
<dd> <p>Displays information about all the hosts with at least one UDP port open.</p>  </dd> 
<dt><b>etterlog -B -s -n -F TCP:10.0.0.1:20:10.0.0.2:35426 logfile.ecp &gt; example.tar.gz</b></dt> 
<dd> <p>Dumps in binary form the data sent by 10.0.0.1 over the data port of FTP. Since the headers are omitted, you will get the file as it was.</p>    </dd>
</dl> <h2>ORIGINAL AUTHORS</h2>
<p>Alberto Ornaghi (ALoR) &lt;alor@users.sf.net&gt; <br/> Marco Valleri (NaGA) &lt;naga@antifork.org&gt;</p> <h2>PROJECT STEWARDS</h2>
<p>Emilio Escobar (exfil) &lt;eescobar@gmail.com&gt; <br/> Eric Milam (Brav0Hax) &lt;jbrav.hax@gmail.com&gt;</p> <h2>OFFICIAL DEVELOPERS</h2>
<p>Mike Ryan (justfalter) &lt;falter@gmail.com&gt; <br/> Gianfranco Costamagna (LocutusOfBorg) &lt;costamagnagianfranco@yahoo.it&gt; <br/> Antonio Collarino (sniper) &lt;anto.collarino@gmail.com&gt; <br/> Ryan Linn &lt;sussuro@happypacket.net&gt; <br/> Jacob Baines &lt;baines.jacob@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Dhiru Kholia (kholia) &lt;dhiru@openwall.com&gt; <br/> Alexander Koeppe (koeppea) &lt;format_c@online.de&gt; <br/> Martin Bos (PureHate) &lt;purehate@backtrack.com&gt; <br/> Enrique Sanchez <br/> Gisle Vanem &lt;giva@bgnett.no&gt; <br/> Johannes Bauer &lt;JohannesBauer@gmx.de&gt; <br/> Daten (Bryan Schneiders) &lt;daten@dnetc.org&gt;</p>

 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-ettercap/">ettercap</a>(8)</i> <i><a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8)</i> <i>etter.conf(5)</i> <i><a href="/docs/linux/man/8-ettercap_curses/">ettercap_curses</a>(8)</i> <i><a href="/docs/linux/man/8-ettercap_plugins/">ettercap_plugins</a>(8)</i> <i>ettercap-pkexec(8)</i></p>
