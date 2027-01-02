---
title: "horst(8)"
name: "horst"
section: "8"
letter: "h"
url: "/docs/linux/man/8-horst/"
description: "horst – Highly Optimized Radio Scanning Tool"
---

<p>horst – Highly Optimized Radio Scanning Tool</p> <h2>SYNOPSIS</h2>
<pre><code>horst [-v] [-h] [-q] [-D] [-a] [-c file] [-C channel] [-i interface] [-t sec] [-V view] [-d ms] [-b bytes] [-M file] [-s] [-u] [-N] [-n IP] [-p port] [-o file] [-X name] [-x command] [-e mac] [-f pkt_name] [-m mode] [-B BSSID]</code></pre><h2>DESCRIPTION</h2>
<p><b>horst</b> is a small, lightweight IEEE802.11 wireless LAN analyzer with a text interface. Its basic function is similar to tcpdump, Wireshark or Kismet, but it's much smaller and shows different, aggregated information which is not easily available from other tools. It is mainly targeted at debugging wireless LANs with a focus on ad-hoc (IBSS) mode in larger mesh networks. It can be useful to get a quick overview of what's going on on all wireless LAN channels and to identify problems.</p>
<dl> 
<dt>•</dt> 
<dd>Shows signal values per station.</dd> 
<dt>•</dt> 
<dd>Calculates channel utilization (&quot;usage&quot;) by adding up the amount of time the packets actually occupy the medium.</dd> 
<dt>•</dt> 
<dd>&quot;Spectrum Analyzer&quot; shows signal levels and usage per channel.</dd> 
<dt>•</dt> 
<dd>Text-based &quot;graphical&quot; packet history, with signal, packet type and physical rate</dd> 
<dt>•</dt> 
<dd>Shows all stations per ESSID and the live TSF per node as it is counting.</dd> 
<dt>•</dt> 
<dd>Detects IBSS &quot;splits&quot; (same ESSID but different BSSID - this is a common driver problem).</dd> 
<dt>•</dt> 
<dd>Statistics of packets/bytes per physical rate and per packet type.</dd> 
<dt>•</dt> 
<dd>Has some support for mesh protocols (OLSR and batman).</dd> 
<dt>•</dt> 
<dd>Can filter specific packet types, source MAC addresses or BSSIDs.</dd> 
<dt>•</dt> 
<dd>Client/server support for monitoring on remote nodes.</dd> 
<dt>•</dt> 
<dd>Can be controlled via a named pipe.  </dd>
</dl>
<dl> 
<dt>See MONITOR MODE below for more information about the network interface setup.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Don't show user interface. This is only useful in conjunction when running in server mode (-C) or writing to a file (-o).</dd> 
<dt><b>-D</b></dt> 
<dd>Show lot's of debugging output, including a full package dump. Only available when compiled with DEBUG=1.</dd> 
<dt><b>-a</b></dt> 
<dd>Always add virtual monitor interface. Don't try to set existing interface to monitor mode.</dd> 
<dt><b>-c </b><i>configfile</i></dt> 
<dd>Use configfile instead of the default &quot;/etc/horst.conf&quot;.</dd> 
<dt><b>-C </b><i>channel</i></dt> 
<dd>Set inital channel (number not frequency).</dd> 
<dt><b>-i </b><i>intf</i></dt> 
<dd>Operate on the given network interface instead of the default &quot;wlan0&quot;.</dd> 
<dt><b>-t </b><i>sec</i></dt> 
<dd>Timeout (remove) nodes after not receiving packets from them for this time in seconds (default: 60 sec).</dd> 
<dt><b>-V </b><i>view</i></dt> 
<dd>Display 'view'. Valid view names are &quot;history&quot;, &quot;hist&quot;, &quot;essid&quot;, &quot;statistics&quot;, &quot;stats&quot;, &quot;spectrum&quot;, &quot;spec&quot;.</dd> 
<dt><b>-d </b><i>ms</i></dt> 
<dd>Display update interval. The default value of 100ms can be increased to reduce CPU load caused by redrawing the screen.</dd> 
<dt><b>-b </b><i>bytes</i></dt> 
<dd>Receive buffer size. The receive buffer size can be set to tune memory consumption and reduce lost packets under load.</dd> 
<dt><b>-M </b><i>filename</i></dt> 
<dd>MAC address to host name mapping file. The file can either be a dhcp.leases file from dnsmasq or contain mappings in the form &quot;MAC&lt;space&gt;name&quot; (e.g.: &quot;00:01:02:03:04:05 test&quot;) line by line (default filename: /tmp/dhcp.leases).</dd> 
<dt><b>-s</b></dt> 
<dd>Show a poor mans &quot;spectrum analyzer&quot;. The same can be achieved by running <b>horst</b> as normal and pressing the button 's' (Spec); then 'c' (Chan) and 'a' (Automatically change channel).</dd> 
<dt><b>-u</b></dt> 
<dd>Upper channel limit for the automatic channel change.</dd> 
<dt><b>-N</b></dt> 
<dd>Allow client connections. Server mode. Only one client connection is supported at the moment (default: off).</dd> 
<dt><b>-n </b><i>IP</i></dt> 
<dd>Connect to a <b>horst</b> instance running in server-mode at the specified IP address.</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Use the specified port (default: 4444) for client/server connections.</dd> 
<dt><b>-o </b><i>filename</i></dt> 
<dd>Write a information about each received packet into file. Note that you can send to STDOUT by using <b>-o /dev/stdout</b>. See OUTPUT FILE FORMAT below.</dd> 
<dt><b>-X</b></dt> 
<dd>Accept control commands on a named pipe (default /tmp/horst).</dd> 
<dt><b>-X </b><i>name</i></dt> 
<dd>Accept control commands on a named pipe with given name or set pipe name used with -x.</dd> 
<dt><b>-x </b><i>command</i></dt> 
<dd>Send control command to another <b>horst</b> process who was started with -X and then exit. Multiple commands can be concatenated with ';'. Currently implemented commands are:</dd>
</dl> <dl> 
<dt>pause</dt> 
<dd>Pause <b>horst</b> processing</dd> 
<dt>resume</dt> 
<dd>Resume <b>horst</b> processing</dd> 
<dt>reset</dt> 
<dd>Reset all history, statistics and views</dd> 
<dt>channel=X</dt> 
<dd>Set channel channel number</dd> 
<dt>channel_scan=X</dt> 
<dd>Automatically change channels (1 or 0)</dd> 
<dt>channel_dwell=X</dt> 
<dd>Set channel dwell time when automatically changing channel (ms)</dd> 
<dt>channel_upper=X</dt> 
<dd>Set max channel when automatically changing channel</dd> 
<dt>outfile=X</dt> 
<dd>Write to outfile named X. If the file is already open, it is cleared and re-openend. If filename is not specified (&quot;outfile=&quot;) any existing file is closed and no file is written.</dd>
</dl> 
<dl> 
<dt><b>-e </b><i>MAC</i></dt> 
<dd>Filter all MAC addresses except these, to show only packets originating from the specified MAC addresses. This option can be specified multiple times.</dd> 
<dt><b>-f </b><i>pkt_type</i></dt> 
<dd>Filter all packets except these. This option can be specified multiple times. For valid packet names see NAMES AND ABBREVIATIONS below.</dd> 
<dt><b>-m </b><i>(AP|STA|ADH|PRB|WDS|UNKNOWN)</i></dt> 
<dd>Only show/include packets and nodes of this mode. Note that the mode is infered by the information of packets we received and it may take some time until a node is properly classified. This option can be specified multiple times.</dd> 
<dt><b>-B </b><i>BSSID</i></dt> 
<dd>Only show/include packets which belong to the given BSSID.   </dd>
</dl> <h2>TEXT USER INTERFACE</h2>
<p>The ncurses-based text interface tries to display a lot of information, so it may look confusing at first. Below we describe the different screens and options.</p>

