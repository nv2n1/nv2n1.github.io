---
title: "mosquitto(8)"
name: "mosquitto"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mosquitto/"
description: "mosquitto – an MQTT broker"
---

<p>mosquitto – an MQTT broker</p> <h2>SYNOPSIS</h2>
<pre><code>mosquitto [-c config file] [-d | --daemon] [-p port number] [-q] [-v] [--tls-keylog file]</code></pre><h2>DESCRIPTION</h2>
<p><b>mosquitto</b> is a broker for the MQTT protocol version 5.0/3.1.1/3.1.</p>
<p>It is part of the overall mosquitto project. See <b>mosquitto</b>(7) for an overview of all man pages.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--config-file</b></p>
<p>Load configuration from a file. If not given, then the broker will listen on port 1883 bound to the loopback interface, and the default values as described in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) are used.</p>
<p><br/>
<b>Important</b>
<br/>
See the <b>-p</b> option for a description of changes in behaviour from 1.6.x to 2.0.</p> <p><b>-d</b>, <b>--daemon</b></p>
<p>Run <b>mosquitto</b> in the background as a daemon. All other behaviour remains the same.</p>
<p><b>-p</b>, <b>--port</b></p>
<p>Listen on the port specified. May be specified up to 10 times to open multiple sockets listening on different ports.</p>
<p><br/>
<b>Important</b>
<br/>
In version 1.6.x and earlier, the listener defined by <b>-p</b> (or the default port of 1883) would be bound to all interfaces and so be accessible from any network. It could also be used in combination with <b>-c</b>.</p><p>From version 2.0 onwards, the listeners defined with <b>-p</b> are bound to the loopback interface only, and so can only be connected to from the local machine. If both <b>-p</b> is used and a listener is defined in a configuration file, then the <b>-p</b> options are IGNORED.</p>
 <p><b>-q</b>, <b>--quiet</b></p>
<p>Available from version 2.1.</p><p>Disable all logging. This is equivalent to setting <b>log_type</b> to <b>none</b> in the configuration file. This overrides any logging options given in the configuration file and also overrides <b>--verbose</b>.</p> <p><b>--test-config</b></p>
<p>Available from version 2.1.</p><p>Load the config file specified with <b>-c</b>, and verify that it is valid but do not start the broker. The broker exit code will be 0 if the config was valid, or non-zero if no config file was specified or the config file was invalid.</p> <p><b>--tls-keylog</b> <i>file</i></p>
<p>Available from version 2.1.</p><p>Log TLS connection information to <i>file</i>. This option allows tools such as <b>tcpdump</b>, <b>wireshark</b> and <b>mqttshark</b> to decrypt TLS traffic and inspect the MQTT traffic. In Wireshark this can be done by setting the <b>(Pre)-Master-Secret log filename</b> option for the <b>Transport Layer Security</b> protocol.</p>
<p>This option should be used for debugging only, it must not be used in production.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Use verbose logging. This is equivalent to setting <b>log_type</b> to <b>all</b> in the configuration file. This overrides any logging options given in the configuration file.</p> <h2>CONFIGURATION</h2>
<p>The broker can be configured using a configuration file as described in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) and this is the main point of information for mosquitto. The files required for SSL/TLS support are described in <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7).</p> <h2>PLATFORM LIMITATIONS</h2>
<p>Some versions of Windows have limitations on the number of concurrent connections due to the Windows API being used. In modern versions of Windows, e.g. Windows 10 or Windows Server 2019, this is approximately 8192 connections. In earlier versions of Windows, this limit is 2048 connections.</p> <h2>MQTT SUPPORT</h2>
<p>Mosquitto supports MQTT v5.0, v3.1.1, and v3.1.</p> <h3>MQTT v5.0</h3>
<p>Mosquitto provides full MQTT v5.0 support, but some features are not used directly. The following sections describe the new features and explain where Mosquitto does not make use of a feature.</p>
<p><b>Features</b> <br/>
</p> <p><b>Enhanced authentication</b></p>
<p>Basic MQTT authentication uses username/password checks. Enhanced authentication allows different authentication schemes to be integrated into MQTT, and even those schemes with multiple step processes. Clients request a particular type of authentication and if the broker is configured for that scheme the authentication continues. Mosquitto supports enhanced authentication through plugins.</p>
<p><b>Error handling</b></p>
<p>Most MQTT packets now have the concept of a <b>reason code</b> which indicates success or failure, and what the failure was. Mosquitto provides full support for reason codes, but does not make use of the <b>reason string</b> feature which can be used to provide a human readable error string to explain the reason code.</p>
<p><b>Flow control</b></p>
<p>The number of &quot;in flight&quot; messages for QoS 1 and QoS 2 can be controlled by both the client and the broker.</p>
<p><b>Request / response</b></p>
<p>MQTT v5.0 adds a request/response pattern that allows a client to publish a message and instruct the subscribers of that message where to publish a response.</p>
<p><b>Server redirection</b></p>
<p>Server redirection is the concept of telling a client to connect to a different MQTT broker, either on CONNECT or with a broker initiated DISCONNECT. Mosquitto does not currently make use of this feature.</p>
<p><b>Shared subscriptions</b></p>
<p>When multiple clients subscribe to the same shared subscription, only one client out of the group will receive each message which allows for distributing work loads.</p> <p><b>Packet properties</b> <br/>
</p> <p>MQTT v5.0 allows properties to be added to packets to control certain behaviour. Unless noted, Mosquitto support the properties listed below.</p>
<p><b>CONNECT</b></p> 
<p>•Authentication data</p>

