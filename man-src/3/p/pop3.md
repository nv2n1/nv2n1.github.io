---
title: "pop3(3)"
name: "pop3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pop3/"
description: "pop3 – Tcl client for POP3 email protocol"
---

<p>pop3 – Tcl client for POP3 email protocol</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pop3 ?1.11?</p><p>::pop3::open ?-msex 0|1? ?-retr-mode retr|list|slow? ?-socketcmd cmdprefix? ?-stls 0|1? ?-tls-callback stls-callback-command? host username password ?port?</p><p>::pop3::config chan</p><p>::pop3::status chan</p><p>::pop3::last chan</p><p>::pop3::retrieve chan startIndex ?endIndex?</p><p>::pop3::delete chan startIndex ?endIndex?</p><p>::pop3::list chan ?msg?</p><p>::pop3::top chan msg n</p><p>::pop3::uidl chan ?msg?</p><p>::pop3::capa chan</p><p>::pop3::close chan</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>pop3</b> package provides a simple Tcl-only client library for the POP3 email protocol as specified in <i>RFC 1939</i> [http://www.rfc-editor.org/rfc/rfc1939.txt]. It works by opening the standard POP3 socket on the server, transmitting the username and password, then providing a Tcl API to access the POP3 protocol commands. All server errors are returned as Tcl errors (thrown) which must be caught with the Tcl <b>catch</b> command.</p> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>API</h2>
<dl> 
<dt><b>::pop3::open</b> ?<b>-msex</b> 0|1? ?<b>-retr-mode</b> retr|list|slow? ?<b>-socketcmd</b> cmdprefix? ?<b>-stls</b> 0|1? ?<b>-tls-callback</b> stls-callback-command? <i>host username password</i> ?<i>port</i>?</dt> 
<dd>Open a socket connection to the server specified by <i>host</i>, transmit the <i>username</i> and <i>password</i> as login information to the server. The default port number is <b>110</b>, which can be overridden using the optional <i>port</i> argument. The return value is a channel used by all of the other ::pop3 functions. <p>The command recognizes three options</p> </dd>
</dl> <dl> 
<dt><b>-msex</b> boolean</dt> 
<dd>Setting this option tells the package that the server we are talking to is an MS Exchange server (which has some oddities we have to work around). The default is <b>False</b>.</dd> 
<dt><b>-retr-mode</b> retr|list|slow</dt> 
<dd>The retrieval mode determines how exactly messages are read from the server. The allowed values are <b>retr</b>, <b>list</b> and <b>slow</b>. The default is <b>retr</b>. See <b>::pop3::retrieve</b> for more information.</dd> 
<dt><b>-socketcmd</b> cmdprefix</dt> 
<dd>This option allows the user to overide the use of the builtin <b>socket</b> command with any API-compatible command. The envisioned main use is the securing of the new connection via SSL, through the specification of the command <b>tls::socket</b>. This command is specially recognized as well, changing the default port of the connection to <b>995</b>.</dd> 
<dt><b>-stls</b> boolean</dt> 
<dd>Setting this option tells the package to secure the connection using SSL or TLS. It performs STARTTLS as described in IETF RFC 2595, it first opens a normal, unencrypted connection and then negotiates a SSLv3 or TLSv1 connection. If the connection cannot be secured, the connection will be closed and an error will be returned</dd> 
<dt><b>-tls-callback</b> stls-callback-command</dt> 
<dd>This option allows the user to overide the <b>tls::callback</b> used during the <b>-stls</b> SSL/TLS handshake. See the TLS manual for details on how to implement this callback.</dd>
</dl> <dl> 
<dt><b>::pop3::config</b> <i>chan</i></dt> 
<dd>Returns the configuration of the pop3 connection identified by the channel handle <i>chan</i> as a serialized array.</dd> 
<dt><b>::pop3::status</b> <i>chan</i></dt> 
<dd>Query the server for the status of the mail spool. The status is returned as a list containing two elements, the first is the number of email messages on the server and the second is the size (in octets, 8 bit blocks) of the entire mail spool.</dd> 
<dt><b>::pop3::last</b> <i>chan</i></dt> 
<dd>Query the server for the last email message read from the spool. This value includes all messages read from all clients connecting to the login account. This command may not be supported by the email server, in which case the server may return 0 or an error.</dd> 
<dt><b>::pop3::retrieve</b> <i>chan startIndex</i> ?<i>endIndex</i>?</dt> 
<dd>Retrieve a range of messages from the server. If the <i>endIndex</i> is not specified, only one message will be retrieved. The return value is a list containing each message as a separate element. See the <i>startIndex</i> and <i>endIndex</i> descriptions below. <p>The retrieval mode determines how exactly messages are read from the server. The mode <b>retr</b> assumes that the RETR command delivers the size of the message as part of the command status and uses this to read the message efficiently. In mode <b>list</b> RETR does not deliver the size, but the LIST command does and we use this to retrieve the message size before the actual retrieval, which can then be done efficiently. In the last mode, <b>slow</b>, the system is unable to obtain the size of the message to retrieve in any manner and falls back to reading the message from the server line by line.</p> <p>It should also be noted that the system checks upon the configured mode and falls back to the slower modes if the above assumptions are not true.</p> </dd> 
<dt><b>::pop3::delete</b> <i>chan startIndex</i> ?<i>endIndex</i>?</dt> 
<dd>Delete a range of messages from the server. If the <i>endIndex</i> is not specified, only one message will be deleted. Note, the indices are not reordered on the server, so if you delete message 1, then the first message in the queue is message 2 (message index 1 is no longer valid). See the <i>startIndex</i> and <i>endIndex</i> descriptions below.</dd>
</dl> <dl> 
<dt><i>startIndex</i></dt> 
<dd>The <i>startIndex</i> may be an index of a specific message starting with the index 1, or it have any of the following values:</dd>
</dl> <dl> 
<dt><b>start</b></dt> 
<dd>This is a logical value for the first message in the spool, equivalent to the value 1.</dd> 
<dt><b>next</b></dt> 
<dd>The message immediately following the last message read, see <b>::pop3::last</b>.</dd> 
<dt><b>end</b></dt> 
<dd>The most recent message in the spool (the end of the spool). This is useful to retrieve only the most recent message.</dd>
</dl> <dl> 
<dt><i>endIndex</i></dt> 
<dd>The <i>endIndex</i> is an optional parameter and defaults to the value &quot;-1&quot;, which indicates to only retrieve the one message specified by <i>startIndex</i>. If specified, it may be an index of a specific message starting with the index &quot;1&quot;, or it may have any of the following values:</dd>
</dl> <dl> 
<dt><b>last</b></dt> 
<dd>The message is the last message read by a POP3 client, see <b>::pop3::last</b>.</dd> 
<dt><b>end</b></dt> 
<dd>The most recent message in the spool (the end of the spool).</dd>
</dl> <dl> 
<dt><b>::pop3::list</b> <i>chan</i> ?<i>msg</i>?</dt> 
<dd>Returns the scan listing of the mailbox. If parameter <i>msg</i> is given, then the listing only for that message is returned.</dd> 
<dt><b>::pop3::top</b> <i>chan</i> <i>msg</i> <i>n</i></dt> 
<dd>Optional POP3 command, not all servers may support this. <b>::pop3::top</b> retrieves headers of a message, specified by parameter <i>msg</i>, and number of <i>n</i> lines from the message body.</dd> 
<dt><b>::pop3::uidl</b> <i>chan</i> ?<i>msg</i>?</dt> 
<dd>Optional POP3 command, not all servers may support this. <b>::pop3::uidl</b> returns the uid listing of the mailbox. If the parameter <i>msg</i> is specified, then the listing only for that message is returned.</dd> 
<dt><b>::pop3::capa</b> <i>chan</i></dt> 
<dd>Optional POP3 command, not all servers may support this. <b>::pop3::capa</b> returns a list of the capabilities of the server. TOP, SASL, UIDL, LOGIN-DELAY and STLS are typical capabilities. See IETF RFC 2449.</dd> 
<dt><b>::pop3::close</b> <i>chan</i></dt> 
<dd>Gracefully close the connect after sending a POP3 QUIT command down the socket.</dd>
</dl> <h2>SECURE MAIL TRANSFER</h2>
<p>A pop3 connection can be secured with SSL/TLS by requiring the package <b>TLS</b> and then using either the option <b>-socketcmd</b> or the option <b>-stls</b> of the command <b>pop3::open</b>. The first method, option <b>-socketcmd</b>, will force the use of the <b>tls::socket</b> command when opening the connection. This is suitable for POP3 servers which expect SSL connections only. These will generally be listening on port 995.</p> <pre>	package require tls
	tls::init -cafile /path/to/ca/cert -keyfile ...
	# Create secured pop3 channel
	pop3::open -socketcmd tls::socket \
		$thehost $theuser $thepassword
	...
</pre><p>The second method, option <b>-stls</b>, will connect to the standard POP3 port and then perform an STARTTLS handshake. This will only work for POP3 servers which have this capability. The package will confirm that the server supports STARTTLS and the handshake was performed correctly before proceeding with authentication.</p><pre>	package require tls
	tls::init -cafile /path/to/ca/cert -keyfile ...
	# Create secured pop3 channel
	pop3::open -stls 1 \
		$thehost $theuser $thepassword
	...
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pop3</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>email, mail, pop, pop3, rfc 1939, secure, ssl, tls</p> <h2>CATEGORY</h2>
<p>Networking</p>