<dl> 
<dt>Main screen</dt> 

</dl> <p>The initial (main) screen is split into three parts. The upper area shows a list of aggregated &quot;node&quot; information, the most useful information about each sender which was discovered, one per line:</p>
 
<dl> 
<dt><b>/</b></dt> 
<dd>&quot;Spinner&quot; to show activity</dd> 
<dt><b>Pk</b></dt> 
<dd>Percentage of this node's packets in relation to all received packets</dd> 
<dt><b>Re%</b></dt> 
<dd>Percentage of retried frames of all frames this node sent</dd> 
<dt><b>Cha</b></dt> 
<dd>Channel number</dd> 
<dt><b>Sig</b></dt> 
<dd>Signal value (RSSI) in dBm</dd> 
<dt><b>RAT</b></dt> 
<dd>Physical data rate</dd> 
<dt><b>TRANSMITTER</b></dt> 
<dd>MAC address of sender</dd> 
<dt><b>MODE</b></dt> 
<dd>Operating Mode (AP, AHD, PRB, STA, WDS), see &quot;NAMES AND ABBREVIATIONS&quot;</dd> 
<dt><b>ENCR</b></dt> 
<dd>Encryption (WPA1, WPA2, WEP)</dd> 
<dt><b>ESSID</b></dt> 
<dd>ESSID</dd> 
<dt><b>INFO</b></dt> 
<dd>Additional info like &quot;BATMAN&quot;, IP address...  </dd>
</dl> <p>The lower area shows a scrolling list of packets as they come in:</p>
 
