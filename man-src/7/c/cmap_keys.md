---
title: "cmap_keys(7)"
name: "cmap_keys"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmap_keys/"
description: "cmap_keys – Overview of keys stored in the Configuration Map"
---

<p>cmap_keys – Overview of keys stored in the Configuration Map</p>
 <h2>OVERVIEW</h2>
<p>There are 3 main types of keys stored in CMAP:</p>
<p>* Mapping of values stored in the config file.</p>
<p>* Runtime statistics.</p>
<p>* Other user created values.</p>
<p>In this man page, wild-cards have the usual meaning.</p>
 <h2>ICMAP KEYS</h2>
<p>These keys are in the icmap (default) map</p>
<dl> 
<dt>internal_configuration.*</dt> 
<dd>Internal configuration data. All keys in this prefix are read only. It's only useful for getting a list of loaded services.  </dd> 
<dt>logging.*</dt> 
<dd>Values read from the configuration file. It's possible to change them at runtime. If subsystem specific configuration is needed, the key must be in the form logging.logger_subsys.SERVICE.key, where SERVICE is upper case name of the service and key is same as in the configuration file. All values are of string type.  </dd> 
<dt>nodelist.*</dt> 
<dd>Values are read from the configuration file only (dynamic updates are not allowed). Each node element in the configuration file gets assigned its position starting from zero. So the first node from the config file has nodelist.node.0. prefix. To be a valid entry, each node must have <b>ring0_addr</b> key. To change the <b>nodeid</b> key, use a u32 data type. <p>Local node position is stored in <b>local_node_pos</b> key (RO), so it's easy to find out nodeid/ring addresses of the local node directly from cmap.</p>  </dd> 
<dt>runtime.blackbox.*</dt> 
<dd>Trigger keys for storing fplay data. It's recommended that you use the corosync-blackbox command to change keys in this prefix.  </dd> 
<dt>runtime.force_gather</dt> 
<dd>Set to 'yes' to force the processor to move into the GATHER state. This operation is dangerous and is not recommended.  </dd> 
<dt>runtime.config.*</dt> 
<dd>Contains the values actually in use by the totem membership protocol. Values here are either taken from the Corosync configuration file, defaults or computed from entries in the config file. For information on individual keys please refer to the man page <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5).  </dd> 
<dt>runtime.services.*</dt> 
<dd>Prefix with statistics for service engines. Each service has its own <b>service_id</b> key in the prefix with the name runtime.services.SERVICE., where SERVICE is the lower case name of the service. Inside the service prefix is the number of messages received and sent by the corosync engine in the format runtime.services.SERVICE.EXEC_CALL.rx and runtime.services.SERVICE.EXEC_CALL.tx, where EXEC_CALL is the internal id of the service call (so for example 3 in cpg service is receive of multicast message from other nodes).  </dd> 
<dt>runtime.totem.members.*</dt> 
<dd>Prefix containing members of the totem single ring protocol. Each member keys has format runtime.totem.members.NODEID.KEY, where key is one of: <p><b>config_version</b> Config version of the member node.</p>  </dd> 
<dt>resources.process.PID.*</dt> 
<dd>Prefix created by applications using SAM with CMAP integration. It contains the following keys: <p><b>recovery</b> Recovery policy of the process. Can be one of quit or restart.</p> <p><b>poll_period</b> Value passed in sam_initialize as a time_interval.</p> <p><b>last_updated</b> Last time SAM received a heartbeat from the client.</p> <p><b>state</b> State of the client. Can be one of failed, stopped, running and waiting for quorum.</p>  </dd> 
<dt>uidgid.*</dt> 
<dd>Information about users/groups which are allowed to make IPC connections to corosync. Entries loaded from configuration file are stored with uidgid.config.* prefix and are pruned on configuration file reload. Dynamic entries has uidgid.* prefix and a configuration file reload doesn't affect them.  </dd> 
<dt>quorum.cancel_wait_for_all</dt> 
<dd>Tells votequorum to cancel waiting for all nodes at cluster startup. Can be used to unblock quorum if notes are known to be down. For pcs use only.  </dd> 
<dt>cfg.shutdown_timeout</dt> 
<dd>Sets the timeout within which daemons that are registered for cfg callbacks must respond to a corosync_cfg_try_shutdown() request. the default is 5000 mS  </dd> 
<dt>config.reload_in_progress</dt> 
<dd>This value will be set to 1 (or created) when a corosync.conf reload is started, and set to 0 when the reload is completed. This allows interested subsystems to do atomic reconfiguration rather than changing each key. Note that individual add/change/delete notifications will still be sent during a reload.  </dd> 
<dt>config.totemconfig_reload_in_progress</dt> 
<dd>This key is similar to <b>config.totemconfig_reload_in_progress</b> but changed after the totem config trigger is processed. It is useful (mainly) for situations when <b>nodelist.local_node_pos</b> must be correctly reinstated before anything else.  </dd>
</dl> <h2>STATS KEYS</h2>
<p>These keys are in the stats map. All keys in this map are read-only. Modification tracking of individual keys is supported in the stats map, but not prefixes. Add/Delete operations are supported on prefixes though so you can track for new ipc connections or knet interfaces.</p>
<dl> 
<dt>stats.srp.*</dt> 
<dd>Prefix containing statistics about totem. Typical key prefixes: <p><b>commit_entered</b> Number of times the processor entered COMMIT state.</p> <p><b>commit_token_lost</b> Number of times the processor lost token in COMMIT state.</p> <p><b>consensus_timeouts</b> How many times the processor timed out forming a consensus about membership.</p> <p><b>continuous_gather</b> How many times the processor was not able to reach consensus.</p> <p><b>firewall_enabled_or_nic_failure</b> Set to 1 when processor was not able to reach consensus for long time. The usual reason is a badly configured firewall or connection failure.</p> <p><b>gather_entered</b> Number of times the processor entered GATHER state.</p> <p><b>gather_token_lost</b> Number of times the processor lost token in GATHER state.</p> <p><b>mcast_retx</b> Number of retransmitted messages.</p> <p><b>mcast_rx</b> Number of received multicast messages.</p> <p><b>mcast_tx</b> Number of transmitted multicast messages.</p> <p><b>memb_commit_token_rx</b> Number of received commit tokens.</p> <p><b>memb_commit_token_tx</b> Number of transmitted commit tokens.</p> <p><b>memb_join_rx</b> Number of received join messages.</p> <p><b>memb_join_tx</b> Number of transmitted join messages.</p> <p><b>memb_merge_detect_rx</b> Number of received member merge messages.</p> <p><b>memb_merge_detect_tx</b> Number of transmitted member merge messages.</p> <p><b>orf_token_rx</b> Number of received orf tokens.</p> <p><b>orf_token_tx</b> Number of transmitted orf tokens.</p> <p><b>recovery_entered</b> Number of times the processor entered recovery.</p> <p><b>recovery_token_lost</b> Number of times the token was lost in recovery state.</p> <p><b>rx_msg_dropped</b> Number of received messages which were dropped because they were not expected (as example multicast message in commit state).</p> <p><b>token_hold_cancel_rx</b> Number of received token hold cancel messages.</p> <p><b>token_hold_cancel_tx</b> Number of transmitted token hold cancel messages.</p> <p><b>mtt_rx_token</b> Mean transit time of token in milliseconds. In other words, time between two consecutive token receives.</p> <p><b>avg_token_workload</b> Average time in milliseconds of holding time of token on the current processor.</p> <p><b>avg_backlog_calc</b> Average number of not yet sent messages on the current processor.</p>  </dd> 
<dt>stats.knet.nodeX.linkY.*</dt> 
<dd>Statistics about the network traffic to and from each node and link when using tke kronosnet transport <p><b>connected</b> Whether the link is connected or not</p> <p><b>up_count</b> Number of times this link has changed state to UP</p> <p><b>down_count</b> Number of times this link has changed state to DOWN</p> <p><b>latency_ave / latency_max / latency_max</b> Calculated latencies of this link. Note that if there has been no traffic on the link then latency_min will show a very large number.</p> <p><b>latency_samples</b> The number of samples used to calculate the latency figures, so you have some idea of their precision.</p> <p><b>rx_data_packets / tx_data_packets</b> The number of packets sent/received on this link</p> <p><b>rx_data_bytes / tx_data_bytes</b> The number of bytes sent/received on this link</p> <p><b>rx_pmtu_packets / tx_pmtu_packets</b> The number of packets sent/received by the PMTUd subsystem</p> <p><b>rx_pmtu_bytes / tx_pmtu_bytes</b> The number of bytes sent/received by the PMTUd subsystem</p> <p><b>rx_ping_packets / tx_ping_packets</b> The number of packets sent/received as pings</p> <p><b>rx_ping_bytes / tx_ping_bytes</b> The number of bytes sent/received as pings</p> <p><b>rx_pong_packets / tx_pong_packets</b> The number of packets sent/received as pongs</p> <p><b>rx_pong_bytes / tx_pong_bytes</b> The number of bytes sent/received as pongs</p> <p><b>rx_total_packets / tx_total_packets</b> The total number of packets sent/received. The aggregate of all of the above packet stats</p> <p><b>rx_total_bytes / tx_total_bytes</b> The total number of bytes sent/received. The aggregate of all of the above bytes stats</p> <p><b>tx_data_retries / tx_pmtu_retries / tx_ping_retries / tx_pong_retries / tx_total_retries</b> Number of times a transmit operation had to be retried due to the socket returning EAGAIN</p>  </dd> 
<dt>stats.ipcs.*</dt> 
<dd>There is information about total number of active connections from client programs at the time the request was made. <b>active</b> number of closed connections during whole runtime of corosync <b>closed</b> Total number of connections that have been made since corosync was started  </dd> 
<dt>stats.ipcs.ID.*</dt> 
<dd>Each IPC connection has a unique ID. This is in the form [[serviceX:][PID:]internal_id. <p>Typical keys in this prefix are:</p> <p><b>proc_name</b> process name of connected process (unavailable on some platforms)</p> <p><b>dispatched</b> number of dispatched messages.</p> <p><b>invalid_request</b> number of requests made by IPC which are invalid (calling non-existing call, ...).</p> <p><b>name</b> contains short name of the IPC connection (unavailable on some platforms).</p> <p><b>overload</b> is number of requests which were not processed because of overload.</p> <p><b>queue_size</b> contains the number of messages in the queue waiting for send.</p> <p><b>recv_retries</b> is the total number of interrupted receives.</p> <p><b>requests</b> contains the number of requests made by IPC.</p> <p><b>responses</b> is the number of responses sent to the IPC client.</p> <p><b>send_retries</b> contains the total number of interrupted sends.</p> <p><b>service_id</b> contains the ID of service which the IPC is connected to.</p>   </dd> 
<dt>stats.schedmiss.&lt;n&gt;.*</dt> 
<dd>If corosync is not scheduled after the required period of time it will log this event and also write an entry to the stats cmap under this key. There can be up to 10 entries (0..9) in here, when an 11th event happens the earliest will be removed. <p>These events will always be in reverse order, so stats.schedmiss.0.* will always be the latest event kept and 9 the oldest. If you want to listen for notifications then you are recommended to listen for changes to stats.schedmiss.0.timestamp or stats.schedmiss.0.delay.</p> <p><b>timestamp</b> The time of the event in ms since the Epoch (ie time_t * 1000 but with valid milliseconds).</p> <p><b>delay</b> The time that corosync was paused (in ms, float value).</p>   </dd> 
<dt>stats.clear.*</dt> 
<dd>These are write-only keys used to clear the stats for various subsystems <p><b>totem</b> Clears the pg &amp; srp totem stats.</p> <p><b>knet</b> Clears the knet stats</p> <p><b>ipc</b> Clears the ipc stats</p> <p><b>schedmiss</b> Clears the schedmiss stats</p> <p><b>all</b> Clears all of the above stats</p>   </dd>
</dl> <h2>DYNAMIC CHANGE USER/GROUP PERMISSION TO USE COROSYNC IPC</h2>
<p>Is the same as in the configuration file. eg: to add UID 500 use</p>
<p># corosync-cmapctl -s uidgid.uid.500 u8 1</p>
<p>GID is similar, so to add a GID use</p>
<p># corosync-cmapctl -s uidgid.gid.500 u8 1</p>
<p>For removal of permissions, simply delete the key</p>
<p># corosync-cmapctl -d uidgid.gid.500</p>

 <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7), <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5), <b><a href="/docs/linux/man/8-corosync-cmapctl/">corosync-cmapctl</a></b>(8)</p>
