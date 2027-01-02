---
title: "xdp-trafficgen(8)"
name: "xdp-trafficgen"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xdp-trafficgen/"
description: "XDP-trafficgen – an XDP-based traffic generator"
---

<p>XDP-trafficgen – an XDP-based traffic generator</p> <h2>SYNOPSIS</h2>
<p>XDP-trafficgen is a packet generator utilising the XDP kernel subsystem to generate packets transmit them through a network interface. Packets are dynamically generated and transmitted in the kernel, allowing for high performance (millions of packets per second per core).</p><p>XDP-trafficgen supports generating UDP traffic with fixed or dynamic destination ports, and also has basic support for generating dummy TCP traffic on a single flow.</p><h3>Running xdp-traffigen</h3><p>The syntax for running xdp-trafficgen is:</p><pre><code>Usage: xdp-trafficgen COMMAND [options]
COMMAND can be one of:
       udp         - run in UDP mode
       xsk-udp     - run in UDP mode (using AF_XDP sockets)
       tcp         - run in TCP mode
       probe       - probe kernel support</code></pre><p>Each command, and its options are explained below. Or use xdp-trafficgen COMMAND --help to see the options for each command.</p><h2>The UDP command</h2>
<p>The UDP command generates UDP traffic to a given destination IP and either a fixed destination port, or a range of port numbers. Only IPv6 traffic is supported, and the generated packets will have their IP hop limit set to 1, so they can't be routed.</p>

<p>The syntax for the <i>udp</i> command is:</p>