<dl> 
<dt><b>Cha</b></dt> 
<dd>Channel number</dd> 
<dt><b>Sig</b></dt> 
<dd>Signal value (RSSI) in dBm</dd> 
<dt><b>RAT</b></dt> 
<dd>Physical data rate</dd> 
<dt><b>TRANSMITTER</b></dt> 
<dd>MAC address of sender</dd> 
<dt><b>BSSID</b></dt> 
<dd>BSSID</dd> 
<dt><b>TYPE</b></dt> 
<dd>Packet type, see &quot;NAMES AND ABBREVIATIONS&quot;</dd> 
<dt><b>INFO</b></dt> 
<dd>Additional info like ESSID, TFS, IP address...  </dd>
</dl> <p>The lower right box shows bar graphs for:</p>
 
<dl> 
<dt><b>Signal</b></dt> 
<dd>of last received packet in green</dd> 
<dt><b>bps</b></dt> 
<dd>Bits per second of all received packets</dd> 
<dt><b>Usage</b></dt> 
<dd>Percentage of channel use  </dd>
</dl> <p>The lower edge is the menu and status bar, it shows which keys to press for other screens. The status shows &quot;&gt;&quot; when <b>horst</b> is running or &quot;=&quot; when it is paused, then &quot;F&quot; when any kind of filter is active, the Channel, the monitor interface in use and the time.</p>
 
<dl> 
<dt>Pause ('p' or &lt;space&gt;)</dt> 
<dd> <p>Can be used to pause/resume <b>horst</b>. When <b>horst</b> is paused it will loose packets received in the mean time.</p>  </dd> 
<dt>Reset ('r')</dt> 
<dd> <p>Clears all history and aggregated statistical data.</p>  </dd> 
<dt>History ('h')</dt> 
<dd> <p>The history screen scrolls from right to left and shows a bar for each packet indicating the signal level. In the line below that, the packet type is indicated by one character (See NAMES AND ABBREVIATIONS below) and the rough physical data rate is indicated below that in blue.</p>  </dd> 
<dt>ESSID ('e')</dt> 
<dd> <p>The ESSID screen groups information by ESSID and shows the mode (AP, IBSS), the MAC address of the sender, the BSSID, the TSF, the beacon interval, the channel, the signal, a &quot;W&quot; when encrytoion is used and the IP address if known.</p>  </dd> 
<dt>Statistics ('a')</dt> 
<dd> <p>The statistics screen groups packets by physical rate and by packet type and shows other kinds of aggregated and statistical information based on packets.</p>  </dd> 
<dt>Spectrum Analyzer ('s')</dt> 
<dd> <p>The &quot;poor mans spectrum analyzer&quot; screen is only really useful when <b>horst</b> is started with the -s option or the &quot;Automatically change channel&quot; option is selected in the &quot;Chan&quot; settings, or the config option channel_scan is set.</p> <p>It shows the available channels horizontally and vertical bars for each channel:</p>  </dd>
<dd><b>Signal</b> in green</dd> 
 
