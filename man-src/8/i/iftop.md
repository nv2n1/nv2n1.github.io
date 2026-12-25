---
title: "iftop(8)"
name: "iftop"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iftop/"
description: "iftop – display bandwidth usage on an interface by host"
---

<p>iftop – display bandwidth usage on an interface by host</p>
 <h2>SYNOPSIS</h2>
<pre><code>iftop -h | [-nNpblBP] [-i
    interface] [-f filter code] [-F
    net/mask] [-G net6/mask6]</code></pre><h2>DESCRIPTION</h2>
<p><b>iftop</b> listens to network traffic on a named <i>interface</i>, or on the first interface it can find which looks like an external interface if none is specified, and displays a table of current bandwidth usage by pairs of hosts. <b>iftop</b> must be run with sufficient permissions to monitor all network traffic on the <i>interface</i>; see <b>pcap</b>(3) for more information, but on most systems this means that it must be run as root.</p>
<p>By default, <b>iftop</b> will look up the hostnames associated with addresses it finds in packets. This can cause substantial traffic of itself, and may result in a confusing display. You may wish to suppress display of DNS traffic by using filter code such as <b>not port domain</b>, or switch it off entirely, by using the <b>-n</b> option or by pressing <b>r</b> when the program is running.</p>
<p>By default, <b>iftop</b> counts all IP packets that pass through the filter, and the direction of the packet is determined according to the direction the packet is moving across the interface. Using the <b>-F</b> option it is possible to get <b>iftop</b> to show packets entering and leaving a given network. For example, <b>iftop -F 10.0.0.0/255.0.0.0</b> will analyse packets flowing in and out of the 10.* network.</p>
<p>Some other filter ideas:</p>
<dl> 
<dt><b>not ether host ff:ff:ff:ff:ff:ff</b></dt> 
<dd>Ignore ethernet broadcast packets.</dd> 
<dt><b>port http and not host </b><i>webcache.example.com</i></dt> 
<dd>Count web traffic only, unless it is being directed through a local web cache.</dd> 
<dt><b>icmp</b></dt> 
<dd>How much bandwidth are users wasting trying to figure out why the network is slow?  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a summary of usage.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't do hostname lookups.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not resolve port number to service names</dd> 
<dt><b>-p</b></dt> 
<dd>Run in promiscuous mode, so that traffic which does not pass directly through the specified interface is also counted.</dd> 
<dt><b>-P</b></dt> 
<dd>Turn on port display.</dd> 
<dt><b>-l</b></dt> 
<dd>Display and count datagrams addressed to or from link-local IPv6 addresses. The default is not to display that address category.</dd> 
<dt><b>-b</b></dt> 
<dd>Don't display bar graphs of traffic.</dd> 
<dt><b>-m</b> <i>limit</i></dt> 
<dd>Set the upper limit for the bandwidth scale. Specified as a number with a 'K', 'M' or 'G' suffix.</dd> 
<dt><b>-B</b></dt> 
<dd>Display bandwidth rates in bytes/sec rather than bits/sec.</dd> 
<dt><b>-i</b> <i>interface</i></dt> 
<dd>Listen to packets on <i>interface</i>.</dd> 
<dt><b>-f</b> <i>filter code</i></dt> 
<dd>Use <i>filter code</i> to select the packets to count. Only IP packets are ever counted, so the specified code is evaluated as <b>(</b><i>filter code</i><b>) and ip</b>.</dd> 
<dt><b>-F</b> <i>net</i>/<i>mask</i></dt> 
<dd>Specifies an IPv4 network for traffic analysis. If specified, iftop will only include packets flowing in to or out of the given network, and packet direction is determined relative to the network boundary, rather than to the interface. You may specify <i>mask</i> as a dotted quad, such as /255.255.255.0, or as a single number specifying the number of bits set in the netmask, such as /24.</dd> 
<dt><b>-G</b> <i>net6</i>/<i>mask6</i></dt> 
<dd>Specifies an IPv6 network for traffic analysis. The value of <i>mask6</i> can be given as a prefix length or as a numerical address string for more compound bitmasking.</dd> 
<dt><b>-c</b> <i>config file</i></dt> 
<dd>Specifies an alternate config file. If not specified, iftop will use <b>~/.iftoprc</b> if it exists. See below for a description of config files</dd> 
<dt><b>-t</b> <i>text output mode</i></dt> 
<dd>Use text interface without ncurses and print the output to STDOUT.   </dd>
</dl> <h2>DISPLAY</h2>
<p>When running, <b>iftop</b> uses the whole screen to display network usage. At the top of the display is a logarithmic scale for the bar graph which gives a visual indication of traffic.</p>
<p>The main part of the display lists, for each pair of hosts, the rate at which data has been sent and received over the preceding 2, 10 and 40 second intervals. The direction of data flow is indicated by arrows, &lt;= and =&gt;. For instance,</p>
<pre>foo.example.com  =&gt;  bar.example.com      1Kb  500b   100b
                 &lt;=                       2Mb    2Mb    2Mb
