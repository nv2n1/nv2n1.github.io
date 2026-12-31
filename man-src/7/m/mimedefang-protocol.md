---
title: "mimedefang-protocol(7)"
name: "mimedefang-protocol"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mimedefang-protocol/"
description: "mimedefang-protocol – Conventions used by mimedefang(8) to communicate with filter programs."
---

<p>mimedefang-protocol – Conventions used by <b><a href="/docs/linux/man/8-mimedefang/">mimedefang</a></b>(8) to communicate with filter programs.</p>
 <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/8-mimedefang/">mimedefang</a></b>(8) and <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8) provide a simplified mechanism for hooking scripts and programs into Sendmail's milter API.</p>
<p>The milter API is multi-threaded and written in C; <b>mimedefang</b> lets you write single-threaded filters written in the language of your choice. Some of the flexibility and speed of milter is sacrificed, but the ease of writing filters more than compensates for this slight loss.</p>
<p>This manual describes how <b>mimedefang</b> communicates with the filter program, and gives you enough information to write your own filter program as a replacement for <b>mimedefang.pl</b> if you wish.</p>
 <h2>PROTOCOL OVERVIEW</h2>
<p>The protocol is a simple file-based protocol. For each invocation of a filter, <b>mimedefang</b> creates a unique working directory and populates it with files. It calls the filter, which is expected to populate the working directory with more files, which communicate the scan results back to <b>mimedefang</b>. This simple mechanism allows you to easily write filters in scripting languages without worrying about C-level details.</p>
 <h2>FILTER INVOCATION</h2>
<p>The filter program may be invoked in one of five ways:</p>

