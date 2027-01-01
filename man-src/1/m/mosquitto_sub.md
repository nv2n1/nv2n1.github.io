---

title: "mosquitto_sub(1)"
name: "mosquitto_sub"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_sub/"
description: "mosquitto_sub – an MQTT version 5/3.1.1/3.1 client for subscribing to topics"
---

<p>mosquitto_sub – an MQTT version 5/3.1.1/3.1 client for subscribing to topics</p> <h2>SYNOPSIS</h2>
<p>mosquitto_sub [options] {-t message-topic... | -U unsubscribe-topic...}</p><p>options: [auth-options] [connection-options] [misc-options] [mqtt-options] [output-options] [tls-certificate-options | tls-psk-options]</p><p>auth-options: [-u username] [-P password]</p><p>connection-options: {[-h hostname] [--unix socket path] [-p port-number] | -L URL } [-A bind-address] [--nodelay] [-S] [--ws] [--proxy socks-url]</p><p>misc-options: [-E] [-o config-file] [-W message-processing-timeout]</p><p>mqtt-options: [-c] [-D command identifier value] [-i client-id] [-I client-id-prefix] [-k keepalive-time] [-q message-QoS] [--retain-as-published] [--retain-handling always | new | never] [-V protocol-version] [-x session-expiry-interval] [--will-topic topic [--will-payload payload] [--will-qos qos] [--will-retain]]</p><p>output-options: [-d] [-C msg-count] [--message-rate] [-N] [--pretty] [--random-filter chance] [--remove-retained] [-R | --retained-only] [--quiet] [-T filter-out...] [-v] [-w | --watch]</p><p>tls-certificate-options: [--no-tls] {--cafile file | --capath dir} [--tls-use-os-certs] [--cert file] [--key file] [--ciphers ciphers] [--insecure] [--tls-alpn protocol] [--tls-keylog file] [--tls-version version] [--tls-engine engine] [--keyform {pem | engine}] [--tls-engine-kpass-sha1 kpass-sha1]</p><p>tls-psk-options: --psk hex-key --psk-identity identity [--ciphers ciphers] [--tls-version version]</p><p>mosquitto_sub [--help]</p><h2>DESCRIPTION</h2>
<p><b>mosquitto_sub</b> is a simple MQTT version 5/3.1.1 client that will subscribe to topics and print the messages that it receives.</p>
<p>In addition to subscribing to topics, <b>mosquitto_sub</b> can filter out received messages so they are not printed (see the <b>-T</b> option) or unsubscribe from topics (see the <b>-U</b> option). Unsubscribing from topics is useful for clients connecting with clean session set to false.</p> <h2>ENCRYPTED CONNECTIONS</h2>
<p>This client supports TLS encrypted connections. It is strongly recommended that you use an encrypted connection for anything more than the most basic setup.</p>
<p>To enable TLS connections when using x509 certificates, one of either <b>--cafile</b> or <b>--capath</b> can be provided as an option.</p>
<p>Alternatively, if the <b>-p 8883</b> option is used then the OS provided certificates will be loaded and neither <b>--cafile</b> or <b>--capath</b> are needed.</p>
<p>To enable TLS connections when using TLS-PSK, you must use the <b>--psk</b> and the <b>--psk-identity</b> options.</p> <h2>OPTIONS</h2>
<p>There are three ways to provide options to mosquitto_sub: the default config file, a specified config file, or options on the command line.</p> <h3>Default Config File</h3>
<p>The default config file is located at <b>$XDG_CONFIG_HOME/mosquitto_sub</b> or <b>$HOME/.config/mosquitto_sub</b> on POSIX systems, or <b>%USERPROFILE%\mosquitto_sub</b> on Windows.</p>
<p>The contents of the config file should consist of options, one per line in the format: <b>-option </b><b></b><i>value</i>. If options are also specified on the command line, those options will override the same options set in the config file. The exceptions to this are the message type options, of which only one can be specified. Note also that currently some options cannot be negated, e.g. <b>-S</b>. TLS encryption options can be negated with the <b>--no-tls</b> option.</p>
<p>Config file lines that have a <b>#</b> as the first character are treated as comments and not processed any further.</p>
<p>It is suggested that config files are primarily used for authentication purposes. Use of a config file allows you to authenticate without the need to show the username and password on the command line.</p> <h3>Config File</h3>
<p>Available from version 2.1.</p>
<p>A config file can be specified on the command line using <b>-o </b><b></b><i>config-file</i>. If the <b>-o</b> option is used, the default config file will not be loaded.</p>
<p>The format is the same as for the default config file.</p> <h3>The options</h3>
<p><b>-A</b></p>
<p>Bind the outgoing connection to a local ip address/hostname. Use this argument if you need to restrict network communication to a particular interface.</p>
<p><b>-c</b>, <b>--disable-clean-session</b></p>
<p>Disable 'clean session' / enable persistent client mode. When this argument is used, the broker will be instructed not to clean existing sessions for the same client id when the client connects, and sessions will never expire when the client disconnects. MQTT v5 clients can change their session expiry interval with the <b>-x</b> argument.</p><p>When a session is persisted on the broker, the subscriptions for the client will be maintained after it disconnects, along with subsequent QoS 1 and QoS 2 messages that arrive. When the client reconnects and does not clean the session, it will receive all of the queued messages.</p>
<p>If using this option, the client id must be set manually with <b>--id</b>.</p> <p><b>--cafile</b></p>
<p>Define the path to a file containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>See also <b>--capath</b></p> <p><b>--capath</b></p>
<p>Define the path to a directory containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>For <b>--capath</b> to work correctly, the certificate files must have &quot;.crt&quot; as the file ending and you must run &quot;openssl rehash &lt;path to capath&gt;&quot; each time you add/remove a certificate.</p>
<p>See also <b>--cafile</b></p> <p><b>--cert</b></p>
<p>Define the path to a file containing a PEM encoded certificate for this client, if required by the server.</p><p>See also <b>--key</b> and the Encrypted Connections section.</p> <p><b>--ciphers</b></p>
<p>An openssl compatible list of TLS ciphers to support in the client. See <b>ciphers</b>(1) for more information.</p>
<p><b>-C</b></p>
<p>Disconnect and exit the program immediately after the given count of messages have been received. This may be useful in shell scripts where on a single status value is required, for example.</p><p>Combine with <b>-R</b> or <b>--retain-handling never</b> to print only the first set of fresh messages (i.e. that does not have the retained flag set), or with <b>-T</b> to filter which topics are processed.</p> <p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug messages.</p>
<p><b>-D</b>, <b>--property</b></p>
<p>Set MQTT v5 properties for with this client. If you use this option, the client will be set to be an MQTT v5 client. This option has two forms:</p><p><b>-D command identifier value</b></p>
<p><b>-D command identifier name value</b></p>
<p><b>command</b> is the MQTT command/packet identifier and can be one of CONNECT, PUBLISH, PUBACK, PUBREC, PUBCOMP, SUBSCRIBE, UNSUBSCRIBE, DISCONNECT, AUTH, or WILL. The properties available for each command are listed in the Properties section.</p>
<p><b>identifier</b> is the name of the property to add. This is as described in the specification, but with '-' as a word separator. For example: <b>payload-format-indicator</b>. More details are in the Properties section.</p>
<p><b>value</b> is the value of the property to add, with a data type that is property specific.</p>
<p><b>name</b> is only used for the <b>user-property</b> property as the first of the two strings in the string pair. In that case, <b>value</b> is the second of the strings in the pair.</p> <p><b>-E</b></p>
<p>If this option is given, <b>mosquitto_sub</b> will exit immediately that all of its subscriptions have been acknowledged by the broker. In conjunction with <b>-c</b> this allows a durable client session to be initialised on the broker for future use without requiring any messages to be received.</p>
<p><b>-F</b></p>
<p>Specify output printing format. This option allows you to choose what information from each message is printed to the screen. See the Output Format section below for full details.</p><p>This option overrides the <b>-v</b> option, but does not override the <b>-N</b> option.</p> <p><b>--help</b></p>
<p>Display usage information.</p>
<p><b>-h</b>, <b>--host</b></p>
<p>Specify the host to connect to. Defaults to localhost.</p>
<p><b>-i</b>, <b>--id</b></p>
<p>The id to use for this client. If not given, a client id will be generated depending on the MQTT version being used. For v3.1.1/v3.1, the client generates a client id in the format <b>mosq-XXXXXXXXXXXXXXXXXX</b>, where the <b>X</b> are replaced with random alphanumeric characters. For v5.0, the client sends a zero length client id, and the server will generate a client id for the client.</p>
<p><b>-I</b>, <b>--id-prefix</b></p>
<p>Provide a prefix that the client id will be built from by appending the process id of the client. This is useful where the broker is using the clientid_prefixes option. Cannot be used at the same time as the <b>--id</b> argument.</p>
<p><b>--insecure</b></p>
<p>When using certificate based encryption, this option disables verification of the server hostname in the server certificate. This can be useful when testing initial server configurations but makes it possible for a malicious third party to impersonate your server through DNS spoofing, for example. Use this option in testing only. If you need to resort to using this option in a production environment, your setup is at fault and there is no point using encryption.</p>
<p><b>-k</b>, <b>--keepalive</b></p>
<p>The number of seconds between sending PING commands to the broker for the purposes of informing it we are still connected and functioning. Defaults to 60 seconds.</p>
<p><b>--key</b></p>
<p>Define the path to a file containing a PEM encoded private key for this client, carrying out mutual TLS with the server.</p><p>See also <b>--cert</b> and the Encrypted Connections section.</p> <p><b>--keyform</b></p>
<p>Specifies the type of private key in use when making TLS connections.. This can be &quot;pem&quot; or &quot;engine&quot;. This parameter is useful when a TPM module is being used and the private key has been created with it. Defaults to &quot;pem&quot;, which means normal private key files are used.</p><p>See also <b>--tls-engine</b>.</p> <p><b>-L</b>, <b>--url</b></p>
<p>Specify specify user, password, hostname, port and topic at once as a URL. The URL must be in the form: mqtt(s)://[username[:password]@]host[:port]/topic or ws(s)://[username[:password]@]host[:port]/path</p><p>Depending on the scheme, the port will default to different values. mqtt:// - 1883, mqtts:// - 8883, ws:// - 80, wss:// - 443.</p> <p><b>--message-rate</b></p>
<p>Available from version 2.1.</p><p>Instead of printing the messages received, print a count of the messages received at one second intervals. Other options related to output formatting are not valid when this option is active.</p> <p><b>-N</b></p>
<p>Do not append an end of line character to the payload when printing. This allows streaming of payload data from multiple messages directly to another application unmodified. Only really makes sense when not using <b>-v</b>.</p>
<p><b>--nodelay</b></p>
<p>Disable Nagle's algorithm for the socket. This means that latency of sent messages is reduced, which is particularly noticeable for small, reasonably infrequent messages. Using this option may result in more packets being sent than would normally be necessary.</p>
<p><b>--no-tls</b></p>
<p>Available from version 2.1.</p><p>Disable all use of TLS encryption. This is useful if you specify TLS options in a configuration file but want to disable those options. It also stops the automatic use of TLS when connecting to port 8883.</p> <p><b>-o</b> <i>config-file</i></p>
<p>Available from version 2.1.</p><p>Load options from a config file. See the Default Config File and Config File sections at the start of the Options section.</p> <p><b>-p</b>, <b>--port</b></p>
<p>Connect to the port specified. If not given, the default of 1883 for plain MQTT or 8883 for MQTT over TLS will be used.</p>
<p><b>-P</b>, <b>--pw</b></p>
<p>Provide a password to be used for authenticating with the broker. Using this argument without also specifying a username is invalid when using MQTT v3.1 or v3.1.1.</p><p>See also the <b>--username</b> option.</p> <p><b>--pretty</b></p>
<p>When using the JSON output format %j or %J, the default is to print in an unformatted fashion. Specifying <b>--pretty</b> prints messages in a prettier, more human readable format.</p>
<p><b>--proxy</b></p>
<p>Specify a SOCKS5 proxy to connect through. &quot;None&quot; and &quot;username&quot; authentication types are supported. The <b>socks-url</b> must be of the form <b>socks5h://[username[:password]@]host[:port]</b>. The protocol prefix <b>socks5h</b> means that hostnames are resolved by the proxy. The symbols %25, %3A and %40 are URL decoded into %, : and @ respectively, if present in the username or password.</p><p>If username is not given, then no authentication is attempted. If the port is not given, then the default of 1080 is used.</p>
<p>If the host is given as an IPv6 address, it must be enclosed in square brackets, e.g. <b>socks5h://[::1]:1080</b>. Note that square brackets have special meaning in some shells, so the proxy url may need quoting in double or single quotes.</p>
<p>More SOCKS versions may be available in the future, depending on demand, and will use different protocol prefixes as described in <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1).</p> <p><b>--psk</b></p>
<p>Provide the hexadecimal (no leading 0x) pre-shared-key matching the one used on the broker to use TLS-PSK encryption support. <b>--psk-identity</b> must also be provided to enable TLS-PSK.</p>
<p><b>--psk-identity</b></p>
<p>The client identity to use with TLS-PSK support. This may be used instead of a username if the broker is configured to do so.</p>
<p><b>-q</b>, <b>--qos</b></p>
<p>Specify the quality of service desired for the incoming messages, from 0, 1 and 2. Defaults to 0. See <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7) for more information on QoS.</p><p>The QoS applies to all topics subscribed to in a single instance of this client.</p> <p><b>--quiet</b></p>
<p>If this argument is given, no runtime errors will be printed. This excludes any error messages given in case of invalid user input (e.g. using <b>--port</b> without a port).</p>
<p><b>-R</b></p>
<p>If this argument is given, messages that are received that have the retain bit set will not be printed. Messages with retain set are &quot;stale&quot;, in that it is not known when they were originally published. When subscribing to a wildcard topic there may be a large number of retained messages. This argument suppresses their display.</p><p>See also <b>--retain-handling</b>.</p> <p><b>--random-filter</b></p>
<p>This option can be used to reduce the proportion of messages that mosquitto_sub prints. The default behaviour is to print all incoming messages. Setting the <i>chance</i> to a floating point value between 0.1 and 100.0 will ensure that on average that percentage of messages will be printed.</p>
<p><b>--remove-retained</b></p>
<p>If this argument is given, then when mosquitto_sub receives a message with the retained bit set, it will send a message to the broker to clear that retained message. This applies to all received messages except those that are filtered out by the <b>-T</b> option. This option still takes effect even if <b>-R</b> is used. See also the <b>--retain-as-published</b> and <b>--retained-only</b> options.</p><p><b>Example 1. </b> Remove all retained messages on the server, assuming we have access to do so, and then exit:</p>
 <pre>	mosquitto_sub -t '#' --remove-retained --retained-only</pre> <p><b>Example 2. </b> Remove a whole tree, with the exception of a single topic:</p>
 <pre>	mosquitto_sub -t 'bbc/#' -T bbc/bbc1 --remove-retained</pre> <p><b>--retained-only</b></p>
