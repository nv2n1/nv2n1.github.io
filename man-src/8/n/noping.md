---
title: "noping(8)"
name: "noping"
section: "8"
letter: "n"
url: "/docs/linux/man/8-noping/"
description: "oping – send ICMP ECHO_REQUEST to network hosts"
---

<p>oping – send ICMP ECHO_REQUEST to network hosts</p> <h2>SYNOPSIS</h2>
<p>oping [-4 | -6] [-c count] [-i interval] host [host [host ...]]</p><p>oping [-4 | -6] [-c count] [-i interval] -f filename</p><p>noping [-4 | -6] [-c count] [-i interval] host [host [host ...]]</p><p>noping [-4 | -6] [-c count] [-i interval] -f filename</p><h2>DESCRIPTION</h2>
<p><b>oping</b> uses ICMPv4 or ICMPv6 ECHO_REQUEST packets to measure a hosts reachability and the network latency. In contrast to the original <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8) utility <b>oping</b> can send ICMP packets to multiple hosts in parallel and wait for all ECHO_RESPONSE packets to arrive. In contrast to the <b>fping</b> utility (URL is listed in &quot;SEE ALSO&quot;) <b>oping</b> can use both, IPv4 and IPv6 transparently and side by side.</p>
<p><b>noping</b> is an ncurses-based front-end to <i>liboping</i> which displays ping statistics online and highlights aberrant round-trip times if the terminal supports colors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Force the use of IPv4.</dd> 
<dt><b>-6</b></dt> 
<dd>Force the use of IPv6.</dd> 
<dt><b>-c</b> <i>count</i></dt> 
<dd>Send (and receive) <i>count</i> ICMP packets, then stop and exit.</dd> 
<dt><b>-i</b> <i>interval</i></dt> 
<dd>Send one ICMP packet (per host) each <i>interval</i> seconds. This can be a floating-point number to specify sub-second precision.</dd> 
<dt><b>-w</b> <i>timeout</i></dt> 
<dd>Specifies the time to wait for an &quot;ECHO REPLY&quot; packet before giving up, in seconds. This can be a floating point number for sub-second precision. Defaults to <b>1.0</b> seconds.</dd> 
<dt><b>-t</b> <i>ttl</i></dt> 
<dd>Set the IP Time to Live to <i>ttl</i>. This must be a number between (and including) 1 and 255. If omitted, the value <b>64</b> is used.</dd> 
<dt><b>-I</b> <i>address</i></dt> 
<dd>Set the source address to use. You may either specify an IP number or a hostname. You <b>cannot</b> pass the interface name, as you can with GNU's <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8) - use the <b>-D</b> option for that purpose.</dd> 
<dt><b>-D</b> <i>interface name</i></dt> 
<dd>Set the outgoing network device to use.</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Instead of specifying hostnames on the command line, read them from <i>filename</i>. If <i>filename</i> is <b>-</b>, read from &quot;STDIN&quot;. <p>If <i>oping</i> is installed with the SetUID-bit, it will set the effective UID to the real UID before opening the file. In the special (but common) case that <i>oping</i> is owned by the super-user (UID 0), this means that privileges are temporarily dropped before opening the file, in order to prevent users from reading arbitrary files on the system.</p> <p>If your system doesn't provide <i>saved set-user IDs</i> (this was an optional feature before POSIX 2001), the behavior is different because it is not possible to <i>temporarily</i> drop privileges. The alternative behavior is: If the real user ID (as returned by <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2)) and the effective user ID (as returned by <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2)) differ, the only argument allowed for this option is &quot;-&quot; (i.e. standard input).</p> </dd> 
<dt><b>-O</b> <i>filename</i></dt> 
<dd>Write measurements in <i>Comma Separated Values</i> (CSV) format to <i>filename</i>. This option writes three columns per row: wall clock time in (fractional) seconds since epoch, hostname and the round trip time in milliseconds.</dd> 
<dt><b>-Q</b> <i>qos</i></dt> 
<dd>Specify the <i>Quality of Service</i> (QoS) for outgoing packets. This is a somewhat tricky option, since the meaning of the bits in the IPv4 header has been revised several times. <p>The currently recommended method is <i>Differentiated Services</i> which is used in IPv6 headers as well. There are shortcuts for various predefined <i>per-hop behaviors</i> (PHBs):</p> </dd>
</dl> <dl> 
<dt><b>be</b></dt> 
<dd>Selects the <i>Best Effort</i> behavior. This is the default behavior.</dd> 
<dt><b>ef</b></dt> 
<dd>Selects the <i>Expedited Forwarding</i> (EF) per-hop behavior, as defined in <i>RFC 3246</i>. This PHB is characterised by low delay, low loss and low jitter, i.e. high priority traffic.</dd> 
<dt><b>va</b></dt> 
<dd>Selects the <i>Voice Admitted</i> (VA) per-hop behavior, as defined in <i>RFC 5865</i>. This traffic class is meant for <i>Voice over IP</i> (VoIP) traffic which uses <i>Call Admission Control</i> (CAC) for reserving network capacity.</dd> 
<dt><b>af</b><i>c</i><i>p</i></dt> 
<dd>Selects one of 12 differentiated services code points (DSCPs), which are organized in four <i>classes</i> with three <i>priorities</i> each. Therefore, <i>c</i> must be a number between 1 through 4 and <i>p</i> must be a number between 1 through 3, for example &quot;af13&quot;, &quot;af22&quot; and &quot;af41&quot;. In each class, the lower priority number takes precedence over the higher priority number.</dd> 
<dt><b>cs</b><i>n</i></dt> 
<dd>Selects one of the eight <i>Class Selector</i> PHBs. <i>n</i> is a number between 0 through 7. The class selectors have been defined to be compatible to the <i>Precedence</i> field in the IPv4 header as defined in <i>RFC 791</i>. Please note that &quot;cs0&quot; is synonymous to &quot;be&quot;.</dd>
</dl> <p>The old definition of the same bits in the IPv4 header was as <i>Type of</i> <i>Service</i> (ToS) field, specified in <i>RFC 1349</i>. It defined four possible values which have appropriate aliases. Please note that this use of the bits is <b>deprecated</b> and the meaning is limited to IPv4!</p>
<dl> 
<dt><b>lowdelay</b></dt> 
<dd>Minimize delay</dd> 
<dt><b>throughput</b></dt> 
<dd>Maximize throughput</dd> 
<dt><b>reliability</b></dt> 
<dd>Maximize reliability</dd> 
<dt><b>mincost</b></dt> 
<dd>Minimize monetary cost</dd>
</dl> <p>Alternatively, you can also specify the byte manually. You can use either a decimal number (0-255), a hexadecimal number (0x00-0xff) or an octal number (00-0377) using the usual &quot;0x&quot; and &quot;0&quot; prefixes for hexadecimal and octal respectively.</p>
<p>The printed lines will contain information about the QoS field of received packets if either a non-standard QoS setting was used on outgoing packets or if the QoS byte of incoming packets is not zero. In other words, the QoS information is omitted if both, the outgoing and the incoming QoS bytes are zero. The received byte is always interpreted as <i>Differentiated Services Code Point</i> (DSCP) and <i>Explicit Congestion Notification</i> (ECN), even if the deprecated <i>Type of Service</i> (ToS) aliases were used to specify the bits of outgoing packets.</p> <dl> 
<dt><b>-m</b> <i>mark</i></dt> 
<dd><i>Linux only</i> Sets the <i>mark</i> (an integer number) on outgoing packets. This can be used by <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) and other networking infrastructure for filtering and routing.</dd> 
<dt><b>-u</b>|<b>-U</b></dt> 
<dd><i>noping only</i> <b>-u</b> forces UTF-8 output, <b>-U</b> disables UTF-8 output. If neither is given, the codeset is automatically determined from the locale.</dd> 
<dt><b>-g</b> <b>none</b>|<b>prettyping</b>|<b>boxplot</b>|<b>histogram</b></dt> 
<dd><i>noping only</i> Selects the graph to display.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Do not show a graph.</dd> 
<dt><b>prettyping</b></dt> 
<dd>Show a graph with time on the x-axis, the y-axis shows the round-trip time. This is the default graph. <p>If your terminal supports unicode and colors, they are used to improve the precision of the data shown: a green box is drawn for round-trip times up to one third of the configured timeout, the height representing the RTT. Longer RTTs will start to fill the box yellow (with a green background) and then red (with a yellow background). Lost packages are drawn as a bold red explamation mark.</p> </dd> 
<dt><b>boxplot</b></dt> 
<dd>Show a <i>box plot</i> where the x-axis, i.e. the width of the window, is the round-trip time. The entire width of the window it the ping interval, set with the <b>-i</b> option. <p>The box is sized so it contains 50% of the replies. The vertical line shows the median. The whiskers are sized to contain 95% of the replies -- 2.5% below the whiskers and 2.5% above.</p>  <pre>  |----------[#####|##########]--------------------------------------------|
  ^          ^     ^          ^                                            ^
 2.5%       25%   50%        75%                                         97.5%
    </pre> </dd> 
<dt><b>histogram</b></dt> 
<dd>Show a <i>histrogram</i> of the round-trip times. The width of the window is taken as round-trip time from 0ms on the left to the <i>interval</i> (the <b>-i</b> option, default 1000ms) on the right. <p>The height of the graph is scaled so that the most-used buckets vertically fills the line. The buckets are colored green up to and including the 80th percentile, yellow up to and including the 95th percentile and red for the remainder.</p> </dd>
</dl> 
<dl> 
<dt><b>-H</b> <i>height</i></dt> 
<dd>Sets the height of the boxs containing each graph. The &lt;height&gt; must be a number between 1 and 5. The default is <b>5</b> lines, which shows the maximum amount of information. Reducing the size will remove the textual information and will eventually remove the box drawn around the graph - showing only the graph when set to <b>1</b> line.</dd> 
<dt><b>-b</b></dt> 
<dd>Audible bell. Print a ASCII BEL character (\a or 0x07) when a packet is received before the timeout occurs. This can be useful in order to monitory hosts' connectivity without looking physically at the console, for example to trace network cables (start audible beep, disconnect cable N: if beep stops, the cable was in use) or to tell when a host returns from a reboot. <p>This relies on the terminal bell to be functional. To enable the terminal bell, use the following instructions.</p> </dd>
</dl> <ul> <li>the visual bell is disabled in your terminal emulator, with the +vb commandline flag or the following in your .Xresources:  <pre> XTerm*visualBell: false
    </pre> </li> <li>the PC speaker module is loaded in your kernel:  <pre> modprobe pcspkr
    </pre> </li> <li>X11 has the terminal bell enabled:  <pre> xset b on; xset b 100
    </pre> </li> <li>and finally, if you are using PulseAudio, that the module-x11-bell module is loaded with a pre-loaded sample defined in your pulseaudio configuration:  <pre> load-sample-lazy x11-bell /usr/share/sounds/freedesktop/stereo/complete.oga
 load-module module-x11-bell sample=x11-bell
    </pre> </li>
</ul> 
<dl> 
<dt><b>-P</b> <i>percent</i></dt> 
<dd>Configures the latency percentile to report. <i>percent</i> must be a number between zero and 100, exclusively in both cases. In general, defaults to <b>95</b>. If <b>-c</b> is given and a number less than 20, this would be the same as the maximum. In this case the default is chosen so that it excludes the maximum, e.g. if <b>-c 5</b> is given, the default is <i>80</i>. The calculated percentile is based on the last 900 packets (15 minutes with the default interval).</dd> 
<dt><b>-Z</b> <i>percent</i></dt> 
<dd>If any hosts have a drop rate higher than <i>percent</i>, where <i>percent</i> is a number between zero and 100 inclusively, exit with a non-zero exit status. Since it is not possible to have a higher drop rate than 100%, passing this limit will effectively disable the feature (the default). Setting the option to zero means that the exit status will only be zero if <i>all</i> replies for <i>all</i> hosts have been received. <p>The exit status will indicate the number of hosts with more than <i>percent</i> packets lost, up to a number of 255 failing hosts.</p> </dd>
</dl> <h2>COLORS</h2>
<p>If supported by the terminal, <i>noping</i> will highlight the round-trip times (RTT) using the colors green, yellow and red. Green signals RTTs that are in the &quot;expected&quot; range, yellow marks moderately unusual times and times that differ a lot from the expected value are printed in red.</p>
<p>The information used to categorize round-trip times is the <i>percentile</i>. RTTs in the 80th percentile are considered to be &quot;normal&quot; and are printed in green. RTTs within the 95th percentile are considered &quot;moderately unusual&quot; and are printed in yellow. RTTs above that are considered to be &quot;unusual&quot; and are printed in red.</p> <h2>INTERACTIVE KEYBOARD CONTROLS</h2>
<p>When running <i>noping</i>, the type of graph being displayed can be changed by using the <b>g</b> key. The height of the graph boxes can also be increased and decreased with <b>+</b> and <b>-</b> keys. A new host can be added at any time with the <b>a</b> key.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), &lt;http://fping.org/&gt;, <b>liboping</b>(3)</p> <h2>LICENSE</h2>
<p><i>oping</i> and <i>noping</i> are licensed under the GPL 2. No other version of the license is applicable.</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