</pre><p>shows, on the first line, traffic from <b>foo.example.com</b> to <b>bar.example.com</b>; in the preceding 2 seconds, this averaged 1Kbit/s, around half that amount over the preceding 10s, and a fifth of that over the whole of the last 40s. During each of those intervals, the data sent in the other direction was about 2Mbit/s. On the actual display, part of each line is inverted to give a visual indication of the 10s average of traffic. You might expect to see something like this where host <b>foo</b> is making repeated HTTP requests to <b>bar</b>, which is sending data back which saturates a 2Mbit/s link.</p><p>By default, the pairs of hosts responsible for the most traffic (10 second average) are displayed at the top of the list.</p>
<p>At the bottom of the display, various totals are shown, including peak traffic over the last 40s, total traffic transferred (after filtering), and total transfer rates averaged over 2s, 10s and 40s.</p>
 <h2>SOURCE / DEST AGGREGATION</h2>
<p>By pressing <b>s</b> or <b>d</b> while <b>iftop</b> is running, all traffic for each source or destination will be aggregated together. This is most useful when <b>iftop</b> is run in promiscuous mode, or is run on a gateway machine.</p>
 <h2>PORT DISPLAY</h2>
<p><b>S</b> or <b>D</b> toggle the display of source and destination ports respectively. <b>p</b> will toggle port display on/off.</p>
 <h2>DISPLAY TYPE</h2>
<p><b>t</b> cycles through the four line display modes; the default 2-line display, with sent and received traffic on separate lines, and 3 1-line displays, with sent, received, or total traffic shown.</p>
 <h2>DISPLAY ORDER</h2>
<p>By default, the display is ordered according to the 10s average (2nd column). By pressing <b>1</b>, <b>2</b> or <b>3</b> it is possible to sort by the 1st, 2nd or 3rd column. By pressing <b>&lt;</b> or <b>&gt;</b> the display will be sorted by source or destination hostname respectively.</p>
 <h2>DISPLAY FILTERING</h2>
<p><b>l</b> allows you to enter a POSIX extended regular expression that will be used to filter hostnames shown in the display. This is a good way to quickly limit what is shown on the display. Note that this happens at a much later stage than filter code, and does not affect what is actually captured. Display filters DO NOT affect the totals at the bottom of the screen.</p>
 <h2>PAUSE DISPLAY / FREEZE ORDER</h2>
<p><b>P</b> will pause the current display.</p>
<p><b>o</b> will freeze the current screen order. This has the side effect that traffic between hosts not shown on the screen at the time will not be shown at all, although it will be included in the totals at the bottom of the screen.</p>
 <h2>SCROLL DISPLAY</h2>
<p><b>j</b> and <b>k</b> will scroll the display of hosts. This feature is most useful when the display order is frozen (see above).</p>
 <h2>FILTER CODE</h2>
<p><b>f</b> allows you to edit the filter code whilst iftop running. This can lead to some unexpected behaviour.</p>
 <h2>CONFIG FILE</h2>