<p>If this argument is given, only messages that are received that have the retain bit set will be printed. Messages with retain set are &quot;stale&quot;, in that it is not known when they were originally published. With this argument in use, the receipt of the first non-stale message will cause the client to exit. See also the <b>--retain-as-published</b> option.</p>
<p><b>--retain-as-published</b></p>
<p>If this argument is given, the subscriptions will have the &quot;retain as published&quot; option set. This means that the retain flag on an incoming message will be exactly as set by the publishing client, rather than indicating whether the message is fresh/stale.</p><p>This option is not valid for MQTT v3.1/v3.1.1 clients.</p> <p><b>--retain-handling</b> always | new | never</p>
<p>Available from version 2.1.</p><p>Use this option to control the retain handling option when making a subscription. This controls under what circumstances an existing retained message is sent to the client when the subscription is made.</p>

<p>•<b>always</b> - always deliver retained messages</p>

<p>•<b>new</b> - deliver retained messages the first time a subscription is made, but not on subsequent subscriptions. This is useful for the case where you have a long running client using a non-clean session. If the connection is dropped briefly, when the client reconnects you will not receive the retained messages again.</p>

<p>•<b>never</b> - never deliver retained messages</p> <p><b>-S</b></p>
<p>Use SRV lookups to determine which host to connect to. Performs lookups to <b>_mqtt._tcp.&lt;host&gt;</b> when used in conjunction with <b>-h</b>, otherwise uses <b>_mqtt._tcp.&lt;local dns domain&gt;</b>.</p>
<p><b>-t</b>, <b>--topic</b></p>
<p>The MQTT topic to subscribe to. See <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7) for more information on MQTT topics.</p><p>This option may be repeated to subscribe to multiple topics.</p> <p><b>-T</b>, <b>--filter-out</b></p>
<p>Suppress printing of topics that match the filter. This allows subscribing to a wildcard topic and only printing a partial set of the wildcard hierarchy.</p><p>For example, subscribe to the BBC tree, but suppress output from Radio 3:</p>

