---
title: "xymond(8)"
name: "xymond"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond/"
description: "xymond – Master network daemon for a Xymon server"
---

<p>xymond – Master network daemon for a Xymon server</p> <h2>SYNOPSIS</h2>
<pre><code>xymond [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond is the core daemon in the Xymon Monitor. It is designed to handle monitoring of a large number of hosts, with a strong focus on being a high-speed, low-overhead implementation of a Big Brother compatible server.</p>
<p>To achieve this, xymond stores all information about the state of the monitored systems in memory, instead of storing it in the host filesystem. A number of plug-ins can be enabled to enhance the basic operation; e.g. a set of plugins are provided to implement persistent storage in a way that is compatible with the Big Brother daemon. However, even with these plugins enabled, xymond still performs much faster than the standard bbd daemon.</p>
<p>xymond is normally started and controlled by the <i>xymonlaunch(8)</i> tool, and the command used to invoke xymond should therefore be in the tasks.cfg file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--hosts=FILENAME</dt> 
<dd>Specifies the path to the Xymon hosts.cfg file. This is used to check if incoming status messages refer to known hosts; depending on the &quot;--ghosts&quot; option, messages for unknown hosts may be dropped. If this option is omitted, the default path used is set by the HOSTSCFG environment variable.  </dd> 
<dt>--checkpoint-file=FILENAME</dt> 
<dd>With regular intervals, xymond will dump all of its internal state to this check-point file. It is also dumped when xymond terminates, or when it receives a SIGUSR1 signal.  </dd> 
<dt>--checkpoint-interval=N</dt> 
<dd>Specifies the interval (in seconds) between dumps to the check-point file. The default is 900 seconds (15 minutes).  </dd> 
<dt>--restart=FILENAME</dt> 
<dd>Specifies an existing file containing a previously generated xymond checkpoint. When starting up, xymond will restore its internal state from the information in this file. You can use the same filename for &quot;--checkpoint-file&quot; and &quot;--restart&quot;.  </dd> 
<dt>--ghosts={allow|drop|log|match}</dt> 
<dd>How to handle status messages from unknown hosts. The &quot;allow&quot; setting accepts all status messages, regardless of whether the host is known in the hosts.cfg file or not. &quot;drop&quot; silently ignores reports from unknown hosts. &quot;log&quot; works like drop, but logs the event in the xymond output file. &quot;match&quot; will try to match the name of the unknown host reporting with the known names by ignoring any domain-names - if a match is found, then a temporary client alias is automatically generated. The default is &quot;log&quot;.  </dd> 
<dt>--no-purple</dt> 
<dd>Prevent status messages from going purple when they are no longer valid. Unlike the standard bbd daemon, purple-handling is done by xymond.  </dd> 
<dt>--merge-clientlocal</dt> 
<dd>The <i>client-local.cfg(5)</i> file contains client-configuration which can be found matching a client against its hostname, its classname, or the name of the OS the client is running. By default xymond will return one entry from the file to the client, looking for a hostname, classname or OS match (in that order). This option causes xymond to merge all matching entries together into one and return all of it to the client.  </dd> 
<dt>--listen=IP[:PORT]</dt> 
<dd>Specifies the IP-address and port where xymond will listen for incoming connections. By default, xymond listens on IP 0.0.0.0 (i.e. all IP- addresses available on the host) and port 1984.  </dd> 
<dt>--lqueue=NUMBER</dt> 
<dd>Specifies the listen-queue for incoming connections. You don't need to tune this unless you have a very busy xymond daemon.  </dd> 
<dt>--no-bfq</dt> 
<dd>Tells xymond to NOT use the local messagequeue interface for receiving status- updates from xymond_client and xymonnet.  </dd> 
<dt>--daemon</dt> 
<dd>xymond is normally started by <i>xymonlaunch(8)</i>. If you do not want to use xymonlaunch, you can start xymond with this option; it will then detach from the terminal and continue running as a background task.  </dd> 
<dt>--timeout=N</dt> 
<dd>Set the timeout used for incoming connections. If a status has not been received more than N seconds after the connection was accepted, then the connection is dropped and any status message is discarded. Default: 10 seconds.  </dd> 
<dt>--flap-count=N</dt> 
<dd>Track the N latest status-changes for flap-detection. See the <b>--flap-seconds</b> option also. To disable flap-checks globally, set N to zero. To disable for a specific host, you must use the &quot;noflap&quot; option in <i>hosts.cfg(5)</i>. Default: 5  </dd> 
<dt>--flap-seconds=N</dt> 
<dd>If a status changes more than <b>flap-count</b> times in N seconds or less, then it is considered to be flapping. In that case, the status is locked at the most severe level until the flapping stops. The history information is not updated after the flapping is detected. <b>NOTE:</b> If this is set higher than the default value, you should also use the <b>--flap-count</b> option to ensure that enough status-changes are stored for flap detection to work. The flap-count setting should be at least (N/300)-1, e.g. if you set flap-seconds to 3600 (1 hour), then flap-count should be at least (3600/300)-1, i.e. 11. Default: 1800 seconds (30 minutes).  </dd> 
<dt>--delay-red=N</dt> 
 
<dt>--delay-yellow=N</dt> 
<dd>Sets the delay before a red/yellow status causes a change in the web page display. Is usually controlled on a per-host basis via the <b>delayred</b> and <b>delayyellow</b> settings in <i>hosts.cfg(5)</i> but these options allow you to set a default value for the delays. The value N is in minutes. Default: 0 minutes (no delay). Note: Since most tests only execute once every 5 minutes, it will usually not make sense to set N to anything but a multiple of 5.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the content of FILENAME as environment settings before starting xymond. This is mostly used when running as a stand-alone daemon; if xymond is started by xymonlaunch, the environment settings are controlled by the xymonlaunch tasks.cfg file.  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>xymond writes the process-ID it is running with to this file. This is for use in automated startup scripts. The default file is $XYMONSERVERLOGS/xymond.pid.  </dd> 
<dt>--log=FILENAME</dt> 
<dd>Redirect all output from xymond to FILENAME.  </dd> 
<dt>--store-clientlogs[=[!]COLUMN]</dt> 
<dd>Determines which status columns can cause a client message to be broadcast to the CLICHG channel. By default, no client messages are pushed to the CLICHG channel. If this option is specified with no parameter list, all status columns that go into an alert state will trigger the client data to be sent to the CLICHG channel. If a parameter list is added to this option, only those status columns listed in the list will cause the client data to be sent to the CLICHG channel. Several column names can be listed, separated by commas. If all columns are given as &quot;!COLUMNNAME&quot;, then all status columns except those listed will cause the client data to be sent.  </dd> 
<dt>--status-senders=IP[/MASK][,IP/MASK]</dt> 
<dd>Controls which hosts may send &quot;status&quot;, &quot;combo&quot;, &quot;config&quot; and &quot;query&quot; commands to xymond. <p>By default, any host can send status-updates. If this option is used, then status-updates are accepted only if they are sent by one of the IP-addresses listed here, or if they are sent from the IP-address of the host that the updates pertains to (this is to allow Xymon clients to send in their own status updates, without having to list all clients here). So typically you will need to list your servers running network tests here.</p> <p>The format of this option is a list of IP-addresses, optionally with a network mask in the form of the number of bits. E.g. if you want to accept status-updates from the host 172.16.10.2, you would use <br/> --status-senders=172.16.10.2 <br/> whereas if you want to accept status updates from both 172.16.10.2 and from all of the hosts on the 10.0.2.* network (a 24-bit IP network), you would use <br/> --status-senders=172.16.10.2,10.0.2.0/24</p>  </dd> 
<dt>--maint-senders=IP[/MASK][,IP/MASK]</dt> 
<dd>Controls which hosts may send maintenance commands to xymond. Maintenance commands are the &quot;enable&quot;, &quot;disable&quot;, &quot;ack&quot; and &quot;notes&quot; commands. Format of this option is as for the --status-senders option. It is strongly recommended that you use this to restrict access to these commands, so that monitoring of a host cannot be disabled by a rogue user - e.g. to hide a system compromise from the monitoring system. <p><b>Note:</b> If messages are sent through a proxy, the IP-address restrictions are of little use, since the messages will appear to originate from the proxy server address. It is therefore strongly recommended that you do NOT include the address of a server running xymonproxy in the list of allowed addresses.</p>  </dd> 
<dt>--www-senders=IP[/MASK][,IP/MASK]</dt> 
<dd>Controls which hosts may send commands to retrieve the state of xymond. These are the &quot;xymondlog&quot;, &quot;xymondboard&quot; and &quot;xymondxboard&quot; commands, which are used by <i>xymongen(1)</i> and <i>combostatus(1)</i> to retrieve the state of the Xymon system so they can generate the Xymon webpages. <p><b>Note:</b> If messages are sent through a proxy, the IP-address restrictions are of little use, since the messages will appear to originate from the proxy server address. It is therefore strongly recommended that you do NOT include the address of a server running xymonproxy in the list of allowed addresses.</p>  </dd> 
<dt>--admin-senders=IP[/MASK][,IP/MASK]</dt> 
<dd>Controls which hosts may send administrative commands to xymond. These commands are the &quot;drop&quot; and &quot;rename&quot; commands. Access to these should be restricted, since they provide an un-authenticated means of completely disabling monitoring of a host, and can be used to remove all traces of e.g. a system compromise from the Xymon monitor. <p><b>Note:</b> If messages are sent through a proxy, the IP-address restrictions are of little use, since the messages will appear to originate from the proxy server address. It is therefore strongly recommended that you do NOT include the address of a server running xymonproxy in the list of allowed addresses.</p>  </dd> 
<dt>--no-download</dt> 
<dd>Disable the &quot;download&quot; command which can be used by clients to pull files from the Xymon server. The use of these may be seen as a security risk since they allow file downloads.  </dd> 
<dt>--ack-each-color</dt> 
<dd>By default, sending an ACK for a yellow status stops alerts from being sent while the status remains yellow or red. A status change from yellow to red will not re-enable alerts - the ACK covers all non-green statuses. With this option, an ACK is valid only for the color of the status when the ACK was sent. So an ACK for a yellow status is ignored if the status later changes to red, but an ACK for a red status covers both yellow and red. <br/> Note: An ACK for a red status will clear any existing yellow acks. This means that a long-lived ack for yellow is lost when you send a short-lived ack for red. Hence alerts will restart when the red ack expires, even if the status by then has changed to yellow.  </dd> 
<dt>--ack-log=FILENAME</dt> 
<dd>Log acknowledgements created on the Critical Systems page to FILENAME. NB, acknowledgements created by the Acknowledge Alert CGI are automatically written to acknowledge.log in the Xymon server log directory. Alerts from the Critical Systems page can be directed to the same log.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd> 
<dt>--dbghost=HOSTNAME</dt> 
<dd>For troubleshooting problems with a specific host, it may be useful to track the exact communications from a single host. This option causes xymond to dump all traffic from a single host to the file &quot;/tmp/xymond.dbg&quot;.  </dd>
</dl> <h2>HOW ALERTS TRIGGER</h2>
<p>When a status arrives, xymond matches the old and new color against the &quot;alert&quot; colors (from the &quot;ALERTCOLORS&quot; setting) and the &quot;OK&quot; colors (from the &quot;OKCOLORS&quot; setting). The old and new color falls into one of three categories:</p>
<p><b>OK:</b> The color is one of the &quot;OK&quot; colors (e.g. &quot;green&quot;).</p>
<p><b>ALERT:</b> The color is one of the &quot;alert&quot; colors (e.g. &quot;red&quot;).</p>
<p><b>UNDECIDED:</b> The color is neither an &quot;alert&quot; color nor an &quot;OK&quot; color (e.g. &quot;yellow&quot;).</p>
<p>If the new status shows an ALERT state, then a message to the <i>xymond_alert(8)</i> module is triggered. This may be a repeat of a previous alert, but <i>xymond_alert(8)</i> will handle that internally, and only send alert messages with the interval configured in <i>alerts.cfg(5).</i></p>
<p>If the status goes from a not-OK state (ALERT or UNDECIDED) to OK, and there is a record of having been in a ALERT state previously, then a recovery message is triggered.</p>
<p>The use of the OK, ALERT and UNDECIDED states make it possible to avoid being flooded with alerts when a status flip-flops between e.g yellow and red, or green and yellow.</p>
 <h2>CHANNELS</h2>
<p>A lot of functionality in the Xymon server is delegated to &quot;worker modules&quot; that are fed various events from xymond via a &quot;channel&quot;. Programs access a channel using IPC mechanisms - specifically, shared memory and semaphores - or by using an instance of the <i>xymond_channel(8)</i> intermediate program. xymond_channel enables access to a channel via a simple file I/O interface.</p>
<p>A skeleton program for hooking into a xymond channel is provided as part of Xymon in the <i>xymond_sample(8)</i> program.</p>
<p>The following channels are provided by xymond:</p>
<p><b>status</b> This channel is fed the contents of all incoming &quot;status&quot; and &quot;summary&quot; messages.</p>
<p><b>stachg</b> This channel is fed information about tests that change status, i.e. the color of the status-log changes.</p>
<p><b>page</b> This channel is fed information about tests where the color changes between an alert color and a non-alert color. It also receives information about &quot;ack&quot; messages.</p>
<p><b>data</b> This channel is fed information about all &quot;data&quot; messages.</p>
<p><b>notes</b> This channel is fed information about all &quot;notes&quot; messages.</p>
<p><b>enadis</b> This channel is fed information about hosts or tests that are being disabled or enabled.</p>
<p><b>client</b> This channel is fed the contents of the client messages sent by Xymon clients installed on the monitored servers.</p>
<p><b>clichg</b> This channel is fed the contents of a host client messages, whenever a status for that host goes red, yellow or purple.</p>
<p>Information about the data stream passed on these channels is in the Xymon source-tree, see the &quot;xymond/new-daemon.txt&quot; file.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>Re-read the hosts.cfg configuration file.  </dd> 
<dt>SIGUSR1</dt> 
<dd>Force an immediate dump of the checkpoint file.  </dd>
</dl> <h2>BUGS</h2>
<p>Timeout of incoming connections are not strictly enforced. The check for a timeout only triggers during the normal network handling loop, so a connection that should timeout after N seconds may persist until some activity happens on another (unrelated) connection.</p>
 <h2>FILES</h2>
<p>If ghost-handling is enabled via the &quot;--ghosts&quot; option, the hosts.cfg file is read to determine the names of all known hosts.</p>
 <h2>SEE ALSO</h2>
<p>xymon(7), xymonserver.cfg(5).</p>
