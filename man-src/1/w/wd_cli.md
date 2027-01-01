---
title: "wd_cli(1)"
name: "wd_cli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wd_cli/"
description: "wd_cli – Watchdog Command Line Interface (CLI) utility for the external health-check system integration."
---

<p>wd_cli – Watchdog Command Line Interface (CLI) utility for the external health-check system integration.</p> <h2>SYNOPSIS</h2>
<pre><code>wd_cli [operation...] [node search option...] [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wd_cli</b> Provides a convenient and easy to use interface to interact with watchdog and perform health check related node operations.</p> <h2>OPERATIONS</h2>
<p><b>-i</b> <br/> <b>--info</b></p>
<p>Get the node status for node(s) based on node search criteria</p>
<p><b>-I </b><b></b><i>NEW_STATUS</i> <br/> <b>--inform=</b><b></b><i>NEW_STATUS</i></p>
<p>Update the watchdog node status. Allowed values are DEAD and ALIVE</p> <h2>NODE SEARCH OPTIONS</h2>
<p><b>-a </b> <br/> <b>--all</b></p>
<p>Select all nodes (only available with --info operation)</p>
<p><b>-n </b><b></b><i>WATCHDOG_NODE_ID</i> <br/> <b>--node-id=</b><b></b><i>WATCHDOG_NODE_ID</i></p>
<p>Select watchdog node by node_id.</p>
<p><b>-N </b><b></b><i>NODE_NAME</i> <br/> <b>--node-name=</b><b></b><i>NODE_NAME</i></p>
<p>Select watchdog node by name.</p>
<p><b>-H </b><b></b><i>HOSTNAME</i> <br/> <b>--node-host=</b><b></b><i>HOSTNAME</i></p>
<p>Select watchdog node by hostname.</p>
<p><b>-P </b><b></b><i>PORT_NO</i> <br/> <b>--node-port=</b><b></b><i>PORT_NO</i></p>
<p>Select watchdog node by port number.</p> <h2>OPTIONS</h2>
<p><b>-k </b><b></b><i>KEY</i> <br/> <b>--auth-key=</b><b></b><i>KEY</i></p>
<p>Watchdog auth key. Specifying auth-key over rides the pgpool.conf-&gt;wd_authkey value.</p>
<p><b>-f </b><b></b><i>CONFIG_FILE</i> <br/> <b>--config-file=</b><b></b><i>CONFIG_FILE</i></p>
<p>Specifies the pgpool.conf file.</p>
<p><b>-s </b><b></b><i>SOCKET_DIR</i> <br/> <b>--socket-dir=</b><b></b><i>SOCKET_DIR</i></p>
<p>Path to the watchdog IPC socket directory. Specifying socket-dir over rides the pgpool.conf-&gt;wd_ipc_socket_dir value.</p>
<p><b>-p </b><b></b><i>PORT_NO</i> <br/> <b>--ipc-port=</b><b></b><i>PORT_NO</i></p>
<p>Port number of watchdog IPC socket. Specifying ipc-port over rides the pgpool.conf-&gt;wd_port value.</p>
<p><b>-m </b><b></b><i>message_string</i> <br/> <b>--message=</b><b></b><i>message_string</i></p>
<p>Optional message string to be passed to Pgpool-II along with the node status.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Enable verbose messages.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Prints version information.</p>
<p><b>-d</b> <br/> <b>--debug</b></p>
<p>Enable debug output.</p>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Prints the help for wd_cli.</p> <h2>EXAMPLE</h2>
<p>When some external health-check system is configured to monitor the health of Pgpool-II cluster and it detects a node failure. wd_cli utility can be used to pass this information to Pgpool-II cluster so that it can take the appropriate actions.</p>
 <pre>    #inform Pgpool-II about node named RN-110 failure
    wd_cli --inform DEAD -N 'RN-110' -p 9001 -m 'Pgpool node with name RN-110 is not reachable'
   </pre> 

 <pre>    #inform Pgpool-II about node-id 10 failure
    wd_cli --inform DEAD -n 10 -m 'Pgpool node with ID 10 is not responding'
   </pre> <p>Similarly to inform Pgpool-II about the node is alive again.</p>
 <pre>    #inform Pgpool-II about node-id 10 re-joining
    wd_cli --inform ALIVE -n 10 -m 'Pgpool node with ID 10 is reachable again'
   </pre> <p>wd_cli can also be used to get the current status of cluster nodes.</p>
 <pre>    wd_cli -f simple_conf/watchdog/pgpool_wd1.conf --info -v --all
	Total Watchdog nodes configured for lifecheck:  2
	*****************
	Node ID:           0
	Node Status code   4
	Node Status:       LEADER
	Node Name:         localhost:9991 Linux localhost.localdomain
	Node Host:         localhost
	Node WD Port:      9001
	Node Pgpool Port:  9991
	Node ID:           1
	Node Status code   7
	Node Status:       STANDBY
	Node Name:         localhost:9992 Linux localhost.localdomain
	Node Host:         localhost
	Node WD Port:      9002
	Node Pgpool Port:  9992
   </pre>