<p>iftop can read its configuration from a config file. If the <b>-c</b> option is not specified, iftop will attempt to read its configuration from <b>~/.iftoprc</b>, if it exists. Any command line options specified will override settings in the config file.</p>
<p>The config file consists of one configuration directive per line. Each directive is a name value pair, for example:</p>
<pre>interface: eth0
</pre><p>sets the network interface. The following config directives are supported:</p>
<dl> 
<dt><b>interface:</b> <i>if</i></dt> 
<dd>Sets the network interface to <i>if</i>.</dd> 
<dt><b>dns-resolution:</b> <i>(yes|no)</i></dt> 
<dd>Controls reverse lookup of IP addresses.</dd> 
<dt><b>port-resolution:</b> <i>(yes|no)</i></dt> 
<dd>Controls conversion of port numbers to service names.</dd> 
<dt><b>filter-code:</b> <i>bpf</i></dt> 
<dd>Sets the filter code to <i>bpf</i>.</dd> 
<dt><b>show-bars:</b> <i>(yes|no)</i></dt> 
<dd>Controls display of bar graphs.</dd> 
<dt><b>promiscuous:</b> <i>(yes|no)</i></dt> 
<dd>Puts the interface into promiscuous mode.</dd> 
<dt><b>port-display:</b> <i>(off|source-only|destination-only|on)</i></dt> 
<dd>Controls display of port numbers.</dd> 
<dt><b>link-local:</b> <i>(yes|no)</i></dt> 
<dd>Determines displaying of link-local IPv6 addresses.</dd> 
<dt><b>hide-source:</b> <i>(yes|no)</i></dt> 
<dd>Hides source host names.</dd> 
<dt><b>hide-destination:</b> <i>(yes|no)</i></dt> 
<dd>Hides destination host names.</dd> 
<dt><b>use-bytes:</b> <i>(yes|no)</i></dt> 
<dd>Use bytes for bandwidth display, rather than bits.</dd> 
<dt><b>sort:</b> <i>(2s|10s|40s|source|destination)</i></dt> 
<dd>Sets which column is used to sort the display.</dd> 
<dt><b>line-display:</b> <i>(two-line|one-line-both|one-line-sent|one-line-received)</i></dt> 
<dd>Controls the appearance of each item in the display.</dd> 
<dt><b>show-totals:</b> <i>(yes|no)</i></dt> 
<dd>Shows cumulative total for each item.</dd> 
<dt><b>log-scale:</b> <i>(yes|no)</i></dt> 
<dd>Use a logarithmic scale for bar graphs.</dd> 
<dt><b>max-bandwidth:</b> <i>bw</i></dt> 
<dd>Fixes the maximum for the bar graph scale to <i>bw</i>, e.g. &quot;10M&quot;. Note that the value has to always be in bits, regardless if the option to display in bytes has been chosen.</dd> 
<dt><b>net-filter:</b> <i>net/mask</i></dt> 
<dd>Defines an IP network boundary for determining packet direction.</dd> 
<dt><b>net-filter6:</b> <i>net6/mask6</i></dt> 
<dd>Defines an IPv6 network boundary for determining packet direction.</dd> 
<dt><b>screen-filter:</b> <i>regexp</i></dt> 
<dd>Sets a regular expression to filter screen output.  </dd>
</dl> <h2>QUIRKS (aka they're features, not bugs)</h2>
<p>There are some circumstances in which iftop may not do what you expect. In most cases what it is doing is logical, and we believe it is correct behaviour, although I'm happy to hear reasoned arguments for alternative behaviour.</p>
<p><b>Totals don't add up</b></p>
<p>There are several reasons why the totals may not appear to add up. The most obvious is having a screen filter in effect, or screen ordering frozen. In this case some captured information is not being shown to you, but is included in the totals.</p>
<p>A more subtle explanation comes about when running in promiscuous mode without specifying a <b>-F</b> option. In this case there is no easy way to assign the direction of traffic between two third parties. For the purposes of the main display this is done in an arbitrary fashion (by ordering of IP addresses), but for the sake of totals all traffic between other hosts is accounted as incoming, because that's what it is from the point of view of your interface. The <b>-F</b> option allows you to specify an arbitrary network boundary, and to show traffic flowing across it.</p>
<p><b>Peak totals don't add up</b></p>
<p>Again, this is a feature. The peak sent and peak received didn't necessarily happen at the same time. The peak total is the maximum of sent plus received in each captured time division.</p>
<p><b>Changing the filter code doesn't seem to work</b></p>
<p>Give it time. Changing the filter code affects what is captured from the time that you entered it, but most of what is on the display is based on some fraction of the last 40s window of capturing. After changing the filter there may be entries on the display that are disallowed by the current filter for up to 40s. DISPLAY FILTERING has immediate effect and does not affect what is captured.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>~/.iftoprc</b></dt> 
<dd>Configuration file for iftop.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8), <b>pcap</b>(3), <b>driftnet</b>(1).</p>
 <h2>AUTHOR</h2>
<p>Paul Warren &lt;pdw@ex-parrot.com&gt;</p>
 <h2>VERSION</h2>
<p>$Id: iftop.8,v 1.31 2014/01/05 17:22:39 pdw Exp $</p>
 <h2>COPYING</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