<p>•mosquitto_sub -t bbc/# -T bbc/radio3</p>
<p>This option may be repeated to filter out multiple topics or topic trees.</p> <p><b>--tls-alpn</b></p>
<p>Provide a protocol to use when connecting to a broker that has multiple protocols available on a single port, e.g. MQTT and WebSockets.</p>
<p><b>--tls-engine</b></p>
<p>A valid openssl engine id. These can be listed with the <b>openssl engine</b> command.</p><p>See also <b>--keyform</b>.</p> <p><b>--tls-engine-kpass-sha1</b></p>
<p>SHA1 of the private key password when using an TLS engine. Some TLS engines such as the TPM engine may require the use of a password in order to be accessed. This option allows a hex encoded SHA1 hash of the password to the engine directly, instead of the user being prompted for the password.</p><p>See also <b>--tls-engine</b>.</p> <p><b>--tls-keylog</b> <i>file</i></p>
<p>Available from version 2.1.</p><p>Log TLS connection information to <i>file</i>. This option allows tools such as <b>tcpdump</b>, <b>wireshark</b> and <b>mqttshark</b> to decrypt TLS traffic and inspect the MQTT traffic. In Wireshark this can be done by setting the <b>(Pre)-Master-Secret log filename</b> option for the <b>Transport Layer Security</b> protocol.</p>
<p>This option should be used for debugging only, it must not be used in production.</p> <p><b>--tls-use-os-certs</b></p>
<p>If used, this will load and trust the OS provided CA certificates. This can be used in conjunction with <b>--cafile</b> and <b>--capath</b> and can be used on its own to enable TLS mode. This will be set by default if <b>-L mqtts://...</b> is used, or if port is 8883 and no other certificate options are used.</p>
<p><b>--tls-version</b></p>
<p>Choose which TLS protocol version to use when communicating with the broker. Valid options are <b>tlsv1.3</b> and <b>tlsv1.2</b>. The default value is <b>tlsv1.2</b>. Must match the protocol version used by the broker.</p>
<p><b>-u</b>, <b>--username</b></p>
<p>Provide a username to be used for authenticating with the broker.</p><p>See also the <b>--pw</b> argument.</p> <p><b>--unix</b></p>
<p>Connect to a broker through a local unix domain socket instead of a TCP socket. This is a replacement for <b>-h</b> and <b>-L</b>. For example: <b>mosquitto_pub --unix /tmp/mosquitto.sock ...</b></p><p>See the <b>socket_domain</b> option in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) to configure Mosquitto to listen on a unix socket.</p> <p><b>-U</b>, <b>--unsubscribe</b></p>
<p>A topic that will be unsubscribed from. This may be used on its own or in conjunction with the <b>--topic</b> option and only makes sense when used in conjunction with <b>--clean-session</b>.</p><p>If used with <b>--topic</b> then subscriptions will be processed before unsubscriptions.</p>
<p>Note that it is only possible to unsubscribe from subscriptions that have previously been made. It is not possible to punch holes in wildcard subscriptions. For example, subscribing to <b>sensors/#</b> and then unsubscribing from <b>sensors/+/temperature</b> as shown below will still result in messages matching the <b>sensors/+/temperature</b> being delivered to the client.</p>

