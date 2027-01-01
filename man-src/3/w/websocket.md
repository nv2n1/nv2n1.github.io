---
title: "websocket(3)"
name: "websocket"
section: "3"
letter: "w"
url: "/docs/linux/man/3-websocket/"
description: "websocket – Tcl implementation of the websocket protocol"
---

<p>websocket – Tcl implementation of the websocket protocol</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require http 2.7</p><p>package require logger</p><p>package require sha1</p><p>package require base64</p><p>package require websocket ?1.6?</p><p>::websocket::open url handler ?options?</p><p>::websocket::send sock type ?msg? ?final?</p><p>::websocket::server sock</p><p>::websocket::live sock path cb ?proto?</p><p>::websocket::test srvSock cliSock path ?hdrs? ?qry?</p><p>::websocket::upgrade sock</p><p>::websocket::takeover sock handler ?server?</p><p>::websocket::conninfo sock what</p><p>::websocket::find ?host? ?port?</p><p>::websocket::configure sock args</p><p>::websocket::loglevel ?loglvl?</p><p>::websocket::close sock ?code? ?reason?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>NOTE: THIS DOCUMENTATION IS WORK IN PROGRESS...</p>
<p>The websocket library is a pure Tcl implementation of the WebSocket specification covering the needs of both clients and servers. Websockets provide a way to upgrade a regular HTTP connection into a long-lived and continuous binary or text communication between the client and the server. The library offers a high-level interface to receive and send data as specified in RFC 6455 (v. 13 of the protocol), relieving callers from all necessary protocol framing and reassembly. It implements the ping facility specified by the standard, together with levers to control it. Pings are server-driven and ensure the liveness of the connection across home (NAT) networks. The library has a number of introspection facilities to inquire about the current state of the connection, but also to receive notifications of incoming pings, if necessary. Finally, the library contains a number of helper procedures to facilitate the upgrading handshaking in existing web servers.</p>
<p>Central to the library is the procedure <b>websocket::takeover</b> that will take over a regular socket and treat it as a WebSocket, thus performing all necessary protocol framing, packetisation and reassembly in servers and clients. The procedure also takes a handler, a command that will be called back each time a (possibly reassembled) packet from the remote end is ready for delivery at the original caller. While exported by the package, the command <b>websocket::takeover</b> is seldom called in applications, since the package provides other commands that are specifically tuned for the needs of clients and servers.</p>
<p>Typically, clients will open a connection to a remote server by providing a WebSocket URL (<i>ws:</i> or <i>wss:</i> schemes) and the handler described above to the command <b>websocket::open</b>. The opening procedure is a wrapper around the latest http::geturl implementations: it arranges to keep the socket created within the http library opened for reuse, but confiscates it from its (internal) map of known sockets for its own use.</p>
<p>Servers will start by registering themselves through the command <b>::websocket::server</b> and a number of handlers for paths using the command <b>::websocket::live</b>. Then for each incoming client connection, they should test the incoming request to detect if it is an upgrade request using <b>::websocket::test</b> and perform the final handshake to place the socket connection under the control of the websocket library and its central procedure using <b>::websocket::upgrade</b>.</p>
<p>Apart from these main commands, the package provides a number of commands for introspection and basic operations on the websockets that it has under its control. As WebSockets connections are long-lived, most remaining communication with the library will be by way of callbacks, i.e. commands that are triggered whenever important events within the library have occur, but mostly whenever data has been received on a WebSocket.</p> <h2>CALLBACKS</h2>
<p>A number of commands of the library take a handler handler command as an argument, a command which will be called back upon reception of data, but also upon important events within the library or events resulting from control messages sent by the remote end. For each callback being performed, the following arguments will be appended:</p>
<dl> 
<dt><i>sock</i></dt> 
<dd>The identifier of the WebSocket, as returned for example by <b>::websocket::open</b></dd> 
<dt><i>type</i></dt> 
<dd>A textual type describing the event or message content, can be one of the following</dd>
</dl> <dl> 
<dt><b>text</b></dt> 
<dd>Complete text message</dd> 
<dt><b>binary</b></dt> 
<dd>Complete binary message</dd> 
<dt><b>ping</b></dt> 
<dd>Incoming ping message</dd> 
<dt><b>pong</b></dt> 
<dd>Response to incoming ping message</dd> 
<dt><b>connect</b></dt> 
<dd>Notification of successful connection to server</dd> 
<dt><b>disconnect</b></dt> 
<dd>Disconnection from remote end</dd> 
<dt><b>close</b></dt> 
<dd>Pending closure of connection</dd> 
<dt><b>timeout</b></dt> 
<dd>Notification of connection timeout</dd> 
<dt><b>error</b></dt> 
<dd>Notification of error condition</dd>
</dl> <dl> 
<dt><i>msg</i></dt> 
<dd>Will contain the data of the message, whenever this is relevant, i.e. when the <i>type</i> is <b>text</b>, <b>binary</b>, <b>ping</b> or <b>pong</b> and whenever there is data available.</dd>
</dl> <h2>API</h2>
<dl> 
<dt><b>::websocket::open</b> <i>url</i> <i>handler</i> ?<i>options</i>?</dt> 
<dd>This command is used in clients to open a WebSocket to a remote websocket-enabled HTTP server. The URL provided as an argument in <i>url</i> should start with ws: or wss:, which are the WebSockets counterpart of http: and https:. The <i>handler</i> is a command that will be called back on data reception or whenever important events occur during the life of the websocket. <b>::websocket::open</b> will return a socket which serves as both the identifier of the websocket and of the physical low-level socket to the server. This socket can be used in a number of other commands for introspection or for controlling the behaviour of the library. Being essentially a wrapper around the <b>::http::geturl</b> command, this command provides mostly the same set of dash-led options than <b>::http::geturl</b>. Documented below are the options that differ from <b>::http::geturl</b> and which are specific to the WebSocket library.</dd>
</dl> <dl> 
<dt>-headers</dt> 
<dd>This option is supported, knowing that a number of headers will be automatically added internally in the library in order to be able to handshake the upgrading of the socket from a regular HTTP socket to a WebSocket with the server.</dd> 
<dt>-validate</dt> 
<dd>This option is not supported as it has no real point for WebSockets.</dd> 
<dt>-handler</dt> 
<dd>This option is used internally by the websocket library and cannot be used.</dd> 
<dt>-command</dt> 
<dd>This option is used internally by the websocket library and cannot be used.</dd> 
<dt>-protocol</dt> 
<dd>This option specifies a list of application protocols to handshake with the server. This protocols might help the server triggering application specific features. The http::geturl option -protocol is used internally by the websocket library and cannot be used.</dd> 
<dt>-timeout</dt> 
<dd>This option is supported, but will implemented as part of the library to enable a number of finalising cleanups.</dd>
</dl> <dl> 
<dt><b>::websocket::send</b> <i>sock</i> <i>type</i> ?<i>msg</i>? ?<i>final</i>?</dt> 
<dd>This command will send a fragment or a control message to the remote end of the WebSocket identified by <i>sock</i>. The type of the message specified in <i>type</i> can either be an integer according to the specification or (preferrably) one of the following case insensitive strings: &quot;text&quot;, &quot;binary&quot; or &quot;ping&quot;. The content of the message to send to the remote end is contained in <i>msg</i> and message fragmentation is made possible by the setting the argument <i>final</i> to non-true, knowing that the type of each fragment has then to be the same. The command returns the number of bytes that were effectively sent, or -1 on errors. Serious errors, such as when <i>sock</i> does not identify a known WebSocket or when the connection is not stable yet will generate errors that must be catched.</dd> 
<dt><b>::websocket::server</b> <i>sock</i></dt> 
<dd>This command registers the (accept) socket <i>sock</i> as the identifier fo an HTTP server that is capable of doing WebSockets. Paths onto which this server will listen for incoming connections should be declared using <b>::websocket::live</b>.</dd> 
<dt><b>::websocket::live</b> <i>sock</i> <i>path</i> <i>cb</i> ?<i>proto</i>?</dt> 
<dd>This procedure registers callbacks that will be performed on a WebSocket compliant server registered with <b>::websocket::server</b> whenever a client connects to a matching path and protocol. <i>sock</i> is the listening socket of the websocket compliant server declared using <b>::websocket::server</b>. <i>path</i> is a glob-style path to match in client request, whenever this will occur. <i>cb</i> is the command to callback (see Callbacks). <i>proto</i> is a glob-style protocol name matcher.</dd> 
<dt><b>::websocket::test</b> <i>srvSock</i> <i>cliSock</i> <i>path</i> ?<i>hdrs</i>? ?<i>qry</i>?</dt> 
<dd>This procedure will test if the connection from an incoming client on socket <i>cliSock</i> and on the path <i>path</i> is the opening of a WebSocket stream within a known server <i>srvSock</i>. The incoming request is not upgraded at once, instead a (temporary) context for the incoming connection is created. This allows server code to perform a number of actions, if necessary, before the WebSocket stream connection goes live. The text is made by analysing the content of the headers <i>hdrs</i> which should contain a dictionary list of the HTTP headers of the incoming client connection. The command will return <b>1</b> if this is an incoming WebSocket upgrade request and <b>0</b> otherwise.</dd> 
<dt><b>::websocket::upgrade</b> <i>sock</i></dt> 
<dd>Upgrade the socket <i>sock</i> that had been deemed by <b>::websocket::test</b> to be a WebSocket connection request to a true WebSocket as recognised by this library. As a result, the necessary connection handshake will be sent to the client, and the command will arrange for relevant callbacks to be made during the life of the WebSocket, notably using the specifications described by <b>::websocket::live</b>.</dd> 
<dt><b>::websocket::takeover</b> <i>sock</i> <i>handler</i> ?<i>server</i>?</dt> 
<dd>Take over the existing opened socket <i>sock</i> to implement sending and receiving WebSocket framing on top of the socket. The procedure arranges for <i>handler</i> to be called back whenever messages, control messages or other important internal events are received or occured. <i>server</i> defaults to <b>0</b> and can be set to <b>1</b> (or a boolean that evaluates to true) to specify that this is a WebSocket within a server. Apart from specificities in the protocol, servers should ping their clients at regular intervals in order to keep the connection opened at all time. When <i>server</i> is set to true, the library will arrange to send these pings automatically.</dd> 
<dt><b>::websocket::conninfo</b> <i>sock</i> <i>what</i></dt> 
<dd>Provides callers with some introspection facilities in order to get some semi-internal information about an existing websocket connection. Depending on the value of the <i>what</i> argument, the procedure returns the following piece of information:</dd>
</dl> <dl> 
<dt><b>peername</b></dt> 
<dd>Name (preferred) or IP of remote end.</dd> 
<dt><b>sockname</b></dt> 
<dd>or <b>name</b> Name or IP of local end.</dd> 
<dt><b>closed</b></dt> 
<dd><b>1</b> if the connection is closed, <b>0</b> otherwise</dd> 
<dt><b>client</b></dt> 
<dd><b>1</b> if the connection is a client websocket, <b>0</b> otherwise</dd> 
<dt><b>server</b></dt> 
<dd><b>1</b> if the connection is a server websocket, <b>0</b> otherwise</dd> 
<dt><b>type</b></dt> 
<dd><b>server</b> if the connection is a server websocket, <b>client</b> otherwise.</dd> 
<dt><b>handler</b></dt> 
<dd>The handler command associated to the websocket</dd> 
<dt><b>state</b></dt> 
<dd>The state of the websocket, which can be one of:</dd>
</dl> <dl> 
<dt><b>CONNECTING</b></dt> 
<dd>Connection to remote end is in progress.</dd> 
<dt><b>CONNECTED</b></dt> 
<dd>Connection is connected to remote end.</dd> 
<dt><b>CLOSED</b></dt> 
<dd>Connection is closed.</dd>
</dl> <dl> 
<dt><b>::websocket::find</b> ?<i>host</i>? ?<i>port</i>?</dt> 
<dd>Look among existing websocket connections for the ones that match the hostname and port number filters passed as parameters. This lookup takes the remote end into account and the <i>host</i> argument is matched both against the hostname (whenever available) and the IP address of the remote end. Both the <i>host</i> and <i>port</i> arguments are glob-style string matching filters and default to <b>*</b>, i.e. will match any host and/or port number.</dd> 
<dt><b>::websocket::configure</b> <i>sock</i> <i>args</i></dt> 
<dd>This command takes a number of dash-led options (and their values) to configure the behaviour of an existing websocket connection. The recognised options are the following (they can be shortened to the lowest common denominator):</dd>
</dl> <dl> 
<dt><b>-keepalive</b></dt> 
<dd>is the number of seconds between each keepalive pings being sent along the connection. A zero or negative number will effectively turn off the feature. In servers, <b>-keepalive</b> defaults to 30 seconds, and in clients, no pings are initiated.</dd> 
<dt><b>-ping</b></dt> 
<dd>is the text that is used during the automated pings. This text defaults to the empty string, leading to an empty ping.</dd>
</dl> <dl> 
<dt><b>::websocket::loglevel</b> ?<i>loglvl</i>?</dt> 
<dd>Set or query the log level of the library, which defaults to error. Logging is built on top of the logger module, and the library makes use of the following levels: <b>debug</b>, <b>info</b>, <b>notice</b>, <b>warn</b> and <b>error</b>. When called with no argument, this procedure will simply return the current log level. Otherwise <i>loglvl</i> should contain the desired log level.</dd> 
<dt><b>::websocket::close</b> <i>sock</i> ?<i>code</i>? ?<i>reason</i>?</dt> 
<dd>Gracefully close a websocket that was directly or indirectly passed to <b>::websocket::takeover</b>. The procedure will optionally send the <i>code</i> and describing <i>reason</i> as part of the closure handshake. Good defaults are provided, so that reasons for a number of known codes will be sent back. Only the first 125 characters of a reason string will be kept and sent as part of the handshake. The known codes are:</dd>
</dl> <dl> 
<dt><b>1000</b></dt> 
<dd>Normal closure (the default <i>code</i> when none provided).</dd> 
<dt><b>1001</b></dt> 
<dd>Endpoint going away</dd> 
<dt><b>1002</b></dt> 
<dd>Protocol Error</dd> 
<dt><b>1003</b></dt> 
<dd>Received incompatible data type</dd> 
<dt><b>1006</b></dt> 
<dd>Abnormal closure</dd> 
<dt><b>1007</b></dt> 
<dd>Received data not consistent with type</dd> 
<dt><b>1008</b></dt> 
<dd>Policy violation</dd> 
<dt><b>1009</b></dt> 
<dd>Received message too big</dd> 
<dt><b>1010</b></dt> 
<dd>Missing extension</dd> 
<dt><b>1011</b></dt> 
<dd>Unexpected condition</dd> 
<dt><b>1015</b></dt> 
<dd>TLS handshake error</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example script is a client that opens a websocket connection to an echo service, waits 400ms to ensure that the connection is really established and sends a single textual message which should be echoed back by the echo service. A real example would probably use the <b>connect</b> callback to know when connection to the remote server has been establish and would only send data at that time. Finally the script closes the connection.</p> <pre>package require websocket
::websocket::loglevel debug
proc handler { sock type msg } {
    switch -glob -nocase -- $type {
	co* {
	    puts &quot;Connected on $sock&quot;
	}
	te* {
	    puts &quot;RECEIVED: $msg&quot;
	}
	cl* -
	dis* {
	}
    }
}
proc test { sock } {
    puts &quot;[::websocket::conninfo $sock type] from [::websocket::conninfo $sock sockname] to [::websocket::conninfo $sock peername]&quot;
    ::websocket::send $sock text &quot;Testing, testing...&quot;
    after 2000 ::websocket::close $sock
}
set sock [::websocket::open ws://ws.ifelse.io/ handler]
after 400 test $sock
vwait forever
</pre><p>Example code for a websocket server is provided in the Tcllib directory &quot;examples/websocket&quot;.</p><h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>websocket</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>http</p> <h2>KEYWORDS</h2>
<p>http, internet, net, rfc 6455</p> <h2>CATEGORY</h2>
<p>Networking</p>
