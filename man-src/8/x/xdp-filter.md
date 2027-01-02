---
title: "xdp-filter(8)"
name: "xdp-filter"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xdp-filter/"
description: "xdp-filter – a simple XDP-powered packet filter"
---

<p>xdp-filter – a simple XDP-powered packet filter</p> <h2>SYNOPSIS</h2>
<p>XDP-filter is a packet filtering utility powered by XDP. It is deliberately simple and so does not have the same matching capabilities as, e.g., netfilter. Instead, thanks to XDP, it can achieve very high drop rates: tens of millions of packets per second on a single CPU core.</p><h3>Running xdp-filter</h3><p>The syntax for running xdp-filter is:</p><pre><code>xdp-filter COMMAND [options]
Where COMMAND can be one of:
       load        - load xdp-filter on an interface
       unload      - unload xdp-filter from an interface
       port        - add a port to the filter list
       ip          - add an IP address to the filter list
       ether       - add an Ethernet MAC address to the filter list
       status      - show current xdp-filter status
       poll        - poll statistics output
       help        - show the list of available commands</code></pre><p>Each command, and its options are explained below. Or use xdp-filter COMMAND --help to see the options for each command.</p><h2>The LOAD command</h2>
<p>To use <i>xdp-filter</i>, it must first be loaded onto an interface. This is accomplished with the <i>load</i> command, which takes the name of the interface as a parameter, and optionally allows specifying the features that should be included. By default all features are loaded, but de-selecting some features can speed up the packet matching, and increase performance by a substantial amount.</p>

<p>The syntax for the <i>load</i> command is:</p>

