---
title: "nfpcapd(1)"
name: "nfpcapd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfpcapd/"
description: "nfpcapd – pcap capture to netflow daemon"
---

<p>nfpcapd – pcap capture to netflow daemon</p> <h2>SYNOPSIS</h2>
<pre><code>nfpcapd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfpcapd</b> is the pcap capture daemon of the nfdump tools. It reads network packets from an interface or from a file and directly creates nfdump records. Nfdump records are written either locally to a directory in the same format as nfcapd, or can be forwarded to a nfcapd collector somewhere else in the network. Nfpcapd is nfcapd's pcap brother and shares many options and generates the same type of files. nfpcapd likewise creates, rotates and stores files. See also nfpcap(1) for more information on common option.</p>
<p>nfpcapd optionally also stores pcap traffic data in separate files and uses the same rotation interval as for the netflow data. Storing pcap traffic data file is only possible locally.</p>
<p>nfpcapd is multithreaded and uses separate threads for packet, netflow and pcap processing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i <i>interface</i></b></dt> 
<dd>Listen on this interface in promisc mode for packet processing.</dd> 
<dt><b>-r <i>file</i></b></dt> 
<dd>Read and process packets from this file. This file is a pcap compatible file</dd> 
<dt><b>-s <i>snaplen</i></b></dt> 
<dd>Limit the snaplen on collected packets. The default is 1522 bytes. The snaplen needs to be large enough to process all required protocols. The snaplen must not be smaller than 54 bytes.</dd> 
<dt><b>-B <i>cachesize</i></b></dt> 
<dd>Sets the number of initial cache nodes required by the flow cache. By default the cache size is set to 512k nodes should be fine. If the cache runs out of nodes, new nodes are dynamically added.</dd> 
<dt><b>-e <i>active,inactive</i></b></dt> 
<dd>Sets the active and inactive flow expire values in s. The default is 300,60. <br/> <b>Active timeout:</b> A flow gets flushed to disk after this period even if it is still active. As a rule of thumb, it should correspond with the -t rotation value, in order to reflect continuous traffic in the flow files. <br/> <b>Inactive timeout:</b> A flow gets flushed to disk after being inactive for this number of seconds. It frees up node resources. <br/> On busy networks these values can be set to more aggressive timeouts.</dd> 
<dt><b>-I <i>IdentString ( capital letter i )</i></b></dt> 
<dd>Specifies an ident string, which describes the source e.g. the name of the interface or host. This string is put into the stat record to identify the source. Default is 'none'. Same is <a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1)</dd> 
<dt><b>-l <i>flowdir ( letter ell )</i></b></dt> 
<dd>Specifies the base directory to store the flow files. If a sub hierarchy is specified with -S the final directory is concatenated to <i>base_directory/sub_hierarchy</i>.</dd> 
<dt><b>-p <i>pcapdir</i></b></dt> 
<dd>Store network packets in pcap compatible files in this directory and rotate files the same as the flow files. Sub hierarchy directories are applied likewise.</dd> 
<dt><b>-H <i>&lt;host[/port]&gt;</i></b></dt> 
<dd>Send nfdump records to a remote nfcapd collector. Default port is 9995.</dd> 
<dt><b>-S <i>&lt;num&gt;</i></b></dt> 
<dd>Allows to specify an additional directory sub hierarchy to store the data files. The default is 0, no sub hierarchy, which means the files go directly in the base directory (-l). The base directory (-l) is concatenated with the specified sub hierarchy format to form the final data directory. For a full list of hierarchies see <a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1).</dd> 
<dt><b>-t <i>interval</i></b></dt> 
<dd>Specifies the time interval in seconds to rotate files. The default value is 300s ( 5min ). The smallest interval can be set to 2s. The intervals are in sync with wall clock.</dd> 
<dt><b>-P <i>pidfile</i></b></dt> 
<dd>Specify name of pidfile. Default is no pidfile.</dd> 
<dt><b>-D</b></dt> 
<dd>Daemon mode: fork to background and detach from terminal. Nfpcapd terminates on signal TERM, INT and HUP.</dd> 
<dt><b>-d</b></dt> 
<dd>De-duplicate packets with a window size of 4. This option is useful, if packets in a pcap file are duplicated for some unknown reason. If packets on multiple span ports are sent to the collector they got de-duplicated within the window size. Note: The de-duplication works on the IP layer to the end of the packet, which means layer 1 and VLAN/MPLS layers are stripped. If used together with -p, the resulting pcaps are de-duplicated as well.</dd> 
<dt><b>-E</b></dt> 
<dd>Verbose flow printing. Print flows on stdout, when flushed to disk. Use verbose printing only for debugging purpose in order to see if your setup works. Running nfpcapd in verbose mode limits processing bandwidth!</dd> 
<dt><b>-u <i>userid</i></b></dt> 
<dd>Change to the user <i>userid</i> as soon as possible. Only root is allowed to use this option. Uid/Gid is switched after opening the reading device.</dd> 
<dt><b>-g <i>groupid</i></b></dt> 
<dd>Change to the group <i>groupid</i> as soon as possible. Only root is allowed use this option. Uid/Gid is switched after opening the reading device.</dd> 
<dt><b>-o option[,option]</b></dt> 
<dd>Adds options to nfpcapd. Two options are available: <br/> <i>fat</i>	 Add Mac addresses, optional Vlan and MPLS labels. <br/> <i>payload</i> Add the payload bytes of the first packet of a connection.</dd> 
<dt><b>-z=lzo</b></dt> 
<dd>Compress flows. Use fast LZO1X-1 compression in output file.</dd> 
<dt><b>-z=bz2</b></dt> 
<dd>Compress flows. Use bz2 compression in output file. Note: not recommended while collecting</dd> 
<dt><b>-z=lz4[:level]</b></dt> 
<dd>Compress flows. Use LZ4 compression in output file.</dd> 
<dt><b>-z=zstd[:level]</b></dt> 
<dd>Compress flows. Use zstd compression in output file.</dd> 
<dt><b>-W <i>workers</i></b></dt> 
<dd>Sets the number of workers to compress flows. Defaults to 4. Must not be greater than the number of cores online. Useful for higher levels of compression for lz4 or zstd and large amount of flows per second.</dd> 
<dt><b>-V</b></dt> 
<dd>Print nfpcapd version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help text to stdout with all options and exit.</dd> 
<dt><b>'&lt;filter&gt;'</b></dt> 
<dd>Optional pcap compatible packet filter. The filter needs to be put within quotes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or 255 if initialization failed.</p> <h2>LOGGING</h2>
<p>nfpcapd logs to syslog with SYSLOG_FACILITY LOG_DAEMON. For normal operation level 'error' should be fine. More information is reported at level 'info'.</p>
<p>A small statistic about the collected flows, as well as errors are reported at the end of every interval to syslog with level 'info'.</p> <h2>EXAMPLES</h2>
<p>Read packets from interface eth0</p>
<p><b>nfpcapd -i eth0 -j -D -l /netflow/flows -S 2 -I any -P /var/run/nfpcapd.pid</b></p>
<p>Read packets from interface mx0 and store also packets in pcap files.</p>
<p><b>nfpcapd -i vmx0 -j -D -l /netflow/flows -p /netflow/caps</b></p>
<p>Send records to a remote host</p>
<p><b>nfpcapd -i eth1 -H 192.168.200.10/12344 -D -e 60,20</b></p> <h2>NOTES</h2>
<p>nfpcapd can store records either locally or send it to a remote host but not both at the same time. <br/> If records are sent to a remote nfcapd process, both programs nfcapd and nfpcapd must be of the same endian architecture (both big or little endian). nfpcapd uses netflow version 240 for sending flows.</p>
<p>The flow cache is checked in regular 10s intervals and expires flows according to the expire values. Expired flows are flushed and processed and nodes are freed up.</p>
<p>A smaller snaplen may improve performance, but may result in loss of information. The smallest snaplen of 54 bytes can process regular TCP/UDP/ICMP packets. In case of Vlan or MPLS labels, not enough information may be available for correct protocol decoding. Nfdump records may be incomplete and and set to 0.</p>
<p>If IP packets are fragmented, they are reassembled before processing. All IP fragments need to be reassembled in order to be passed to the next stage. If not all fragments are correctly assembled within 15s since the first fragment arrived, all fragments are discarded.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1), <a href="/docs/linux/man/1-nfdump/">nfdump</a>(1), <a href="/docs/linux/man/1-nfexpire/">nfexpire</a>(1)</p> <h2>BUGS</h2>
<p>No software without bugs! Please report any bugs back to me.</p>