<p>•Authentication method</p>

<p>•Maximum packet size</p>

<p>•Receive maximum</p>

<p>•Request problem information - supported but not used</p>

<p>•Request response information - supported but not used</p>

<p>•Session expiry interval</p>

<p>•Topic alias maximum</p>

<p>•User property</p> <p><b>Last will and testament</b></p> 
<p>•Content type</p>

<p>•Correlation data</p>

<p>•Message expiry interval</p>

<p>•Payload format indicator</p>

<p>•Response topic</p>

<p>•User property</p>

<p>•Will delay interval</p> <p><b>CONNACK</b></p> 
<p>•Assigned client identifier</p>

<p>•Authentication data</p>

<p>•Authentication method</p>

<p>•Maximum packet size</p>

<p>•Maximum qos</p>

<p>•Reason string - supported but not used</p>

<p>•Receive maximum</p>

<p>•Response information - supported but not used</p>

<p>•Retain available</p>

<p>•Server keep alive</p>

<p>•Server reference - supported but not used</p>

<p>•Session expiry interval</p>

<p>•Shared subscription available</p>

<p>•Subscription identifiers available</p>

<p>•Topic alias maximum</p>

<p>•User property</p>

<p>•Wildcard subscription available</p> <p><b>PUBLISH</b></p> 
<p>•Content type</p>

<p>•Correlation data</p>

<p>•Message expiry interval</p>

<p>•Payload format indicator</p>

<p>•Response topic</p>

<p>•Subscription identifier</p>

<p>•Topic alias</p>

<p>•User property</p> <p><b>PUBACK / PUBREC / PUBREL / PUBCOMP / SUBACK / SUBSCRIBE / SUBACK</b></p> 
<p>•Reason string - supported but not used</p>

<p>•User property</p> <p><b>SUBSCRIBE</b></p> 
<p>•Subscription identifier</p>

<p>•User property</p> <p><b>DISCONNECT</b></p> 
<p>•Reason string - supported but not used</p>

<p>•Server reference - supported but not used</p>

<p>•Session expiry interval</p>

<p>•User property</p> <p><b>AUTH</b></p> 
<p>•Authentication method</p>

<p>•Authentication data</p>

<p>•Reason string - supported but not used</p>

