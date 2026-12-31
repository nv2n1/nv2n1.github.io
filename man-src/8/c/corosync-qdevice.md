---
title: "corosync-qdevice(8)"
name: "corosync-qdevice"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qdevice/"
description: "corosync-qdevice – QDevice daemon"
---

<p>corosync-qdevice – QDevice daemon</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qdevice [-dfh] [-S option=value[,option2=value2,...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qdevice</b> is a daemon running on each node of a cluster. It provides a configured number of votes to the quorum subsystem based on a third-party arbitrator's decision. Its primary use is to allow a cluster to sustain more node failures than standard quorum rules allow. It is recommended for clusters with an even number of nodes and highly recommended for 2 node clusters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Forcefully turn on debug information without the need to change corosync.conf. For bumping syslog messages priority to info, use this parameter twice.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not daemonize, run in the foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Show short help text</dd> 
<dt><b>-S</b></dt> 
<dd>Set advanced settings described in its own section below. This option shouldn't be generally used because most of the options are not safe to change.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>corosync-qdevice</b> reads its configuration from corosync.conf file.</p>
<p>The main configuration is within <b>quorum.device</b> sub-key. Each model also has its own configuration within a similarly named sub-key.</p>
<dl> 
<dt><b>model</b></dt> 
<dd>Specifies the model to be used. This parameter is required. <b>corosync-qdevice</b> is modular and is able to support multiple different models. The model basically defines what type of arbitrator is used. Currently only <i>net</i> is supported.</dd> 
<dt><b>timeout</b></dt> 
<dd>Specifies how often <b>corosync-qdevice</b> should call the votequorum_qdevice_poll function. It is also used by the <i>net</i> model to adjust its hearbeat timeout. It is recommended that you don't change this value. Default is <i>10000</i>.</dd> 
<dt><b>sync_timeout</b></dt> 
<dd>Specifies how often <b>corosync-qdevice</b> should call the votequorum_qdevice_poll function during a sync phase. It is recommended that you don't change this value. Default is <i>30000</i>.</dd> 
<dt><b>votes</b></dt> 
<dd>The number of votes provided to the cluster by qdevice. Default is (number_of_nodes - 1) or generally sum(votes_per_node) - 1.  </dd>
</dl>
<p><b>quorum.device.heuristics</b> subkey holds the configuration of the heuristics. Heuristics are set of commands executed locally on startup, cluster membership change, successful connect to <b>corosync-qnetd</b> and optionally also at regular times. Commands are executed in parallel. When all commands finish successfully (their return error code is zero) on time, heuristics have passed, otherwise they have failed. The heuristics result is sent to <b>corosync-qnetd</b> and there it's used in calculations to determine which partition should be quorate.</p>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Specifies maximum time in milliseconds how long <b>corosync-qdevice</b> waits till the heuristics commands finish. If some command doesn't finish before the timeout, it's killed and heuristics fail. This timeout is used for heuristics executed at regular times. Default value is half of the <b>quorum.device.timeout</b>, so <i>5000</i>.</dd> 
<dt><b>sync_timeout</b></dt> 
<dd>Similar to quorum.device.heuristics.timeout but used during membership changes. Default value is half of the <b>quorum.device.sync_timeout</b>, so <i>15000</i>.</dd> 
<dt><b>interval</b></dt> 
<dd>Specifies interval between two regular heuristics execution. Default value is 3 * <b>quorum.device.timeout</b>, so <i>30000</i>.</dd> 
<dt><b>mode</b></dt> 
<dd>Can be one of <i>on</i>, <i>sync</i> or <i>off</i> and specifies mode of operation of heuristics. Default is <i>off</i>, which means heuristics are disabled. When <i>sync</i> is set, heuristics are executed only during startup, membership change and when connection to <b>corosync-qnetd</b> is established. When heuristics should be running also on regular basis, this option should be set to <i>on</i> value.</dd> 
<dt><b>exec_NAME</b></dt> 
<dd>defines executables. <i>NAME</i> can be arbitrary valid cmap key name string and it has no special meaning. The value of this variable must contain a command to execute. The value is parsed (split) into arguments similarly as Bourne shell would do. Quoting is possible by using backslash and double quotes.  </dd>
</dl>
<p><b>quorum.device.net</b> subkey holds the configuration for <b>model</b> <i>net</i>.</p>
<dl> 
<dt><b>tls</b></dt> 
<dd>Can be one of <i>on</i>, <i>off</i> or <i>required</i> and specifies if tls should be used. <i>on</i> means a connection with TLS is attempted first, but if the server doesn't advertise TLS support then non-TLS will be used. <i>off</i> is used then TLS is not required and it's then not even tried. This mode is the only one which doesn't need a properly initialized NSS database. <i>required</i> means TLS is required and if the server doesn't support TLS, qdevice will exit with error message. Default is <i>on</i>.</dd> 
<dt><b>host</b></dt> 
<dd>Specifies the IP address or host name of the qnetd server to be used. This parameter is required.</dd> 
<dt><b>port</b></dt> 
<dd>Specifies TCP port of qnetd server. Default is <i>5403</i>.</dd> 
<dt><b>algorithm</b></dt> 
<dd>Decision algorithm. Can be one of the <i>ffsplit</i> or <i>lms</i>. (actually there are also <i>test</i> and <i>2nodelms</i>, both of which are mainly for developers and shouldn't be used for production clusters). For a description of what each algorithm means and how the algorithms differ see their individual sections. Default value is <i>ffsplit</i>.</dd> 
<dt><b>tie_breaker</b></dt> 
<dd>can be one of <i>lowest</i>, <i>highest</i> or valid_node_id (number) values. It's used as a fallback if qdevice has to decide between two or more equal partitions. <i>lowest</i> means the partition with the lowest node id is chosen. <i>highest</i> means the partition with highest node id is chosen. And valid_node_id means that the partition containing the node with the given node id is chosen. Default is <i>lowest</i>.</dd> 
<dt><b>connect_timeout</b></dt> 
<dd>Timeout when <b>corosync-qdevice</b> is trying to connect to <b>corosync-qnetd</b> host. Default is 0.8 * <b>quorum.device.timeout</b>.</dd> 
<dt><b>force_ip_version</b></dt> 
<dd>can be one of <i>0|4|6</i> and forces the software to use the given IP version. <i>0</i> (default value) means IPv6 is preferred and IPv4 should be used as a fallback.</dd> 
<dt><b>keep_active_partition_tie_breaker</b></dt> 
<dd>Can be one of <i>on</i> or <i>off</i> and specifies if keep active partition tie breaker should be used. When this option is enabled and tie happens QNetd will prefer partition with members of previously active (quorate) partition. This is hard-coded behavior of LMS algorithm so this setting affects only FFSplit algorithm. Default is <i>on</i>.  </dd>
</dl>
<p>Logging configuration is within the <b>logging</b> directive. <b>corosync-qdevice</b> parses and supports only <b>debug</b> option. The <b>logger_subsys</b> sub-directive can be also used if <b>subsys</b> is set to <i>QDEVICE</i>.</p>

<p>For <b>corosync-qdevice</b> to work correctly, the <b>nodelist</b> directive has to be used and properly configured. Also the <i>net</i> model requires that <b>totem.cluster_name</b> option is set.</p>
 <h2>MODEL NET TLS CONFIGURATION</h2>
<p>For <b>model</b> <i>net</i> to work using TLS, it's necessary to create the NSS database, import Qnetd CA certificate, and get/distribute a valid client certificate.</p>
<p>If pcs is used (recommended) the following steps are not needed because pcs does them automatically.</p>
<p><b>corosync-qdevice-net-certutil</b> is the tool to perform required actions semi-automatically. Please consult the help output of it and its man page. For a first time configuration it may make sense to start with the <b>-Q</b> option.</p>
<p>If TLS is not required just edit corosync.conf file and set <b>quorum.device.net.tls</b> to <i>off</i>.</p>
<p>Depending on configuration of NSS (stored in nss.config file usually in /etc/crypto-policies/back-ends/ directory) disabled ciphers or too short keys may be rejected. Proper solution is to regenerate NSS databases for both <b>corosync-qnetd</b> and <b>corosync-qdevice</b> daemons. As a quick workaround it's also possible to set environment variable <i>NSS_IGNORE_SYSTEM_POLICY=1</i> before running <b>corosync-qdevice</b> daemon.</p>
<p>When NSS is updated it may also be needed to upgrade database into new format. There is no consensus on recommended way, but following command seems to work just fine (if qdevice sysconfdir is set to /etc)</p>

<pre># certutil -N -d /etc/corosync/qdevice/net/nssdb -f /etc/corosync/qdevice/net/nssdb/pwdfile.txt</pre>
 <h2>MODEL NET ALGORITHMS</h2>
<p>Algorithms are used to change behavior of how <b>corosync-qnetd</b> provides votes to a given node/partition. Currently there are two algorithms supported.</p>
<dl> 
<dt><b>ffsplit</b></dt> 
<dd>This one makes sense only for clusters with an even number of nodes. It provides exactly one vote to the partition with the highest number of active nodes. If there are two exactly similar partitions, it provides its vote to the partition with higher score. The score is computed as (number_of_connected_nodes + number_of_connected_nodes_with_passed_heuristics - number_of_connected_nodes_with_failed_heuristics) If the scores are equal, the vote is provided to partition with the most clients connected to the qnetd server. If this number is also equal, then the tie_breaker is used. It is able to transition its vote if the currently active partition becomes partitioned and a non-active partition still has at least 50% of the active nodes. Because of this, a vote is not provided if the qnetd connection is not active. <p>To use this algorithm it's required to set the number of votes per node to 1 (default) and the qdevice number of votes has to be also 1. This is achieved by setting <b>quorum.device.votes</b> key in corosync.conf file to 1.</p> </dd> 
<dt><b>lms</b></dt> 
<dd>Last-man-standing. If the node is the only one left in the cluster that can see the qnetd server then we return a vote. <p>If more than one node can see the qnetd server but some nodes can't see each other then the cluster is divided up into 'partitions' based on their ring_id and this algorithm returns a vote to the partition with highest heuristics score (computed the same way as for the <b>ffsplit</b> algorithm), or if there is more than 1 partition with equal scores, the largest active partition or, if there is more than 1 equal partition, the partition that contains the tie_breaker node (lowest, highest, etc). For LMS to work, the number of qdevice votes has to be set to default (so just delete <b>quorum.device.votes</b> key from corosync.conf).</p>  </dd>
</dl> <h2>ADVANCED SETTINGS</h2>
<p>Set by using <b>-S</b> option. The default value is shown in parentheses) Options beginning with <b>net_</b> prefix are specific to <b>model</b> <i>net</i>.</p>
<dl> 
<dt><b>lock_file</b></dt> 
<dd>Lock file location. (/var/run/corosync-qdevice/corosync-qdevice.pid)</dd> 
<dt><b>local_socket_file</b></dt> 
<dd>Internal IPC socket file location. (/var/run/corosync-qdevice/corosync-qdevice.sock)</dd> 
<dt><b>local_socket_umask</b></dt> 
<dd>Octal value of umask used before creating of internal IPC socket file or empty if umask shouldn't be modified. ()</dd> 
<dt><b>local_socket_gid</b></dt> 
<dd>Sets the group ownership for the internal IPC socket file. This can be specified as a group name or a numeric GID. An empty value or the default of -1 leaves the group ownership unchanged. (-1)</dd> 
<dt><b>local_socket_backlog</b></dt> 
<dd>Parameter passed to listen syscall. (10)</dd> 
<dt><b>max_cs_try_again</b></dt> 
<dd>How many times to retry the call to a corosync function which has returned CS_ERR_TRY_AGAIN. (10)</dd> 
<dt><b>votequorum_device_name</b></dt> 
<dd>Name used for qdevice registration. (Qdevice)</dd> 
<dt><b>ipc_max_clients</b></dt> 
<dd>Maximum allowed simultaneous IPC clients. (10)</dd> 
<dt><b>ipc_max_receive_size</b></dt> 
<dd>Maximum size of a message received by IPC client. (4096)</dd> 
<dt><b>ipc_max_send_size</b></dt> 
<dd>Maximum size of a message allowed to be sent to an IPC client. (65536)</dd> 
<dt><b>master_wins</b></dt> 
<dd>Force enable/disable master wins. (default is model)</dd> 
<dt><b>heuristics_ipc_max_send_buffers</b></dt> 
<dd>Maximum number of heuristics worker send buffers. (128)</dd> 
<dt><b>heuristics_ipc_max_send_receive_size</b></dt> 
<dd>Maximum size of a message allowed to be send to, or received from heuristics worker. (4096)</dd> 
<dt><b>heuristics_min_timeout</b></dt> 
<dd>Minimum heuristics timeout accepted by client in ms. (1000)</dd> 
<dt><b>heuristics_max_timeout</b></dt> 
<dd>Maximum heuristics timeout accepted by client in ms. (120000)</dd> 
<dt><b>heuristics_min_interval</b></dt> 
<dd>Minimum heuristics interval accepted by client in ms. (1000)</dd> 
<dt><b>heuristics_max_interval</b></dt> 
<dd>Maximum heuristics interval accepted by client in ms. (3600000)</dd> 
<dt><b>heuristics_max_execs</b></dt> 
<dd>Maximum number of exec_ commands. (32)</dd> 
<dt><b>heuristics_use_execvp</b></dt> 
<dd>Use execvp instead of execv for executing commands. (off)</dd> 
<dt><b>heuristics_max_processes</b></dt> 
<dd>Maximum number of processes running at one time. (160)</dd> 
<dt><b>heuristics_kill_list_interval</b></dt> 
<dd>Interval between status is gathered and eventually signal is sent to processes which didn't finished on time in ms. (5000)</dd> 
<dt><b>net_nss_db_dir</b></dt> 
<dd>NSS database directory. (/etc/corosync/qdevice/net/nssdb)</dd> 
<dt><b>net_initial_msg_receive_size</b></dt> 
<dd>Initial (used during connection parameters negotiation) maximum size of the receive buffer for message (maximum allowed message size received from qnetd). (32768)</dd> 
<dt><b>net_initial_msg_send_size</b></dt> 
<dd>Initial (used during connection parameter negotiation) maximum size of one send buffer (message) to be sent to server. (32768)</dd> 
<dt><b>net_min_msg_send_size</b></dt> 
<dd>Minimum required size of one send buffer (message) to be sent to server. (32768)</dd> 
<dt><b>net_max_msg_receive_size</b></dt> 
<dd>Maximum allowed size of receive buffer for a message sent by server. (16777216)</dd> 
<dt><b>net_max_send_buffers</b></dt> 
<dd>Maximum number of send buffers. (10)</dd> 
<dt><b>net_nss_qnetd_cn</b></dt> 
<dd>Canonical name of qnetd server certificate. (Qnetd Server)</dd> 
<dt><b>net_nss_client_cert_nickname</b></dt> 
<dd>NSS nickname of qdevice client certificate. (Cluster Cert)</dd> 
<dt><b>net_heartbeat_interval_min</b></dt> 
<dd>Minimum heartbeat timeout accepted by client in ms. (1000)</dd> 
<dt><b>net_heartbeat_interval_max</b></dt> 
<dd>Maximum heartbeat timeout accepted by client in ms. (120000)</dd> 
<dt><b>net_min_connect_timeout</b></dt> 
<dd>Minimum connection timeout accepted by client in ms. (1000)</dd> 
<dt><b>net_max_connect_timeout</b></dt> 
<dd>Maximum connection timeout accepted by client in ms. (120000)</dd> 
<dt><b>net_test_algorithm_enabled</b></dt> 
<dd>Enable test algorithm. (if built with --enable-debug on, otherwise off)  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Define qdevice with <i>net</i> model connecting to qnetd running on qnetd.example.org host, using <i>ffsplit</i> algorithm. Heuristics is set to <i>sync</i> mode and executes two commands.</p>

<pre>quorum {
  provider: corosync_votequorum
  device {
    votes: 1
    model: net
    net {
      tls: on
      host: qnetd.example.org
      algorithm: ffsplit
    }
    heuristics {
      mode: sync
      exec_ping: /bin/ping -q -c 1 &quot;www.example.org&quot;
      exec_test_txt_exists: /usr/bin/test -f /tmp/test.txt
    }
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qdevice-tool/">corosync-qdevice-tool</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice-net-certutil/">corosync-qdevice-net-certutil</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8) <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5) <b><a href="/docs/linux/man/3-votequorum_qdevice_poll/">votequorum_qdevice_poll</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>
