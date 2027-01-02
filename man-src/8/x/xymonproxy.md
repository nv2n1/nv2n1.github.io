---
title: "xymonproxy(8)"
name: "xymonproxy"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymonproxy/"
description: "xymonproxy – Xymon message proxy"
---

<p>xymonproxy – Xymon message proxy</p> <h2>SYNOPSIS</h2>
<pre><code>xymonproxy [options] --server=$XYMSRV</code></pre><h2>DESCRIPTION</h2>
<p><i>xymonproxy(8)</i> is a proxy for forwarding Xymon messages from one server to another. It will typically be needed if you have clients behind a firewall, so they cannot send status messages to the Xymon server directly.</p>
<p>xymonproxy serves three purposes. First, it acts as a regular proxy server, allowing clients that cannot connect directly to the Xymon servers to send data. Although xymonproxy is optimized for handling status messages, it will forward all types of messages, including notes- and data-messages.</p>
<p>Second, it acts as a buffer, smoothing out peak loads if many clients try to send status messages simultaneously. xymonproxy can absorb messages very quickly, but will queue them up internally and forward them to the Xymon server at a reasonable pace.</p>
<p>Third, xymonproxy merges small &quot;status&quot; messages into larger &quot;combo&quot; messages. This can dramatically decrease the number of connections that need to go from xymonproxy to the Xymon server. The merging of messages causes &quot;status&quot; messages to be delayed for up to 0.25 seconds before being sent off to the Xymon server.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--server=SERVERIP[:PORT][,SERVER2IP[:PORT]]</dt> 
<dd>Specifies the IP-address and optional portnumber where incoming messages are forwarded to. The default portnumber is 1984, the standard Xymon port number. If you have setup the normal Xymon environment, you can use &quot;--server=$XYMSRV&quot;. Up to 3 servers can be specified; incoming messages are sent to all of them (except &quot;config&quot;, &quot;query&quot; and &quot;download&quot; messages, which go to the LAST server only). If you have Xymon clients sending their data via this proxy, note that the clients will receive their configuration data from the LAST of the servers listed here. This option is required.  </dd> 
<dt>--listen=LOCALIP[:PORT]</dt> 
<dd>Specifies the IP-adress where xymonproxy listens for incoming connections. By default, xymonproxy listens on all IP-addresses assigned to the host. If no portnumber is given, port 1984 will be used.  </dd> 
<dt>--timeout=N</dt> 
<dd>Specifies the number of seconds after which a connection is aborted due to a timeout. Default: 10 seconds.  </dd> 
<dt>--report=[PROXYHOSTNAME.]SERVICE</dt> 
<dd>If given, this option causes xymonproxy to send a status report every 5 minutes to the Xymon server about itself. If you have set the standard Xymon environment, you can use &quot;--report=xymonproxy&quot; to have xymonproxy report its status to a &quot;xymonproxy&quot; column in Xymon. The default for PROXYHOSTNAME is the $MACHINE environment variable, i.e. the hostname of the server running xymonproxy. See REPORT OUTPUT below for an explanation of the report contents.  </dd> 
<dt>--lqueue=N</dt> 
<dd>Size of the listen-queue where incoming connections can queue up before being processed. This should be large to accommodate bursts of activity from clients. Default: 512.  </dd> 
<dt>--daemon</dt> 
<dd>Run in daemon mode, i.e. detach and run as a background process. This is the default.  </dd> 
<dt>--no-daemon</dt> 
<dd>Runs xymonproxy as a foreground process.  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>Specifies the location of a file containing the process-ID of the xymonproxy daemon process. Default: /var/run/xymonproxy.pid.  </dd> 
<dt>--logfile=FILENAME</dt> 
<dd>Sends all logging output to the specified file instead of stderr.  </dd> 
<dt>--log-details</dt> 
<dd>Log details (IP-address, message type and hostname) to the logfile. This can also be enabled and disabled at run-time by sending the xymonproxy process a SIGUSR1 signal.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>REPORT OUTPUT</h2>
<p>If enabled via the &quot;--report&quot; option, xymonproxy will send a status message about itself to the Xymon server once every 5 minutes.</p>
<p>The status message includes the following information:</p>

