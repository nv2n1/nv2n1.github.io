---
title: "sctp(4)"
name: "sctp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sctp/"
description: "sctp – Internet Stream Control Transmission Protocol"
---

<p><code>sctp</code> – Internet Stream Control Transmission Protocol</p> <h2>SYNOPSIS</h2>
<p>options SCTP options SCTP_SUPPORT</p><pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int
socket(AF_INET, SOCK_STREAM, IPPROTO_SCTP);
int
socket(AF_INET, SOCK_SEQPACKET, IPPROTO_SCTP);</code></pre><h2>DESCRIPTION</h2>
<p>The SCTP protocol provides reliable, flow-controlled, two-way transmission of data. It is a message oriented protocol and can support the <code>SOCK_STREAM</code> and <code>SOCK_SEQPACKET</code> abstractions. SCTP uses the standard Internet address format and, in addition, provides a per-host collection of “port addresses”. Thus, each address is composed of an Internet address specifying the host and network, with a specific SCTP port on the host identifying the peer entity.</p>
<p>There are two models of programming in SCTP. The first uses the <code>SOCK_STREAM</code> abstraction. In this abstraction sockets utilizing the SCTP protocol are either “active” or “passive”. Active sockets initiate connections to passive sockets. By default, SCTP sockets are created active; to create a passive socket, the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call must be used after binding the socket with the <a href="/docs/linux/man/2-bind/">bind</a>(2) or <a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a>(3) system calls. Only passive sockets may use the <a href="/docs/linux/man/2-accept/">accept</a>(2) call to accept incoming connections. Only active sockets may use the <a href="/docs/linux/man/2-connect/">connect</a>(2) call to initiate connections.</p>
<p>The other abstraction <code>SOCK_SEQPACKET</code> provides a “connectionless” mode of operation in that the user may send to an address (using any of the valid send calls that carry a socket address) and an association will be setup implicitly by the underlying SCTP transport stack. This abstraction is the only one capable of sending data on the third leg of the four-way handshake. A user must still call <a href="/docs/linux/man/2-listen/">listen</a>(2) to allow the socket to accept connections. Calling <a href="/docs/linux/man/2-listen/">listen</a>(2) however does not restrict the user from still initiating implicit connections to other peers.</p>
<p>The SCTP protocol directly supports multi-homing. So when binding a socket with the “wildcard” address <code>INADDR_ANY</code>, the SCTP stack will inform the peer about all of the local addresses that are deemed in scope of the peer. The peer will then possibly have multiple paths to reach the local host.</p>
<p>The SCTP transport protocol is also multi-streamed. Multi-streaming refers to the ability to send sub-ordered flows of messages. A user performs this by specifying a specific stream in one of the extended send calls such as the <a href="/docs/linux/man/3-sctp_send/">sctp_send</a>(3) function call. Sending messages on different streams will allow parallel delivery of data i.e., a message loss in stream 1 will not block the delivery of messages sent in stream 2.</p>
<p>The SCTP transport protocol also provides a unordered service as well. The unordered service allows a message to be sent and delivered with no regard to the ordering of any other message.</p>
<p>The SCTP kernel implementation may either be compiled into the kernel, or loaded dynamically as a module. To support dynamic loading of the stack, the kernel must be compiled with <code>options SCTP_SUPPORT</code>.</p> <h3>Extensions</h3>
<p>The FreeBSD implementation of SCTP also supports the following extensions:</p>
<dl> 
<dt>sctp partial reliability</dt> 
<dd>This extension allows one to have message be skipped and not delivered based on some user specified parameters.</dd> 
<dt>sctp dynamic addressing</dt> 
<dd>This extension allows addresses to be added and deleted dynamically from an existing association.</dd> 
<dt>sctp authentication</dt> 
<dd>This extension allows the user to authenticate specific peer chunks (including data) to validate that the peer who sent the message is in fact the peer who setup the association. A shared key option is also provided for so that two stacks can pre-share keys.</dd> 
<dt>packet drop</dt> 
<dd>Some routers support a special satellite protocol that will report losses due to corruption. This allows retransmissions without subsequent loss in bandwidth utilization.</dd> 
<dt>stream reset</dt> 
<dd>This extension allows a user on either side to reset the stream sequence numbers used by any or all streams.</dd>
</dl> <h3>Socket Options</h3>
<p>SCTP supports a number of socket options which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) or <a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a>(3):</p>
<dl> 
<dt><code>SCTP_NODELAY</code></dt> 
<dd>Under most circumstances, SCTP sends data when it is presented; when outstanding data has not yet been acknowledged, it gathers small amounts of output to be sent in a single packet once an acknowledgement is received. For some clients, such as window systems that send a stream of mouse events which receive no replies, this packetization may cause significant delays. The boolean option <code>SCTP_NODELAY</code> defeats this algorithm.</dd> 
<dt><code>SCTP_RTOINFO</code></dt> 
<dd>This option returns specific information about an associations “Retransmission Time Out”. It can also be used to change the default values.</dd> 
<dt><code>SCTP_ASSOCINFO</code></dt> 
<dd>This option returns specific information about the requested association.</dd> 
<dt><code>SCTP_INITMSG</code></dt> 
<dd>This option allows you to get or set the default sending parameters when an association is implicitly setup. It allows you to change such things as the maximum number of streams allowed inbound and the number of streams requested of the peer.</dd> 
<dt><code>SCTP_AUTOCLOSE</code></dt> 
<dd>For the one-to-many model (<code>SOCK_SEQPACKET</code>) associations are setup implicitly. This option allows the user to specify a default number of idle seconds to allow the association be maintained. After the idle timer (where no user message have been sent or have been received from the peer) the association will be gracefully closed. The default for this value is 0, or unlimited (i.e., no automatic close).</dd> 
<dt><code>SCTP_SET_PEER_PRIMARY_ADDR</code></dt> 
<dd>The dynamic address extension allows a peer to also request a particular address of its be made into the primary address. This option allows the caller to make such a request to a peer. Note that if the peer does not also support the dynamic address extension, this call will fail. Note the caller must provide a valid local address that the peer has been told about during association setup or dynamically.</dd> 
<dt><code>SCTP_PRIMARY_ADDR</code></dt> 
<dd>This option allows the setting of the primary address that the caller wishes to send to. The caller provides the address of a peer that is to be made primary.</dd> 
<dt><code>SCTP_ADAPTATION_LAYER</code></dt> 
<dd>The dynamic address extension also allows a user to pass a 32 bit opaque value upon association setup. This option allows a user to set or get this value.</dd> 
<dt><code>SCTP_DISABLE_FRAGMENTS</code></dt> 
<dd>By default SCTP will fragment user messages into multiple pieces that will fit on the network and then later, upon reception, reassemble the pieces into a single user message. If this option is enabled instead, any send that exceeds the path maximum transfer unit (P-MTU) will fail and the message will NOT be sent.</dd> 
<dt><code>SCTP_PEER_ADDR_PARAMS</code></dt> 
<dd>This option will allow a user to set or get specific peer address parameters.</dd> 
<dt><code>SCTP_DEFAULT_SEND_PARAM</code></dt> 
<dd>When a user does not use one of the extended send calls (e.g., <a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a>(3)) a set of default values apply to each send. These values include things like the stream number to send to as well as the per-protocol id. This option lets a caller both get and set these values. If the user changes these default values, then these new values will be used as the default whenever no information is provided by the sender (i.e., the non-extended API is used).</dd> 
<dt><code>SCTP_EVENTS</code></dt> 
<dd>SCTP has non-data events that it can communicate to its application. By default these are all disabled since they arrive in the data path with a special flag <code>MSG_NOTIFICATION</code> set upon the received message. This option lets a caller both get what events are current being received as well as set different events that they may be interested in receiving.</dd> 
<dt><code>SCTP_I_WANT_MAPPED_V4_ADDR</code></dt> 
<dd>SCTP supports both IPV4 and IPV6. An association may span both IPV4 and IPV6 addresses since SCTP is multi-homed. By default, when opening an IPV6 socket, when data arrives on the socket from a peer's V4 address the V4 address will be presented with an address family of AF_INET. If this is undesirable, then this option can be enabled which will then convert all V4 addresses into mapped V6 representations.</dd> 
<dt><code>SCTP_MAXSEG</code></dt> 
<dd>By default SCTP chooses its message fragmentation point based upon the smallest P-MTU of the peer. This option lets the caller set it to a smaller value. Note that while the user can change this value, if the P-MTU is smaller than the value set by the user, then the P-MTU value will override any user setting.</dd> 
<dt><code>SCTP_DELAYED_ACK_TIME</code></dt> 
<dd>This option lets the user both set and get the delayed ack time (in milliseconds) that SCTP is using. The default is 200 milliseconds.</dd> 
<dt><code>SCTP_PARTIAL_DELIVERY_POINT</code></dt> 
<dd>SCTP at times may need to start delivery of a very large message before the entire message has arrived. By default SCTP waits until the incoming message is larger than one fourth of the receive buffer. This option allows the stacks value to be overridden with a smaller value.</dd> 
<dt><code>SCTP_FRAGMENT_INTERLEAVE</code></dt> 
<dd>SCTP at times will start partial delivery (as mentioned above). In the normal case successive reads will continue to return the rest of the message, blocking if needed, until all of that message is read. However this means other messages may have arrived and be ready for delivery and be blocked behind the message being partially delivered. If this option is enabled, when a partial delivery message has no more data to be received, then a subsequent read may return a different message that is ready for delivery. By default this option is off since the user must be using the extended API's to be able to tell the difference between messages (via the stream and stream sequence number).</dd> 
<dt><code>SCTP_AUTH_CHUNK</code></dt> 
<dd>By default only the dynamic addressing chunks are authenticated. This option lets a user request an additional chunk be authenticated as well. Note that successive calls to this option will work and continue to add more chunks that require authentication. Note that this option only effects future associations and not existing ones.</dd> 
<dt><code>SCTP_AUTH_KEY</code></dt> 
<dd>This option allows a user to specify a shared key that can be later used to authenticate a peer.</dd> 
<dt><code>SCTP_HMAC_IDENT</code></dt> 
<dd>This option will let you get or set the list of HMAC algorithms used to authenticate peers. Note that the HMAC values are in priority order where the first HMAC identifier is the most preferred and the last is the least preferred.</dd> 
<dt><code>SCTP_AUTH_ACTIVE_KEY</code></dt> 
<dd>This option allows you to make a key active for the generation of authentication information. Note that the peer must have the same key or else the data will be discarded.</dd> 
<dt><code>SCTP_AUTH_DELETE_KEY</code></dt> 
<dd>This option allows you to delete an old key.</dd> 
<dt><code>SCTP_USE_EXT_RECVINFO</code></dt> 
<dd>The sockets api document allows an extended send/receive information structure to be used. The extended structure includes additional fields related to the next message to be received (after the current receive completes) if such information is known. By default the system will not pass this information. This option allows the user to request this information.</dd> 
<dt><code>SCTP_AUTO_ASCONF</code></dt> 
<dd>By default when bound to all address and the system administrator has enables automatic dynamic addresses, the SCTP stack will automatically generate address changes into add and delete requests to any peers by setting this option to true. This option allows an endpoint to disable that behavior.</dd> 
<dt><code>SCTP_MAXBURST</code></dt> 
<dd>By default SCTP implements micro-burst control so that as the congestion window opens up no large burst of packets can be generated. The default burst limit is four. This option lets the user change this value.</dd> 
<dt><code>SCTP_CONTEXT</code></dt> 
<dd>Many sctp extended calls have a context field. The context field is a 32 bit opaque value that will be returned in send failures. This option lets the caller set the default context value to use when none is provided by the user.</dd> 
<dt><code>SCTP_EXPLICIT_EOR</code></dt> 
<dd>By default, a single send is a complete message. SCTP generates an implied record boundary. If this option is enabled, then all sends are part of the same message until the user indicates an end of record with the special flag <code>SCTP_EOR</code> passed in the sctp_sndrcvinfo flags field. This effectively makes all sends part of the same message until the user specifies differently. This means that a caller must NOT change the stream number until after the <code>SCTP_EOR</code> is passed to SCTP else an error will be returned.</dd> 
<dt><code>SCTP_STATUS</code></dt> 
<dd>This option is a read-only option that returns various status information about the specified association.</dd> 
<dt><code>SCTP_GET_PEER_ADDR_INFO</code></dt> 
<dd>This read-only option returns information about a peer address.</dd> 
<dt><code>SCTP_PEER_AUTH_CHUNKS</code></dt> 
<dd>This read-only option returns a list of the chunks the peer requires to be authenticated.</dd> 
<dt><code>SCTP_LOCAL_AUTH_CHUNKS</code></dt> 
<dd>This read-only option returns a list of the locally required chunks that must be authenticated.</dd> 
<dt><code>SCTP_RESET_STREAMS</code></dt> 
<dd>This socket option is used to cause a stream sequence number or all stream sequence numbers to be reset. Note that the peer SCTP endpoint must also support the stream reset extension as well.</dd>
</dl> <h3>MIB Variables</h3>
<p>The SCTP protocol implements a number of variables in the <var>net.inet.sctp</var> branch of the sysctl(3) MIB.</p>
<dl> 
<dt><b>Congestion Control</b></dt> 
<dd> <dl> 
<dt><var>default_cc_module</var></dt> 
<dd>Default congestion control module. Default value is 0. The minimum is 0, and the maximum is 3. A value of 0 enables the default congestion control algorithm. A value of 1 enables the High Speed congestion control algorithm. A value of 2 enables the HTCP congestion control algorithm. A value of 3 enables the data center congestion control (DCCC) algorithm.</dd> 
<dt><var>initial_cwnd</var></dt> 
<dd>Defines the initial congestion window size in MTUs.</dd> 
<dt><var>cwnd_maxburst</var></dt> 
<dd>Use congestion control instead of 'blind' logic to limit maximum burst when sending. Default value is 1. May be set to 0 or 1.</dd> 
<dt><var>ecn_enable</var></dt> 
<dd>Enable Explicit Congestion Notification (ECN). Default value is 1. May be set to 0 or 1.</dd> 
<dt><var>rttvar_steady_step</var></dt> 
<dd>Number of identical bandwidth measurements DCCC takes to try step down the congestion window. Default value is 20. The minimum is 0, and the maximum is 65535.</dd> 
<dt><var>rttvar_eqret</var></dt> 
<dd>Whether DCCC reduces the congestion window size when round-trip time and bandwidth remain unchanged. Default value is 0. May be set to 0 or 1.</dd> 
<dt><var>rttvar_bw</var></dt> 
<dd>Shift amount DCCC uses for bandwidth smoothing on round-trip-time calculation. Default value is 4. The minimum is 0, and the maximum is 32.</dd> 
<dt><var>rttvar_rtt</var></dt> 
<dd>Shift amount DCCC uses for round-trip-time smoothing on round-trip-time calculation. Default value is 5. The minimum is 0, and the maximum is 32.</dd> 
<dt><var>use_dcccecn</var></dt> 
<dd>Enable ECN when using DCCC. Default value is 1. May be set to 0 or 1.</dd> </dl> </dd> 
<dt><b>Misc</b></dt> 
<dd> <dl> 
<dt><var>getcred</var></dt> 
<dd>Get the ucred of a SCTP connection.</dd> 
<dt><var>assoclist</var></dt> 
<dd>List of active SCTP associations.</dd> 
<dt><var>stats</var></dt> 
<dd>SCTP statistics (struct sctp_stat).</dd> 
<dt><var>diag_info_code</var></dt> 
<dd>Diagnostic information error cause code.</dd> 
<dt><var>blackhole</var></dt> 
<dd>Enable SCTP blackholing. See blackhole(4) for more details.</dd> 
<dt><var>sendall_limit</var></dt> 
<dd>Maximum message size (in bytes) that can be transmitted with SCTP_SENDALL flags set.</dd> 
<dt><var>buffer_splitting</var></dt> 
<dd>Enable send/receive buffer splitting.</dd> 
<dt><var>vtag_time_wait</var></dt> 
<dd>Vtag wait time in seconds, 0 to disable.</dd> 
<dt><var>nat_friendly_init</var></dt> 
<dd>Enable sending of the NAT-friendly SCTP option on INITs.</dd> 
<dt><var>enable_sack_immediately</var></dt> 
<dd>Enable sending of the SACK-IMMEDIATELY bit.</dd> 
<dt><var>udp_tunneling_port</var></dt> 
<dd>Set the SCTP/UDP tunneling port.</dd> 
<dt><var>mobility_fasthandoff</var></dt> 
<dd>Enable SCTP fast handoff.</dd> 
<dt><var>mobility_base</var></dt> 
<dd>Enable SCTP base mobility</dd> 
<dt><var>default_frag_interleave</var></dt> 
<dd>Default fragment interleave level.</dd> 
<dt><var>default_ss_module</var></dt> 
<dd>Default stream scheduling module.</dd> 
<dt><var>log_level</var></dt> 
<dd>Ltrace/KTR trace logging level.</dd> 
<dt><var>max_retran_chunk</var></dt> 
<dd>Number of retransmissions of a DATA chunk before an association is aborted.</dd> 
<dt><var>min_residual</var></dt> 
<dd>Minimum residual data chunk in second part of split.</dd> 
<dt><var>strict_data_order</var></dt> 
<dd>Enforce strict data ordering, abort if control inside data.</dd> 
<dt><var>abort_at_limit</var></dt> 
<dd>Abort when one-to-one hits qlimit.</dd> 
<dt><var>hb_max_burst</var></dt> 
<dd>Confirmation heartbeat max burst.</dd> 
<dt><var>do_sctp_drain</var></dt> 
<dd>Flush chunks in receive queues with TSN higher than the cumulative TSN if the system is low on mbufs.</dd> 
<dt><var>max_chained_mbufs</var></dt> 
<dd>Default max number of small mbufs on a chain.</dd> 
<dt><var>abc_l_var</var></dt> 
<dd>SCTP ABC max increase per SACK (L).</dd> 
<dt><var>nat_friendly</var></dt> 
<dd>SCTP NAT friendly operation.</dd> 
<dt><var>cmt_use_dac</var></dt> 
<dd>CMT DAC on/off flag.</dd> 
<dt><var>cmt_on_off</var></dt> 
<dd>CMT settings.</dd> 
<dt><var>outgoing_streams</var></dt> 
<dd>Default number of outgoing streams.</dd> 
<dt><var>incoming_streams</var></dt> 
<dd>Default number of incoming streams.</dd> 
<dt><var>add_more_on_output</var></dt> 
<dd>When space-wise is it worthwhile to try to add more to a socket send buffer.</dd> 
<dt><var>path_pf_threshold</var></dt> 
<dd>Default potentially failed threshold.</dd> 
<dt><var>path_rtx_max</var></dt> 
<dd>Default maximum of retransmissions per path.</dd> 
<dt><var>assoc_rtx_max</var></dt> 
<dd>Default maximum number of retransmissions per association.</dd> 
<dt><var>init_rtx_max</var></dt> 
<dd>Default maximum number of retransmissions for INIT chunks.</dd> 
<dt><var>valid_cookie_life</var></dt> 
<dd>Default cookie lifetime in seconds.</dd> 
<dt><var>init_rto_max</var></dt> 
<dd>Default maximum retransmission timeout during association setup in ms.</dd> 
<dt><var>rto_initial</var></dt> 
<dd>Default initial retransmission timeout in ms.</dd> 
<dt><var>rto_min</var></dt> 
<dd>Default minimum retransmission timeout in ms.</dd> 
<dt><var>rto_max</var></dt> 
<dd>Default maximum retransmission timeout in ms.</dd> 
<dt><var>secret_lifetime</var></dt> 
<dd>Default secret lifetime in seconds.</dd> 
<dt><var>shutdown_guard_time</var></dt> 
<dd>Shutdown guard timer in seconds (0 means 5 times RTO.Max).</dd> 
<dt><var>pmtu_raise_time</var></dt> 
<dd>Default PMTU raise timer in seconds.</dd> 
<dt><var>heartbeat_interval</var></dt> 
<dd>Default heartbeat interval in ms.</dd> 
<dt><var>asoc_resource</var></dt> 
<dd>Max number of cached resources in an association.</dd> 
<dt><var>sys_resource</var></dt> 
<dd>Max number of cached resources in the system.</dd> 
<dt><var>sack_freq</var></dt> 
<dd>Default SACK frequency.</dd> 
<dt><var>delayed_sack_time</var></dt> 
<dd>Default delayed SACK timer in ms.</dd> 
<dt><var>chunkscale</var></dt> 
<dd>Tunable for scaling of number of chunks and messages.</dd> 
<dt><var>min_split_point</var></dt> 
<dd>Minimum size when splitting a chunk.</dd> 
<dt><var>pcbhashsize</var></dt> 
<dd>Tunable for PCB hash table sizes.</dd> 
<dt><var>tcbhashsize</var></dt> 
<dd>Tunable for TCB hash table sizes.</dd> 
<dt><var>maxchunks</var></dt> 
<dd>Default max chunks on queue per association.</dd> 
<dt><var>fr_maxburst</var></dt> 
<dd>Default max burst for SCTP endpoints when fast retransmitting.</dd> 
<dt><var>maxburst</var></dt> 
<dd>Default max burst for SCTP endpoints.</dd> 
<dt><var>peer_chkoh</var></dt> 
<dd>Amount to debit peers rwnd per chunk sent.</dd> 
<dt><var>strict_sacks</var></dt> 
<dd>Enable SCTP Strict SACK checking.</dd> 
<dt><var>pktdrop_enable</var></dt> 
<dd>Enable SCTP PKTDROP.</dd> 
<dt><var>nrsack_enable</var></dt> 
<dd>Enable SCTP NR-SACK.</dd> 
<dt><var>reconfig_enable</var></dt> 
<dd>Enable SCTP RE-CONFIG.</dd> 
<dt><var>asconf_enable</var></dt> 
<dd>Enable SCTP ASCONF.</dd> 
<dt><var>auth_enable</var></dt> 
<dd>Enable SCTP AUTH.</dd> 
<dt><var>pr_enable</var></dt> 
<dd>Enable PR-SCTP.</dd> 
<dt><var>auto_asconf</var></dt> 
<dd>Enable SCTP Auto-ASCONF.</dd> 
<dt><var>recvspace</var></dt> 
<dd>Maximum incoming SCTP buffer size.</dd> 
<dt><var>sendspace</var></dt> 
<dd>Maximum outgoing SCTP buffer size.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-accept/">accept</a>(2), <a href="/docs/linux/man/2-bind/">bind</a>(2), <a href="/docs/linux/man/2-connect/">connect</a>(2), <a href="/docs/linux/man/2-listen/">listen</a>(2), <a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a>(3), <a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a>(3), <a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a>(3), <a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a>(3), <a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a>(3), blackhole(4)</p> <h2>BUGS</h2>
<p>The <code>sctp</code> kernel module cannot be unloaded.</p>
