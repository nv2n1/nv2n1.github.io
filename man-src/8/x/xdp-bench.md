---
title: "xdp-bench(8)"
name: "xdp-bench"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xdp-bench/"
description: "XDP-bench – a simple XDP benchmarking tool"
---

<p>XDP-bench – a simple XDP benchmarking tool</p> <h2>SYNOPSIS</h2>
<p>XDP-bench is a benchmarking utility for exercising the different operation modes of XDP. It is intended to be a simple program demonstrating the various operating modes; these include dropping packets, hairpin forwarding (using the XDP_TX return code), and redirection using the various in-kernel packet redirection facilities.</p><p>The drop and TX modes support various options to control whether packet data is touched (read or written) before being dropped or transmitted. The redirection modes support using the simple ifindex-based bpf_redirect helper, the bpf_redirect_map helper using a cpumap as its target, bpf_redirect_map using a devmap as its target, and the devmap's broadcast mode which allows redirecting to multiple devices.</p><p>There is more information on the meaning of the output in both default (terse) and extended output mode, in the Output Format Description section below.</p><h3>Running xdp-bench</h3><p>The syntax for running xdp-bench is:</p><pre><code>Usage: xdp-bench COMMAND [options]
COMMAND can be one of:
       drop           - Drop all packets on an interface
       pass           - Pass all packets to the network stack
       tx             - Transmit packets back out on an interface (hairpin forwarding)
       redirect       - XDP redirect using the bpf_redirect() helper
       redirect-cpu   - XDP CPU redirect using BPF_MAP_TYPE_CPUMAP
       redirect-map   - XDP redirect using BPF_MAP_TYPE_DEVMAP
       redirect-multi - XDP multi-redirect using BPF_MAP_TYPE_DEVMAP and the BPF_F_BROADCAST flag
       xsk-drop       - AF_XDP socket-based drop
       xsk-tx         - AF_XDP socket-based hairpin forwarding</code></pre><p>Each command, and its options are explained below. Or use xdp-bench COMMAND --help to see the options for each command.</p><h2>The DROP command</h2>
<p>In this mode, <i>xdp-bench</i> installs an XDP program on an interface that simply drops all packets. There are options to control what to do with the packet before dropping it (touch the packet data or not), as well as which statistics to gather. This is a basic benchmark for the baseline (best-case) performance of XDP on an interface.</p>

<p>The syntax for the <i>drop</i> command is:</p>