<dl> 
<dt><i>filter_prog</i> <i>directory</i></dt> 
<dd>If the program is invoked with a single argument which is an absolute path name (called the <b>working directory</b>, the program is expected to perform filtering in that directory and then exit.  </dd> 
<dt><i>filter_prog</i> <b>-server</b></dt> 
<dd>If the program is invoked with the single argument <b>-server</b>, it is expected to run as a server. See SERVER MODE for details.  </dd> 
<dt><i>filter_prog</i> <b>-serveru</b></dt> 
<dd>If the program is invoked with the single argument <b>-serveru</b>, it is expected to run as a server. In addition, anything it prints to file descriptor 3 is used to update the &quot;worker status&quot; field in the multiplexor. This lets the filter inform administrators exactly what it is doing. (See the <b>-Z</b> option to <b>mimedefang-multiplexor</b>.)  </dd> 
<dt><i>filter_prog</i> <b>-embserver</b></dt> 
<dd>Similar to <b>-server</b>, but used by the embedded Perl code. The program should run any initialization routines and then exit. The multiplexor will subsequently call the Perl routine <b>do_main_loop</b> when it is time for the worker to begin running in server mode.  </dd> 
<dt><i>filter_prog</i> <b>-embserveru</b></dt> 
<dd>Similar to <b>-embserver</b> with the additional magic of updating the worker status from data written to file descriptor 3.  </dd>
</dl> <h2>INITIAL FILE LAYOUT</h2>
<p>When the filter begins a scan, it should change directories to the working directory. In that directory, it will find the following files.</p>

<dl> 
<dt><b>INPUTMSG</b></dt> 
<dd>A file containing the complete input e-mail message, including headers.  </dd> 
<dt><b>HEADERS</b></dt> 
<dd>A file containing just the headers, one per line. Headers which are continued over several lines in the original message are collapsed into a single line in this file.  </dd> 
<dt><b>COMMANDS</b></dt> 
<dd>A file containing a list of commands. Each command is a single letter and may be followed by arguments. Each command is on its own line.  </dd>
</dl> <h2>THE COMMANDS FILE</h2>
<p>All commands have their arguments encoded as follows: All characters outside the range 33 to 126 ASCII, as well as the characters &quot;%&quot;, &quot;\&quot;, &quot;'&quot; and double-quote, are replaced by a percent sign followed by two hex digits specifying the character's numerical value. The filter must un-escape the arguments when it reads the COMMANDS file.</p>

<p>The commands from the C to Perl filters are:</p>

<dl> 
<dt><b>S<i>sender</i></b></dt> 
<dd>The sender of the message.  </dd> 
<dt><b>s<i>esmtp_arg</i></b></dt> 
<dd>An ESMTP argument associated with the sender (such as SIZE=54432). There is one <b>s</b> line for each ESMTP argument.  </dd> 
<dt><b>U<i>subject</i></b></dt> 
<dd>The message subject.  </dd> 
<dt><b>X<i>message_id</i></b></dt> 
<dd>The Message-ID.  </dd> 
<dt><b>R<i>recipient</i> <i>mailer</i> <i>host</i> <i>addr</i></b></dt> 
<dd>A recipient. There is one <b>R</b> line for each recipient. The <i>mailer</i>, <i>host</i> and <i>addr</i> parts of the line are the values of the Sendmail {rcpt_mailer}, {rcpt_host} and {rcpt_addr} macros if they are available, or &quot;?&quot; if not.  </dd> 
<dt><b>r<i>esmtp_arg</i></b></dt> 
<dd>An ESMTP argument associated with the <i>most recent</i> recipient (such as NOTIFY=never). There is one <b>r</b> line for each SMTP argument.  </dd> 
<dt><b>!</b></dt> 
<dd>If this command is present, there are suspicious characters in the message headers.  </dd> 
<dt><b>?</b></dt> 
<dd>If this command is present, there are suspicious characters in the message body.  </dd> 
<dt><b>I<i>host_addr</i></b></dt> 
<dd>The SMTP relay host's IP address in dotted-quad notation.  </dd> 
<dt><b>i<i>identifier</i></b></dt> 
<dd>An identifier generated by MIMEDefang. On a given host, this identifier is very likely to be unique over a timespan of about 24 years.  </dd> 
<dt><b>J<i>host_addr</i></b></dt> 
<dd>The &quot;real&quot; SMTP relay host's IP address in dotted-quad notation. Multi-stage MIMEDefang relays can use a special IP validation header so that even the innermost MIMEDefang relay can see the &quot;original&quot; relay's IP address.  </dd> 
<dt><b>H<i>host_name</i></b></dt> 
<dd>The SMTP relay host name.  </dd> 
<dt><b>E<i>argument</i></b></dt> 
<dd>The argument to the SMTP &quot;EHLO&quot; or &quot;HELO&quot; command.  </dd> 
<dt><b>Q<i>qid</i></b></dt> 
<dd>The message's Sendmail queue-ID.  </dd> 
<dt><b>=<i>macro</i> <i>val</i></b></dt> 
<dd>Set the value of the specified Sendmail macro to <i>val</i>. Both <i>macro</i> and <i>val</i> are percent-encoded, but the single space character between them is not.  </dd>
</dl> <h2>FILTER OPERATION</h2>
<p>When the filter performs a scan, it can make use of all the information in the files mentioned previously. If the filter needs temporary working files, it should create a subdirectory under the working directory for its own use. In this case, you do not have to clean up your working files, because <b>mimedefang</b> deletes the working directory when the filter returns.</p>
 <h2>FINAL FILE LAYOUT</h2>
<p>The filter communicates the results of the scan back to <b>mimedefang</b> by creating additional files in the working directory. The most important file is called RESULTS, and it contains a list of one-letter, one-line commands back to the filter. As usual, command arguments are percent-escaped. The commands from the filter back to <b>mimedefang</b> are:</p>

<dl> 
<dt><b>B<i>code</i> <i>dsn</i> <i>reply_text</i></b></dt> 
<dd>Bounce (reject) the message with the specified SMTP reply code, DSN code and reply text.  </dd> 
<dt><b>D</b></dt> 
<dd>Silently discard the message and pretend it was delivered.  </dd> 
<dt><b>T<i>code</i> <i>dsn</i> <i>reply_text</i></b></dt> 
<dd>Return an SMTP temporary failure code with the specified SMTP code, DSN and reply text.  </dd> 
<dt><b>C</b></dt> 
<dd>Replace the message body. If this command is present, the file NEWBODY must contain the new message body.  </dd> 
<dt><b>M<i>header_val</i></b></dt> 
<dd>Replace the MIME Content-Type header with a new value. Used to change MIME boundaries or convert non-MIME to MIME messages.  </dd> 
<dt><b>H<i>header</i> <i>val</i></b></dt> 
<dd>Add a new header <i>header</i> with value <i>val</i>. The <i>header</i> should not contain a colon. Each of <i>header</i> and <i>val</i> is percent-escaped, but the single space between them is not.  </dd> 
<dt><b>N<i>header</i> <i>index</i> <i>val</i></b></dt> 
<dd>Adds a new header <i>header</i> with value <i>val</i> in position <i>index</i>. An index of zero specifies that the new header should be prepended before all existing headers.  </dd> 
<dt><b>I<i>header</i> <i>index</i> <i>val</i></b></dt> 
<dd>Replace the <i>index'th</i> occurrence of <i>header</i> with value <i>val</i>. The <i>index</i> is 1-based. The <i>header</i> should not contain a colon. Each of <i>header</i>, <i>index</i> and <i>val</i> is percent-escaped, but the single space between them is not.  </dd> 
<dt><b>J<i>header</i> <i>index</i></b></dt> 
<dd>Delete the <i>index</i>'th occurrence of <i>header</i>.  </dd> 
<dt><b>R<i>recip</i></b></dt> 
<dd>Add a new recipient <i>recip</i> to the message.  </dd> 
<dt><b>S<i>recip</i></b></dt> 
<dd>Delete <i>recip</i> from the list of message recipients.  </dd> 
<dt><b>f<i>sender</i></b></dt> 
<dd>Change the envelope sender to <i>sender</i>. This is only supported by Sendmail 8.14.0 and higher.  </dd> 
<dt><b>F</b></dt> 
<dd>Indicate that we have finished issuing commands. Anything after an F line is ignored.  </dd>
</dl> <h2>SERVER MODE</h2>
<p>In server mode, <b>mimedefang-multiplexor</b> runs the filter program continuously in a server loop. The filter program reads commands from standard input, and writes results to standard output. The filter program <i>must</i> exit shortly after it sees EOF on its standard input. If it does not exit within 10 seconds, it will be terminated with SIGTERM. If that still does not work, then after a further 10 seconds, it is killed with SIGKILL.</p>

<dl> 
<dt><b>SERVER COMMANDS</b></dt> 
<dd> <p>All server commands are single line commands. Each command is followed by a space-separated list of arguments; each argument is percent-encoded. The commands defined are:</p>  </dd> 
<dt><b>ping</b></dt> 
<dd>Elicits a reply of &quot;PONG&quot; from the server.  </dd> 
<dt><b>scan <i>queue_id</i> <i>dir</i></b></dt> 
<dd>Run a scan for the mail identiefied by the Sendmail queue-ID <i>queue_id</i> in the directory <i>dir</i>. The command is terminated with a newline. The server must write a newline-terminated &quot;ok&quot; if the scan completed successfully, or &quot;error: msg&quot; if something went wrong.  </dd> 
<dt><b>relayok <i>ip_addr</i> <i>hostname</i> <i>client_port</i> <i>daemon_ip</i> <i>daemon_port</i></b></dt> 
<dd>Test whether or not to accept a connection from the specified host. The server must write &quot;ok 1&quot; if we will accept the connection, or &quot;ok 0 error_message code dsn&quot; if not. It can indicate a temporary failure by writing &quot;ok -1 error_message code dsn&quot;. Note that even if the connection is accepted, a later scan can still reject the message based on other criteria. &quot;ip_addr&quot; is the IP address of the relay and &quot;hostname&quot; is the hostname (if it could be determined; otherwise, the IP address in square brackets).  </dd> 
<dt><b>helook <i>ip_addr</i> <i>hostname</i> <i>helo_string</i> <i>client_port</i> <i>daemon_ip</i> <i>daemon_port</i></b></dt> 
<dd>Test whether or not to accept the HELO/EHLO command. The server must write &quot;ok 1&quot; if we will accept the mail attempt, or &quot;ok 0 error_message code dsn&quot; if not. &quot;ok -1 error_message code dsn&quot; indicates a temporary failure. <i>helo_string</i> is the argument to the HELO/EHLO command. The remaining arguments have the same meaning as in <b>relayok</b>.  </dd> 
<dt><b>senderok <i>sender_addr</i> <i>ip_addr</i> <i>hostname</i> <i>helo_string</i> <i>dir</i> <i>queue_id</i> [<i>esmtp_args</i>...]</b></dt> 
<dd> <p>Test whether or not to accept mail from the specified sender. The server must write &quot;ok 1&quot; if we will accept the mail attempt, or &quot;ok 0 error_message code dsn&quot; if not. &quot;ok -1 error_message code dsn&quot; indicates a temporary failure. Note that even if the sender is accepted, a later scan can still reject the message based on other criteria. &quot;sender_addr&quot; is the sender's e-mail address. The &quot;ip_addr&quot; and &quot;hostname&quot; arguments are as in <b>relayok</b>. &quot;helo_string&quot; is the argument to the SMTP HELO/EHLO command. &quot;dir&quot; is the MIMEDefang spool directory, and &quot;queue_id&quot; is the Sendmail queue identifier.</p> <p>The optional &quot;esmtp_args&quot; are space-separated, percent-encoded ESMTP arguments supplied with the MAIL FROM: command.</p>  </dd> 
<dt><b>recipok <i>recip_addr</i> <i>sender_addr</i> <i>ip_addr</i> <i>hostname</i> <i>first_recip</i> <i>helo_string</i> <i>dir</i> <i>queue_id</i> [<i>esmtp_args</i>...]</b></dt> 
<dd>Test whether or not to accept mail for the specified recipient. The server must write &quot;ok 1&quot; if we will accept it, or &quot;ok 0 error_message code dsn&quot; if not. ok -1 error_message code dsn&quot; indicates a temporary-failure. <p>&quot;recip_addr&quot; is the argument to the RCPT TO: command, and &quot;first_recip&quot; is the argument to the first RCPT TO: command for this message. Other arguments are as in <b>senderok</b>.</p>  </dd> 
<dt><b>map <i>map_name</i> <i>key</i></b></dt> 
<dd>If you are using a map socket (the <b>-N</b> option to <b>mimedefang-multiplexor</b>), then the server should look up the key <i>key</i> in the map <i>map_name</i>. The server should print a single line to standard output. The first word on the line should be one of OK, NOTFOUND, TEMP, TIMEOUT or PERM, indicating a successful lookup, absence of the key, a temporary failure, a timeout or a permanent failure, respectively. This should be followed by a space and a percent-encoded string representing the value of the key (if it was found) or an optional error message (if something went wrong.)  </dd> 
<dt><b>tick <i>band</i></b></dt> 
<dd>The filter should run <b>filter_tick</b> with the specified <i>band</i> argument. It should print a single line to standard output: <p>tock <i>band</i></p>  </dd> 
<dt><b>Additional Commands</b></dt> 
<dd>The filter can define a function <b>filter_unknown_cmd</b> that can extend the list of server commands. If you do this, make sure all of your commands start with an upper-case letter to avoid conflicts if more built-in commands are defined in the future.  </dd> 
<dt><b>SERVER REPLIES</b></dt> 
<dd> <p>The reply codes are:</p>  </dd> 
<dt><b>ok [<i>return_code</i>] [<i>parameters</i>]</b></dt> 
<dd>The operation completed successfully. Some operations have an associated return code, and possibly other parameters as well. See the source code for the gory details.  </dd> 
<dt><b>error: <i>Message</i></b></dt> 
<dd>The operation failed. <i>Message</i> may give additional details.  </dd>
</dl>
<p>In server mode, you should <i>not</i> write anything to standard output except reply codes, or the multiplexor will become confused. You should <i>not</i> terminate the program in server mode; simply echo an <b>error:</b> reply and return to the server loop.</p>
<p>When you send a reply code back to the multiplexor, be sure to terminate it with a newline, and to flush standard output. If your program uses the Standard I/O library, standard output may not be flushed immediately, and <b>mimedefang-multiplexor</b> will wait forever for the filter's reply, and eventually kill the filter on the assumption it has hung up.</p>
<p>In server mode, if the filter program receives a SIGINT signal, it must terminate. This is used by <b>mimedefang-multiplexor</b> to terminate workers after they have processed a given number of e-mail messages.</p>
 <h2>AUTHOR</h2>
<p><b>mimedefang</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>https://www.mimedefang.org/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5)</p>
