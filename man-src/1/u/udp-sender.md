---

title: "udp-sender(1)"
name: "udp-sender"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udp-sender/"
description: "udp-sender – broadcast file on a LAN"
---

<p>udp-sender – broadcast file on a LAN</p> <h2>SYNOPSIS</h2>
<pre><code>udp-sender [--file file] [--full-duplex] [--half-duplex] [--pipe pipe] [--portbase portbase] [--blocksize size] [--interface net-interface] [--mcast-data-address data-mcast-address] [--mcast-rdv-address mcast-rdv-address] [--max-bitrate bitrate] [--pointopoint] [--async] [--log file] [--min-slice-size min] [--max-slice-size max] [--slice-size] [--ttl time-to-live] [--fec stripesxredundancy/stripesize] [--print-seed] [--rexmit-hello-interval interval] [--autostart autostart] [--broadcast] [--min-receivers receivers] [--min-wait sec] [--max-wait sec] [--nokbd] [--retries-until-drop n] [--bw-period n] [--rate-governor module.so:key1=value1,key2=value2] [--stat-period n] [--print-uncompressed-position flag]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Udp-sender&quot; is used to broadcast a file (for instance a disk image) to multiple &quot;udp-receivers&quot; on the local LAN. In order to do this, it uses Ethernet multicast or broadcast, so that all receivers profit from the same physical datastream. Thus, sending to 10 destinations does not take more time than it would take to send just 2.</p> <h2>OPTIONS</h2> <h3>Basic options</h3>
<dl> 
<dt>--file <i>file</i></dt> 
<dd>Reads data to be transmitted from <i>file</i>. If this parameter is not supplied, data to be transmitted is read from stdin instead.</dd> 
<dt>--pipe <i>command</i></dt> 
<dd>Sends data through <i>pipe</i> before transmitting it. This is useful for compressing/decompressing it, or for stripping out unused blocks. The <i>command</i> gets a direct handle on the input file or device, and thus may seek inside it, if needed. &quot;Udpcast&quot; itself also keeps a handle on the file, which is used for an informal progress display. The <i>command</i>'s stdout is a pipe to udpcast.</dd> 
<dt>--autostart <i>n</i></dt> 
<dd>Starts transmission after <i>n</i> retransmissions of hello packet, without waiting for a key stroke. Useful for unattended operation, where udp-sender is started from a cron-job for a broadcast/multicast at a scheduled time.</dd>
</dl> <h3>Networking options</h3>
<p>The following networking options should be supplied both on the sender and the receivers:</p>
<dl> 
<dt>--portbase <i>portbase</i></dt> 
<dd>Default ports to use for udpcast. Two ports are used: <i>portbase</i> and <i>portbase+1</i> . Thus, <i>Portbase</i> must be even. Default is 9000. The same <i>portbase</i> must be specified for both &quot;udp-sender&quot; and &quot;udp-receiver&quot;.</dd> 
<dt>--interface <i>interface</i></dt> 
<dd>Network interface used to send out the data. Default is &quot;eth0&quot;</dd> 
<dt>--ttl <i>time to live</i></dt> 
<dd>Sets the <i>time-to-live</i> parameter for the multicast packets. Should theoretically allow to use UDPCast beyond the local network, but not tested for lack of a multicast router.</dd> 
<dt>--mcast-rdv-address <i>address</i></dt> 
<dd>Uses a non-standard address for the control (rendez-vous) connection. This address is used by the sender and receivers to &quot;find&quot; each other. This is <b>not</b> the address that is used to transfer the actual data. This setting may be used if multicast beyond the local network is desired. <p>On the receiver, the unicast address of the sender may be specified. In that case, the sender needs to be started before the receivers, and without specifying an &quot;mcast-rdv-address&quot;.</p> <p>Specifying a unicast address on the sender would usually not make much sense, as this would cause the sender to contact a single receiver at that address.</p> <p>By default &quot;mcast-rdv-address&quot; is the Ethernet broadcast address if &quot;ttl&quot; is 1, and 224.0.0.1 otherwise.</p> </dd>
</dl>
<p>The following networking options should be supplied only on the sender:</p>
<dl> 
<dt>--mcast-data-address <i>address</i></dt> 
<dd>Uses the given address for multicasting the data. If not specified, the program will automatically derive a multicast address from its own IP (by keeping the last 17 bits of the IP and then prepending 233.254).</dd> 
<dt>--pointopoint</dt> 
<dd>Point-to-point mode. Only a single receiver is allowed, but the data will be directly send to this receiver (in unicast mode), rather than multicast/broadcast all over the place. If no async mode is chosen, and there happens to be only one receiver, point-to-point is activated automatically.</dd> 
<dt>--nopointopoint</dt> 
<dd>Don't use point-to-point, even if there is only one single receiver.</dd> 
<dt>--full-duplex</dt> 
<dd>Use this option if you use a full-duplex network. T-base-10 or 100 is full duplex if equipped with a switch. Hub based networks, or T-base-2 networks (coaxial cable) are only <b>half-duplex</b> and you should not use this option with these networks, or else you may experience a 10% performance hit. <p>N.B. On high-latency WAN links, the full-duplex option can lead to substantial performance improvements, because it allows udp-sender to send more data while it is still waiting for the previous batch to get acknowledged.</p> </dd> 
<dt>--half-duplex</dt> 
<dd>Use half duplex mode (needed for Hub based or T-base-2 networks). This is the default behavior in this version of udpcast.</dd> 
<dt>--broadcast</dt> 
<dd>Use Ethernet broadcast, rather than multicast. Useful if you have Ethernet cards which don't support multicast. <p>By default, &quot;udpcast&quot; uses multicast. This allows sending the data only to those receivers that requested it. Ethernet cards of machines which <i>don't</i> participate in the transmission automatically block out the packets at the hardware level. Moreover, network switches are able to selectively transmit the packets only to those network ports to which receivers are connected. Both features thus allow a much more efficient operation than broadcast. This option should only be supplied on the sender.</p> </dd> 
<dt>-b blocksize</dt> 
<dd>Choses the packet size. Default (and also maximum) is 1456.</dd>
</dl> <h3>Unidirectional mode (without return channel)</h3>
<p>The options described below are useful in situations where no &quot;return channel&quot; is available, or where such a channel is impractical due to high latency. In an unidirectional setup (i.e. without return channel), the sender only sends data but doesn't expect any reply from the receiver.</p>
<p>Unidirectional options must be used together, or else the transfer will not work correctly. You may for example use the following command line:</p>
<p>&quot;udp-sender --async --max-bitrate 10m --fec 8x8&quot;</p>
<dl> 
<dt>--async</dt> 
<dd>Asynchronous mode. Do not request confirmations from the receiver. Best used together with forward error correction and bandwidth limitation, or else the receiver will abort the reception as soon as it misses a packet. When the receiver aborts the reception in such a way, it will print a list of packets lost in the slice causing the problem. You can use this list to tune the forward error correction parameters.</dd> 
<dt>--max-bitrate <i>bitrate</i></dt> 
<dd>Limits bandwidth used by udpcast. Useful in asynchronous mode, or else the sender may send too fast for the switch and/or receiver to keep up. Bitrate may be expressed in bits per second (--bitrate 5000000), kilobits per second (&quot;--bitrate 5000k&quot;) or megabits per second (&quot;--bitrate 5m&quot;). This is the raw bitrate, including packet headers, forward error correction, retransmissions, etc. Actual payload bitrate will be lower.</dd> 
<dt>--fec <i>interleave</i><i>&quot;x&quot;</i><i>redundancy</i><i>&quot;/&quot;</i><i>stripesize</i></dt> 
<dd>Enables forward error correction. The goal of forward error correction is to transmit redundant data, in order to make up for packets lost in transit. Indeed, in unidirectional mode, the receivers have no way of requesting retransmission of lost packets, thus the only way to address packet loss is to include redundant information to begin with. The algorithm is designed in such a way that if <i>r</i> redundant packets are transmitted, that those can be used to compensate for the loss of <i>any</i> r packets in the same FEC group (stripe). <p>In order to increase robustness of the FEC algorithm against burst packet losses, each <i>slice</i> is divided in <i>interleave</i> stripes. Each stripe has <i>stripesize</i> blocks (if not specified, stripesize is calculated by diving <i>slice-size</i> by <i>interleave</i>). For each stripe, <i>redundancy</i> FEC packets are added. Stripes are organized in such a fashion that consecutive packets belong to different stripes. This way, we ensure that burst losses affect different stripes, rather than using all FEC packets of a single stripe. Example: &quot;--fec 8x8/128&quot;</p> </dd> 
<dt>--rate-governor <i>module.so:key1=value1,key2=value2</i></dt> 
<dd>Applies a dynamically loadable rate governor. <i>module.so</i> is the name of the preloadable module, which is followed by a number of property assignments (<i>key1=value1</i>). The rate governor controls the transmission rate according to various criteria, such as congestion information received from a routing or encapsulating device. See comments in &quot;/usr/include/udpcast/rateGovernor.h&quot; and example in &quot;examples/rateGovernor&quot; for more details</dd> 
<dt>--rexmit-hello-interval <i>timeout</i></dt> 
<dd>If set, rebroadcasts the HELLO packet used for initiating the casting each <i>timeout</i> milliseconds. <p>This option is useful together with <i>asyc mode</i>, because with async mode the receiver won't send a connection request to the sender (and hence won't get a connection reply). In <i>async mode</i>, the receivers get all needed information from the <i>hello</i> packet instead, and are thus particularly dependent on the reception of this packet, making retransmission useful.</p> <p>This option is also useful on networks where packet loss is so high that even with connection requests, sender and receiver would not find each other otherwise.</p> </dd> 
<dt>--retries-until-drop <i>retries</i></dt> 
<dd>How many time to send a REQACK until dropping a receiver. Lower retrycounts make &quot;udp-sender&quot; faster to react to crashed receivers, but they also increase the probability of false alerts (dropping receivers that are not actually crashed, but merely slow to respond for whatever reason)</dd> 
<dt>--streaming</dt> 
<dd>Allows receivers to join an ongoing transmission mid through</dd>
</dl> <h3>Keyboardless mode</h3>
<p>The options below help to run a sender in unattended mode.</p>
<dl> 
<dt>--min-receivers <i>n</i></dt> 
<dd>Automatically start as soon as a minimal number of receivers have connected.</dd> 
<dt>--min-wait <i>t</i></dt> 
<dd>Even when the necessary amount of receivers <i>do</i> have connected, still wait until <i>t</i> seconds since first receiver connection have passed.</dd> 
<dt>--max-wait <i>t</i></dt> 
<dd>When not enough receivers have connected (but at least one), start anyways when <i>t</i> seconds since first receiver connection have passed.</dd> 
<dt>--nokbd</dt> 
<dd>Do not read start signal from keyboard, and do not display any message telling the user to press any key to start.</dd> 
<dt>--start-timeout <i>sec</i></dt> 
<dd>sender aborts at start if it doesn't see a receiver within this many seconds. Furthermore, transmission of data needs to start within this delay. Once transmission is started, the timeout no longer applies.</dd> 
<dt>--daemon-mode</dt> 
<dd>Do not exit when done, but instead wait for the next batch of receivers. If this option is given twice, udp-sender puts itself into the background, closes its standard file descriptors, and acts as a real daemon.</dd> 
<dt>--pid-file <i>file</i></dt> 
<dd>Allow to specify a pid file. If given together with &quot;--daemon-mode&quot;, udp-sender will write its pid into this file. If given together with &quot;--kill&quot;, the process with the given pid will be killed.</dd> 
<dt>--kill</dt> 
<dd>Shuts down the udp-sender identified by the pid file (which also must be specified). Kill does not interrupt an ongoing transmission, but instead waits until it is finished.</dd>
</dl>
<p>Example:</p>
<p>&quot;udp-sender -f zozo --min-receivers 5 --min-wait 20 --max-wait 80&quot;</p>
<ul> <li>If one receiver connects at 18h00.00, and 4 more within the next 5 minutes, start at 18h00.20. (5 receivers connected, but min-wait not yet passed)</li> <li>If one receiver connects at 18h00.00, and 3 more within the next 5 minutes, then a last one at 18h00.25, start right after.</li> <li>If one receiver connects at 18h00.00, then 3 more within the next 15 minutes, then no one, start at 18h01.20. (not enough receivers, but we start anyways after max-wait).</li>
</ul> <h3>Logging and statistics options</h3>
<p>The options instruct &quot;udp-sender&quot; to log some additional statistics to a file:</p>
<dl> 
<dt>--stat-period <i>seconds</i></dt> 
<dd>Every so much milliseconds, print some statistics to stderr: how much bytes sent so far log, position in uncompressed file (if applicable), retransmit count... By default, this is printed every half second.</dd> 
<dt>--print-uncompressed-position <i>flag</i></dt> 
<dd>By default, udp-sender only prints the position in uncompressed file if the 2 following conditions are met:</dd>
</dl> <ul> <li>Input is piped via a compressor (&quot;-p &quot; option).</li> <li>The primary input is seekable (file or device)</li>
</ul> <p>With the &quot;--print-uncompressed-position&quot;, options, you can change this behavior:</p>
<ul> <li>If flag is 0, uncompressed position will <b>never</b> be printed, even if above conditions are met</li> <li>If flag is 1, uncompressed position will <b>always</b> be printed, even if above conditions are <b>not</b> met</li>
</ul> 
<dl> 
<dt>--log <i>file</i></dt> 
<dd>Logs some stuff into <i>file</i>.</dd> 
<dt>--no-progress</dt> 
<dd>Do not display progress statistics.</dd> 
<dt>--bw-period <i>seconds</i></dt> 
<dd>Every so much seconds, log instantenous bandwidth seen during that period. Note: this is different from the bandwidth displayed to stderr of the receiver, which is the average since start of transmission.</dd>
</dl> <h3>Tuning options (sender)</h3>
<p>The following tuning options are all about slice size. Udpcast groups its data in <i>slices</i>, which are a series of blocks (UDP packets). These groups are relevant for</p>
<ul> <li>data retransmission: after each slice, the server asks the receivers whether they have received all blocks, and if needed retransmits what has been missing</li> <li>forward error correction: each slice has its set of data blocks, and matching FEC blocks.</li>
</ul>
<dl> 
<dt>--min-slice-size <i>size</i></dt> 
<dd>minimum slice size (expressed in blocks). Default is 16. When dynamically adjusting slice size (only in non-duplex mode), never use smaller slices than this. Ignored in duplex mode (default).</dd> 
<dt>--max-slice-size <i>size</i></dt> 
<dd>maximum slice size (expressed in blocks). Default is 1024. When dynamically adjusting slice size (only in non-duplex mode), never use larger slices than this. Ignored in duplex mode (default).</dd> 
<dt>--default-slice-size <i>size</i></dt> 
<dd>Slice size used (starting slice size in half-duplex mode).</dd> 
<dt>--rehello-offset <i>offs</i></dt> 
<dd>in streaming mode, how many packets before end of slice the hello packet will be transferred (default 50). Chose larger values if you notice that receivers are excessively slow to pick up running transmission</dd>
</dl> <h3>Tuning the forward error correction</h3>
<p>There are three parameters on which to act:</p>
<dl> 
<dt>redundancy</dt> 
<dd>This influences how much extra packets are included per stripe. The higher this is, the more redundancy there is, which means that the transmission becomes more robust against loss. However, CPU time necessary is also proportional to redundancy (a factor to consider on slow PC's), and of course, a higher redundancy augments the amount of data to be transmitted.</dd> 
<dt>interleave</dt> 
<dd>This influences among how many stripes the data is divided. Higher interleave improves robustness against burst loss (for example, 64 packets in a row...). It doesn't increase robustness against randomly spread packet loss. <b>Note</b>: interleave bigger than 8 will force a smaller stripesize, due to the fact that slicesize is limited to 1024.</dd> 
<dt>stripesize</dt> 
<dd>How many data blocks there are in a stripe. Due to the algorithm used, this cannot be more than 128. Reducing stripe size is an indirect way of augmenting (relative) redundancy, without incurring the CPU penalty of larger (absolute) redundancy. However, a larger absolute redundancy is still preferable over a smaller stripesize, because it improves robustness against clustered losses. For instance, if 8/128 is preferable over 4/64, because with 8/128 the 8 FEC packets can be used to compensate for the loss of any of the 128 data packets, whereas with 4/64, each group of 4 FEC packets can only be used against its own set of 64 data packets. If for instance the first 8 packets were lost, they would be recoverable with 8/128, but not with 4/64.</dd>
</dl>
<p>Considering these, change parameters as follows:</p>
<ul> <li>If you observe long stretches of lost packets, increase interleave</li> <li>If you observe that transfer is slowed down by CPU saturation, decrease redundancy and stripesize proportionnally.</li> <li>If you observe big <i>variations</i> in packet loss rate, increase redundancy and stripesize proportionnally.</li> <li>If you just observe high loss, but not necessarily clustered in any special way, increase redundancy or decrease stripesize</li> <li>Be aware that network equipment or the receiver may be dropping packets because of a bandwidth which is too high. Try limiting it using &quot;max-bitrate&quot;</li> <li>The receiver may also be dropping packets because it cannot write the data to disk fast enough. Use hdparm to optimize disk access on the receiver. Try playing with the settings in &quot;/proc/sys/net/core/rmem_default&quot; and &quot;/proc/sys/net/core/rmem_max&quot;, i.e. setting them to a higher value.</li>
</ul> <h2>SEE ALSO</h2>
<p>udp-receiver</p> <h2>AUTHOR</h2>
<p>Alain Knaff</p>
