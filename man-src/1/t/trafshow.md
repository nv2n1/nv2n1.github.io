---

title: "trafshow(1)"
name: "trafshow"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trafshow/"
description: "trafshow – full screen show network traffic"
---

<p>trafshow – full screen show network traffic</p> <h2>SYNOPSIS</h2>
<pre><code>trafshow [-vpnb] [-a len] [-c conf] [-i name] [-s str] [-u port] [-R refresh] [-P purge] [-F file | expr]</code></pre><h2>DESCRIPTION</h2>
<p><b>TrafShow</b> is a simple interactive program that gather the <b>network traffic</b> from all libpcap-capable interfaces to accumulate it in memory cache, and then separately display it on appropriated curses window in line-narrowed manner as a list of network flows sorted by throughput. Display updates occurs nearly in real time, asynchronously from the data collecting. It look like a <b>live show</b> of traffic flows. Any kind of network traffic are mixed together in the one live-show screen, an Ethernet, IP, etc. <br/> <b>Hint</b>: Please press `<b>H</b>' key inside a show to get brief help!</p>
<p>The IP traffic can be <b>aggregated</b> by netmask prefix bits and service ports to reorganize a heap of trivial flows into the treelike hierarchies suitable for human perception. The user can glance over the list of resulting flows and select at their to browse detail. So you can deepen into the traffic inheritance hierarchy and inspect the packets of each trivial flow in variety of presentations: raw-hex, ascii, time-stamp. <br/> The program make aggregation automatically when number of flows will exceed some reasonable amount. Just a few seconds after launch may be required for adaptation to your volume of traffic. Use <b>-a</b> <i>len</i> option (see below) to overwrite the default behaviour.</p>
<p><b>TrafShow</b> also listens on UDP port (9995 by default) for diverse feeders of <b>Cisco</b> <b>Netflow</b> and then separately display the collected data in the same manner as described above. The following versions of Netflow are currently supported: V1, V5, V7. Use <b>-u</b> <i>port</i> option (see below) to overwrite the default behaviour.</p>
<p>This program may be found wonderful at lest to locate suspicious traffic on the net very quickly on demand, or to evaluate real time traffic bandwidth utilization, in a simplest and convenient environment. But it is not intended for collecting and analysis of the network traffic for a long period of time, nor for billing!</p>
<p>The program pretend to be IPv6 compatible and ready to using, but it is not tested enough. You can define INET6 to do so.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print detailed version information and exit.</dd> 
<dt><b>-p</b></dt> 
<dd>Do not put interface(s) into promiscuous mode.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not convert numeric values to names (host addresses, port numbers, etc.). The mode can be toggled On/Off during a show by pressing the `<b>N</b>' key.</dd> 
<dt><b>-b</b></dt> 
<dd>To place a backflow entries near to the main streams in the sorted list of traffic flows. <br/> <b>Note</b>: this mode can raise the system load dangerously high because it take a lot of CPU cycles!</dd> 
<dt><b>-a</b> <i>len</i></dt> 
<dd>To aggregate traffic flows using IP netmask prefix <i>len</i>. This option also turn on service ports aggregation. The <i>len</i> expected as number of <b>bits</b> in the network portion of IP addresses (like CIDR). The aggragation <i>len</i> can be changed during a show by pressing the `<b>A</b>' key, and turned Off by empty string. <br/> <b>Hint</b>: Please use <i>0</i> to reduce output just for network services.</dd> 
<dt><b>-c</b> <i>conf</i></dt> 
<dd>Use alternate color <i>config file</i> instead of default <i>/etc/trafshow</i>.</dd> 
<dt><b>-i</b> <i>name</i></dt> 
<dd>Listen on the specified network interface <i>name</i>. If unspecified, <b>TrafShow</b> collect data from <i>all</i> network interfaces, configured <b>UP</b> in the system. In the last case the system must supply enough number of packet capture devices (like /dev/bpf#).</dd> 
<dt><b>-s</b> <i>str</i></dt> 
<dd>To search and follow for list <b>item</b> matched by <i>string</i>, moving the cursor bar. The found <b>item</b> try to stay highlighted. The mode can be turned Off by `<b>Ctrl</b>-<b>/</b>' key press or [re]entered again by `<b>/</b>' key directly in the live show.</dd> 
<dt><b>-u</b> <i>port</i></dt> 
<dd>Listen on the specified UDP <i>port</i> number for the <b>Cisco Netflow</b> feed. The default port number is <i>9995</i>. <br/> <b>Hint</b>: Please use <i>0</i> to disable this functionality.</dd> 
<dt><b>-R</b> <i>refresh</i></dt> 
<dd>Set the <b>refresh period</b> of data show to <i>seconds</i>, <i>2</i> seconds by default. This option can be changed during a show by pressing the `<b>R</b>' key.</dd> 
<dt><b>-P</b> <i>purge</i></dt> 
<dd>Set the expired data <b>purge period</b> to <i>seconds</i>, <i>10</i> seconds by default. This option can be changed during a show by pressing the `<b>P</b>' key.</dd> 
<dt><b>-F</b> <i>file</i></dt> 
<dd>Use <i>file</i> as input for the <b>filter expression</b>.</dd> 
<dt><i>expr</i></dt> 
<dd>Select which packets will be displayed. If no <i>expression</i> is given, all packets on the net will be displayed. Otherwise, only packets for which <i>expression</i> is `true' will be displayed. <br/> The <b>filter expression</b> can be changed during a show by pressing the `<b>F</b>' key, and turned Off by empty string. <br/> Please see <b>tcpdump</b>(1) man page for syntax of <b>filter expression</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/trafshow</i></dt> 
<dd>The default colors configuration file if any.</dd> 
<dt><i>$HOME/.trafshow</i></dt> 
<dd>The personal file with the user defined colors.</dd>
</dl> <h2>COLORS</h2>
<p>If <b>TrafShow</b> has been compiled with modern curses libraries such as <b>Slang</b> or <b>Ncurses</b> it been able to show colored traffic on the color-capable terminal. Hopefully, no special actions required to install them because your system has it by default (leastwise last years).</p>
<p>The syntax of <b>TrafShow</b> color configuration file as follow:</p>
<dl> 
<dt><i>default</i> <i>fcolor</i><b>:</b><i>bcolor</i></dt> 
<dd>Set the default screen background color-pair</dd> 
<dt><i>port</i>[<b>/</b><i>proto</i>] <i>fcolor</i><b>:</b><i>bcolor</i></dt> 
<dd>Set color pattern by service port</dd> 
<dt>[<i>proto</i>] <i>src</i>[<b>/</b><i>mask</i>][<b>,</b><i>port</i>] <i>dst</i>[<b>/</b><i>mask</i>][<b>,</b><i>port</i>] <i>fcolor</i><b>:</b><i>bcolor</i></dt> 
<dd>Set color pattern by pair of source and destination addresses</dd>
</dl>
<p>The tokens <i>*</i>, <i>any</i>, or <i>all</i> matchs <b>ANY</b> in the pattern. Where <i>fcolor</i> is foreground color and <i>bcolor</i> is background color. <br/> The fcolor and bcolor may be one of the following:</p>
<dl> 
<dt><i>black red green yellow blue magenta cyan white</i></dt> 
<dd>It posible to indicate color as number from 0 to 7.</dd>
</dl>
<p>The upper-case <i>F</i>color mean <b>bright on</b>. The upper-case <i>B</i>color mean <b>blink on</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-pcap/">pcap</a>(3), tcpdump(1), bpf(4)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Van Jacobson &lt;van(at)helios.ee.lbl.gov&gt; and Steven McCanne &lt;mccanne(at)helios.ee.lbl.gov&gt;, all of Lawrence Berkeley Laboratory, University of California, Berkeley. Special thank to Jun-ichiro itojun Hagino &lt;itojun(at)iijlab.net&gt; for IPv6 patches.</p> <h2>AUTHOR</h2>
<p>Vladimir Vorobyev &lt;bob(at)turbo.nsk.su&gt;.</p> <h2>BUGS</h2>
<p>Depending of traffic volume, <b>TrafShow</b> can take a lot of CPU cycles and memory. <br/> It is impossible to use packet matching <b>expressions</b> in the NetFlow mode.</p>