<p>•mosquitto_sub -t sensors/# -U sensors/+/temperature -v</p>
<p>Note also that because retained messages are published by the broker on receipt of a SUBSCRIBE command, subscribing and unsubscribing to the same topic may result in messages being received at the client.</p>
<p>This option may be repeated to unsubscribe from multiple topics.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Print received messages verbosely. With this argument, messages will be printed as &quot;topic payload&quot;. When this argument is not given, the messages are printed as &quot;payload&quot;.</p><p>See also <b>-F</b>.</p> <p><b>-V</b>, <b>--protocol-version</b></p>
<p>Specify which version of the MQTT protocol should be used when connecting to the remote broker. Can be <b>5</b>, <b>311</b>, <b>31</b>, or the more verbose <b>mqttv5</b>, <b>mqttv311</b>, or <b>mqttv31</b>. Defaults to <b>311</b>.</p>
<p><b>-W</b></p>
<p>Provide a timeout as an integer number of seconds. The client will stop processing messages and disconnect after this number of seconds has passed. The timeout starts just after the client has connected to the broker.</p>
<p><b>-w</b>, <b>--watch</b></p>
<p>Available from version 2.1.</p><p>Messages will be printed on a fixed line number based on the topic and order in which topics are received. Useful for monitoring multiple topics that have single line payloads. Unexpected behaviour will occur if there are more topics than lines in the terminal, or if the payload occupies more than a single line. This can be used in conjuction with other output options e.g. <b>-F</b>.</p>
<p>Requires ANSI escape code support in the terminal.</p> <p><b>--will-payload</b></p>
<p>Specify a message that will be stored by the broker and sent out if this client disconnects unexpectedly. This must be used in conjunction with <b>--will-topic</b>.</p>
<p><b>--will-qos</b></p>
<p>The QoS to use for the Will. Defaults to 0. This must be used in conjunction with <b>--will-topic</b>.</p>
<p><b>--will-retain</b></p>
<p>If given, if the client disconnects unexpectedly the message sent out will be treated as a retained message. This must be used in conjunction with <b>--will-topic</b>.</p>
<p><b>--will-topic</b></p>
<p>The topic on which to send a Will, in the event that the client disconnects unexpectedly.</p>
<p><b>--ws</b></p>
<p>Connect using WebSockets instead of plain TCP.</p>
<p><b>-x</b></p>
<p>Set the session-expiry-interval property on the CONNECT packet. If you use this option, the client will be set to be an MQTT v5 client. Set to 0-4294967294 to specify the session will expire in that many seconds after the client disconnects, or use -1, 4294967295, or ∞ for a session that does not expire. Defaults to -1 if -c is also given, or 0 if -c not given.</p><p>If the session is set to never expire, either with -x or -c, then a client id must be provided.</p> <h2>OUTPUT FORMAT</h2>
<p>There are three ways of formatting the printed output. In all cases a new-line character is appended for each message received unless the <b>-N</b> argument is given.</p>
<p>Payload-only is the default output format and will print the payload exactly as it is received.</p>
<p>Verbose mode is activated with <b>-v</b> and prints the message topic and the payload, separated by a space.</p>
<p>The final option is formatted output, which allows the user to define a custom output format. The behaviour is controlled with the <b>-F format-string</b> option. The format string is a free text string where interpreted sequences are replaced by different parameters. The available interpreted sequences are described below.</p>
<p>Three characters are used to start an interpreted sequence: <b>%</b>, <b>@</b> and <b>\</b>. Sequences starting with <b>%</b> are either parameters related to the MQTT message being printed, or are helper sequences to avoid the need to type long date format strings for example. Sequences starting with <b>@</b> are passed to the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) function (with the @ replaced with a % - note that only the character immediately after the @ is passed to strftime). This allows the construction of a wide variety of time based outputs. The output options for strftime vary from platform to platform, so please check what is available for your platform. One extension to strftime is provided which is <b>@N</b>, which can be used to obtain the number of nanoseconds passed in the current second. The resolution of this option varies depending on the platform. The final sequence character is <b>\</b>, which is used to input some characters that would otherwise be difficult to enter.</p> <h3>Flag characters</h3>
<p>The parameters %A, %C, %d, %E, %F, %f, %I, %l, %m, %p, %R, %S, %t, %x, and %X can have optional flags immediately after the % character.</p>
<p><b>0</b></p>
<p>The value should be zero padded. This applies to the parameters %A, %E, %d, %F, %f, %l, %m, %S, %X, and %x. It will be ignored for other parameters. If used with the <b>-</b> flag, the <b>0</b> flag will be ignored.</p>
<p><b>-</b></p>
<p>The value will be left aligned to the field width, padded with blanks. The default is right alignment, with either 0 or blank padding.</p> <h3>Field width</h3>
<p>Some of the MQTT related parameters can be formatted with an option to set their field width in a similar way to regular printf style formats, i.e. this sets the minimum width when printing this parameter. If the output length is smaller than this width, the field will be padded to meet this width. This applies to the options %A, %C, %d, %E, %F, %f, %I, %l, %m, %p, %R, %S, %t, %x, %X.</p>
<p>For example <b>%10t</b> would set the minimum topic field width to 10 characters.</p> <h3>Maximum width</h3>
<p>Some of the MQTT related parameters can be formatted with an option to set a maximum field width in a similar way to regular printf style formats, for example <b>%.20t</b> for a maximum width of 20. This applies to the options %C, %I, %R, %t.</p>
<p>For example <b>%10.10t</b> would set the minimum topic field width to 10 characters, and the maximum topic width to 10 characters, i.e. the field will always be exactly 10 characters long.</p> <h3>Hexadecimal binary field width</h3>
<p>The %x and %X parameters output the payload as a single hexadecimal string by default. It is also possible to split the hexadecimal payload into fields by a chosen length of nibbles. For example, <b>%.2x</b> would split the payload into two nibble or one byte values, separated by spaces and might produce an output of 18 83.</p>
<p>The separator character is a space by default, but can be changed to one of <b>!&quot;#$&amp;'()*+,-./:;&lt;=&gt;?@[\]^_`{|}~</b> by adding that character after the binary field width. For example <b>%.2:x</b> might produce an output of 18:83.</p> <h3>Floating point number printing consideration</h3>
<p>The output format supports only the IEEE 754 floating point standard as described in Annex F of ISO/IEC 9899:1999. Don't try to use %f or %d if the platform of the publisher uses a different floating point representation standard than IEEE 754 or you will get invalid data. If you are unsure what floating representation your platform is using, then it is most likely IEEE 754. If you get malformed or unexpected values, check if the floating point number in the payload from the publisher is encoded in IEEE 754.</p>
<p>If want to print floats, make sure you only subscribe to topics that send only IEEE 754 formatted floats. The processing is very strict about floats and if anything that is not a float is received, an error message will be printed.</p> <h3>MQTT related parameters</h3>
<p>•<b>%%</b> a literal %.</p>