<p><i>xdp-bench drop [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface the XDP program should be installed on.</p>

<p>The supported options are:</p> <h3>-p, --packet-operation &lt;ACTION&gt;</h3>
<p>Specify which operation should be taken on the packet before dropping it. The following actions are available:</p>
 <pre>no-touch		- Drop the packet without touching the packet data
read-data		- Read a field in the packet header before dropping
parse-ip		- Parse the IP header field before dropping
swap-macs		- Swap the source and destination MAC addresses before dropping
<i></i></pre> 
<p>Whether to touch the packet before dropping it can have a significant performance impact as this requires bringing packet data into the CPU cache (and flushing it back out if writing).</p>

<p>The default for this option is <i>no-touch</i>.</p> <h3>-l, --load-mode &lt;MODE&gt;</h3>
<p>Specify which mechanism xdp-bench should use to load (and store) the packet data. The following modes are available:</p>
 <pre>dpa		- Use traditional Direct Packet Access from the XDP program
load-bytes	- Use the xdp_load_bytes() and xdp_store_bytes() helper functions
<i></i></pre> 
<p>This can be used to benchmark the various packet access modes supported by the kernel.</p>

<p>The default for this option is <i>dpa</i>.</p> <h3>-r, --rxq-stats</h3>
<p>If set, the XDP program will also gather statistics on which receive queue index each packet was received on. This is displayed in the extended output mode along with per-CPU data (which, depending on the hardware configuration may or may not be equivalent).</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The PASS command</h2>
<p>In this mode, <i>xdp-bench</i> installs an XDP program on an interface that passes all packets to the network stack after processing them (returning <i>XDP_PASS</i>). There are options to control what to do with the packet before passing it (touch the packet data or not), as well as which statistics to gather. This is a basic benchmark for the overhead of installing an XDP program on an interface while still running the regular network stack.</p>

<p>The syntax for the <i>pass</i> command is:</p>

<p><i>xdp-bench pass [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface the XDP program should be installed on.</p>

<p>The supported options are:</p> <h3>-p, --packet-operation &lt;ACTION&gt;</h3>
<p>Specify which operation should be taken on the packet before passing it. The following actions are available:</p>
 <pre>no-touch		- Pass the packet without touching the packet data
read-data		- Read a field in the packet header before passing
parse-ip		- Parse the IP header field before passing
swap-macs		- Swap the source and destination MAC addresses before passing
<i></i></pre> 
<p>The default for this option is <i>no-touch</i>.</p> <h3>-l, --load-mode &lt;MODE&gt;</h3>
<p>Specify which mechanism xdp-bench should use to load (and store) the packet data. The following modes are available:</p>
 <pre>dpa		- Use traditional Direct Packet Access from the XDP program
load-bytes	- Use the xdp_load_bytes() and xdp_store_bytes() helper functions
<i></i></pre> 
<p>This can be used to benchmark the various packet access modes supported by the kernel.</p>

<p>The default for this option is <i>dpa</i>.</p> <h3>-r, --rxq-stats</h3>
<p>If set, the XDP program will also gather statistics on which receive queue index each packet was received on. This is displayed in the extended output mode along with per-CPU data (which, depending on the hardware configuration may or may not be equivalent).</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The TX command</h2>
<p>In this mode, <i>xdp-bench</i> installs an XDP program on an interface that performs so-called &quot;hairpin forwarding&quot;, which means each packet is transmitted back out the same interface (using the <i>XDP_TX</i> return code).. There are options to control what to do with the packet before transmitting it (touch the packet data or not), as well as which statistics to gather.</p>

<p>The syntax for the <i>tx</i> command is:</p>

<p><i>xdp-bench tx [options] &lt;ifname&gt;</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the interface the XDP program should be installed on.</p>

<p>The supported options are:</p> <h3>-p, --packet-operation &lt;ACTION&gt;</h3>
<p>Specify which operation should be taken on the packet before transmitting it. The following actions are available:</p>
 <pre>no-touch		- Transmit the packet without touching the packet data
read-data		- Read a field in the packet header before transmitting
parse-ip		- Parse the IP header field before transmitting
swap-macs		- Swap the source and destination MAC addresses before transmitting
<i></i></pre> 
<p>To allow the packet to be successfully transmitted back to the sender, the MAC addresses have to be swapped, so that the source MAC matches the network device. However, there is a performance overhead in doing swapping, so this option allows this function to be turned off.</p>

<p>The default for this option is <i>swap-macs</i>.</p> <h3>-l, --load-mode &lt;MODE&gt;</h3>
<p>Specify which mechanism xdp-bench should use to load (and store) the packet data. The following modes are available:</p>
 <pre>dpa		- Use traditional Direct Packet Access from the XDP program
load-bytes	- Use the xdp_load_bytes() and xdp_store_bytes() helper functions
<i></i></pre> 
<p>This can be used to benchmark the various packet access modes supported by the kernel.</p>

<p>The default for this option is <i>dpa</i>.</p> <h3>-r, --rxq-stats</h3>
<p>If set, the XDP program will also gather statistics on which receive queue index each packet was received on. This is displayed in the extended output mode along with per-CPU data (which, depending on the hardware configuration may or may not be equivalent).</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The REDIRECT command</h2>
<p>In this mode, <i>xdp-bench</i> sets up packet redirection between the two interfaces supplied on the command line using the <i>bpf_redirect</i> BPF helper triggered on packet reception on the ingress interface.</p>

<p>The syntax for the <i>redirect</i> command is:</p>

<p><i>xdp-bench redirect [options] &lt;ifname_in&gt; &lt;ifname_out&gt;</i></p>

<p>Where <i>&lt;ifname_in&gt;</i> is the name of the input interface from where packets will be redirect to the output interface <i>&lt;ifname_out&gt;</i>.</p>

<p>The supported options are:</p> <h3>-l, --load-mode &lt;MODE&gt;</h3>
<p>Specify which mechanism xdp-bench should use to load (and store) the packet data. The following modes are available:</p>
 <pre>dpa		- Use traditional Direct Packet Access from the XDP program
load-bytes	- Use the xdp_load_bytes() and xdp_store_bytes() helper functions
<i></i></pre> 
<p>This can be used to benchmark the various packet access modes supported by the kernel.</p>

<p>The default for this option is <i>dpa</i>.</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-s, --stats</h3>
<p>Enable statistics for successful redirection. This option comes with a per packet tracing overhead, for recording all successful redirections.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The REDIRECT-CPU command</h2>
<p>In this mode, <i>xdp-bench</i> sets up packet redirection using the <i>bpf_redirect_map</i> BPF helper triggered on packet reception on the ingress interface, using a cpumap as its target. Hence, this tool can be used to redirect packets on an interface from one CPU to another. In addition to this, the tool then supports redirecting the packet to another output device when it is processed on the target CPU.</p>

<p>The syntax for the <i>redirect-cpu</i> command is:</p>

<p><i>xdp-bench redirect-cpu [options] &lt;ifname&gt; -c 0 ... -c N</i></p>

<p>Where <i>&lt;ifname&gt;</i> is the name of the input interface from where packets will be redirect to the target CPU list specified using <i>-c</i>.</p>

<p>The supported options are:</p> <h3>-c, --cpu &lt;CPU&gt;</h3>
<p>Specify a possible target CPU index. This option must be passed at least once, and can be passed multiple times to specify a list of CPUs. Which CPU is chosen for a given packet depends on the value of the <i>--program-mode</i> option, described below.</p> <h3>-p, --program-mode &lt;MODE&gt;</h3>
<p>Specify a program that embeds a predefined policy deciding how packets are redirected to different CPUs. The following options are available:</p>
 <pre>no-touch		- Redirect without touching packet data
touch		- Read packet data before redirecting
round-robin	- Cycle between target CPUs in a round-robin fashion (for each packet)
l4-proto		- Choose the target CPU based on the layer-4 protocol of packet
l4-filter		- Like l4-proto, but drop UDP packets with destination port 9 (used by pktgen)
l4-hash		- Use source and destination IP hashing to pick target CPU
l4-sport		- Use modulo of source port to pick target CPU
l4-dport		- Use modulo of destination port to pick target CPU
<i></i></pre> 
<p>The <i>no-touch</i> and <i>touch</i> modes always redirect packets to the same CPU (the first value supplied to <i>--cpu</i>). The <i>round-robin</i> and <i>l4-hash</i> modes distribute packets between all the CPUs supplied as <i>--cpu</i> arguments, while <i>l4-proto</i> and <i>l4-filter</i> send TCP and unrecognised packets to CPU index 0, UDP packets to CPU index 1 and ICMP packets to CPU index 2 (where the index refers to the order the actual CPUs are given on the command line).</p>

<p>The default for this option is <i>l4-hash</i>.</p> <h3>-r --remote-action &lt;ACTION&gt;</h3>
<p>If this option is set, a separate program is installed into the cpumap, which will be invoked on the remote CPU after the packet is processed there. The action can be either <i>drop</i> or <i>pass</i> which will drop the packet or pass it to the regular networking stack, respectively. Or it can be <i>redirect</i>, which will cause the packet to be redirected to another interface and transmitted out that interface on the remote CPU. If this option is set to <i>redirect</i> the target device must be specified using <i>--redirect-device</i>.</p>

<p>The default for this option is <i>disabled</i>.</p> <h3>-r, --redirect-device &lt;IFNAME&gt;</h3>
<p>Specify the device to redirect the packet to when it is received on the target CPU. Note that this option can only be specified with <i>--remote-action redirect</i>.</p> <h3>-q, --qsize &lt;PACKETS&gt;</h3>
<p>Set the queue size for the per-CPU cpumap ring buffer used for redirecting packets from multiple CPUs to one CPU. The default value is 2048 packets.</p> <h3>-x, --stress-mode</h3>
<p>Stress the cpumap implementation by deallocating and reallocating the cpumap ring buffer on each polling interval.</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-s, --stats</h3>
<p>Enable statistics for successful redirection. This option comes with a per packet tracing overhead, for recording all successful redirections.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The REDIRECT-MAP command</h2>
<p>In this mode, <i>xdp-bench</i> sets up packet redirection between two interfaces supplied on the command line using the <i>bpf_redirect_map()</i> BPF helper triggered on packet reception on the ingress interface, using a devmap as its target.</p>

<p>The syntax for the <i>redirect-map</i> command is:</p>

<p><i>xdp-bench redirect-map [options] &lt;ifname_in&gt; &lt;ifname_out&gt;</i></p>

<p>Where <i>&lt;ifname_in&gt;</i> is the name of the input interface from where packets will be redirect to the output interface <i>&lt;ifname_out&gt;</i>.</p>

<p>The supported options are:</p> <h3>-X, --load-egress</h3>
<p>Load a program in the devmap entry used for redirection, so that it is invoked after the packet is redirected to the target device, before it is transmitted out of the output interface. The program can be selected via the <i>egress-mode</i> option.</p> <h3>-A, --egress-mode &lt;MODE&gt;</h3>
<p>Set egress program to load:</p>
 <pre>forward	- Update the packet data so its source MAC address matches the one of the destination interface.
drop		- Drop packet.
<i></i></pre> 
<p>The default for this option is <i>forward</i>.</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-s, --stats</h3>
<p>Enable statistics for successful redirection. This option comes with a per packet tracing overhead, for recording all successful redirections.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The REDIRECT-MULTI command</h2>
<p>In this mode, <i>xdp-bench</i> sets up one-to-many packet redirection between interfaces supplied on the command line, using the <i>bpf_redirect_map</i> BPF helper triggered on packet reception on the ingress interface, using a devmap as its target. The packet is broadcast to all output interfaces specified on the command line, using devmap's packet broadcast feature.</p>

<p>The syntax for the <i>redirect-multi</i> command is:</p>

<p><i>xdp-bench redirect-multi [options] &lt;ifname_in&gt; &lt;ifname_out1&gt; ... &lt;ifname_outN&gt;</i></p>

<p>Where <i>&lt;ifname_in&gt;</i> is the name of the input interface from where packets will be redirect to one or many output interface(s).</p>

<p>The supported options are:</p> <h3>-X, --load-egress</h3>
<p>Load a program in the devmap entry used for redirection, so that it is invoked after the packet is redirected to the target device, before it is transmitted out of the output interface. The program can be selected via the <i>egress-mode</i> option.</p> <h3>-A, --egress-mode &lt;MODE&gt;</h3>
<p>Set egress program to load:</p>
 <pre>forward	- Update the packet data so its source MAC address matches the one of the destination interface.
drop		- Drop packet.
<i></i></pre> 
<p>The default for this option is <i>forward</i>.</p> <h3>-i, --interval &lt;SECONDS&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The unit of interval is in seconds.</p> <h3>-s, --stats</h3>
<p>Enable statistics for successful redirection. This option comes with a per packet tracing overhead, for recording all successful redirections.</p> <h3>-e, --extended</h3>
<p>Start xdp-bench in &quot;extended&quot; output mode. If not set, xdp-bench will start in &quot;terse&quot; mode. The output mode can be switched by hitting C-$ while the program is running. See also the <b>Output Format Description</b> section below.</p> <h3>-m, --mode</h3>
<p>Selects the XDP program mode (native or skb). Note that native XDP mode is the default, and loading the redirect program in skb manner is neither performant, nor recommended. However, this option is useful if the interface driver lacks native XDP support, or when simply testing the tool.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>The XSK-DROP and XSK-TX commands</h2>
<p>In these modes, xdp-bench drops or mirrors incoming packets (like when using the <i>drop</i> or <i>tx</i> commands), but using an <i>AF_XDP</i> socket that passes the packets directly from the XDP hook to userspace. These modes can be used to test and benchmark <i>AF_XDP</i> sockets. The two commands differ only in the action taken - the syntax and options are otherwise identical.</p>

<p>The code for these commands are derived from the <i>xdpsock</i> utility previously part of the kernel sources, and more recently the bpf-examples repository. The <i>xsk-drop</i> command corresponds to the <i>--rxdrop</i> option of <i>xdpsock</i>, and the <i>xsk-tx</i> command corresponds to the <i>--l2fwd</i> command of <i>xdpsock</i>.</p>

<p>The syntax and options for the two commands are identical:</p>

<p><i>xdp-bench xsk-drop [options] &lt;ifname&gt;</i></p>

<p>or</p>

<p><i>xdp-bench xsk-tx [options] &lt;ifname&gt;</i></p>

<p>The supported options are:</p> <h3>-q, --queue &lt;queue&gt;</h3>
<p>Select the hardware receive queue to use for the test. The <i>AF_XDP</i> socket is bound to this queue, which means that <i>xdp-bench</i> will process all packets arriving on it. The default is to use queue 0.</p> <h3>-i, --interval &lt;seconds&gt;</h3>
<p>Set the polling interval for collecting all statistics and displaying them to the output. The default interval is 2 seconds.</p> <h3>-f, --frame-size &lt;size&gt;</h3>
<p>Set the size of the memory frames used to receive packets. Incoming packets will always use a memory chunk of this size, regardless of the size of the packet on the wire. The size must be a power of two, unless the <i>--unaligned</i> flag is used. The default is 4096 bytes (which corresponds to the page size on most systems).</p> <h3>-d, --duration &lt;seconds&gt;</h3>
<p>Set the test duration, in seconds. The default is 0 (run forever).</p> <h3>-b, --batch-size &lt;packets&gt;</h3>
<p>Set the batch size for the receive loop. This is the maximum number of packets processed at once each time the loop runs. The default is 64 packets.</p> <h3>-I, --irq-string &lt;irq-string&gt;</h3>
<p>Enable printing of interrupt statistics for the interrupt number associated with <i>irq-string</i> in /proc/interrupts. The string is used to find a matching IRQ number by simple substring matching. No default (which means no IRQ statistics are printed).</p> <h3>-p, --poll</h3>
<p>Use the <i>poll()</i> system call to get notifications for new packets, instead of running in a loop constantly checking for new packets.</p> <h3>-m, --no-need-wakeup</h3>
<p>Don't set the <i>XDP_USE_NEED_WAKEUP</i> flag when binding the <i>AF_XDP</i> socket. The flag is set by default, and causes the kernel driver to occasionally go to sleep and yield the CPU to the userspace application when receiving packets.</p> <h3>-u, --unaligned</h3>
<p>Support receiving unaligned packets, i.e., packets that are not aligned to the beginning of a data frame. When set, <i>xdp-bench</i> will enable huge pages for the userspace memory buffer used to receive packets. Setting this option enables frame sizes that are not a power of two (see the <i>--frame-size</i> option).</p> <h3>-M, --shared-umem</h3>
<p>Enable shared userspace memory across multiple <i>AF_XDP</i> sockets. When this option is set, <i>xdp-bench</i> will create four sockets that share the same userspace memory buffer, and packets will be sent to each socket in a round-robin fashion.</p> <h3>-x, --extra-stats</h3>
<p>Print extra packet statistics at each output interval.</p> <h3>-Q, --quiet</h3>
<p>Don't print any statistics at each output interval.</p> <h3>-a, --app-stats</h3>
<p>Print additional application-level statistics at each output interval.</p> <h3>-B, --busy-poll</h3>
<p>Set the <i>SO_PREFER_BUSY_POLL</i> socket option, which enables the application to busy-poll without IRQs ever being enabled on the hardware queue being processed. To make use of this option, the <i>napi_defer_hard_irqs</i> and <i>gro_flush_timeout</i> sysctls should be set for the interface in question. For more information, see <i>https://docs.kernel.org/networking/napi.html#software-irq-coalescing</i>.</p> <h3>-F, --frags</h3>
<p>Enable XDP fragments. This makes it possible to receive packets that are larger than the system page size, and requires kernel and driver support.</p> <h3>-C, --copy-mode &lt;mode&gt;</h3>
<p>Select the copying mode for the packets. Set to one of <i>auto</i>, <i>copy</i>, or <i>zero-copy</i>. The default is <i>auto</i>, which lets the kernel pick. Using zero-copy requires kernel and driver support, and can only be used when attaching the XDP program in native mode (see <i>--attach-mode</i>).</p> <h3>-w, --clock &lt;clock&gt;</h3>
<p>Choose the clock that will be used for all timer events in the application. The valid values are MONOTONIC, REALTIME, TAI and BOOTTIME, and the default is MONOTONIC.</p> <h3>-W, --policy &lt;policy&gt;</h3>
<p>Set the scheduler policy for the application before running. Valid values are <i>SCHED_OTHER</i> and <i>SCHED_FIFO</i>, and the default is <i>SCHED_OTHER</i>.</p> <h3>-U, --schpri &lt;priority&gt;</h3>
<p>Set the scheduler priority when using <i>SCHED_FIFO</i>. Defaults to 0.</p> <h3>-A, --attach-mode &lt;mode&gt;</h3>
<p>Set the XDP program attach mode (native or skb). The default is native mode. Note that zero-copy can only be used in native mode.</p> <h3>-v, --verbose</h3>
<p>Enable verbose logging. Supply twice to enable verbose logging from the underlying <i>libxdp</i> and <i>libbpf</i> libraries.</p> <h3>--version</h3>
<p>Show the application version and exit.</p> <h3>-h, --help</h3>
<p>Display a summary of the available options</p> <h2>Output Format Description</h2>
<p>By default, redirect success statistics are disabled, use <i>--stats</i> to enable. The terse output mode is default, extended output mode can be activated using the <i>--extended</i> command line option.</p>

<p>SIGQUIT (Ctrl + \) can be used to switch the mode dynamically at runtime.</p>

<p>Terse mode displays at most the following fields:</p> <pre>rx/s		Number of packets received per second
redir/s	Number of packets successfully redirected per second
err,drop/s	Aggregated count of errors per second (including dropped packets when not using the drop command)
xmit/s	Number of packets transmitted on the output device per second
<i></i></pre> 
<p>Extended output mode displays at most the following fields:</p> <pre>FIELD		  DESCRIPTION
receive	       Displays the number of packets received and errors encountered
                        Whenever an error or packet drop occurs, details of per CPU error
                        and drop statistics will be expanded inline in terse mode.
                                        pkt/s		- Packets received per second
                                        drop/s		- Packets dropped per second
                                        error/s		- Errors encountered per second
                                        redirect	- Displays the number of packets successfully redirected
                       Errors encountered are expanded under redirect_err field
                       Note that passing -s to enable it has a per packet overhead
                                        redir/s		- Packets redirected successfully per second
redirect_err	  Displays the number of packets that failed redirection
                        The errno is expanded under this field with per CPU count
                       The recognized errors are:
                                        EINVAL:		Invalid redirection
                                        ENETDOWN:	Device being redirected to is down
                                        EMSGSIZE:	Packet length too large for device
                                        EOPNOTSUPP:	Operation not supported
                                        ENOSPC:		No space in ptr_ring of cpumap kthread
                                        error/s		- Packets that failed redirection per second
enqueue to cpu N Displays the number of packets enqueued to bulk queue of CPU N
                       Expands to cpu:FROM-&gt;N to display enqueue stats for each CPU enqueuing to CPU N
                       Received packets can be associated with the CPU redirect program is enqueuing
                       packets to.
                                        pkt/s		- Packets enqueued per second from other CPU to CPU N
                                        drop/s		- Packets dropped when trying to enqueue to CPU N
                                        bulk-avg	- Average number of packets processed for each event
kthread	       Displays the number of packets processed in CPUMAP kthread for each CPU
                       Packets consumed from ptr_ring in kthread, and its xdp_stats (after calling
                       CPUMAP bpf prog) are expanded below this. xdp_stats are expanded as a total and
                       then per-CPU to associate it to each CPU's pinned CPUMAP kthread.
                                        pkt/s		- Packets consumed per second from ptr_ring
                                        drop/s		- Packets dropped per second in kthread
                                        sched		- Number of times kthread called schedule()
                       xdp_stats (also expands to per-CPU counts)
                                        pass/s		- XDP_PASS count for CPUMAP program execution
                                        drop/s		- XDP_DROP count for CPUMAP program execution
                                        redir/s		- XDP_REDIRECT count for CPUMAP program execution
xdp_exception	  Displays xdp_exception tracepoint events
                        This can occur due to internal driver errors, unrecognized
                       XDP actions and due to explicit user trigger by use of XDP_ABORTED
                       Each action is expanded below this field with its count
                                        hit/s		- Number of times the tracepoint was hit per second
devmap_xmit      Displays devmap_xmit tracepoint events
                        This tracepoint is invoked for successful transmissions on output
                       device but these statistics are not available for generic XDP mode,
                       hence they will be omitted from the output when using SKB mode
                                        xmit/s		- Number of packets that were transmitted per second
                                        drop/s		- Number of packets that failed transmissions per second
                                        drv_err/s	- Number of internal driver errors per second
                                        bulk-avg	- Average number of packets processed for each event
<i></i></pre> <h2>BUGS</h2>
<p>Please report any bugs on Github: <i>https://github.com/xdp-project/xdp-tools/issues</i></p> <h2>AUTHOR</h2>
<p>Earlier xdp-redirect tools were written by Jesper Dangaard Brouer and John Fastabend. They were then rewritten to support more features by Kumar Kartikeya Dwivedi, who also ported them to xdp-tools together with Toke Høiland-Jørgensen. This man page was written by Kumar Kartikeya Dwivedi and Toke Høiland-Jørgensen.</p>
