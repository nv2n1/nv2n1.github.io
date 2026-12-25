---

title: "smtp-sink(1)"
name: "smtp-sink"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smtp-sink/"
description: "smtp-sink – parallelized SMTP/LMTP test server"
---

<p>smtp-sink – parallelized SMTP/LMTP test server</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>smtp-sink [options] [inet:][host]:port backlog</p><p>smtp-sink [options] unix:pathname backlog</p><h2>DESCRIPTION</h2><p><b>smtp-sink</b> listens on the named host (or address) and port. It takes SMTP messages from the network and throws them away. The purpose is to measure client performance, not protocol compliance.</p>
<p><b>smtp-sink</b> may also be configured to capture each mail delivery transaction to file. Since disk latencies are large compared to network delays, this mode of operation can reduce the maximal performance by several orders of magnitude.</p>
<p>Connections can be accepted on IPv4 or IPv6 endpoints, or on UNIX-domain sockets. IPv4 and IPv6 are the default. This program is the complement of the <b><a href="/docs/linux/man/1-smtp-source/">smtp-source</a></b>(1) program.</p>
<p>Note: this is an unsupported test program. No attempt is made to maintain compatibility between successive versions.</p>
<p>Arguments:</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Support IPv4 only. This option has no effect when Postfix is built without IPv6 support.</dd> 
<dt><b>-6</b></dt> 
<dd>Support IPv6 only. This option is not available when Postfix is built without IPv6 support.</dd> 
<dt><b>-8</b></dt> 
<dd>Do not announce 8BITMIME support.</dd> 
<dt><b>-a</b></dt> 
<dd>Do not announce SASL authentication support.</dd> 
<dt><b>-A </b><i>delay</i></dt> 
<dd>Wait <i>delay</i> seconds after responding to DATA, then abort prematurely with a 550 reply status. Do not read further input from the client; this is an attempt to block the client before it sends &quot;.&quot;. Specify a zero delay value to abort immediately.</dd> 
<dt><b>-b </b><i>soft-bounce-reply</i></dt> 
<dd>Use <i>soft-bounce-reply</i> for soft reject responses. The default reply is &quot;450 4.3.0 Error: command failed&quot;.</dd> 
<dt><b>-B </b><i>hard-bounce-reply</i></dt> 
<dd>Use <i>hard-bounce-reply</i> for hard reject responses. The default reply is &quot;500 5.3.0 Error: command failed&quot;.</dd> 
<dt><b>-c</b></dt> 
<dd>Display running counters that are updated whenever an SMTP session ends, a QUIT command is executed, or when &quot;.&quot; is received.</dd> 
<dt><b>-C</b></dt> 
<dd>Disable XCLIENT support.</dd> 
<dt><b>-d </b><i>dump-template</i></dt> 
<dd>Dump each mail transaction to a single-message file whose name is created by expanding the <i>dump-template</i> via <a href="/docs/linux/man/3-strftime/">strftime</a>(3) and appending a pseudo-random hexadecimal number (example: &quot;%Y%m%d%H/%M.&quot; expands into &quot;2006081203/05.809a62e3&quot;). If the template contains &quot;/&quot; characters, missing directories are created automatically. The message dump format is described below. <p>Note: this option keeps one capture file open for every mail transaction in progress.</p> </dd> 
<dt><b>-D </b><i>dump-template</i></dt> 
<dd>Append mail transactions to a multi-message dump file whose name is created by expanding the <i>dump-template</i> via <a href="/docs/linux/man/3-strftime/">strftime</a>(3). If the template contains &quot;/&quot; characters, missing directories are created automatically. The message dump format is described below. <p>Note: this option keeps one capture file open for every mail transaction in progress.</p> </dd> 
<dt><b>-e</b></dt> 
<dd>Do not announce ESMTP support.</dd> 
<dt><b>-E</b></dt> 
<dd>Do not announce ENHANCEDSTATUSCODES support.</dd> 
<dt><b>-f </b><i>command,command,...</i></dt> 
<dd>Reject the specified commands with a hard (5xx) error code. This option implies <b>-p</b>. <p>Examples of commands are CONNECT, HELO, EHLO, LHLO, MAIL, RCPT, VRFY, DATA, ., RSET, NOOP, and QUIT. Separate command names by white space or commas, and use quotes to protect white space from the shell. Command names are case-insensitive.</p> </dd> 
<dt><b>-F</b></dt> 
<dd>Disable XFORWARD support.</dd> 
<dt><b>-h</b><i> hostname</i></dt> 
<dd>Use <i>hostname</i> in the SMTP greeting, in the HELO response, and in the EHLO response. The default hostname is &quot;smtp-sink&quot;.</dd> 
<dt><b>-H</b><i> delay</i></dt> 
<dd>Delay the first read operation after receiving DATA (time in seconds). Combine with a large test message and a small TCP window size (see the <b>-T</b> option) to test the Postfix client write_wait() implementation.</dd> 
<dt><b>-L</b></dt> 
<dd>Enable LMTP instead of SMTP.</dd> 
<dt><b>-m </b><i>count</i> (default: 256)</dt> 
<dd>An upper bound on the maximal number of simultaneous connections that <b>smtp-sink</b> will handle. This prevents the process from running out of file descriptors. Excess connections will stay queued in the TCP/IP stack.</dd> 
<dt><b>-M </b><i>count</i></dt> 
<dd>Terminate after receiving <i>count</i> messages.</dd> 
<dt><b>-n </b><i>count</i></dt> 
<dd>Terminate after <i>count</i> sessions.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not announce support for DSN.</dd> 
<dt><b>-p</b></dt> 
<dd>Do not announce support for ESMTP command pipelining.</dd> 
<dt><b>-P</b></dt> 
<dd>Change the server greeting so that it appears to come through a CISCO PIX system. Implies <b>-e</b>.</dd> 
<dt><b>-q </b><i>command,command,...</i></dt> 
<dd>Disconnect (without replying) after receiving one of the specified commands. <p>Examples of commands are CONNECT, HELO, EHLO, LHLO, MAIL, RCPT, VRFY, DATA, ., RSET, NOOP, and QUIT. Separate command names by white space or commas, and use quotes to protect white space from the shell. Command names are case-insensitive.</p> </dd> 
<dt><b>-Q </b><i>command,command,...</i></dt> 
<dd>Send a 421 reply and disconnect after receiving one of the specified commands. <p>Examples of commands are CONNECT, HELO, EHLO, LHLO, MAIL, RCPT, VRFY, DATA, ., RSET, NOOP, and QUIT. Separate command names by white space or commas, and use quotes to protect white space from the shell. Command names are case-insensitive.</p> </dd> 
<dt><b>-r </b><i>command,command,...</i></dt> 
<dd>Reject the specified commands with a soft (4xx) error code. This option implies <b>-p</b>. <p>Examples of commands are CONNECT, HELO, EHLO, LHLO, MAIL, RCPT, VRFY, DATA, ., RSET, NOOP, and QUIT. Separate command names by white space or commas, and use quotes to protect white space from the shell. Command names are case-insensitive.</p> </dd> 
<dt><b>-R </b><i>root-directory</i></dt> 
<dd>Change the process root directory to the specified location. This option requires super-user privileges. See also the <b>-u</b> option.</dd> 
<dt><b>-s </b><i>command,command,...</i></dt> 
<dd>Log the named commands to syslogd. <p>Examples of commands are CONNECT, HELO, EHLO, LHLO, MAIL, RCPT, VRFY, DATA, ., RSET, NOOP, and QUIT. Separate command names by white space or commas, and use quotes to protect white space from the shell. Command names are case-insensitive.</p> </dd> 
<dt><b>-S start-string</b></dt> 
<dd>An optional string that is prepended to each message that is written to a dump file (see the dump file format description below). The following C escape sequences are supported: \a (bell), \b (backspace), \f (formfeed), \n (newline), \r (carriage return), \t (horizontal tab), \v (vertical tab), \<i>ddd</i> (up to three octal digits) and \\ (the backslash character).</dd> 
<dt><b>-t </b><i>timeout</i> (default: 100)</dt> 
<dd>Limit the time for receiving a command or sending a response. The time limit is specified in seconds.</dd> 
<dt><b>-T </b><i>windowsize</i></dt> 
<dd>Override the default TCP window size. To work around broken TCP window scaling implementations, specify a value &gt; 0 and &lt; 65536.</dd> 
<dt><b>-u </b><i>username</i></dt> 
<dd>Switch to the specified user privileges after opening the network socket and optionally changing the process root directory. This option is required when the process runs with super-user privileges. See also the <b>-R</b> option.</dd> 
<dt><b>-v</b></dt> 
<dd>Show the SMTP conversations.</dd> 
<dt><b>-w </b><i>delay</i></dt> 
<dd>Wait <i>delay</i> seconds before responding to a DATA command.</dd> 
<dt><b>-W </b><i>command:delay[:odds]</i></dt> 
<dd>Wait <i>delay</i> seconds before responding to <i>command</i>. If <i>odds</i> is also specified (a number between 1-99 inclusive), wait for a random multiple of <i>delay</i>. The random multiplier is equal to the number of times the program needs to roll a dice with a range of 0..99 inclusive, before the dice produces a result greater than or equal to <i>odds</i>.</dd> 
<dt>[<b>inet:</b>][<i>host</i>]:<i>port</i></dt> 
<dd>Listen on network interface <i>host</i> (default: any interface) TCP port <i>port</i>. Both <i>host</i> and <i>port</i> may be specified in numeric or symbolic form.</dd> 
<dt><b>unix:</b><i>pathname</i></dt> 
<dd>Listen on the UNIX-domain socket at <i>pathname</i>.</dd> 
<dt><i>backlog</i></dt> 
<dd>The maximum length of the queue of pending connections, as defined by the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call.</dd>
</dl> <h2>DUMP FILE FORMAT</h2>
<pre></pre>
<p>Each dumped message contains a sequence of text lines, terminated with the newline character. The sequence of information is as follows:</p>
<ul> <li>The optional string specified with the <b>-S</b> option.</li> <li>The <b>smtp-sink</b> generated headers as documented below.</li> <li>The message header and body as received from the SMTP client.</li> <li>An empty line.</li>
</ul>
<p>The format of the <b>smtp-sink</b> generated headers is as follows:</p>
<dl> 
<dt><b>X-Client-Addr: </b><i>text</i></dt> 
<dd>The client IP address without enclosing []. An IPv6 address is prefixed with &quot;ipv6:&quot;. This record is always present.</dd> 
<dt><b>X-Client-Proto: </b><i>text</i></dt> 
<dd>The client protocol: SMTP, ESMTP or LMTP. This record is always present.</dd> 
<dt><b>X-Helo-Args: </b><i>text</i></dt> 
<dd>The arguments of the last HELO or EHLO command before this mail delivery transaction. This record is present only if the client sent a recognizable HELO or EHLO command before the DATA command.</dd> 
<dt><b>X-Mail-Args: </b><i>text</i></dt> 
<dd>The arguments of the MAIL command that started this mail delivery transaction. This record is present exactly once.</dd> 
<dt><b>X-Rcpt-Args: </b><i>text</i></dt> 
<dd>The arguments of an RCPT command within this mail delivery transaction. There is one record for each RCPT command, and they are in the order as sent by the client.</dd> 
<dt><b>Received: </b><i>text</i></dt> 
<dd>A message header for compatibility with mail processing software. This three-line header marks the end of the headers provided by <b>smtp-sink</b>, and is formatted as follows:</dd>
</dl> <dl> 
<dt><b>from </b><i>helo</i> ([<i>addr</i>])</dt> 
<dd>The HELO or EHLO command argument and client IP address. If the client did not send HELO or EHLO, the client IP address is used instead.</dd> 
<dt><b>by </b><i>host</i><b> (smtp-sink) with </b><i>proto</i><b> id </b><i>random</i><b>;</b></dt> 
<dd>The hostname specified with the <b>-h</b> option, the client protocol (see <b>X-Client-Proto</b> above), and the pseudo-random portion of the per-message capture file name.</dd> 
<dt><i>time-stamp</i></dt> 
<dd>A time stamp as defined in RFC 2822.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>smtp-source(1), SMTP/LMTP message generator</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