<p>•<b>%A</b> the MQTT v5 topic-alias property, if present.</p>

<p>•<b>%C</b> the MQTT v5 content-type property, if present.</p>

<p>•<b>%D</b> the MQTT v5 correlation-data property, if present. Note that this property is specified as binary data, so may produce non-printable characters.</p>

<p>•<b>%d</b> the payload treated as an 8 byte IEEE 754 float (double).</p>

<p>•<b>%E</b> the MQTT v5 message-expiry-interval property, if present.</p>

<p>•<b>%F</b> the MQTT v5 payload-format-indicator property, if present.</p>

<p>•<b>%f</b> the payload treated as an 4 byte IEEE 754 float.</p>

<p>•<b>%l</b> the length of the payload in bytes.</p>

<p>•<b>%m</b> the message id (only relevant for messages with QoS&gt;0).</p>

<p>•<b>%P</b> the MQTT v5 user-property property, if present. This will be printed in the form key:value. It is possible for any number of user properties to be attached to a message, and to have duplicate keys.</p>

<p>•<b>%p</b> the payload raw bytes (may produce non-printable characters depending on the payload).</p>

<p>•<b>%q</b> the message QoS.</p>

<p>•<b>%R</b> the MQTT v5 response-topic property, if present.</p>

<p>•<b>%r</b> the retained flag for the message.</p>

