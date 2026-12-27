---
title: "tcpreplay(1)"
name: "tcpreplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpreplay/"
description: "tcpreplay – Replay network traffic stored in pcap files"
---

<p><b>tcpreplay</b> - Replay network traffic stored in pcap files</p> <h2>SYNOPSIS</h2>
<p>tcpreplay [-flags] [-flag [value]] [--option-name[[=| ]value]] &lt;pcap_file(s)&gt; | &lt;pcap_dir(s)&gt;</p><p>tcpreplay is a tool for replaying network traffic from files saved with tcpdump or other tools which write pcap(3) files.</p><h2>DESCRIPTION</h2>
<p>The basic operation of tcpreplay is to resend all packets from the input file(s) at the speed at which they were recorded, or a specified data rate, up to as fast as the hardware is capable.</p>
<p>Optionally, the traffic can be split between two interfaces, written to files, filtered and edited in various ways, providing the means to test firewalls, NIDS and other network devices.</p>
<p>For more details, please see the Tcpreplay Manual at: http://tcpreplay.appneta.com</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>number</i>, <b>--dbug</b>=<i>number</i></dt> 
<dd>Enable debugging output. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 5</pre> The default <i>number</i> for this option is: <br/> 0 <p>If configured with --enable-debug, then you can specify a verbosity level for debugging output. Higher numbers increase verbosity.</p> </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode. <p>Print nothing except the statistics at the end of the run</p> </dd> 
<dt><b>-T</b> <i>string</i>, <b>--timer</b>=<i>string</i></dt> 
<dd>Select packet timing mode: select, ioport, gtod, nano. This option may appear up to 1 times. The default <i>string</i> for this option is: <br/> gtod <p>Allows you to select the packet timing method to use:</p> <p><i>nano</i> - Use nanosleep() API</p> <p><i>select</i> - Use select() API</p> <p><i>ioport</i> - Write to the i386 IO Port 0x80</p> <p><i>gtod [default]</i> - Use a gettimeofday() loop</p> </dd> 
<dt><b>--maxsleep</b>=<i>number</i></dt> 
<dd>Sleep for no more then X milliseconds between packets. This option takes an integer number as its argument. The default <i>number</i> for this option is: <br/> 0 <p>Set a limit for the maximum number of milliseconds that tcpreplay will sleep between packets. Effectively prevents long delays between packets without effecting the majority of packets. Default is disabled.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print decoded packets via tcpdump to STDOUT. This option may appear up to 1 times.  </dd> 
<dt><b>-A</b> <i>string</i>, <b>--decode</b>=<i>string</i></dt> 
<dd>Arguments passed to tcpdump decoder. This option may appear up to 1 times. This option must appear in combination with the following options: verbose. <p>When enabling verbose mode (<b>-v</b>) you may also specify one or more additional arguments to pass to <b>tcpdump</b> to modify the way packets are decoded. By default, -n and -l are used. Be sure to quote the arguments like: -A &quot;-axxx&quot; so that they are not interpreted by tcpreplay. Please see the tcpdump(1) man page for a complete list of options.</p> </dd> 
<dt><b>-K</b>, <b>--preload-pcap</b></dt> 
<dd>Preloads packets into RAM before sending. <p>This option loads the specified pcap(s) into RAM before starting to send in order to improve replay performance while introducing a startup performance hit. Preloading can be used with or without <b>--loop</b>. This option also suppresses flow statistics collection for every iteration, which can significantly reduce memory usage. Flow statistics are predicted based on options supplied and statistics collected from the first loop iteration.</p> </dd> 
<dt><b>-c</b> <i>string</i>, <b>--cachefile</b>=<i>string</i></dt> 
<dd>Split traffic via a tcpprep cache file. This option may appear up to 1 times. This option must appear in combination with the following options: intf2. This option must not appear in combination with any of the following options: dualfile. <p>If you have a pcap file you would like to use to send bi-directional traffic through a device (firewall, router, IDS, etc) then using tcpprep you can create a cachefile which tcpreplay will use to split the traffic across two network interfaces.</p> </dd> 
<dt><b>-2</b>, <b>--dualfile</b></dt> 
<dd>Replay two files at a time from a network tap. This option may appear up to 1 times. This option must appear in combination with the following options: intf2. This option must not appear in combination with any of the following options: cachefile. <p>If you captured network traffic using a network tap, then you can end up with two pcap files- one for each direction. This option will replay these two files at the same time, one on each interface and inter-mix them using the timestamps in each.</p> </dd> 
<dt><b>-i</b> <i>string</i>, <b>--intf1</b>=<i>string</i></dt> 
<dd>Client to server/RX/primary traffic output interface. This option may appear up to 1 times. This option is a member of the intf1 class of options. <p>Required network interface used to send either all traffic or traffic which is marked as 'primary' via tcpprep. Primary traffic is usually client-to-server or inbound (RX) on khial virtual interfaces.</p> </dd> 
<dt><b>-I</b> <i>string</i>, <b>--intf2</b>=<i>string</i></dt> 
<dd>Server to client/TX/secondary traffic output interface. This option may appear up to 1 times. <p>Optional network interface used to send traffic which is marked as 'secondary' via tcpprep. Secondary traffic is usually server-to-client or outbound (TX) on khial virtual interfaces. Generally, it only makes sense to use this option with --cachefile.</p> </dd> 
<dt><b>-w</b> <i>string</i>, <b>--write</b>=<i>string</i></dt> 
<dd>Pcap file to receive traffic outputs. This option may appear up to 1 times. This option is a member of the intf1 class of options. This option must not appear in combination with any of the following options: intf2. <p>Optional pcap file name used to receive traffic.</p> </dd> 
<dt><b>--include</b>=<i>string</i></dt> 
<dd>Send only selected packet numbers. This option may appear up to 1 times. This option must not appear in combination with any of the following options: exclude. <p>Override default of processing all packets stored in the capture file and only send packets that are part of a supplied list of packet numbers.</p>  <pre>    -x P:1-5,9,15,72-</pre> would skip packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>--exclude</b>=<i>string</i></dt> 
<dd>Send all but selected packet numbers. This option may appear up to 1 times. This option must not appear in combination with any of the following options: include. <p>Override default of processing all packets stored in the capture file and only send packets that are NOT part of a supplied list of packet numbers.</p>  <pre>    -x P:1-5,9,15,72-</pre> would skip packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>--listnics</b></dt> 
<dd>List available network interfaces and exit.  </dd> 
<dt><b>-l</b> <i>number</i>, <b>--loop</b>=<i>number</i></dt> 
<dd>Loop through the capture file X times. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 1  </dd> 
<dt><b>--loopdelay-ms</b>=<i>number</i></dt> 
<dd>Delay between loops in milliseconds. This option must appear in combination with the following options: loop. This option must not appear in combination with any of the following options: loopdelay-ns. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0  </dd> 
<dt><b>--loopdelay-ns</b>=<i>number</i></dt> 
<dd>Delay between loops in nanoseconds. This option must appear in combination with the following options: loop. This option must not appear in combination with any of the following options: loopdelay-ms. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0 <p>By default, tcpreplay will use loop delay with microsecond accuracy (loopdelay-ms). In order to use loop delay with nanosecond accuracy you need to use nano packet timing mode.</p> </dd> 
<dt><b>--pktlen</b></dt> 
<dd>Override the snaplen and use the actual packet len. This option may appear up to 1 times. <p>By default, tcpreplay will send packets based on the size of the &quot;snaplen&quot; stored in the pcap file which is usually the correct thing to do. However, occasionally, tools will store more bytes then told to. By specifying this option, tcpreplay will ignore the snaplen field and instead try to send packets based on the original packet length. Bad things may happen if you specify this option.</p> </dd> 
<dt><b>-L</b> <i>number</i>, <b>--limit</b>=<i>number</i></dt> 
<dd>Limit the number of packets to send. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> -1 <p>By default, tcpreplay will send all the packets. Alternatively, you can specify a maximum number of packets to send.</p> </dd> 
<dt><b>--duration</b>=<i>number</i></dt> 
<dd>Limit the number of seconds to send. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> -1 <p>By default, tcpreplay will send all the packets. Alternatively, you can specify a maximum number of seconds to transmit.</p> </dd> 
<dt><b>-x</b> <i>string</i>, <b>--multiplier</b>=<i>string</i></dt> 
<dd>Modify replay speed to a given multiple. This option may appear up to 1 times. This option must not appear in combination with any of the following options: pps, mbps, oneatatime, topspeed. <p>Specify a value to modify the packet replay speed. Examples:</p> <pre>        2.0 will replay traffic at twice the speed captured
        0.7 will replay traffic at 70% the speed captured</pre> </dd> 