<dd><b>Physical</b> rate in blue</dd> 
 
<dd><b>Channel</b> usage in orange/brown  </dd></dl> <p>By pressing the 'n' key, the display can be changed to show only the average signal level on each channel and the last 4 digits of the MAC address of the individual nodes at the level (height) they were received. This can give a quick graphical overview of the distance of nodes.</p>

<dl> 
<dt>Filters ('f')</dt> 
<dd> <p>This configuration dialog can be used to define the active filters.</p>  </dd> 
<dt>Channel Settings ('c')</dt> 
<dd> <p>This configuration dialog can be used to change the channel changing behaviour of <b>horst</b> or to change to a different channel manually.</p>  </dd> 
<dt>Sort ('o')</dt> 
<dd> <p>Only active in the main screen, can be used to sort the node list in the upper area by Signal, Time, BSSID or Channel.</p>   </dd>
</dl> <h2>NAMES AND ABBREVIATIONS</h2>
<dl> 
<dt>802.11 standard frames</dt> 
<dd>  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Management frames</b></td> </tr> <tr> <td style="border-right-style: solid;">a</td> <td style="border-right-style: solid;">ASOCRQ</td> <td>Association request</td> </tr> <tr> <td style="border-right-style: solid;">A</td> <td style="border-right-style: solid;">ASOCRP</td> <td>Associaion response</td> </tr> <tr> <td style="border-right-style: solid;">a</td> <td style="border-right-style: solid;">REASRQ</td> <td>Reassociation request</td> </tr> <tr> <td style="border-right-style: solid;">A</td> <td style="border-right-style: solid;">REASRP</td> <td>Reassociation response</td> </tr> <tr> <td style="border-right-style: solid;">p</td> <td style="border-right-style: solid;">PROBRQ</td> <td>Probe request</td> </tr> <tr> <td style="border-right-style: solid;">P</td> <td style="border-right-style: solid;">PROBRP</td> <td>Probe response</td> </tr> <tr> <td style="border-right-style: solid;">T</td> <td style="border-right-style: solid;">TIMING</td> <td>Timing Advertisement</td> </tr> <tr> <td style="border-right-style: solid;">B</td> <td style="border-right-style: solid;">BEACON</td> <td>Beacon</td> </tr> <tr> <td style="border-right-style: solid;">t</td> <td style="border-right-style: solid;">ATIM</td> <td>ATIM</td> </tr> <tr> <td style="border-right-style: solid;">D</td> <td style="border-right-style: solid;">DISASC</td> <td>Disassociation</td> </tr> <tr> <td style="border-right-style: solid;">u</td> <td style="border-right-style: solid;">AUTH</td> <td>Authentication</td> </tr> <tr> <td style="border-right-style: solid;">U</td> <td style="border-right-style: solid;">DEAUTH</td> <td>Deauthentication</td> </tr> <tr> <td style="border-right-style: solid;">C</td> <td style="border-right-style: solid;">ACTION</td> <td>Action</td> </tr> <tr> <td style="border-right-style: solid;">c</td> <td style="border-right-style: solid;">ACTNOA</td> <td>Action No Ack</td> </tr> </table>  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Control frames</b></td> </tr> <tr> <td style="border-right-style: solid;">w</td> <td style="border-right-style: solid;">CTWRAP</td> <td>Control Wrapper</td> </tr> <tr> <td style="border-right-style: solid;">b</td> <td style="border-right-style: solid;">BACKRQ</td> <td>Block Ack Request</td> </tr> <tr> <td style="border-right-style: solid;">B</td> <td style="border-right-style: solid;">BACK</td> <td>Block Ack</td> </tr> <tr> <td style="border-right-style: solid;">s</td> <td style="border-right-style: solid;">PSPOLL</td> <td>PS-Poll</td> </tr> <tr> <td style="border-right-style: solid;">R</td> <td style="border-right-style: solid;">RTS</td> <td>RTS</td> </tr> <tr> <td style="border-right-style: solid;">C</td> <td style="border-right-style: solid;">CTS</td> <td>CTS</td> </tr> <tr> <td style="border-right-style: solid;">K</td> <td style="border-right-style: solid;">ACK</td> <td>ACK</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">CFEND</td> <td>CF-End</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">CFENDK</td> <td>CF-End + CF-Ack</td> </tr> </table>  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Data frames</b></td> </tr> <tr> <td style="border-right-style: solid;">D</td> <td style="border-right-style: solid;">DATA</td> <td>Data</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">DCFACK</td> <td>Data + CF-Ack</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">DCFPLL</td> <td>Data + CF-Poll</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">DCFKPL</td> <td>Data + CF-Ack + CF-Poll</td> </tr> <tr> <td style="border-right-style: solid;">n</td> <td style="border-right-style: solid;">NULL</td> <td>Null (no data)</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">CFACK</td> <td>CF-Ack (no data)</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">CFPOLL</td> <td>CF-Poll (no data)</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">CFCKPL</td> <td>CF-Ack + CF-Poll (no data)</td> </tr> <tr> <td style="border-right-style: solid;">Q</td> <td style="border-right-style: solid;">QDATA</td> <td>QoS Data</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">QDCFCK</td> <td>QoS Data + CF-Ack</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">QDCFPL</td> <td>QoS Data + CF-Poll</td> </tr> <tr> <td style="border-right-style: solid;">F</td> <td style="border-right-style: solid;">QDCFKP</td> <td>QoS Data + CF-Ack + CF-Poll</td> </tr> <tr> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">QDNULL</td> <td>QoS Null (no data)</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">QCFPLL</td> <td>QoS CF-Poll (no data)</td> </tr> <tr> <td style="border-right-style: solid;">f</td> <td style="border-right-style: solid;">QCFKPL</td> <td>QoS CF-Ack + CF-Poll (no data)</td> </tr> <tr> <td style="border-right-style: solid;">*</td> <td style="border-right-style: solid;">BADFCS</td> <td>Bad frame checksum</td> </tr> </table>  </dd> 
<dt>Packet types</dt> 
<dd> <p>Similar to 802.11 frames above but higher level and as a bit field (types can overlap, e.g. DATA + IP) and including more information, like IP, ARP, BATMAN, OLSR...</p>  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Packet types</b></td> </tr> <tr> <td style="border-right-style: solid;">CTRL</td> <td style="border-right-style: solid;">0x000001</td> <td>WLAN Control frame</td> </tr> <tr> <td style="border-right-style: solid;">MGMT</td> <td style="border-right-style: solid;">0x000002</td> <td>WLAN Management frame</td> </tr> <tr> <td style="border-right-style: solid;">DATA</td> <td style="border-right-style: solid;">0x000004</td> <td>WLAN Data frame</td> </tr> <tr> <td style="border-right-style: solid;">BADFCS</td> <td style="border-right-style: solid;">0x000008</td> <td>WLAN frame checksum (FCS) bad</td> </tr> <tr> <td style="border-right-style: solid;">BEACON</td> <td style="border-right-style: solid;">0x000010</td> <td>WLAN beacon frame</td> </tr> <tr> <td style="border-right-style: solid;">PROBE</td> <td style="border-right-style: solid;">0x000020</td> <td>WLAN probe request or response</td> </tr> <tr> <td style="border-right-style: solid;">ASSOC</td> <td style="border-right-style: solid;">0x000040</td> <td>WLAN associaction request/response frame</td> </tr> <tr> <td style="border-right-style: solid;">AUTH</td> <td style="border-right-style: solid;">0x000080</td> <td>WLAN authentication frame</td> </tr> <tr> <td style="border-right-style: solid;">RTSCTS</td> <td style="border-right-style: solid;">0x000100</td> <td>WLAN RTS or CTS</td> </tr> <tr> <td style="border-right-style: solid;">ACK</td> <td style="border-right-style: solid;">0x000200</td> <td>WLAN ACK or BlockACK</td> </tr> <tr> <td style="border-right-style: solid;">NULL</td> <td style="border-right-style: solid;">0x000400</td> <td>WLAN NULL Data frame</td> </tr> <tr> <td style="border-right-style: solid;">QDATA</td> <td style="border-right-style: solid;">0x000800</td> <td>WLAN QoS Data frame (WME/WMM)</td> </tr> <tr> <td style="border-right-style: solid;">ARP</td> <td style="border-right-style: solid;">0x001000</td> <td>ARP packet</td> </tr> <tr> <td style="border-right-style: solid;">IP</td> <td style="border-right-style: solid;">0x002000</td> <td>IP packet</td> </tr> <tr> <td style="border-right-style: solid;">ICMP</td> <td style="border-right-style: solid;">0x004000</td> <td>IP ICMP packet</td> </tr> <tr> <td style="border-right-style: solid;">UDP</td> <td style="border-right-style: solid;">0x008000</td> <td>IP UDP</td> </tr> <tr> <td style="border-right-style: solid;">TCP</td> <td style="border-right-style: solid;">0x010000</td> <td>IP TCP</td> </tr> <tr> <td style="border-right-style: solid;">OLSR</td> <td style="border-right-style: solid;">0x020000</td> <td>OLSR protocol</td> </tr> <tr> <td style="border-right-style: solid;">BATMAN</td> <td style="border-right-style: solid;">0x040000</td> <td>BATMAND Layer3 or BATMAN-ADV Layer 2 frame</td> </tr> <tr> <td style="border-right-style: solid;">MESHZ</td> <td style="border-right-style: solid;">0x080000</td> <td>MeshCruzer protocol</td> </tr> </table>  </dd> 
<dt>Operating modes</dt> 
<dd> <p>Bit field of operating mode type which is infered from received packets. Modes may overlap, i.e. it is common to see STA and PRB at the same time.</p>  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Operating modes</b></td> </tr> <tr> <td style="border-right-style: solid;">AP</td> <td style="border-right-style: solid;">0x01</td> <td>Access Point (AP)</td> </tr> <tr> <td style="border-right-style: solid;">ADH</td> <td style="border-right-style: solid;">0x02</td> <td>Ad-hoc node</td> </tr> <tr> <td style="border-right-style: solid;">STA</td> <td style="border-right-style: solid;">0x04</td> <td>Station (AP client)</td> </tr> <tr> <td style="border-right-style: solid;">PRB</td> <td style="border-right-style: solid;">0x08</td> <td>Sent PROBE requests</td> </tr> <tr> <td style="border-right-style: solid;">WDS</td> <td style="border-right-style: solid;">0x10</td> <td>WDS or 4 Address frames</td> </tr> <tr> <td style="border-right-style: solid;">UNKNOWN</td> <td style="border-right-style: solid;">0x20</td> <td>Unknown e.g. RTS/CTS or ACK</td> </tr> </table>  </dd>
</dl> <h2>MONITOR MODE</h2>
<p>To capture and analyze 802.11 traffic, the interface needs to be in monitor mode. You can either setup the interface manually beforehand or let <b>horst</b> setup it automatically at startup. Usually, root privileges are required to modify an interface setup.</p>
<p><b>horst</b> should work with any wireleass LAN card and driver which supports monitor mode, with either &quot;prism2&quot; or &quot;radiotap&quot; headers. This includes most modern mac80211-based drivers.</p>
<p>If the interface is not in monitor mode at startup, <b>horst</b> first tries to put the interface in monitor mode. If it fails (for example when the interface is already in use), a new virtual monitor interface (horst0) is added and used instead. The virtual monitor interface is removed when <b>horst</b> exits. Note that changing the channel via a virtual monitor interface is not allowed by the wireless driver, so options -C and -s do not work when virtual monitor interface is used.</p>
<p>Examples of how to setup an interface manually:</p>