<dl> 
<dt>Incoming messages</dt> 
<dd>The total number of connections accepted from clients since the proxy started. The &quot;(N msgs/second)&quot; is the average number of messages per second over the past 5 minutes.  </dd> 
<dt>Outbound messages</dt> 
<dd>The total number of messages sent to the Xymon server. Note that this is probably smaller than the number of incoming messages, since xymonproxy merges messages before sending them.  </dd> 
<dt>Incoming - Combo messages</dt> 
<dd>The number of &quot;combo&quot; messages received from a client.  </dd> 
<dt>Incoming - Status messages</dt> 
<dd>The number of &quot;status&quot; messages received from a client. xymonproxy attempts to merge these into &quot;combo&quot; messages. The &quot;Messages merged&quot; is the number of &quot;status&quot; messages that were merged into a combo message, the &quot;Resulting combos&quot; is the number of &quot;combo&quot; messages that resulted from the merging.  </dd> 
<dt>Incoming - Other messages</dt> 
<dd>The number of other messages (data, notes, ack, query, ...) messages received from a client.  </dd> 
<dt>Proxy resources - Connection table size</dt> 
<dd>This is the number of connection table slots in the proxy. This measures the number of simultaneously active requests that the proxy has handled, and so gives an idea about the peak number of clients that the proxy has handled simultaneously.  </dd> 
<dt>Proxy resources - Buffer space</dt> 
<dd>This is the number of KB memory allocated for network buffers.  </dd> 
<dt>Timeout details - reading from client</dt> 
<dd>The number of messages dropped because reading the message from the client timed out.  </dd> 
<dt>Timeout details - connecting to server</dt> 
<dd>The number of messages dropped, because a connection to the Xymon server could not be established.  </dd> 
<dt>Timeout details - sending to server</dt> 
<dd>The number of messages dropped because the communication to the Xymon server timed out after a connection was established.  </dd> 
<dt>Timeout details - recovered</dt> 
<dd>When a timeout happens while sending the status message to the server, xymonproxy will attempt to recover the message and retry sending it to the server after waiting a few seconds. This number is the number of messages that were recovered, and so were not lost.  </dd> 
<dt>Timeout details - reading from server</dt> 
<dd>The number of response messages that timed out while attempting to read them from the server. Note that this applies to the &quot;config&quot; and &quot;query&quot; messages only, since all other message types do not get any response from the servers.  </dd> 
<dt>Timeout details - sending to client</dt> 
<dd>The number of response messages that timed out while attempting to send them to the client. Note that this applies to the &quot;config&quot; and &quot;query&quot; messages only, since all other message types do not get any response from the servers.  </dd> 
<dt>Average queue time</dt> 
<dd>The average time it took the proxy to process a message, calculated from the messages that have passed through the proxy during the past 5 minutes. This number is computed from the messages that actually end up establishing a connection to the Xymon server, i.e. status messages that were combined into combo-messages do not go into the calculation - if they did, it would reduce the average time, since it is faster to merge messages than send them out over the network.  </dd>
</dl> <h2></h2>
<p>If you think the numbers do not add up, here is how they relate.</p>
<p>The &quot;Incoming messages&quot; should be equal to the sum of the &quot;Incoming Combo/Status/Page/Other messages&quot;, or slightly more because messages in transit are not included in the per-type message counts.</p>
<p>The &quot;Outbound messages&quot; should be equal to sum of the &quot;Incoming Combo/Page/Other messages&quot;, plus the &quot;Resulting combos&quot; count, plus &quot;Incoming Status messages&quot; minus &quot;Messages merged&quot; (this latter number is the number of status messages that were NOT merged into combos, but sent directly). The &quot;Outbound messages&quot; may be slightly lower than that, because messages in transit are not included in the &quot;Outbound messages&quot; count until they have been fully sent.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt>SIGHUP</dt> 
<dd>Re-opens the logfile, e.g. after it has been rotated.  </dd> 
<dt>SIGTERM</dt> 
<dd>Shut down the proxy.  </dd> 
<dt>SIGUSR1</dt> 
<dd>Toggles logging of individual messages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(1), xymond(1), xymon(7)</p>