<p>•User property</p> <h3>MQTT v3.1.1</h3>
<p>Mosquitto provides full MQTT v3.1.1 support.</p> <h3>MQTT v3.1</h3>
<p>Mosquitto provides full MQTT v3.1 support.</p> <h3>MQTT v3</h3>
<p>MQTT v3 is an obsolete version of the protocol that does not support username/password authentication and used the <b>clean start</b> flag in the CONNECT packet which applied only to the start of a session. An MQTT v3 client will be able to successfully connect to a Mosquitto instance that does not require authentication.</p> <h2>BROKER STATUS</h2>
<p>Clients can find information about the broker by subscribing to topics in the $SYS hierarchy as follows. Topics marked as static are only sent once per client on subscription. All other topics are updated every <b>sys_interval</b> seconds. If <b>sys_interval</b> is 0, then updates are not sent.</p>
<p>Note that if you are using a command line client to interact with the $SYS topics and your shell interprets $ as an environment variable, you need to place the topic in single quotes '$SYS/...' or to escape the dollar symbol: \$SYS/... otherwise the $SYS will be treated as an environment variable.</p>
<p><b>$SYS/broker/bytes/received</b></p>
<p>The total number of bytes received since the broker started.</p>
<p><b>$SYS/broker/bytes/sent</b></p>
<p>The total number of bytes sent since the broker started.</p>
<p><b>$SYS/broker/clients/connected</b>, <b>$SYS/broker/clients/active</b> (deprecated)</p>
<p>The number of currently connected clients.</p>
<p><b>$SYS/broker/clients/expired</b></p>
<p>The number of disconnected persistent clients that have been expired and removed through the persistent_client_expiration option.</p>
<p><b>$SYS/broker/clients/disconnected</b>, <b>$SYS/broker/clients/inactive</b> (deprecated)</p>
<p>The total number of persistent clients (with clean session disabled) that are registered at the broker but are currently disconnected.</p>
<p><b>$SYS/broker/clients/maximum</b></p>
<p>The maximum number of clients that have been connected to the broker at the same time.</p>
<p><b>$SYS/broker/clients/total</b></p>
<p>The total number of connected and disconnected client sessions currently registered on the broker.</p>
<p><b>$SYS/broker/connection/#</b></p>
<p>When bridges are configured to/from the broker, common practice is to provide a status topic that indicates the state of the connection. This is provided within $SYS/broker/connection/ by default. If the value of the topic is 1 the connection is active, if 0 then it is not active. See the Bridges section below for more information on bridges.</p>
<p><b>$SYS/broker/connections/socket/count</b></p>
<p>The total number of socket connections that have been made to the broker, whether or not the MQTT connections were ultimately successful.</p>
<p><b>$SYS/broker/heap/current</b></p>
<p>The current size of the heap memory in use by mosquitto. Note that this topic may be unavailable depending on compile time options.</p>
<p><b>$SYS/broker/heap/maximum</b></p>
<p>The largest amount of heap memory used by mosquitto. Note that this topic may be unavailable depending on compile time options.</p>
<p><b>$SYS/broker/load/connections/+</b></p>
<p>The moving average of the number of CONNECT packets received by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of connections received in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/bytes/received/+</b></p>
<p>The moving average of the number of bytes received by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of bytes received in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/bytes/sent/+</b></p>
<p>The moving average of the number of bytes sent by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of bytes sent in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/messages/received/+</b></p>
<p>The moving average of the number of all types of MQTT messages received by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of messages received in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/messages/sent/+</b></p>
<p>The moving average of the number of all types of MQTT messages sent by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of messages send in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/publish/dropped/+</b></p>
<p>The moving average of the number of publish messages dropped by the broker over different time intervals. This shows the rate at which durable clients that are disconnected are losing messages. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of messages dropped in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/publish/received/+</b></p>
<p>The moving average of the number of publish messages received by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of publish messages received in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/publish/sent/+</b></p>
<p>The moving average of the number of publish messages sent by the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of publish messages sent in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/load/sockets/+</b></p>
<p>The moving average of the number of socket connections opened to the broker over different time intervals. The final &quot;+&quot; of the hierarchy can be 1min, 5min or 15min. The value returned represents the number of socket connections in 1 minute, averaged over 1, 5 or 15 minutes.</p>
<p><b>$SYS/broker/messages/received</b></p>
<p>The total number of messages of any type received since the broker started.</p>
<p><b>$SYS/broker/messages/sent</b></p>
<p>The total number of messages of any type sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/connect/received</b></p>
<p>The total number of MQTT CONNECT messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/connack/sent</b></p>
<p>The total number of MQTT CONNACK messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/publish/dropped</b>, <b>$SYS/broker/publish/messages/dropped</b></p>
<p>The total number of MQTT PUBLISH messages that have been dropped due to inflight/queuing limits. See the max_inflight_messages and max_queued_messages options in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) for more information.</p>
<p><b>$SYS/broker/mqtt/publish/received</b>, <b>$SYS/broker/publish/messages/received</b></p>
<p>The total number of MQTT PUBLISH messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/publish/sent</b>, <b>$SYS/broker/publish/messages/sent</b></p>
<p>The total number of MQTT PUBLISH messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/puback/received</b></p>
<p>The total number of MQTT PUBACK messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/puback/sent</b></p>
<p>The total number of MQTT PUBACK messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubrec/received</b></p>
<p>The total number of MQTT PUBREC messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubrec/sent</b></p>
<p>The total number of MQTT PUBREC messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubrel/received</b></p>
<p>The total number of MQTT PUBREL messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubrel/sent</b></p>
<p>The total number of MQTT PUBREL messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubcomp/received</b></p>
<p>The total number of MQTT PUBCOMP messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/pubcomp/sent</b></p>
<p>The total number of MQTT PUBCOMP messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/subscribe/received</b></p>
<p>The total number of MQTT SUBSCRIBE messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/suback/sent</b></p>
<p>The total number of MQTT SUBACK messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/unsubscribe/received</b></p>
<p>The total number of MQTT UNSUBSCRIBE messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/unsuback/sent</b></p>
<p>The total number of MQTT UNSUBACK messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/pingreq/received</b></p>
<p>The total number of MQTT PINGREQ messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/pingresp/sent</b></p>
<p>The total number of MQTT PINGRESP messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/disconnect/received</b></p>
<p>The total number of MQTT DISCONNECT messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/disconnect/sent</b></p>
<p>The total number of MQTT DISCONNECT messages sent since the broker started.</p>
<p><b>$SYS/broker/mqtt/auth/received</b></p>
<p>The total number of MQTT AUTH messages received since the broker started.</p>
<p><b>$SYS/broker/mqtt/auth/sent</b></p>
<p>The total number of MQTT AUTH messages sent since the broker started.</p>
<p><b>$SYS/broker/packet/out/count</b></p>
<p>The current number of packets queued for delivery across all clients. A large and increasing value here may indicate messages are being sent faster than the network can handle.</p>
<p><b>$SYS/broker/packet/out/bytes</b></p>
<p>The current number of bytes in packets queued for delivery across all clients. A large and increasing value here may indicate messages are being sent faster than the network can handle.</p>
<p><b>$SYS/broker/publish/bytes/received</b></p>
<p>The total number of PUBLISH payload bytes received since the broker started.</p>
<p><b>$SYS/broker/publish/bytes/sent</b></p>
<p>The total number of PUBLISH payload bytes sent since the broker started.</p>
<p><b>$SYS/broker/retained messages/count</b></p>
<p>The total number of retained messages active on the broker.</p>
<p><b>$SYS/broker/store/messages/count</b>, <b>$SYS/broker/messages/stored</b> (deprecated)</p>
<p>The number of messages currently held in the message store. This includes retained messages and messages queued for durable clients.</p>
<p><b>$SYS/broker/store/messages/bytes</b></p>
<p>The number of bytes currently held by message payloads in the message store. This includes retained messages and messages queued for durable clients.</p>
<p><b>$SYS/broker/shared_subscriptions/count</b></p>
<p>The total number of shared subscriptions active on the broker.</p>
<p><b>$SYS/broker/subscriptions/count</b></p>
<p>The total number of subscriptions active on the broker.</p>
<p><b>$SYS/broker/version</b></p>
<p>The version of the broker. Static.</p> <h2>WILDCARD TOPIC SUBSCRIPTIONS</h2>
<p>In addition to allowing clients to subscribe to specific topics, mosquitto also allows the use of two wildcards in subscriptions. <b>+</b> is the wildcard used to match a single level of hierarchy. For example, for a topic of &quot;a/b/c/d&quot;, the following example subscriptions will match:</p>

