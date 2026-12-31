---

title: "qperf(1)"
name: "qperf"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qperf/"
description: "qperf – Measure RDMA and IP performance"
---

<p>qperf – Measure RDMA and IP performance</p> <h2>SYNOPSIS</h2>
<pre><code>qperf
qperf SERVERNODE [OPTIONS] TESTS</code></pre><h2>DESCRIPTION</h2>
<p>qperf measures bandwidth and latency between two nodes. It can work over TCP/IP as well as the RDMA transports. On one of the nodes, qperf is typically run with no arguments designating it the server node. One may then run qperf on a client node to obtain measurements such as bandwidth, latency and cpu utilization.</p>
<p>In its most basic form, qperf is run on one node in server mode by invoking it with no arguments. On the other node, it is run with two arguments: the name of the server node followed by the name of the test. A list of tests can be found in the section, TESTS. A variety of options may also be specified.</p>
<p>One can get more detailed information on qperf by using the --help option. Below are examples of using the --help option:</p>
<p> <br/> qperf --help examples Some examples of using qperf <br/> qperf --help opts Summary of options <br/> qperf --help options Description of options <br/> qperf --help tests Short summary and description of tests <br/> qperf --help TESTNAME More information on test TESTNAME</p> <h2>EXAMPLES</h2>
<p>In these examples, we first run qperf on a node called myserver in server mode by invoking it with no arguments. In all the subsequent examples, we run qperf on another node and connect to the server which we assume has a hostname of myserver.</p>
<dl> 
<dt>To run a TCP bandwidth and latency test:</dt> 
<dd>qperf myserver tcp_bw tcp_lat</dd> 
<dt>To run a SDP bandwidth test for 10 seconds:</dt> 
<dd>qperf myserver -t 10 sdp_bw</dd> 
<dt>To run a UDP latency test and then cause the server to terminate:</dt> 
<dd>qperf myserver udp_lat quit</dd> 
<dt>To measure the RDMA UD latency and bandwidth:</dt> 
<dd>qperf myserver ud_lat ud_bw</dd> 
<dt>To measure RDMA UC bi-directional bandwidth:</dt> 
<dd>qperf myserver rc_bi_bw</dd> 
<dt>To get a range of TCP latencies with a message size from 1 to 64K</dt> 
<dd>qperf myserver -oo msg_size:1:64K:*2 -vu tcp_lat</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ar</b>, <b>--access_recv</b> <i>OnOff</i></dt> 
<dd>If OnOff is non-zero, data is accessed once received. Otherwise, data is ignored. By default, OnOff is 0. This can help to mimic some applications.</dd> 
<dt><b>-ar1</b></dt> 
<dd>Cause received data to be accessed.</dd> 
<dt><b>-ap</b>, <b>--alt_port</b> <i>Port</i></dt> 
<dd>Set alternate path port. This enables automatic path failover.</dd> 
<dt><b>-lap</b>, <b>--loc_alt_port</b> <i>Port</i></dt> 
<dd>Set local alternate path port. This enables automatic path failover.</dd> 
<dt><b>-rap</b>, <b>--rem_alt_port</b> <i>Port</i></dt> 
<dd>Set remote alternate path port. This enables automatic path failover.</dd> 
<dt><b>-ca</b>, <b>--cpu_affinity</b> <i>PN</i></dt> 
<dd>Set cpu affinity to PN. CPUs are numbered sequentially from 0. If PN is &quot;any&quot;, any cpu is allowed otherwise the cpu is limited to the one specified.</dd> 
<dt><b>-lca</b>, <b>--loc_cpu_affinity</b> <i>PN</i></dt> 
<dd>Set local processor affinity to PN.</dd> 
<dt><b>-rca</b>, <b>--rem_cpu_affinity</b> <i>PN</i></dt> 
<dd>Set remote processor affinity to PN.</dd> 
<dt><b>-f</b>, <b>--flip</b> <i>OnOff</i></dt> 
<dd>If non-zero, cause sender and receiver to play opposite roles.</dd> 
<dt><b>-f1</b></dt> 
<dd>Cause sender and receiver to play opposite roles.</dd> 
<dt><b>-h</b>, <b>--help</b> <i>Topic</i></dt> 
<dd>Print out information about Topic. To see the list of topics, type qperf --help</dd> 
<dt><b>-H</b>, <b>--host</b> <i>Host</i></dt> 
<dd>Run test between the current node and the qperf running on node Host. This can also be specified as the first non-option argument.</dd> 
<dt><b>-i</b>, <b>--id</b> <i>Device:Port</i></dt> 
<dd>Use RDMA Device and Port.</dd> 
<dt><b>-li</b>, <b>--loc_id</b> <i>Device:Port</i></dt> 
<dd>Use local RDMA Device and Port.</dd> 
<dt><b>-ri</b>, <b>--rem_id</b> <i>Device:Port</i></dt> 
<dd>Use remote RDMA Device and Port.</dd> 
<dt><b>-lp</b>, <b>--listen_port</b> <i>Port</i></dt> 
<dd>Set the port we listen on to ListenPort. This must be set to the same port on both the server and client machines. The default value is 19765.</dd> 
<dt><b>-oo</b>, <b>--loop</b> <i>Var:Init:Last:Incr</i></dt> 
<dd>Run a test multiple times sequencing through a series of values. Var is the loop variable; Init is the initial value; Last is the value it must not exceed and Incr is the increment. It is useful to set the --verbose_used (-vu) option in conjunction with this option.</dd> 
<dt><b>-m</b>, <b>--msg_size</b> <i>Size</i></dt> 
<dd>Set the message size to Size. The default value varies by test. It is assumed that the value is specified in bytes however, a trailing kib or K, mib or M, or gib or G indicates that the size is being specified in kibibytes, mebibytes or gibibytes respectively while a trailing kb or k, mb or m, or gb or g indicates kilobytes, megabytes or gigabytes respectively.</dd> 
<dt><b>-mt</b>, <b>--mtu_size</b> <i>Size</i></dt> 
<dd>Set the MTU size. Only relevant to the RDMA UC/RC tests. Units are specified in the same manner as the --msg_size option.</dd> 
<dt><b>-n</b>, <b>--no_msgs</b> <i>N</i></dt> 
<dd>Set test duration by number of messages sent instead of time.</dd> 
<dt><b>-cp</b>, <b>--cq_poll</b> <i>OnOff</i></dt> 
<dd>Turn polling mode on or off. This is only relevant to the RDMA tests and determines whether they poll or wait on the completion queues. If OnOff is 0, they wait; otherwise they poll.</dd> 
<dt><b>-lcp</b>, <b>--loc_cq_poll</b> <i>OnOff</i></dt> 
<dd>Locally turn polling mode on or off.</dd> 
<dt><b>-rcp</b>, <b>--rem_cq_poll</b> <i>OnOff</i></dt> 
<dd>Remotely turn polling mode on or off.</dd> 
<dt><b>-cp1</b></dt> 
<dd>Turn polling mode on.</dd> 
<dt><b>-lcp1</b></dt> 
<dd>Turn local polling mode on.</dd> 
<dt><b>-rcp1</b></dt> 
<dd>Turn remote polling mode on.</dd> 
<dt><b>-ip</b>, <b>--ip_port</b> <i>Port</i></dt> 
<dd>Use Port to run the socket tests. This is different from --listen_port which is used for synchronization. This is only relevant for the socket tests and refers to the TCP/UDP/SDP/RDS/SCTP port that the test is run on.</dd> 
<dt><b>-e</b>, <b>--precision</b> <i>Digits</i></dt> 
<dd>Set the number of significant digits that are used to report results.</dd> 
<dt><b>-nr</b>, <b>--rd_atomic</b> <i>Max</i></dt> 
<dd>Set the number of in-flight operations that can be handled for a RDMA read or atomic operation to Max. This is only relevant to the RDMA Read and Atomic tests.</dd> 
<dt><b>-lnr</b>, <b>--loc_rd_atomic</b> <i>Max</i></dt> 
<dd>Set local read/atomic count.</dd> 
<dt><b>-rnr</b>, <b>--rem_rd_atomic</b> <i>Max</i></dt> 
<dd>Set remote read/atomic count.</dd> 
<dt><b>-sl</b>, <b>--service_level</b> <i>SL</i></dt> 
<dd>Set RDMA service level to SL. This is only used by the RDMA tests. The service level must be between 0 and 15. The default service level is 0.</dd> 
<dt><b>-lsl</b>, <b>--loc_service_level</b> <i>SL</i></dt> 
<dd>Set local service level.</dd> 
<dt><b>-rsl</b>, <b>--rem_service_level</b> <i>SL</i></dt> 
<dd>Set remote service level.</dd> 
<dt><b>-sb</b>, <b>--sock_buf_size</b> <i>Size</i></dt> 
<dd>Set the socket buffer size. This is only relevant to the socket tests.</dd> 
<dt><b>-lsb</b>, <b>--loc_sock_buf_size</b> <i>Size</i></dt> 
<dd>Set local socket buffer size.</dd> 
<dt><b>-rsb</b>, <b>--rem_sock_buf_size</b> <i>Size</i></dt> 
<dd>Set remote socket buffer size.</dd> 
<dt><b>-sp</b>, <b>--src_path_bits</b> <i>N</i></dt> 
<dd>Set source path bits. If the LMC is not zero, this will cause the connection to use a LID with the low order LMC bits set to N.</dd> 
<dt><b>-lsp</b>, <b>--loc_src_path_bits</b> <i>N</i></dt> 
<dd>Set local source path bits.</dd> 
<dt><b>-rsp</b>, <b>--rem_src_path_bits</b> <i>N</i></dt> 
<dd>Set remote source path bits.</dd> 
<dt><b>-sr</b>, <b>--static_rate</b> <i>Rate</i></dt> 
<dd>Force InfiniBand static rate. Rate can be one of: 2.5, 5, 10, 20, 30, 40, 60, 80, 120, 1xSDR (2.5 Gbps), 1xDDR (5 Gbps), 1xQDR (10 Gbps), 4xSDR (2.5 Gbps), 4xDDR (5 Gbps), 4xQDR (10 Gbps), 8xSDR (2.5 Gbps), 8xDDR (5 Gbps), 8xQDR (10 Gbps).</dd> 
<dt><b>-lsr</b>, <b>--loc_static_rate</b></dt> 
<dd>Force local InfiniBand static rate</dd> 
<dt><b>-rsr</b>, <b>--rem_static_rate</b></dt> 
<dd>Force remote InfiniBand static rate</dd> 
<dt><b>-t</b>, <b>--time</b> <i>Time</i></dt> 
<dd>Set test duration to Time. Specified in seconds however a trailing m, h or d indicates that the time is specified in minutes, hours or days respectively.</dd> 
<dt><b>-to</b>, <b>--timeout</b> <i>Time</i></dt> 
<dd>Set timeout to Time. This is the timeout used for various things such as exchanging messages. The default is 5 seconds.</dd> 
<dt><b>-lto</b>, <b>--loc_timeout</b> <i>Time</i></dt> 
<dd>Set local timeout to Time. This may be used on the server to set the timeout when initially exchanging data with each client. However, as soon as we receive the client's parameters, the client's remote timeout will override this parameter.</dd> 
<dt><b>-rto</b>, <b>--rem_timeout</b> <i>Time</i></dt> 
<dd>Set remote timeout to Time.</dd> 
<dt><b>-un</b>, <b>--unify_nodes</b></dt> 
<dd>Unify the nodes. Describe them in terms of local and remote rather than send and receive.</dd> 
<dt><b>-uu</b>, <b>--unify_units</b></dt> 
<dd>Unify the units that results are shown in. Uses the lowest common denominator. Helpful for scripts.</dd> 
<dt><b>-ub</b>, <b>--use_bits_per_sec</b></dt> 
<dd>Use bits/sec rather than bytes/sec when displaying networking speed.</dd> 
<dt><b>-cm</b>, <b>--use_cm</b> <i>OnOff</i></dt> 
<dd>Use the RDMA Connection Manager (CM) if OnOff is non-zero. It is necessary to use the CM for iWARP devices. The default is to establish the connection without using the CM. This only works for the tests that use the RC transport.</dd> 
<dt><b>-cm1</b></dt> 
<dd>Use RDMA Connection Manager.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Provide more detailed output. Turns on -vc, -vs, -vt and -vu.</dd> 
<dt><b>-vc</b>, <b>--verbose_conf</b></dt> 
<dd>Provide information on configuration.</dd> 
<dt><b>-vs</b>, <b>--verbose_stat</b></dt> 
<dd>Provide information on statistics.</dd> 
<dt><b>-vt</b>, <b>--verbose_time</b></dt> 
<dd>Provide information on timing.</dd> 
<dt><b>-vu</b>, <b>--verbose_used</b></dt> 
<dd>Provide information on parameters used.</dd> 
<dt><b>-vv</b>, <b>--verbose_more</b></dt> 
<dd>Provide even more detailed output. Turns on -vvc, -vvs, -vvt and -vvu.</dd> 
<dt><b>-vvc</b>, <b>--verbose_more_conf</b></dt> 
<dd>Provide more information on configuration.</dd> 
<dt><b>-vvs</b>, <b>--verbose_more_stat</b></dt> 
<dd>Provide more information on statistics.</dd> 
<dt><b>-vvt</b>, <b>--verbose_more_time</b></dt> 
<dd>Provide more information on timing.</dd> 
<dt><b>-vvu</b>, <b>--verbose_more_used</b></dt> 
<dd>Provide more information on parameters used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>The current version of qperf is printed.</dd> 
<dt><b>-ws</b>, <b>--wait_server</b> <i>Time</i></dt> 
<dd>If the server is not ready, continue to try connecting for Time seconds before giving up. The default is 5 seconds.</dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>conf</b></dt> 
<dd>Show configuration</dd> 
<dt><b>quit</b></dt> 
<dd>Cause the server to quit</dd> 
<dt><b>rds_bw</b></dt> 
<dd>RDS streaming one way bandwidth</dd> 
<dt><b>rds_lat</b></dt> 
<dd>RDS one way latency</dd> 
<dt><b>sctp_bw</b></dt> 
<dd>SCTP streaming one way bandwidth</dd> 
<dt><b>sctp_lat</b></dt> 
<dd>SCTP one way latency</dd> 
<dt><b>sdp_bw</b></dt> 
<dd>SDP streaming one way bandwidth</dd> 
<dt><b>sdp_lat</b></dt> 
<dd>SDP one way latency</dd> 
<dt><b>tcp_bw</b></dt> 
<dd>TCP streaming one way bandwidth</dd> 
<dt><b>tcp_lat</b></dt> 
<dd>TCP one way latency</dd> 
<dt><b>udp_bw</b></dt> 
<dd>UDP streaming one way bandwidth</dd> 
<dt><b>udp_lat</b></dt> 
<dd>UDP one way latency</dd> 
<dt><b>rc_bi_bw</b></dt> 
<dd>RC streaming two way bandwidth</dd> 
<dt><b>rc_bw</b></dt> 
<dd>RC streaming one way bandwidth</dd> 
<dt><b>rc_lat</b></dt> 
<dd>RC one way latency</dd> 
<dt><b>uc_bi_bw</b></dt> 
<dd>UC streaming two way bandwidth</dd> 
<dt><b>uc_bw</b></dt> 
<dd>UC streaming one way bandwidth</dd> 
<dt><b>uc_lat</b></dt> 
<dd>UC one way latency</dd> 
<dt><b>ud_bi_bw</b></dt> 
<dd>UD streaming two way bandwidth</dd> 
<dt><b>ud_bw</b></dt> 
<dd>UD streaming one way bandwidth</dd> 
<dt><b>ud_lat</b></dt> 
<dd>UD one way latency</dd> 
<dt><b>xrc_bi_bw</b></dt> 
<dd>XRC streaming two way bandwidth</dd> 
<dt><b>xrc_bw</b></dt> 
<dd>XRC streaming one way bandwidth</dd> 
<dt><b>xrc_lat</b></dt> 
<dd>XRC one way latency</dd> 
<dt><b>rc_rdma_read_bw</b></dt> 
<dd>RC RDMA read streaming one way bandwidth</dd> 
<dt><b>rc_rdma_read_lat</b></dt> 
<dd>RC RDMA read one way latency</dd> 
<dt><b>rc_rdma_write_bw</b></dt> 
<dd>RC RDMA write streaming one way bandwidth</dd> 
<dt><b>rc_rdma_write_lat</b></dt> 
<dd>RC RDMA write one way latency</dd> 
<dt><b>rc_rdma_write_poll_lat</b></dt> 
<dd>RC RDMA write one way polling latency</dd> 
<dt><b>uc_rdma_write_bw</b></dt> 
<dd>UC RDMA write streaming one way bandwidth</dd> 
<dt><b>uc_rdma_write_lat</b></dt> 
<dd>UC RDMA write one way latency</dd> 
<dt><b>uc_rdma_write_poll_lat</b></dt> 
<dd>UC RDMA write one way polling latency</dd> 
<dt><b>rc_compare_swap_mr</b></dt> 
<dd>RC compare and swap messaging rate</dd> 
<dt><b>rc_fetch_add_mr</b></dt> 
<dd>RC fetch and add messaging rate</dd> 
<dt><b>ver_rc_compare_swap</b></dt> 
<dd>Verify RC compare and swap</dd> 
<dt><b>ver_rc_fetch_add</b></dt> 
<dd>Verify RC fetch and add</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Johann George.</p> <h2>BUGS</h2>
<p>None of the RDMA tests are available if qperf is compiled without the RDMA libraries. None of the XRC tests are available if qperf is compiled without the XRC extensions. The -f option is not yet implemented in many of the tests.</p>