<p>•<b>%S</b> the MQTT v5 subscription-identifier property, if present.</p>

<p>•<b>%t</b> the message topic.</p>

<p>•<b>%x</b> the payload with each byte as a hexadecimal number (lower case).</p>

<p>•<b>%X</b> the payload with each byte as a hexadecimal number (upper case).</p> <h3>Helpers</h3>
<p>•<b>%I</b> ISO-8601 format date and time, e.g. 2016-08-10T09:47:38+0100</p>

<p>•<b>%j</b> JSON output of message parameters and timestamp, with a quoted and escaped payload. For example {&quot;tst&quot;:&quot;2020-05-06T22:12:00.000000+0100&quot;,&quot;topic&quot;:&quot;greeting&quot;,&quot;qos&quot;:0,&quot;retain&quot;:0,&quot;payload&quot;:&quot;hello world&quot;}</p>

<p>•<b>%J</b> JSON output of message parameters and timestamp, with a non-quoted and non-escaped payload - this means the payload must itself be valid JSON. For example: {&quot;tst&quot;:&quot;2020-05-06T22:12:00.000000+0100&quot;,&quot;topic&quot;:&quot;foo&quot;,&quot;qos&quot;:0,&quot;retain&quot;:0,&quot;payload&quot;:{&quot;temperature&quot;:27.0,&quot;humidity&quot;:57}}.</p><p>If the payload is not valid JSON, then the error message &quot;Error: Message payload is not valid JSON on topic &lt;topic&gt;&quot; will be printed to stderr.</p> 
<p>•<b>%U</b> Unix timestamp with nanoseconds, e.g. 1470818943.786368637</p> <h3>Time related parameters</h3>
<p>•<b>@@</b> a literal @.</p>