<dt><b>-p</b> <i>string</i>, <b>--pps</b>=<i>string</i></dt> 
<dd>Replay packets at a given packets/sec. This option may appear up to 1 times. This option must not appear in combination with any of the following options: multiplier, mbps, oneatatime, topspeed. <p>Specify a value to regulate the packet replay to a specific packet-per-second rate. Examples:</p> <pre>        200 will replay traffic at 200 packets per second
        0.25 will replay traffic at 15 packets per minute</pre> </dd> 
<dt><b>-M</b> <i>string</i>, <b>--mbps</b>=<i>string</i></dt> 
<dd>Replay packets at a given Mbps. This option may appear up to 1 times. This option must not appear in combination with any of the following options: multiplier, pps, oneatatime, topspeed. <p>Specify a floating point value for the Mbps rate that tcpreplay should send packets at.</p> </dd> 
<dt><b>-t</b>, <b>--topspeed</b></dt> 
<dd>Replay packets as fast as possible. This option must not appear in combination with any of the following options: mbps, multiplier, pps, oneatatime.  </dd> 
<dt><b>-o</b>, <b>--oneatatime</b></dt> 
<dd>Replay one packet at a time for each user input. This option must not appear in combination with any of the following options: mbps, pps, multiplier, topspeed. <p>Allows you to step through one or more packets at a time.</p> </dd> 
<dt><b>--pps-multi</b>=<i>number</i></dt> 
<dd>Number of packets to send for each time interval. This option must appear in combination with the following options: pps. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> 1 <p>When trying to send packets at very high rates, the time between each packet can be so short that it is impossible to accurately sleep for the required period of time. This option allows you to send multiple packets at a time, thus allowing for longer sleep times which can be more accurately implemented.</p> </dd> 
<dt><b>--unique-ip</b></dt> 
<dd>Modify IP addresses each loop iteration to generate unique flows. This option must appear in combination with the following options: loop. <p>Ensure IPv4 and IPv6 packets will be unique for each <b>--loop</b> iteration. This is done in a way that will not alter packet CRC, and therefore will generally not affect performance. This option will significantly increase the flows/sec over generated over multiple loop iterations.</p> </dd> 
<dt><b>--unique-ip-loops</b>=<i>string</i></dt> 
<dd>Number of times to loop before assigning new unique ip. This option may appear up to 1 times. This option must appear in combination with the following options: unique-ip. <p>Number of <b>--loop</b> iterations before a new unique IP is assigned. Default is 1. Assumes both <b>--loop</b> and <b>--unique-ip</b>.</p> </dd> 
<dt><b>--netmap</b></dt> 
<dd>Write packets directly to netmap enabled network adapter. <p>This feature will detect netmap capable network drivers on Linux and BSD systems. If detected, the network driver is bypassed for the execution duration, and network buffers will be written to directly. This will allow you to achieve full line rates on commodity network adapters, similar to rates achieved by commercial network traffic generators. Note that bypassing the network driver will disrupt other applications connected through the test interface. See INSTALL for more information.</p> <p>This feature can also be enabled by specifying an interface as 'netmap:&lt;intf&gt;' or 'vale:&lt;intf&gt;. For example 'netmap:eth0' specifies netmap over interface eth0.</p> </dd> 
<dt><b>--nm-delay</b>=<i>number</i></dt> 
<dd>Netmap startup delay. This option takes an integer number as its argument. The default <i>number</i> for this option is: <br/> 10 <p>Number of seconds to delay after netmap is loaded. Required to ensure interfaces are fully up before netmap transmit. Requires netmap option. Default is 10 seconds.</p> </dd> 
<dt><b>--no-flow-stats</b></dt> 
<dd>Suppress printing and tracking flow count, rates and expirations. <p>Suppress the collection and printing of flow statistics. This option may improve performance when not using <b>--preload-pcap</b> option, otherwise its only function is to suppress printing.</p> <p>The flow feature will track and print statistics of the flows being sent. A flow is loosely defined as a unique combination of a 5-tuple, i.e. source IP, destination IP, source port, destination port and protocol.</p> <p>If <b>--loop</b> is specified, the flows from one iteration to the next will not be unique, unless the packets are altered. Use <b>--unique-ip</b> or <b>tcpreplay-edit</b> to alter packets between iterations.</p> </dd> 
<dt><b>--flow-expiry</b>=<i>number</i></dt> 
<dd>Number of inactive seconds before a flow is considered expired. This option must not appear in combination with any of the following options: no-flow-stats. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0 <p>This option will track and report flow expirations based on the flow idle times. The timestamps within the pcap file are used to determine the expiry, not the actual timestamp of the packets are replayed. For example, a value of 30 suggests that if no traffic is seen on a flow for 30 seconds, any subsequent traffic would be considered a new flow, and thereby will increment the flows and flows per second (fps) statistics.</p> <p>This option can be used to optimize flow timeout settings for flow products. Setting the timeout low may lead to flows being dropped when in fact the flow is simply slow to respond. Configuring your flow timeouts too high may increase resources required by your flow product.</p> <p>Note that using this option while replaying at higher than original speeds can lead to inflated flows and fps counts.</p> <p>Default is 0 (no expiry) and a typical value is 30-120 seconds.</p> </dd> 
<dt><b>-P</b>, <b>--pid</b></dt> 
<dd>Print the PID of tcpreplay at startup.  </dd> 
<dt><b>--stats</b>=<i>number</i></dt> 
<dd>Print statistics every X seconds, or every loop if '0'. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> <p>Note that timed delays are a &quot;best effort&quot; and long delays between sending packets may cause equally long delays between printing statistics.</p> </dd> 
<dt><b>-W</b>, <b>--suppress-warnings</b></dt> 
<dd>suppress printing warning messages.  </dd> 
<dt><b>--xdp</b></dt> 
<dd>Write packets directly to AF_XDP enabled network adapter. <p>This feature will detect AF_XDP capable network drivers on Linux systems that have 'libxdp-dev' and 'libbpf-dev' installed. If detected, the network stack is bypassed and packets are sent directly to an eBPF enabled driver directly. This will allow you to achieve full line rates on commodity network adapters, similar to rates achieved by commercial network traffic generators.</p> </dd> 
<dt><b>--xdp-batch-size</b>=<i>number</i></dt> 
<dd>The maximum number of packets that can be submitted to the AF_XDP TX ring at once. This option must appear in combination with the following options: xdp, topspeed. This option must not appear in combination with any of the following options: oneatatime, pps-multi. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  1 through 4096</pre> The default <i>number</i> for this option is: <br/> 1 <p>Only allowed if sending at top speed. Values higher than 1 may improve performance at the cost of accuracy.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-h</b>, <b>--less-help</b></dt> 
<dd>Display less usage information and exit.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>$$/</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.tcpreplayrc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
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
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpreplay</b> option definitions.</p>
