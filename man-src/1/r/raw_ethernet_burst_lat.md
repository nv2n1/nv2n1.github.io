---
title: "raw_ethernet_burst_lat(1)"
name: "raw_ethernet_burst_lat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raw_ethernet_burst_lat/"
description: "raw_ethernet_burst_lat – benchmarks for various types of infinabnd performance"
---

<p>ib_write_bw, ib_read_bw, ib_send_bw, ib_atomic_bw, ib_write_lat, ib_read_lat, ib_send_lat, ib_atomic_lat, raw_ethernet_bw, raw_ethernet_lat, raw_ethernet_burst_lat, raw_ethernet_fs_rate – benchmarks for various types of infinabnd performance</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>Perftest is a package that includes various benchmarks that measures</dt> 
<dd>different metrics &amp; verbs performance which include many different options and modes.</dd>
</dl> <h3>RUNNING TESTS</h3>
<dl> 
<dt><b>Server:</b></dt> 
<dd>./&lt;test name&gt; &lt;options&gt;</dd> 
<dt><b>Client:</b></dt> 
<dd>./&lt;test name&gt; &lt;options&gt; &lt;server IP address&gt;</dd> 
<dt><b>Examples:</b></dt> 
<dd>1- Running bidirectional bandwidth test using Write verb for 5 seconds with 8388608 as a message size and 3 qps: <br/> Server: ./ib_write_bw -s 8388608 -b -D 5 -q 3 <br/> Client: ./ib_write_bw -s 8388608 -b -D 5 -q 3 1.1.1.2 <p> <br/> 2- Running latency test using Read verb for 5000 iterations with 32 as a message size: <br/> Server: ./ib_read_lat -s 32 -n 5000 <br/> Client: ./ib_read_lat -s 32 -n 5000 192.168.0.1</p>  </dd>
</dl> <h3>IMPORTANT NOTES</h3>
<dl> 
<dt> <br/> 1- The options that specific to modes in perftest must be the same for both server and client.</dt> 
<dd>2- Perftest applications may need to be ran with sudo when running from non root. <br/> 3- Perftest applications usually installed to the /usr/bin/. <br/> 4- Perftest may print some failures with syndroms to the stderr, perftest get those errors from rdma-core.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Lists the available options to the screen.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Run sizes from 2 till 2^23. <br/> Not relevant for Atomic and RawEth.</dd> 
<dt><b>-A, --atomic_type=&lt;type&gt;</b></dt> 
<dd>Type of atomic operation from {CMP_AND_SWAP,FETCH_AND_ADD} (default FETCH_AND_ADD). <br/> Relevant only for Atomic.</dd> 
<dt><b>-b, --bidirectional</b></dt> 
<dd>Measure bidirectional bandwidth (default unidirectional). <br/> Relevant only for BW.</dd> 
<dt><b>-c, --connection=&lt;RC/XRC/UC/UD/DC/SRD&gt;</b></dt> 
<dd>Connection type RC/XRC/UC/UD/DC/SRD (default RC). <br/> UD relevant only for Send verb. <br/> SRD relevant only for Read, Write and Send verbs. <br/> UC relevant only for Write and Send verbs. <br/> Not relevant for RawEth.</dd> 
<dt><b>--log_dci_streams=&lt;log_num_dci_stream_channels&gt; (default 0)</b></dt> 
<dd>Run DC initiator as DCS instead of DCI with &lt;log_num dci_stream_channels&gt;. <br/> Not relevant for RawEth. <br/> System support required.</dd> 
<dt><b>--log_active_dci_streams=&lt;log_num_active_dci_stream_channels&gt; (default log_num_dci_stream_channels)</b></dt> 
<dd>Not relevant for RawEth. <br/> System support required.</dd> 
<dt><b>--aes_xts</b></dt> 
<dd>Runs traffic with AES_XTS feature (encryption). <br/> Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--encrypt_on_tx</b></dt> 
<dd>Runs traffic with encryption on tx (default decryption on tx). <br/> Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--sig_before</b></dt> 
<dd>Puts signature on data before encrypting it (default after). <br/> Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--aes_block_size=&lt;512,520,4048,4096,4160&gt; (default 512)</b></dt> 
<dd>Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--data_enc_keys_number=&lt;number of data encryption keys&gt; (default 1)</b></dt> 
<dd>Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--kek_path &lt;path to the key encryption key file&gt;</b></dt> 
<dd>Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--credentials_path &lt;path to the credentials file&gt;</b></dt> 
<dd>Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>--data_enc_key_app_path &lt;path to the data encryption key app&gt;</b></dt> 
<dd>Not relevant for RawEth and Write latency. <br/> System support required.</dd> 
<dt><b>-C, --report-cycles</b></dt> 
<dd>Report times in cpu cycle units (default microseconds). <br/> Relevant only for latency.</dd> 
<dt><b>-d, --ib-dev=&lt;dev&gt;</b></dt> 
<dd>Use IB device &lt;dev&gt; (default first device found).</dd> 
<dt><b>-D, --duration</b></dt> 
<dd>Run test for a customized period of seconds.</dd> 
<dt><b>-e, --events</b></dt> 
<dd>Sleep on CQ events (default poll). <br/> Not relevant for Write and RawEth.</dd> 
<dt><b>-X, --vector=&lt;completion vector&gt;</b></dt> 
<dd>Set &lt;completion vector&gt; used for events. <br/> Not relevant for Write and RawEth.</dd> 
<dt><b>-f, --margin</b></dt> 
<dd>measure results within margins. (default=2sec).</dd> 
<dt><b>-F, --CPU-freq</b></dt> 
<dd>Do not show a warning even if cpufreq_ondemand module is loaded, and cpu-freq is not on max.</dd> 
<dt><b>-g, --mcg</b></dt> 
<dd>Send messages to multicast group with 1 QP attached to it. <br/> When there is no multicast gid specified, a default IPv6 typed gid '255:1:0:0:0:2:201:133:0:0:0:0:0:0:0:0' will be used. <br/> Relevant only for send non fsRate.</dd> 
<dt><b>-H, --report-histogram</b></dt> 
<dd>Print out all results (default print summary only). <br/> Relevant only for latency and raw_ethernet_fs_rate.</dd> 
<dt><b>-i, --ib-port=&lt;port&gt;</b></dt> 
<dd>Use port &lt;port&gt; of IB device (default 1).</dd> 
<dt><b>-I, --inline_size=&lt;size&gt;</b></dt> 
<dd>Max size of message to be sent in inline. <br/> Not relevant for Read and Atomic.</dd> 
<dt><b>-l, --post_list=&lt;list size&gt;</b></dt> 
<dd>Post list of send WQEs of &lt;list size&gt; size (instead of single post). <br/> Relevant only for BW and raw_ethernet_burst_lat.</dd> 
<dt><b>--recv_post_list=&lt;list size&gt;</b></dt> 
<dd>Post list of receive WQEs of &lt;list size&gt; size (instead of single post). <br/> Relevant only for BW and raw_ethernet_burst_lat.</dd> 
<dt><b>-L, --hop_limit=&lt;hop_limit&gt;</b></dt> 
<dd>Set hop limit value (ttl for IPv4 RawEth QP). Values 0-255 (default 64). <br/> Relevant only for RawEth <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>-m, --mtu=&lt;mtu&gt;</b></dt> 
<dd>MTU size : 64 - 9600 (default port mtu) for RawEth else 256 - 4096. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>-M, --MGID=&lt;multicast_gid&gt;</b></dt> 
<dd>In multicast, uses &lt;multicast_gid&gt; as the group MGID. <br/> &lt;multicast_gid&gt; can be either decimal or hexadecimal, e.g. regarding the IPv4 224.0.0.30 : <br/> Decimal: 0:0:0:0:0:0:0:0:0:0:255:255:224:0:0:30 , Hexadecimal: 0:0:0:0:0:0:0:0:0:0:0xff:0xff:0xe0:0:0:0x1e <br/> Relevant only for send non fsRate.</dd> 
<dt><b>-n, --iters=&lt;iters&gt;</b></dt> 
<dd>Number of exchanges (at least 5, default for write 5000 else 1000 ).</dd> 
<dt><b>-N, --noPeak</b></dt> 
<dd>Cancel peak-bw calculation (default with peak up to iters=20000). <br/> Relevant only for bandwidth.</dd> 
<dt><b>-o, --outs=&lt;num&gt;</b></dt> 
<dd>Relevant only for Read and Atomic.</dd> 
<dt><b>-O, --dualport</b></dt> 
<dd>Run test in dual-port mode. <br/> Not relevant for RawEth. <br/> Relevant only for bandwidth. <br/> System support required.</dd> 
<dt><b>-p, --port=&lt;port&gt;</b></dt> 
<dd>Listen on/connect to port &lt;port&gt; (default 18515).</dd> 
<dt><b>-q, --qp=&lt;num of qp's&gt;</b></dt> 
<dd>Num of qp's(default 1). <br/> Relevant only for bandwidth.</dd> 
<dt><b>-Q, --cq-mod</b></dt> 
<dd>Generate Cqe only after &lt;--cq-mod&gt; completion. <br/> Relevant only for bandwidth.</dd> 
<dt><b>-r, --rx-depth=&lt;dep&gt;</b></dt> 
<dd>Rx queue size (default 512), if using srq, rx-depth controls max-wr size of the srq. <br/> Relevant only for send non fsRate.</dd> 
<dt><b>-R, --rdma_cm</b></dt> 
<dd>Connect QPs with rdma_cm and run test on those QPs. <br/> Not relevant for RawEth.</dd> 
<dt><b>-s, --size=&lt;size&gt;</b></dt> 
<dd>Size of message to exchange (default 65536 for bw, for lat 2). <br/> Not relevant for Atomic.</dd> 
<dt><b>-S, --sl=&lt;sl&gt;</b></dt> 
<dd>SL (default 0). <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>-t, --tx-depth=&lt;dep&gt;</b></dt> 
<dd>Size of tx queue (default 128 for bw else 1). <br/> Relevant only for bw and raw_ethernet_burst_lat.</dd> 
<dt><b>-T, --tos=&lt;tos value&gt;</b></dt> 
<dd>Set &lt;tos_value&gt; to RDMA-CM QPs. available only with -R flag. values 0-256 (default off). <br/> Not relevant for RawEth</dd> 
<dt><b>-u, --qp-timeout=&lt;timeout&gt;</b></dt> 
<dd>QP timeout, timeout value is 4 usec * 2 ^(timeout), default 14.</dd> 
<dt><b>-U, --report-unsorted</b></dt> 
<dd>(implies -H) print out unsorted results (default sorted). <br/> Relevant only for latency and raw_ethernet_burst_lat and raw_ethernet_fs_rate.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display perftest version number.</dd> 
<dt><b>-W, --report-counters=&lt;list of counter names&gt;</b></dt> 
<dd>Report performance counter change (example: counters/port_xmit_data,hw_counters/out_of_buffer).</dd> 
<dt><b>-x, --gid-index=&lt;index&gt;</b></dt> 
<dd>Test uses GID with GID index. <br/> Not relevant for RawEth.</dd> 
<dt><b>-z, --comm_rdma_cm</b></dt> 
<dd>Communicate with rdma_cm module to exchange data - use regular QPs. <br/> Not relevant for RawEth.</dd> 
<dt><b>--out_json</b></dt> 
<dd>Save the report in a json file.</dd> 
<dt><b>--out_json_file=&lt;file&gt;</b></dt> 
<dd>Name of the report json file. (Default: &quot;perftest_out.json&quot; in the working directory).</dd> 
<dt><b>--cpu_util</b></dt> 
<dd>Show CPU Utilization in report, valid only in Duration mode.</dd> 
<dt><b>--dlid</b></dt> 
<dd>Set a Destination LID instead of getting it from the other side. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--dont_xchg_versions</b></dt> 
<dd>Do not exchange versions and MTU with other side. <br/> Not relevant for RawEth.</dd> 
<dt><b>--force-link=&lt;value&gt;</b></dt> 
<dd>Force the link(s) to a specific type: IB or Ethernet. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--use-srq</b></dt> 
<dd>Use a Shared Receive Queue. --rx-depth controls max-wr size of the SRQ. <br/> Relevant only for Send.</dd> 
<dt><b>--ipv6</b></dt> 
<dd>Use IPv6 GID. Default is IPv4. <br/> Not relevant for RawEth.</dd> 
<dt><b>--ipv6-addr=&lt;IPv6&gt;</b></dt> 
<dd>Use IPv6 address for parameters negotiation. Default is IPv4. <br/> Not relevant for RawEth.</dd> 
<dt><b>--bind_source_ip</b></dt> 
<dd>Source IP of the interface used for connection establishment. By default taken from routing table. <br/> Not relevant for RawEth.</dd> 
<dt><b>--latency_gap=&lt;delay_time&gt;</b></dt> 
<dd>delay time between each post send. <br/> Relevant only for latency.</dd> 
<dt><b>--mmap=file</b></dt> 
<dd>Use an mmap'd file as the buffer for testing P2P transfers. <br/> Not relevant for RawEth.</dd> 
<dt><b>--mmap-offset=&lt;offset&gt;</b></dt> 
<dd>The mmap offset. <br/> Not relevant for RawEth.</dd> 
<dt><b>--mr_per_qp</b></dt> 
<dd>Create memory region for each qp. <br/> Relevant only for bandwidth.</dd> 
<dt><b>--odp</b></dt> 
<dd>Use On Demand Paging instead of Memory Registration. <br/> System support required.</dd> 
<dt><b>--output=&lt;units&gt;</b></dt> 
<dd>Set verbosity output level: bandwidth , message_rate, latency. <br/> Latency measurement is Average calculation. <br/> bw (bandwidth / message_rate), latency (latency).</dd> 
<dt><b>--payload_file_path=&lt;payload_txt_file_path&gt;</b></dt> 
<dd>Set the payload by passing a txt file containing a pattern in the next form(little endian): '0xaaaaaaaa, 0xbbbbbbbb, ... <br/> Not relevant for RawEth and Write latency.</dd> 
<dt><b>--use_old_post_send</b></dt> 
<dd>Use old post send flow (ibv_post_send).</dd> 
<dt><b>--perform_warm_up</b></dt> 
<dd>Perform some iterations before start measuring in order to warming-up memory cache. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--pkey_index=&lt;pkey index&gt;</b></dt> 
<dd>PKey index to use for QP. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--report-both</b></dt> 
<dd>Report RX &amp; TX results separately on Bidirectional BW tests. <br/> Relevant only for bidirectional bandwidth.</dd> 
<dt><b>--report_gbits</b></dt> 
<dd>Report Max/Average BW of test in Gbit/sec (instead of MiB/sec). <br/> Relevant only for bandwidth.</dd> 
<dt><b>--report-per-port</b></dt> 
<dd>Report BW data on both ports when running Dualport and Duration mode. <br/> Not relevant for RawEth. <br/> System support required.</dd> 
<dt><b>--reversed</b></dt> 
<dd>Reverse traffic direction - Server send to client.</dd> 
<dt><b>--run_infinitely</b></dt> 
<dd>Run test forever, print results every &lt;duration&gt; seconds.</dd> 
<dt><b>--retry_count=&lt;value&gt;</b></dt> 
<dd>Set retry count value in rdma_cm mode. <br/> Relevant only for rdma_cm mode. <br/> Not relevant for RawEth.</dd> 
<dt><b>--tclass=&lt;value&gt;</b></dt> 
<dd>Set the Traffic Class in GRH (if GRH is in use). <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--use-null-mr</b></dt> 
<dd>Allocate a null memory region for the client with <b><a href="/docs/linux/man/3-ibv_alloc_null_mr/">ibv_alloc_null_mr</a></b>(3)</dd> 
<dt><b>--use_cuda=&lt;cuda device id&gt;</b></dt> 
<dd>Use CUDA specific device for GPUDirect RDMA testing. <br/> Not relevant for raw_ethernet_fs_rate. <br/> System support required.</dd> 
<dt><b>--use_cuda_bus_id=&lt;cuda full BUS id&gt;</b></dt> 
<dd>Use CUDA specific device, based on its full PCIe address, for GPUDirect RDMA testing. <br/> Not relevant for raw_ethernet_fs_rate. <br/> System support required.</dd> 
<dt><b>--use_cuda_dmabuf</b></dt> 
<dd>Use CUDA DMA-BUF for GPUDirect RDMA testing. <br/> Not relevant for raw_ethernet_fs_rate. <br/> System support required.</dd> 
<dt><b>--use_hl=&lt;hl device id&gt;</b></dt> 
<dd>Use HabanaLabs specific device for HW accelerator direct RDMA testing. <br/> System support required.</dd> 
<dt><b>--use_neuron=&lt;logical neuron core id&gt;</b></dt> 
<dd>Use Neuron specific device for HW accelerator direct RDMA testing. <br/> System support required.</dd> 
<dt><b>--use_neuron_dmabuf</b></dt> 
<dd>Use Neuron DMA-BUF for HW accelerator direct RDMA testing. <br/> System support required.</dd> 
<dt><b>--use_rocm=&lt;rocm device id&gt;</b></dt> 
<dd>Use selected ROCm device for GPUDirect RDMA testing. <br/> Not relevant for raw_ethernet_fs_rate. <br/> System support required.</dd> 
<dt><b>--use_hugepages</b></dt> 
<dd>Use Hugepages instead of contig, memalign allocations. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--wait_destroy=&lt;seconds&gt;</b></dt> 
<dd>Wait &lt;seconds&gt; before destroying allocated resources (QP/CQ/PD/MR..). <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--disable_pcie_relaxed</b></dt> 
<dd>Disable PCIe relaxed ordering. <br/> Relevant only for bandwidth and raw_ethernet_burst_lat. <br/> System support required.</dd> 
<dt><b>--burst_size=&lt;size&gt;</b></dt> 
<dd>Set the amount of messages to send in a burst when using rate limiter. <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--typical_pkt_size=&lt;bytes&gt;</b></dt> 
<dd>Set the size of packet to send in a burst. Only supports PP rate limiter. <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--rate_limit=&lt;rate&gt;</b></dt> 
<dd>Set the maximum rate of sent packages. default unit is [Gbps]. use --rate_units to change that. <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--rate_units=&lt;units&gt;</b></dt> 
<dd>[Mgp] Set the units for rate limit to MiBps (M), Gbps (g) or pps (p). default is Gbps (g). <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--rate_limit_type=&lt;type&gt;</b></dt> 
<dd>[HW/SW/PP] Limit the QP's by HW, PP or by SW. Disabled by default. When rate_limit is not specified HW limit is Default. <br/> Relevant only for bandwidth and raw_ethernet_burst_lat.</dd> 
<dt><b>--use_ooo</b></dt> 
<dd>Use out of order data placement. <br/> System support required.</dd> 
<dt><b>--write_with_imm</b></dt> 
<dd>Use write-with-immediate verb instead of write. <br/> Write tests only.</dd>
</dl> <h3>RawEth only options</h3>
<dl> 
<dt><b>-B, --source_mac</b></dt> 
<dd>Source MAC address by this format XX:XX:XX:XX:XX:XX **MUST** be entered.</dd> 
<dt><b>-E, --dest_mac</b></dt> 
<dd>Destination MAC address by this format XX:XX:XX:XX:XX:XX **MUST** be entered.</dd> 
<dt><b>-G, --use_rss</b></dt> 
<dd>Use RSS on server side. need to open 2^x qps (using -q flag. default is -q 2). open 2^x clients that transmit to this server.</dd> 
<dt><b>-J, --dest_ip</b></dt> 
<dd>Destination ip address by this format X.X.X.X for IPv4 or X:X:X:X:X:X for IPv6 (using to send packets with IP header). <br/> System support required for IPv6.</dd> 
<dt><b>-j, --source_ip</b></dt> 
<dd>Source ip address by this format X.X.X.X for IPv4 or X:X:X:X:X:X for IPv6 (using to send packets with IP header). <br/> System support required for IPv6.</dd> 
<dt><b>-K, --dest_port</b></dt> 
<dd>Destination port number (using to send packets with UDP header as default, or you can use --tcp flag to send TCP Header).</dd> 
<dt><b>-k, --source_port</b></dt> 
<dd>Source port number (using to send packets with UDP header as default, or you can use --tcp flag to send TCP Header).</dd> 
<dt><b>-Y, --ethertype</b></dt> 
<dd>Ethertype value in the ethernet frame by this format 0xXXXX.</dd> 
<dt><b>-Z, --server</b></dt> 
<dd>Choose server side for the current machine (--server/--client must be selected ).</dd> 
<dt><b>--vlan_en</b></dt> 
<dd>Insert vlan tag in ethernet header.</dd> 
<dt><b>--vlan_pcp</b></dt> 
<dd>Specify vlan_pcp value for vlan tag, 0~7. 8 means different vlan_pcp for each packet.</dd> 
<dt><b>-P, --client</b></dt> 
<dd>Choose client side for the current machine (--server/--client must be selected). <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>-v, --mac_fwd</b></dt> 
<dd>Run mac forwarding test. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--flows</b></dt> 
<dd>Set number of TCP/UDP flows, starting from &lt;src_port, dst_port&gt;. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--flows_burst</b></dt> 
<dd>Set number of burst size per TCP/UDP flow. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--promiscuous</b></dt> 
<dd>Run promiscuous mode. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--reply_every</b></dt> 
<dd>In latency test, receiver pong after number of received pings. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--sniffer</b></dt> 
<dd>Run sniffer mode. <br/> Not relevant for raw_ethernet_fs_rate. <br/> System support required.</dd> 
<dt><b>--flow_label=&lt;fl0, fl1,...&gt;</b></dt> 
<dd>IPv6 flow label. <br/> Not relevant for raw_ethernet_fs_rate.</dd> 
<dt><b>--tcp</b></dt> 
<dd>Send TCP Packets. must include IP and Ports information.</dd> 
<dt><b>--raw_ipv6</b></dt> 
<dd>Send IPv6 Packets. <br/> System support required.</dd> 
<dt><b>--raw_mcast.</b></dt> 
<dd>Relevant only for bandwidth.</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt><b>Hassan Khadour &lt;hkhadour@nvidia.com&gt;</b></dt> 
 
<dt><b>Talat Batheesh &lt;talatb@nvidia.com&gt;</b></dt> 

</dl>