<p><i>xdp-filter load [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface to load <i>xdp-filter</i> onto, and must be specified. The supported options are:</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Specifies which mode to load the XDP program to be loaded in. The valid values are 'native', which is the default in-driver XDP mode, 'skb', which causes the so-called <i>skb mode</i> (also known as <i>generic XDP</i>) to be used, or 'hw' which causes the program to be offloaded to the hardware.</p> <h3>-p, --policy &lt;policy&gt;</h3>
<p>This sets the policy <i>xdp-filter</i> applies to packets <b>not</b> matched by any of the filter rules. The default is <i>allow</i>, in which packets not matching any rules are allowed to pass. The other option is <i>deny</i>, in which <b>all</b> packets are dropped <b>except</b> those matched by the filter options.</p>

<p><i>xdp-filter</i> cannot be loaded simultaneously in <i>deny</i> and <i>allow</i> policy modes on the system. Note that loading <i>xdp-filter</i> in <i>deny</i> mode will drop all traffic on the interface until suitable allow rules are installed, so some care is needed to avoid being locked out of a remote system.</p> <h3>-f, --features &lt;feats&gt;</h3>
<p>Use this option to select which features to include when loaded <i>xdp-filter</i>. The default is to load all available features. So select individual features specify one or more of these:</p>

<ul> <li><b>tcp</b>: Support filtering on TCP port number</li> <li><b>udp</b>: Support filtering on UDP port number</li> <li><b>ipv6</b>: Support filtering on IPv6 addresses</li> <li><b>ipv4</b>: Support filtering on IPv4 addresses</li> <li><b>ethernet</b>: Support filtering on Ethernet MAC addresses  </li>
</ul>
<p>Specify multiple features by separating them with a comma. E.g.: <i>tcp,udp,ipv6</i>.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The UNLOAD command</h2>
<p>The <i>unload</i> command unloads <i>xdp-filter</i> from one (or all) interfaces, and cleans up the program state.</p>

<p>The syntax for the <i>load</i> command is:</p>

<p><i>xdp-filter unload [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface to unload <i>xdp-filter</i> from, and must be specified unless the <b>--all</b> option is used. The supported options are:</p> <h3>-a, --all</h3>
<p>Specify this option to remove <i>xdp-filter</i> from all interfaces it was loaded onto. If this option is specified, no <i>&lt;ifname&gt;</i> is needed.</p>

<p>This option can also be used to clean up all <i>xdp-filter</i> state if the XDP program(s) were unloaded by other means.</p> <h3>-k, --keep-maps</h3>
<p>Specify this option to prevent <i>xdp-filter</i> from clearing its map state. By default, all BPF maps no longer needed by any loaded program are removed. However, this will also remove the contents of the maps (the filtering rules), so this option can be used to keep the maps around so the rules persist until <i>xdp-filter</i> is loaded again.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The PORT command</h2>
<p>Use the <i>port</i> command to add a TCP or UDP port to the <i>xdp-filter</i> match list. For this to work, <i>xdp-filter</i> must be loaded with either the <b>udp</b> or the <b>tcp</b> feature (or both) on at least one interface.</p>

<p>The syntax for the <i>port</i> command is:</p>

<p><i>xdp-filter port [options] &lt;port&gt;</i></p>

<p>Where <i>&lt;port&gt;</i> is the port number to add (or remove if the <b>--remove</b> is specified). The supported options are:</p> <h3>-r, --remove</h3>
<p>Remove the port instead of adding it.</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Select filtering mode. Valid options are <b>src</b> and <b>dst</b>, both of which may be specified as <i>src,dst</i>. If <b>src</b> is specified, the port number will added as a <i>source port</i> match, while if <b>dst</b> is specified, the port number will be added as a <i>destination port</i> match. If both are specified, a packet will be matched if <b>either</b> its source or destination port is the specified port number.</p> <h3>-p, --proto &lt;proto&gt;</h3>
<p>Specify one (or both) of <b>udp</b> and/or <b>tcp</b> to match UDP or TCP ports, respectively.</p> <h3>-s, --status</h3>
<p>If this option is specified, the current list of matched ports will be printed after inserting the port number. Otherwise, nothing will be printed.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The IP command</h2>
<p>Use the <i>ip</i> command to add an IPv6 or an IPv4 address to the <i>xdp-filter</i> match list.</p>

<p>The syntax for the <i>ip</i> command is:</p>

<p><i>xdp-filter ip [options] &lt;ip&gt;</i></p>

<p>Where <i>&lt;ip&gt;</i> is the IP address to add (or remove if the <b>--remove</b> is specified). Either IPv4 or IPv6 addresses can be specified, but <i>xdp-filter</i> must be loaded with the corresponding features (<b>ipv4</b> and <b>ipv6</b>, respectively). The supported options are:</p> <h3>-r, --remove</h3>
<p>Remove the IP address instead of adding it.</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Select filtering mode. Valid options are <b>src</b> and <b>dst</b>, both of which may be specified as <i>src,dst</i>. If <b>src</b> is specified, the IP address will added as a <i>source IP</i> match, while if <b>dst</b> is specified, the IP address will be added as a <i>destination IP</i> match. If both are specified, a packet will be matched if <b>either</b> its source or destination IP is the specified IP address.</p> <h3>-s, --status</h3>
<p>If this option is specified, the current list of matched ips will be printed after inserting the IP address. Otherwise, nothing will be printed.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The ETHER command</h2>
<p>Use the <i>ether</i> command to add an Ethernet MAC address to the <i>xdp-filter</i> match list. For this to work, <i>xdp-filter</i> must be loaded with either the <b>ethernet</b> feature on at least one interface.</p>

<p>The syntax for the <i>ether</i> command is:</p>

<p><i>xdp-filter ether [options] &lt;addr&gt;</i></p>

<p>Where <i>&lt;addr&gt;</i> is the MAC address to add (or remove if the <b>--remove</b> is specified). The supported options are:</p> <h3>-r, --remove</h3>
<p>Remove the MAC address instead of adding it.</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Select filtering mode. Valid options are <b>src</b> and <b>dst</b>, both of which may be specified as <i>src,dst</i>. If <b>src</b> is specified, the MAC address will added as a <i>source MAC</i> match, while if <b>dst</b> is specified, the MAC address will be added as a <i>destination MAC</i> match. If both are specified, a packet will be matched if <b>either</b> its source or destination MAC is the specified MAC address.</p> <h3>-s, --status</h3>
<p>If this option is specified, the current list of matched ips will be printed after inserting the MAC address. Otherwise, nothing will be printed.</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The STATUS command</h2>
<p>The <i>status</i> command prints the current status of <i>xdp-filter</i>: Which interfaces it is loaded on, the current list of rules, and some statistics for how many packets have been processed in total, and how many times each rule has been hit.</p>

<p>The syntax for the <i>status</i> command is:</p>

<p><i>xdp-filter status [options]</i></p>

<p>Where the supported options are:</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The POLL command</h2>
<p>The <i>poll</i> command periodically polls the <i>xdp-filter</i> statistics map and prints out the total number of packets and bytes processed by <i>xdp-filter</i>, as well as the number in the last polling interval, converted to packets (and bytes) per second. This can be used to inspect the performance of <i>xdp-filter</i>, and to compare the performance of the different feature sets selectable by the <i>load</i> parameter.</p>

<p>The syntax for the <i>poll</i> command is:</p>

<p><i>xdp-filter poll [options]</i></p>

<p>Where the supported options are:</p> <h3>-i, --interval &lt;interval&gt;</h3>
<p>The polling interval, in milliseconds. Defaults to 1000 (1 second).</p> <h3>-v, --verbose</h3>
<p>Enable debug logging. Specify twice for even more verbosity.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>Examples</h2>
<p>To filter all packets arriving on port 80 on eth0, issue the following commands:</p>
 <pre># xdp-filter load eth0 -f tcp,udp
# xdp-filter port 80
<i></i></pre> 
<p>To filter all packets <b>except</b> those from IP address fc00:dead:cafe::1 issue the following commands (careful, this can lock you out of remote access!):</p>
 <pre># xdp-filter load eth0 -f ipv6 -p deny
# xdp-filter ip fc00:dead:cafe::1 -m src
<b></b></pre> 
<p>To allow packets from <b>either</b> IP fc00:dead:cafe::1 <b>or</b> arriving on port 22, issue the following (careful, this can lock you out of remote access!):</p>
 <pre># xdp-filter load eth0 -f ipv6,tcp -p deny
# xdp-filter port 22
# xdp-filter ip fc00:dead:cafe::1 -m src
<b></b></pre> <h2>BUGS</h2>
<p>Please report any bugs on Github: <i>https://github.com/xdp-project/xdp-tools/issues</i></p> <h2>AUTHOR</h2>
<p>xdp-filter was written by Toke Høiland-Jørgensen and Jesper Dangaard Brouer. This man page was written by Toke Høiland-Jørgensen.</p>
