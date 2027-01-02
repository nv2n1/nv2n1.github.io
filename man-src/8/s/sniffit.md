---
title: "sniffit(8)"
name: "sniffit"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sniffit/"
description: "sniffit – packet sniffer and monitoring tool"
---

<p>sniffit – packet sniffer and monitoring tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>sniffit [-xdabvnN] [-P proto ] [-A char ] [-p port ] [(-r|-R) recordfile ] [-l sniflen ] [-L logparam ] [-F snifdevice ] [-D tty ] [-M plugin ] [(-t Target-IP | -s Source-IP ) | (-i|-I) | -c config-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>sniffit</b> is a packet sniffer for TCP/UDP/ICMP packets. <b>sniffit</b> is able to give you very detailed technical info on these packets (SEQ, ACK, TTL, Window, ...) but also packet contents in different formats (hex or plain text, ...).</p>
<p><b>sniffit</b> can by default handle ethernet and PPP devices, but can easily be forced into using other devices (read the <b>README.FIRST</b> and <b>sn_config.h</b> files on this subject!)</p>
<p>The sniffer can easily be configured in order to 'filter' the incoming packets (to make the sniffing results easier to study). The config file (see <b>sniffit</b>(5) ) allows you to be very specific on the packets to be processed.</p>
<p><b>sniffit</b> also has an interactive mode for active monitoring, and can also be used for continuous monitoring on different levels.</p>
 <h2>NOTE</h2>
<p>This man page is supposed to be a reference manual. So please read <b>README.FIRST</b> first, and use this only for better understanding or for a quick check on the use of <b>sniffit</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Shows the version of <b>sniffit</b> you are running and exits <i>(overrides all)</i>  </dd> 
<dt>-t Target-IP</dt> 
<dd>Only process packets TO Target-IP. If Target-IP is in dot-nr notation, ´x' is allowed as wildcard. (e.g. '-t 157.193.x', '-t x', ...) <i>(NOT compatible with: '-s' '-i' '-I' '-c' '-v' '-L')</i>  </dd> 
<dt>-s Source-IP</dt> 
<dd>Similar to '-t', only process packets FROM Source-IP. <i>(NOT compatible with: '-t' '-i' '-I' '-c' '-v' '-L')</i>  </dd> 
<dt>-b</dt> 
<dd>´both' mode, together with '-s' or '-t', only process FROM/TO the IP specified by '-s' or '-t' <i>(NOT compatible with: '-t' '-i' '-I' '-c' '-v' '-L')</i>  </dd> 
<dt>-c config-file</dt> 
<dd>Use <i>config-file</i> for the packet filtering. This allows you to be very specific on the packets to be processed (see <b>sniffit</b>(5) for details on the format). <i>(NOT compatible with: '-t' '-s' '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-i</dt> 
<dd>Launch the ncurses interface for active monitoring ('interactive mode'). (NOT available if you compiled without INTERACTIVE support see <b>sn_config.h</b> and <b>README.FIRST</b> ) (one of the options '-t' '-s' '-i' '-I' '-c' is required) <i>(NOT compatible with: '-t' '-s' '-c' '-v' '-L')</i>  </dd> 
<dt>-I</dt> 
<dd>Same as '-i', but gives you more information. (one of the options '-t' '-s' '-i' '-I' '-c' is required) <i>(NOT compatible with: '-t' '-s' '-c' '-v' '-L')</i>  </dd> 
<dt>-R &lt;file&gt;</dt> 
<dd>Record all traffic in <i>&lt;file&gt;</i> This file can then be fed to Sniffit with the '-r' option. <i>(Needs a selection parameter like '-c' '-t' '-s')</i> <i>(NOT compatible with '-i' '-I' '-v' '-L' '-r')</i>  </dd> 
<dt>-r &lt;file&gt;</dt> 
<dd>This option feeds the recorded <i>&lt;file&gt; to</i> <b>sniffit.</b> It requires the '-F' option with the correct device. Suppose you log a file on a machine with 'eth0'. When feeding the logged file to <b>sniffit</b> , you will need to add '-F eth0' or '-F eth' to the command line. It doesn't need much explanation that using '-i' or '-I' in combination with '-r' makes no sense (at this moment). <i>(requires '-F', NOT compatible with '-R' '-i' '-I')</i>  </dd> 
<dt>-n</dt> 
<dd>Turn of IP checksum checking. This can show you bogus packets. (mind you ARP, RARP, other non-IP packets will show up bogus too) <i>(compatible with ALL options)</i>  </dd> 
<dt>-N</dt> 
<dd>Don't perform any of the build in Sniffit functions. Useful for only running a Plugin. <i>(compatible with ALL options)</i>  </dd> 
<dt>-x</dt> 
<dd>Prints extended info on TCP packets to stdout (SEQ, ACK, Flags, etc...) Interesting when tracing spoofs, packet loss and other real net debugging/checking tasks. (if you want to log this, pipe stdout to a file) <i>(NOT compatible with: '-i' 'I' '-v')</i>  </dd> 
<dt>-d</dt> 
<dd>´dump mode', shows the packets on the screen (stdout) instead of logging into files (default). Data is printed in bytes (hex). <i>(NOT compatible with: '-i' 'I' '-v' '-L')</i>  </dd> 
<dt>-a</dt> 
<dd>´dump mode', same of '-d' but outputs ASCII. Non printable chars are replaced by '.'. ('-d' and '-a' mix without any problem) <i>(NOT compatible with: '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-P proto</dt> 
<dd>Specify the protocols that should be processed (default TCP). Possible options currently are: IP, TCP, ICMP, UDP. They can be combined. IP, ICMP, UDP info is dumped to stdout. IP gives ADDITIONAL info on the IPwrapping around other packets, it is not needed to specify IP for TCP packet logging. IP, ICMP packets are not filtered (UDP packets are as of 0.3.4). <i>(NOT compatible with: '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-A char</dt> 
<dd>When in 'normal mode' (not '-d','-a','-i','-I','-L'), all non-printable chars will be replaced by <i>char</i> <i>(NOT compatible with: '-a' '-d' '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-p port</dt> 
<dd>Only checks packets going TO (!!) port <i>port</i> , 0 means all ports, default is 0 (all). <i>(NOT compatible with: '-c' '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-l sniflen</dt> 
<dd>Amount of data to log (default 300 bytes) in 'normal mode'. The first <b>sniflen</b> bytes of every connection are logged. Length 0 logs means everything. (look out with diskspace!) <i>(NOT compatible with: '-i' '-I' '-v' '-L')</i>  </dd> 
<dt>-F snifdevice</dt> 
<dd>Force sniffit to use a certain network device. <i>snifdevice</i> can be found with <i>ifconfig</i> (see <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)). <b>sniffit</b> supports ethernet and PPP by default. Read <b>README.FIRST</b> for info on forcing the use of other devices. <i>(compatible with ALL options)</i>  </dd> 
<dt>-D tty</dt> 
<dd>All logging output will be send to that device. <i>(ONLY works with '-i' and '-I')</i>  </dd> 
<dt>-M plugin</dt> 
<dd>Activate Plugin nr. <b>Plugin</b> , for a list on all plugins compiled in your version, just type ' <b>sniffit</b> ´. Read all about Plugins in the PLUGIN-HOWTO (READ IT!) <i>(NOT compatible with: '-i' '-I' '-v')</i>  </dd> 
<dt>-L logparam</dt> 
<dd>Use <b>sniffit</b> as a monitoring tool and enable different logging modes ( <i>logparam</i> ) The File for logging can be specified in the config file (see <b>sniffit</b>(5) ) but is <b>sniffit.log</b> by default. Different <i>logparam can be combined.</i> <i>(ONLY works with '-c')</i>  </dd>
</dl> <h2>NORMAL MODE</h2>
<p>A bunch of <i>sniflen</i> initial bytes (default 300) of each connection is logged into a file <b>x.x.x.x.p-y.y.y.y.o</b> where 'x.x.x.x' is the sending host (port 'p') and 'y.y.y.y' the receiving host (port 'o').</p>
 <h2>DUMP MODE ('-d' and/or '-a')</h2>
<p>Output is dumped to stdout, the packet contents is shown in it's unwrapped form (the complete IP packet).</p>
 <h2>INTERACTIVE MODE ('-i' or '-I')</h2>
<p>Keys available in interactive mode:</p>
<dl> 
<dt>'UP or 'k'</dt> 
<dd>self explanatory</dd> 
<dt>DOWN or j'</dt> 
<dd>self explanatory</dd> 
<dt>F1 or '1'</dt> 
<dd>Enter a host (enter 'all' for no mask) for packet filtering (host that sends the packets)</dd> 
<dt>F2 or '2'</dt> 
<dd>Enter a host (enter 'all' for no mask) for packet filtering. (host that receives the packets)</dd> 
<dt>F3 or '3'</dt> 
<dd>Enter a port (enter '0' for no mask) for packet filtering. (host that sends the packets)</dd> 
<dt>F4 or '4'</dt> 
<dd>Enter a port (enter '0' for no mask) for packet filtering. (host that receives the packets)</dd> 
<dt>F5 or '5'</dt> 
<dd>Start a program 'sniffit_key5' with arguments <i>&lt;from IP&gt; &lt;from port&gt; &lt;to IP&gt; &lt;to port&gt;</i> If the program doesn't exist, nothing is done. Sniffit should be in the same path as sniffit was STARTED FROM (not necessarily the path sniffit is stored in) This function is useful for interactive connection killing or extra monitoring. A little shell script can always transform the arguments given and pass them on to other programs.</dd> 
<dt>F6 or '6'</dt> 
<dd>Same as F5 or '5', but with program 'sniffit_key6'</dd> 
<dt>F7 or '7'</dt> 
<dd>Same as F5 or '5', but with program 'sniffit_key7'</dd> 
<dt>F8 or '8'</dt> 
<dd>Same as F5 or '5', but with program 'sniffit_key8'</dd> 
<dt>ENTER</dt> 
<dd>a window will pop up and log the connection, or the connection output will be send at a chosen device if you used the '-D' option.</dd> 
<dt>'q'</dt> 
<dd>When in logging mode, stop logging. Otherwise, quit.</dd> 
<dt>'n'</dt> 
<dd>Toggle netstatistics. These are sampled at 3 secs, look in the sn_config.h file to change this.</dd> 
<dt>'g'</dt> 
<dd><b>Sniffit</b> is now able to generate some traffic load. Currently this is a 'underdevelloped' feature with very few options, but it will be expanded a lot. Currently only UDP packets are generated. When pressing 'g' you will be asked the source/dest IP/port and how much packets are needed to be transmitted. Packets contain the line: &quot;This Packet was fired with Sniffit!</dd> 
<dt>'r'</dt> 
<dd>Reset.. clears all current connections from memory and restarts.  </dd>
</dl> <h2>LOGGING MODE ('-L')</h2>
<p>Output is saved to <b>sniffit.log</b> , unless you have specified some other name in the config file (see <b>sniffit</b>(5) ).</p>
<dl> 
<dt>raw</dt> 
<dd>Log all SYN, FIN, RST packets. This will give you an overview of all network (TCP) trafic in a 'RAW' way (a connection starting could gives you at least 2 SYN packets, etc...).</dd> 
<dt>norm</dt> 
<dd>Same as raw, but a bit more intelligent. Unless packets are transmitted multiple times because of packet loss, you will only get 1 notice of a connection starting or ending. (the packet id will give you the host that initiated the connection first)</dd> 
<dt>telnet</dt> 
<dd>Sniffit will try to catch login and passwords for this application. (see <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) )</dd> 
<dt>ftp</dt> 
<dd>Sniffit will try to catch login and passwords for this application. (see <b><a href="/docs/linux/man/1-ftp/">ftp</a></b>(1) )</dd> 
<dt>mail</dt> 
<dd>Sniffit will try to identify all mail that was logged.  </dd>
</dl> <h2>IP ICMP UDP LOGGING</h2>
<p>Information on these packets is dumped to stdout. Packet Filtering options only refer to TCP and UDP packets. The contents of UDP packets is only shown when enabling '-a' or '-d'.</p>
 <h2>AUTHOR</h2>
<p>Brecht Claerhout &lt;coder@reptile.rug.ac.be&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>sniffit</b>(5)</p>