<p>•a/b/c/d</p>

<p>•+/b/c/d</p>

<p>•a/+/c/d</p>

<p>•a/+/+/d</p>

<p>•+/+/+/+</p>
<p>The following subscriptions will not match:</p>

<p>•a/b/c</p>

<p>•b/+/c/d</p>

<p>•+/+/+</p>
<p>The second wildcard is <b>#</b> and is used to match all subsequent levels of hierarchy. With a topic of &quot;a/b/c/d&quot;, the following example subscriptions will match:</p>

<p>•a/b/c/d</p>

<p>•#</p>

<p>•a/#</p>

<p>•a/b/#</p>

<p>•a/b/c/#</p>

<p>•+/b/c/#</p>
<p>The $SYS hierarchy does not match a subscription of &quot;#&quot;. If you want to observe the entire $SYS hierarchy, subscribe to $SYS/#.</p>
<p>Note that the wildcards must be only ever used on their own, so a subscription of &quot;a/b+/c&quot; is not valid use of a wildcard. The <b>#</b> wildcard must only ever be used as the final character of a subscription.</p> <h2>BRIDGES</h2>
<p>Multiple brokers can be connected together with the bridging functionality. This is useful where it is desirable to share information between locations, but where not all of the information needs to be shared. An example could be where a number of users are running a broker to help record power usage and for a number of other reasons. The power usage could be shared through bridging all of the user brokers to a common broker, allowing the power usage of all users to be collected and compared. The other information would remain local to each broker.</p>
<p>For information on configuring bridges, see <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5).</p> <h2>SIGNALS</h2>
<p>On POSIX systems Mosquitto can receive signals and act on them as described below. To send signals, use e.g. <b>kill -HUP &lt;process id of mosquitto&gt;</b></p>
<p>SIGHUP</p>
<p>Upon receiving the SIGHUP signal, mosquitto will attempt to reload configuration file data, assuming that the <b>-c</b> argument was provided when mosquitto was started. Not all configuration parameters can be reloaded without restarting. See <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) for details.</p><p>If TLS certificates are in use, then mosquitto will also reload certificate on receiving a SIGHUP.</p>
<p>The logs will also be closed and reopened.</p> <p>SIGRTMIN</p>
<p>Upon receiving the SIGRTMIN signal, mosquitto will close and reopen the logs to support log rotation.</p>
<p>SIGUSR1</p>
<p>Upon receiving the SIGUSR1 signal, mosquitto will write the persistence database to disk. This signal is only acted upon if persistence is enabled.</p>
<p>SIGUSR2</p>
<p>The SIGUSR2 signal causes mosquitto to print out the current subscription tree, along with information about where retained messages exist. This is intended as a testing feature only and may be removed at any time.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>MOSQUITTO_UNSAFE_ALLOW_SYMLINKS</b></p>
<p>By default, sensitive file with a path including a symbolic link will be refused to be loaded. Set this environment variable to any value to allow load files through symbolic links. Note that making use of this variable could expose you to symlink attacks and so it should only be used in cases where you are absolutely sure this is not a risk.</p> <h2>FILES</h2>
<p>/etc/mosquitto/mosquitto.conf</p>
<p>Configuration file. See <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5).</p>
<p>/var/lib/mosquitto/mosquitto.db</p>
<p>Persistent message data storage location if persist enabled.</p>
<p>/etc/hosts.allow, /etc/hosts.deny</p>
<p>Host access control via tcp-wrappers as described in <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5).</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7), <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7), <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5), <b>mosquitto_ctrl</b>(1), <b><a href="/docs/linux/man/1-mosquitto_passwd/">mosquitto_passwd</a></b>(1), <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1), <b>mosquitto_rr</b>(1), <b><a href="/docs/linux/man/1-mosquitto_sub/">mosquitto_sub</a></b>(1), <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3)</p> <h2>THANKS</h2>
<p>Thanks to Andy Stanford-Clark for being one of the people who came up with MQTT in the first place. Thanks to Andy and Nicholas O'Leary for providing clarifications of the protocol.</p>
<p>Thanks also to everybody at the Ubuntu UK Podcast and Linux Outlaws for organising OggCamp, where Andy gave a talk that inspired mosquitto.</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