<dl> 
<dt>Using iw:</dt> 
<dd> <pre>iw wlan0 interface add mon0 type monitor
or
sudo iw wlan1 set type monitor
sudo iw wlan1 set channel 6
    </pre>  </dd> 
<dt>Using iwconfig:</dt> 
<dd> <pre>iwconfig wlan0 mode monitor
iwconfig wlan0 channel 1
ifconfig wlan0 up</pre>  </dd> 
<dt>Using madwifi:</dt> 
<dd>wlanconfig wlan0 create wlandev wifi0 wlanmode monitor  </dd> 
<dt>Using hostap:</dt> 
<dd> <pre>iwconfig wlan0 mode monitor
iwpriv wlan0 monitor_type 1</pre>  </dd>
</dl> <h2>NOTES</h2>
<p>Signal values and ranges may differ between wireless drivers and versions.</p>
 <h2>OUTPUT FILE FORMAT</h2>
<p>The format of the output file (-o flag) is a comma separated list of the following fields in the following order, one packet each line.</p>

<dl> 
<dt>timestamp</dt> 
<dd>Local time, including microseconds (e.g. 2015-05-16 15:05:44.338806 +0300)</dd> 
<dt>packet_type</dt> 
<dd>802.11 MAC packet type name as defined in the section &quot;NAMES AND ABBREVIATIONS&quot;.</dd> 
<dt>wlan_src</dt> 
<dd>Source MAC address</dd> 
<dt>wlan_dst</dt> 
<dd>Destination MAC address</dd> 
<dt>wlan_bssid</dt> 
<dd>BSSID</dd> 
<dt>pkt_types</dt> 
<dd>Higher level packet name as defined in section &quot;NAMES AND ABBREVIATIONS&quot;.</dd> 
<dt>phy_signal</dt> 
<dd>Signal strength in dBm</dd> 
<dt>wlan_len</dt> 
<dd>Packet length (MAC)</dd> 
<dt>phy_rate</dt> 
<dd>Physical data rate</dd> 
<dt>phy_freq</dt> 
<dd>Received while tuned to this frequency.</dd> 
<dt>wlan_tsf</dt> 
<dd>TFS timer value</dd> 
<dt>wlan_essid</dt> 
<dd>ESSID, network name</dd> 
<dt>wlan_mode</dt> 
<dd>Operating modes as defined in &quot;NAMES AND ABBREVIATIONS&quot;.</dd> 
<dt>wlan_channel</dt> 
<dd>Channel number</dd> 
<dt>wlan_wep</dt> 
<dd>Encryption in use</dd> 
<dt>wlan_wpa</dt> 
<dd>WPA1 Encryption in use</dd> 
<dt>wlan_rsn</dt> 
<dd>RSN (WPA2) Encryption in use</dd> 
<dt>ip_src</dt> 
<dd>IP source address (if available)</dd> 
<dt>ip_dst</dt> 
<dd>IP destionation address (if available)   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>horst.conf</b>(5), <b>tcpdump</b>(1), <b><a href="/docs/linux/man/1-wireshark/">wireshark</a></b>(1), <b><a href="/docs/linux/man/1-kismet/">kismet</a></b>(1), <b>README,</b> <b>http://br1.einfach.org/tech/horst</b></p>

 <h2>AUTHOR</h2>
<p><b>horst</b> was written by Bruno Randolf &lt;br1@einfach.org&gt;.</p>
<p>This manual page was written by Antoine Beaupré &lt;anarcat@debian.org&gt;, for the Debian project (and may be used by others).</p>