<p><i>xdp-trafficgen udp [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the destination interface that packets will be transmitted on. Note that the network driver of this network interface must support being the target of XDP redirects (it must implement the <i>ndo_xdp_xmit</i> driver operation).</p>

<p>The supported options are:</p> <h3>-m, --dst-mac &lt;mac addr&gt;</h3>
<p>Set the destination MAC address of generated packets. The default is to generate packets with an all-zero destination MAC.</p> <h3>-M, --src-mac &lt;mac addr&gt;</h3>
<p>Set the source MAC address of the generated packets. The default is to use the MAC address of the interface packets are transmitted on.</p> <h3>-a, --dst-addr &lt;addr&gt;</h3>
<p>Destination IP address of generated packets. The default is the link-local <i>fe80::2</i> address.</p> <h3>-A, --src-addr &lt;addr&gt;</h3>
<p>Source IP address of generated packets. The default is the link-local <i>fe80::1</i> address.</p> <h3>-p, --dst-port &lt;port&gt;</h3>
<p>Destination UDP port of generated packets, or the first port in the range if running with <i>--dyn-ports</i> set. Defaults to 1.</p> <h3>-P, --src-port &lt;port&gt;</h3>
<p>Source UDP port of generated packets. Defaults to 1.</p> <h3>-d, --dyn-ports &lt;num ports&gt;</h3>
<p>Enable dynamic port mode where the destination port is varied over a range of <i>&lt;num ports&gt;</i> starting from the <i>--dst-port</i>.</p> <h3>-n, --num-packets &lt;num packets&gt;</h3>
<p>Number of packets to send before exiting. If not supplied, <i>xdp-trafficgen</i> will keep sending packets until interrupted.</p> <h3>-s, --pkt-size &lt;bytes&gt;</h3>
<p>Size of each UDP packet being sent, including the Ethernet header and checksum. Since <i>xdp-trafficgen</i> generates IPv6 traffic, the minimum size, which is also the default, is 66 bytes.</p>

<p>Older versions of <i>xdp-trafficgen</i> failed to account for the four-byte ethernet checksum that is added at the end of packet, which meant that 64 was allowed (and the default) for size, even though this really generated 68-byte packets on the wire. To be able to fix this bug without breaking existing users, values of 64 or 65 will be clamped to the actual minimum value of 66 with a warning, instead of producing an error.</p> <h3>-t, --threads &lt;threads&gt;</h3>
<p>Number of simultaneous threads to transmit from. Each thread will be pinned to a separate CPU core if possible. Defaults to 1.</p> <h3>-I, --interval &lt;s&gt;</h3>
<p>Output transmission statistics with this interval (in seconds).</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging (-vv: more verbose).</p> <h3>--version</h3>
<p>Display version information and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The XSK-UDP command</h2>
<p>The <i>xsk-udp</i> command also generates UDP traffic, but does so using an <i>AF_XDP</i> socket generates the traffic in userspace. This can be used to test and benchmark <i>AF_XDP</i> sockets for transmitting.</p>

<p>The code for this commands is derived from the <i>xdpsock</i> utility previously part of the kernel sources, and more recently the bpf-examples repository. This command corresponds to the <i>--txonly</i> option of <i>xdpsock</i>.</p>

<p>The syntax for this command is:</p>

<p><i>xdp-trafficgen xsk-udp [options] &lt;ifname&gt;</i></p>

<p>The supported options are:</p> <h3>-m, --dst-mac &lt;mac addr&gt;</h3>
<p>Set the destination MAC address of generated packets. The default is to generate packets with an all-zero destination MAC.</p> <h3>-M, --src-mac &lt;mac addr&gt;</h3>
<p>Set the source MAC address of the generated packets. The default is to use the MAC address of the interface packets are transmitted on.</p> <h3>-y, --timestamp</h3>
<p>Add a timestamp to each packet, using the same header format used by the kernel <i>pktgen</i> utility.</p> <h3>-V, --vlan-tag</h3>
<p>Add a vlan tag to packets, using the ID and PRI specified using the <i>--vlan-id</i> and <i>--vlan-pri</i> options.</p> <h3>-J, --vlan-id</h3>
<p>Set the vlan ID used for packets. Only has an effect when the <i>--vlan-tag</i> option is set. Default: 1.</p> <h3>-K, --vlan-pri</h3>
<p>Set the vlan PRI used for packets. Only has an effect when the <i>--vlan-tag</i> option is set. Default: 0.</p> <h3>-P, --fill-pattern &lt;pattern&gt;</h3>
<p>Use this pattern to fill the packet data. The data pattern is specified as a 32-bit hex value, and defaults to 0.</p> <h3>-T, --tx-cycle-time &lt;us&gt;</h3>
<p>Specify an interval between packet bursts, in microseconds. Each interval, a burst of <i>--batch-size</i> packets are sent. The default is 0 (send packets as fast as possible).</p> <h3>-q, --queue &lt;queue&gt;</h3>
<p>Select the hardware receive queue to use for the test. The <i>AF_XDP</i> socket is bound to this queue, which means that <i>xdp-trafficgen</i> will process all packets arriving on it. The default is to use queue 0.</p> <h3>-i, --interval &lt;seconds&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The default interval is 2 seconds.</p> <h3>-O, --retries &lt;number&gt;</h3>
<p>Set the maximum number retries when completing the last packets of a test run. When ending a test run, <i>xdp-trafficgen</i> will try to release the last packet ring descriptors before exiting, retrying this many times with a 1-second interval in-between. This is only used when <i>--pkt-count</i> is set.</p> <h3>-f, --frame-size &lt;size&gt;</h3>
<p>Set the size of the memory frames used to transmit packets. Packets will always use a memory chunk of this size, regardless of the size of the packet on the wire. The size must be a power of two, unless the <i>--unaligned</i> flag is used. The default is 4096 bytes (which corresponds to the page size on most systems).</p> <h3>-s, --pkt-size &lt;size&gt;</h3>
<p>Set the size of the packets being transmitted. This must be between 64 and 9728 bytes, and defaults to 64.</p> <h3>-d, --duration &lt;seconds&gt;</h3>
<p>Set the test duration, in seconds. The default is 0 (run forever, or until <i>--pkt-count</i> packets have been sent).</p> <h3>-c, --pkt-count &lt;number&gt;</h3>
<p>Set the total number of packets to transmit before exiting. The default is 0 (which means run forever, or until <i>--duration</i> is reached).</p> <h3>-b, --batch-size &lt;packets&gt;</h3>
<p>Set the batch size for the packet processing loop. This is the number of packets sent at once each time the loop runs. The default is 64 packets. See also <i>--tx-cycle-time</i>.</p> <h3>-I, --irq-string &lt;irq-string&gt;</h3>
<p>Enable printing of interrupt statistics for the interrupt number associated with <i>irq-string</i> in /proc/interrupts. The string is used to find a matching IRQ number by simple substring matching. No default (which means no IRQ statistics are printed).</p> <h3>-p, --poll</h3>
<p>Use the <i>poll()</i> system call to get notifications for when a socket is ready to transmit new packets, instead of running in a loop constantly attempting to transmit.</p> <h3>-m, --no-need-wakeup</h3>
<p>Don't set the <i>XDP_USE_NEED_WAKEUP</i> flag when binding the <i>AF_XDP</i> socket. The flag is set by default, and causes the kernel driver to occasionally go to sleep and yield the CPU to the userspace application when processing packets.</p> <h3>-u, --unaligned</h3>
<p>Support sending unaligned packets, i.e., packets that are not aligned to the beginning of a data frame. When set, <i>xdp-trafficgen</i> will enable huge pages for the userspace memory buffer used to hold the packet data being transmitted. Setting this option enables frame sizes that are not a power of two (see the <i>--frame-size</i> option).</p> <h3>-M, --shared-umem</h3>
<p>Enable shared userspace memory across multiple <i>AF_XDP</i> sockets. When this option is set, <i>xdp-trafficgen</i> will create four sockets that share the same userspace memory buffer, and packets will be sent on each socket in a round-robin fashion.</p> <h3>-x, --extra-stats</h3>
<p>Print extra packet statistics at each output interval.</p> <h3>-Q, --quiet</h3>
<p>Don't print any statistics at each output interval.</p> <h3>-a, --app-stats</h3>
<p>Print additional application-level statistics at each output interval.</p> <h3>-C, --copy-mode &lt;mode&gt;</h3>
<p>Select the copying mode for the packets. Set to one of <i>auto</i>, <i>copy</i>, or <i>zero-copy</i>. The default is <i>auto</i>, which lets the kernel pick. Using zero-copy requires kernel and driver support, and can only be used when attaching the XDP program in native mode (see <i>--attach-mode</i>).</p> <h3>-w, --clock &lt;clock&gt;</h3>
<p>Choose the clock that will be used for all timer events in the application. The valid values are MONOTONIC, REALTIME, TAI and BOOTTIME, and the default is MONOTONIC.</p> <h3>-W, --policy &lt;policy&gt;</h3>
<p>Set the scheduler policy for the application before running. Valid values are <i>SCHED_OTHER</i> and <i>SCHED_FIFO</i>, and the default is <i>SCHED_OTHER</i>.</p> <h3>-U, --schpri &lt;priority&gt;</h3>
<p>Set the scheduler priority when using <i>SCHED_FIFO</i>. Defaults to 0.</p> <h3>-A, --attach-mode &lt;mode&gt;</h3>
<p>Set the XDP program attach mode (native or skb) of the XDP program that <i>xdp-trafficgen</i> attaches to the interface to enable XDP support. The default is native mode. Note that zero-copy can only be used in native mode.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The TCP command</h2>
<p>The TCP command generates dummy TCP traffic in a single TCP flow. This relies on first installing an ingress XDP program on the interface used to transmit on. Then, a regular TCP socket connection is established from userspace, and once the handshake is completed, the XDP program will take over and start generating traffic on that flow tuple. The ingress XDP program will intercept ACK packets from the receiver, and keep track of the receive window.</p>

<p>The traffic generator has no congestion control, and only very basic retransmit tracking: in essence, any duplicate ACKs from the receiver will cause the sender to reset its send sequence number to the last ACKed value and restart from there. The same thing happens if no progress on the window is made within two seconds. This means that the traffic generator can generate a large amount of dummy traffic, but if there's packet loss a lot of this can be retransmissions.</p>

<p>The syntax for the <i>tcp</i> command is:</p>

<p><i>xdp-trafficgen tcp [options] -i &lt;ifname&gt; &lt;hostname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the destination interface that packets will be transmitted on and <i>&lt;hostname&gt;</i> is the peer hostname or IP address to connect to (only IPv6 is supported). Note that the network driver of this network interface must support being the target of XDP redirects (it must implement the <i>ndo_xdp_xmit</i> driver operation).</p>

<p>The supported options are:</p> <h3>-p, --dst-port &lt;port&gt;</h3>
<p>Connect to destination &lt;port&gt;. Default 10000.</p> <h3>-m, --mode &lt;mode&gt;</h3>
<p>Load ingress XDP program in &lt;mode&gt;; default native (valid values: native,skb,hw)</p> <h3>-n, --num-packets &lt;port&gt;</h3>
<p>Number of packets to send before exiting. If not supplied, <i>xdp-trafficgen</i> will keep sending packets until interrupted.</p> <h3>-I, --interval &lt;s&gt;</h3>
<p>Output transmission statistics with this interval (in seconds).</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging (-vv: more verbose).</p> <h3>--version</h3>
<p>Display version information and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The PROBE command</h2>
<p>The PROBE command probes the kernel to discover whether it supports the features needed to run xdp-trafficgen. This can be used to discover whether the running kernel is compatible with xdp-trafficgen, as well as to discover whether a particular interface supports sending packets generated by xdp-trafficgen.</p>

<p>The syntax for the <i>probe</i> command is:</p>

<p><i>xdp-trafficgen probe [options]</i></p>

<p>After probing, xdp-trafficgen will print the results of the probing of the kernel, and (if an interface name is supplied), whether the interface supports sending packets generated by xdp-trafficgen. The exit code will be 0 if all probes succeed, and 1 otherwise.</p>

<p>Note that the probing relies on the kernel XDP feature reporting, which was added after the XDP support itself. This means that with some older kernel versions, the probing may fail even though xdp-trafficgen would in fact be able to transmit packets.</p>

<p>The supported options are:</p> <h3>-i, --ifname &lt;ifname&gt;</h3>
<p>Probe the supplied interface name, in addition to doing the general kernel probing.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging (-vv: more verbose).</p> <h3>--version</h3>
<p>Display version information and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>BUGS</h2>
<p>Please report any bugs on Github: <i>https://github.com/xdp-project/xdp-tools/issues</i></p> <h2>AUTHOR</h2>
<p>xdp-trafficgen and this man page were written by Toke Høiland-Jørgensen.</p>