<p>•<b>@X</b> pass the character represented by <b>X</b> to the strftime function as <b>%X</b>. The options supported are platform dependent.</p>

<p>•<b>@N</b> the number of nanoseconds that have passed in the current second, with varying timing resolution depending on platform.</p> <h3>Escape characters</h3>
<p>•<b>\\</b> a literal \.</p>

<p>•<b>\0</b> a null character. Can be used to separate different parameters that may contain spaces (e.g. topic, payload) so that processing with tools such as <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1) is easier.</p>

<p>•<b>\a</b> alert/bell.</p>

<p>•<b>\e</b> the escape sequence, which can be used with ANSI colour codes to provide coloured output for example.</p>

<p>•<b>\n</b> end of line.</p>

<p>•<b>\r</b> carriage return.</p>

<p>•<b>\t</b> horizontal tab.</p>

<p>•<b>\v</b> vertical tab.</p> <h2>WILLS</h2>
<p>The client can register a message with the broker that will be sent out if it disconnects unexpectedly. See <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7) for more information.</p>
<p>The minimum requirement for this is to use <b>--will-topic</b> to specify which topic the will should be sent out on. This will result in a non-retained, zero length message with QoS 0.</p>
<p>Use the <b>--will-retain</b>, <b>--will-payload</b> and <b>--will-qos</b> arguments to modify the other will parameters.</p> <h2>PROPERTIES</h2>
<p>The <b>-D</b> / <b>--property</b> option allows adding properties to different stages of the mosquitto_sub run. The properties supported for each command are as follows:</p> <h3>Connect</h3>
<p>•<b>authentication-data</b> (binary data - note treated as a string)</p>

<p>•<b>authentication-method</b> (UTF-8 string pair)</p>

<p>•<b>maximum-packet-size</b> (32-bit unsigned integer)</p>

<p>•<b>receive-maximum</b> (16-bit unsigned integer)</p>

<p>•<b>request-problem-information</b> (8-bit unsigned integer)</p>

<p>•<b>request-response-information</b> (8-bit unsigned integer)</p>

<p>•<b>session-expiry-interval</b> (32-bit unsigned integer, note use <b>-x</b> instead)</p>

<p>•<b>topic-alias-maximum</b> (16-bit unsigned integer)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Subscribe</h3>
<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Unsubscribe</h3>
<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Disconnect</h3>
<p>•<b>session-expiry-interval</b> (32-bit unsigned integer)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Will properties</h3>
<p>•<b>content-type</b> (UTF-8 string)</p>

<p>•<b>correlation-data</b> (binary data - note treated as a string)</p>

<p>•<b>message-expiry-interval</b> (32-bit unsigned integer)</p>

<p>•<b>payload-format-indicator</b> (8-bit unsigned integer)</p>

<p>•<b>response-topic</b> (UTF-8 string)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p>

<p>•<b>will-delay-interval</b> (32-bit unsigned integer)</p> <h2>EXIT STATUS</h2>
<p>Zero on success, or non-zero on error. If the connection is refused by the broker at the MQTT level, then the exit code is the CONNACK reason code. If another error occurs, the exit code is a libmosquitto return value.</p>
<p>MQTT v3.1.1 CONNACK codes:</p>

<p>•<b>0</b> Success</p>

<p>•<b>1</b> Connection refused: Bad protocol version</p>

<p>•<b>2</b> Connection refused: Identifier rejected</p>

<p>•<b>3</b> Connection refused: Server unavailable</p>

<p>•<b>4</b> Connection refused: Bad username/password</p>

<p>•<b>5</b> Connection refused: Not authorized</p>
<p>MQTT v5 CONNACK codes:</p>

<p>•<b>0</b> Success</p>

<p>•<b>128</b> Unspecified error</p>

<p>•<b>129</b> Malformed packet</p>

<p>•<b>130</b> Protocol error</p>

<p>•<b>131</b> Implementation specific error</p>

<p>•<b>132</b> Unsupported protocol version</p>

<p>•<b>133</b> Client ID not valid</p>

<p>•<b>134</b> Bad username or password</p>

<p>•<b>135</b> Not authorized</p>

<p>•<b>136</b> Server unavailable</p>

<p>•<b>137</b> Server busy</p>

<p>•<b>138</b> Banned</p>

<p>•<b>139</b> Server shutting down</p>

<p>•<b>140</b> Bad authentication method</p>

<p>•<b>141</b> Keep alive timeout</p>

<p>•<b>142</b> Session taken over</p>

<p>•<b>143</b> Topic filter invalid</p>

<p>•<b>144</b> Topic name invalid</p>

<p>•<b>147</b> Receive maximum exceeded</p>

<p>•<b>148</b> Topic alias invalid</p>

<p>•<b>149</b> Packet too large</p>

<p>•<b>148</b> Message rate too high</p>

<p>•<b>151</b> Quota exceeded</p>

<p>•<b>152</b> Administrative action</p>

<p>•<b>153</b> Payload format invalid</p>

<p>•<b>154</b> Retain not supported</p>

<p>•<b>155</b> QoS not supported</p>

<p>•<b>156</b> Use another server</p>

<p>•<b>157</b> Server moved</p>

<p>•<b>158</b> Shared subscriptions not supported</p>

<p>•<b>159</b> Connection rate exceeded</p>

<p>•<b>160</b> Maximum connect time</p>

<p>•<b>161</b> Subscription IDs not supported</p>

<p>•<b>162</b> Wildcard subscriptions not supported</p>
<p>Other codes:</p>

<p>•<b>27</b> Timed out waiting for message</p> <h2>EXAMPLES</h2>
<p>Note that these really are examples - the subscriptions will work if you run them as shown, but there must be something publishing messages on those topics for you to receive anything.</p>
<p>Subscribe to temperature information on localhost with QoS 1:</p>

<p>•mosquitto_sub -t sensors/temperature -q 1</p>
<p>Subscribe to hard drive temperature updates on multiple machines/hard drives. This expects each machine to be publishing its hard drive temperature to sensors/machines/HOSTNAME/temperature/HD_NAME.</p>

<p>•mosquitto_sub -t sensors/machines/+/temperature/+</p>
<p>Subscribe to all broker status messages:</p>

<p>•mosquitto_sub -v -t \$SYS/#</p>
<p>Specify the output format as &quot;ISO-8601 date : topic : payload in hex&quot;</p>

<p>•mosquitto_sub -F '@Y-@m-@dT@H:@M:@S@z : %t : %x' -t '#'</p>
<p>Specify the output format as &quot;seconds since epoch.nanoseconds : retained flag : qos : mid : payload length&quot;</p>

<p>•mosquitto_sub -F '%@s.@N : %r : %q : %m : %l' -q 2 -t '#'</p>
<p>Topic and payload output, but with colour where supported.</p>

<p>•mosquitto_sub -F '\e[92m%t \e[96m%p\e[0m' -q 2 -t '#'</p> <h2>FILES</h2>
<p>$XDG_CONFIG_HOME/mosquitto_sub, $HOME/.config/mosquitto_sub, $HOME/snap/mosquitto/current/.config/mosquitto_sub (for snap installs)</p>
<p>Configuration file for default options.</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7), <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1), <b>mosquitto_rr</b>(1), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3), <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
