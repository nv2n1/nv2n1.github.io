---
title: "pipe(8)"
name: "pipe"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pipe/"
description: "pipe – Postfix delivery to external command"
---

<p>pipe – Postfix delivery to external command</p> <h2>SYNOPSIS</h2>
<pre><code>pipe [generic Postfix daemon options] command_attributes...</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) daemon processes requests from the Postfix queue manager to deliver messages to external commands. This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p>
<p>Message attributes such as sender address, recipient address and next-hop host name can be specified as command-line macros that are expanded before the external command is executed.</p>
<p>The <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) daemon updates queue files and marks recipients as finished, or it informs the queue manager that delivery should be tried again at a later time. Delivery status reports are sent to the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8), <b><a href="/docs/linux/man/8-defer/">defer</a></b>(8) or <b><a href="/docs/linux/man/8-trace/">trace</a></b>(8) daemon as appropriate.</p> <h2>SINGLE-RECIPIENT DELIVERY</h2>
<pre></pre>
<p>Some destinations cannot handle more than one recipient per delivery request. Examples are pagers or fax machines. In addition, multi-recipient delivery is undesirable when prepending a <b>Delivered-to:</b> or <b>X-Original-To:</b> message header.</p>
<p>To prevent Postfix from sending multiple recipients per delivery request, specify</p>

<pre>    <i>transport</i><b>_destination_recipient_limit = 1</b></pre>
<p>in the Postfix <b>main.cf</b> file, where <i>transport</i> is the name in the first column of the Postfix <b>master.cf</b> entry for the pipe-based delivery transport.</p> <h2>COMMAND ATTRIBUTE SYNTAX</h2>
<pre></pre>
<p>The external command attributes are given in the <b>master.cf</b> file at the end of a service definition. The syntax is as follows:</p>
<dl> 
<dt><b>chroot=</b><i>pathname</i> (optional)</dt> 
<dd>Change the process root directory and working directory to the named directory. This happens before switching to the privileges specified with the <b>user</b> attribute, and before executing the optional <b>directory=</b><i>pathname</i> directive. Delivery is deferred in case of failure. <p>This feature is available as of Postfix 2.3.</p> </dd> 
<dt><b>directory=</b><i>pathname</i> (optional)</dt> 
<dd>Change to the named directory before executing the external command. The directory must be accessible for the user specified with the <b>user</b> attribute (see below). The default working directory is <b>$queue_directory</b>. Delivery is deferred in case of failure. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>eol=</b><i>string</i> (optional, default: <b>\n</b>)</dt> 
<dd>The output record delimiter. Typically one would use either <b>\r\n</b> or <b>\n</b>. The usual C-style backslash escape sequences are recognized: <b>\a \b \f \n \r \t \v</b> <b>\</b><i>ddd</i> (up to three octal digits) and <b>\\</b>.</dd> 
<dt><b>flags=BDFORXhqu.&gt;</b> (optional)</dt> 
<dd>Optional message processing flags. By default, a message is copied unchanged.</dd>
</dl> <dl> 
<dt><b>B</b></dt> 
<dd>Append a blank line at the end of each message. This is required by some mail user agents that recognize &quot;<b>From </b>&quot; lines only when preceded by a blank line.</dd> 
<dt><b>D</b></dt> 
<dd>Prepend a &quot;<b>Delivered-To: </b><i>recipient</i>&quot; message header with the envelope recipient address. Note: for this to work, the <i>transport</i><b>_destination_recipient_limit</b> must be 1 (see SINGLE-RECIPIENT DELIVERY above for details). <p>The <b>D</b> flag also enforces loop detection (Postfix 2.5 and later): if a message already contains a <b>Delivered-To:</b> header with the same recipient address, then the message is returned as undeliverable. The address comparison is case insensitive.</p> <p>This feature is available as of Postfix 2.0.</p> </dd> 
<dt><b>F</b></dt> 
<dd>Prepend a &quot;<b>From </b><i>sender time_stamp</i>&quot; envelope header to the message content. This is expected by, for example, <b>UUCP</b> software.</dd> 
<dt><b>O</b></dt> 
<dd>Prepend an &quot;<b>X-Original-To: </b><i>recipient</i>&quot; message header with the recipient address as given to Postfix. Note: for this to work, the <i>transport</i><b>_destination_recipient_limit</b> must be 1 (see SINGLE-RECIPIENT DELIVERY above for details). <p>This feature is available as of Postfix 2.0.</p> </dd> 
<dt><b>R</b></dt> 
<dd>Prepend a <b>Return-Path:</b> message header with the envelope sender address.</dd> 
<dt><b>X</b></dt> 
<dd>Indicate that the external command performs final delivery. This flag affects the status reported in &quot;success&quot; DSN (delivery status notification) messages, and changes it from &quot;relayed&quot; into &quot;delivered&quot;. <p>This feature is available as of Postfix 2.5.</p> </dd> 
<dt><b>h</b></dt> 
<dd>Fold the command-line <b>$original_recipient</b> and <b>$recipient</b> address domain part (text to the right of the right-most <b>@</b> character) to lower case; fold the entire command-line <b>$domain</b> and <b>$nexthop</b> host or domain information to lower case. This is recommended for delivery via <b>UUCP</b>.</dd> 
<dt><b>q</b></dt> 
<dd>Quote white space and other special characters in the command-line <b>$sender</b>, <b>$original_recipient</b> and <b>$recipient</b> address localparts (text to the left of the right-most <b>@</b> character), according to an 8-bit transparent version of RFC 822. This is recommended for delivery via <b>UUCP</b> or <b>BSMTP</b>. <p>The result is compatible with the address parsing of command-line recipients by the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) mail submission command.</p> <p>The <b>q</b> flag affects only entire addresses, not the partial address information from the <b>$user</b>, <b>$extension</b> or <b>$mailbox</b> command-line macros.</p> </dd> 
<dt><b>u</b></dt> 
<dd>Fold the command-line <b>$original_recipient</b> and <b>$recipient</b> address localpart (text to the left of the right-most <b>@</b> character) to lower case. This is recommended for delivery via <b>UUCP</b>.</dd> 
<dt><b>.</b></dt> 
<dd>Prepend &quot;<b>.</b>&quot; to lines starting with &quot;<b>.</b>&quot;. This is needed by, for example, <b>BSMTP</b> software.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Prepend &quot;<b>&gt;</b>&quot; to lines starting with &quot;<b>From </b>&quot;. This is expected by, for example, <b>UUCP</b> software.</dd>
</dl> <dl> 
<dt><b>null_sender</b>=<i>replacement</i> (default: MAILER-DAEMON)</dt> 
<dd>Replace the null sender address (typically used for delivery status notifications) with the specified text when expanding the <b>$sender</b> command-line macro, and when generating a From_ or Return-Path: message header. <p>If the null sender replacement text is a non-empty string then it is affected by the <b>q</b> flag for address quoting in command-line arguments.</p> <p>The null sender replacement text may be empty; this form is recommended for content filters that feed mail back into Postfix. The empty sender address is not affected by the <b>q</b> flag for address quoting in command-line arguments.</p> <p>Caution: a null sender address is easily mis-parsed by naive software. For example, when the <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) daemon executes a command such as:</p>  <pre>    <i>Wrong</i>: command -f$sender -- $recipient</pre> </dd> 
 
<dd>the command will mis-parse the -f option value when the sender address is a null string. For correct parsing, specify <b>$sender</b> as an argument by itself:  <pre>    <i>Right</i>: command -f $sender -- $recipient</pre> </dd> 
 
<dd>NOTE: DO NOT put quotes around the command, $sender, or $recipient.</dd> 
 
<dd>This feature is available as of Postfix 2.3.</dd> 
<dt><b>size</b>=<i>size_limit</i> (optional)</dt> 
<dd>Don't deliver messages that exceed this size limit (in bytes); return them to the sender instead.</dd> 
<dt><b>user</b>=<i>username</i> (required)</dt> 
 
<dt><b>user</b>=<i>username</i>:<i>groupname</i></dt> 
<dd>Execute the external command with the user ID and group ID of the specified <i>username</i>. The software refuses to execute commands with root privileges, or with the privileges of the mail system owner. If <i>groupname</i> is specified, the corresponding group ID is used instead of the group ID of <i>username</i>.</dd> 
<dt><b>argv</b>=<i>command</i>... (required)</dt> 
<dd>The command to be executed. This must be specified as the last command attribute. The command is executed directly, i.e. without interpretation of shell meta characters by a shell command interpreter. <p>Specify &quot;{&quot; and &quot;}&quot; around command arguments that contain whitespace, arguments that begin with &quot;{&quot;, or arguments that must be an empty string (Postfix 3.0 and later). The outer &quot;{&quot; and &quot;}&quot; will be removed, together with any leading or trailing whitespace in the remaining text.</p> <p>In the command argument vector, the following macros are recognized and replaced with corresponding information from the Postfix queue manager delivery request.</p> <p>In addition to the form ${<i>name</i>}, the forms $<i>name</i> and the deprecated form $(<i>name</i>) are also recognized. Specify <b>$$</b> where a single <b>$</b> is wanted.</p> </dd>
</dl> <dl> 
<dt><b>${client_address}</b></dt> 
<dd>This macro expands to the remote client network address. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${client_helo}</b></dt> 
<dd>This macro expands to the remote client HELO command parameter. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${client_hostname}</b></dt> 
<dd>This macro expands to the remote client hostname. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${client_port}</b></dt> 
<dd>This macro expands to the remote client TCP port number. <p>This feature is available as of Postfix 2.5.</p> </dd> 
<dt><b>${client_protocol}</b></dt> 
<dd>This macro expands to the remote client protocol. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${domain}</b></dt> 
<dd>This macro expands to the domain portion of the recipient address. For example, with an address <i>user+foo@domain</i> the domain is <i>domain</i>. <p>This information is modified by the <b>h</b> flag for case folding.</p> <p>This feature is available as of Postfix 2.5.</p> </dd> 
<dt><b>${envid}</b></dt> 
<dd>This macro expands to the RFC 3461 envelope ID if available, otherwise the empty string. <p>This feature is available as of Postfix 3.9.</p> </dd> 
<dt><b>${extension}</b></dt> 
<dd>This macro expands to the extension part of a recipient address. For example, with an address <i>user+foo@domain</i> the extension is <i>foo</i>. <p>A command-line argument that contains <b>${extension}</b> expands into as many command-line arguments as there are recipients.</p> <p>This information is modified by the <b>u</b> flag for case folding.</p> </dd> 
<dt><b>${mailbox}</b></dt> 
<dd>This macro expands to the complete local part of a recipient address. For example, with an address <i>user+foo@domain</i> the mailbox is <i>user+foo</i>. <p>A command-line argument that contains <b>${mailbox}</b> expands to as many command-line arguments as there are recipients.</p> <p>This information is modified by the <b>u</b> flag for case folding.</p> </dd> 
<dt><b>${nexthop}</b></dt> 
<dd>This macro expands to the next-hop hostname. <p>This information is modified by the <b>h</b> flag for case folding.</p> </dd> 
<dt><b>${original_recipient}</b></dt> 
<dd>This macro expands to the complete recipient address before any address rewriting or aliasing. <p>A command-line argument that contains <b>${original_recipient}</b> expands to as many command-line arguments as there are recipients.</p> <p>This information is modified by the <b>hqu</b> flags for quoting and case folding.</p> <p>This feature is available as of Postfix 2.5.</p> </dd> 
<dt><b>${queue_id}</b></dt> 
<dd>This macro expands to the queue id. <p>This feature is available as of Postfix 2.11.</p> </dd> 
<dt><b>${recipient}</b></dt> 
<dd>This macro expands to the complete recipient address. <p>A command-line argument that contains <b>${recipient}</b> expands to as many command-line arguments as there are recipients.</p> <p>This information is modified by the <b>hqu</b> flags for quoting and case folding.</p> </dd> 
<dt><b>${sasl_method}</b></dt> 
<dd>This macro expands to the name of the SASL authentication mechanism in the AUTH command when the Postfix SMTP server received the message. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${sasl_sender}</b></dt> 
<dd>This macro expands to the SASL sender name (i.e. the original submitter as per RFC 4954) in the MAIL FROM command when the Postfix SMTP server received the message. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${sasl_username}</b></dt> 
<dd>This macro expands to the SASL user name in the AUTH command when the Postfix SMTP server received the message. <p>This feature is available as of Postfix 2.2.</p> </dd> 
<dt><b>${sender}</b></dt> 
<dd>This macro expands to the envelope sender address. By default, the null sender address expands to MAILER-DAEMON; this can be changed with the <b>null_sender</b> attribute, as described above. <p>This information is modified by the <b>q</b> flag for quoting.</p> </dd> 
<dt><b>${size}</b></dt> 
<dd>This macro expands to Postfix's idea of the message size, which is an approximation of the size of the message as delivered.</dd> 
<dt><b>${user}</b></dt> 
<dd>This macro expands to the username part of a recipient address. For example, with an address <i>user+foo@domain</i> the username part is <i>user</i>. <p>A command-line argument that contains <b>${user}</b> expands into as many command-line arguments as there are recipients.</p> <p>This information is modified by the <b>u</b> flag for case folding.</p> </dd>
</dl> <h2>STANDARDS</h2>
<pre>RFC 3463 (Enhanced status codes)</pre> <h2>DIAGNOSTICS</h2><p>Command exit status codes are expected to follow the conventions defined in &lt;<b>sysexits.h</b>&gt;. Exit status 0 means normal successful completion.</p>
<p>In the case of a non-zero exit status, a limited amount of command output is logged, and reported in a delivery status notification. When the output begins with a 4.X.X or 5.X.X enhanced status code, the status code takes precedence over the non-zero exit status (Postfix version 2.3 and later).</p>
<p>After successful delivery (zero exit status) a limited amount of command output is logged, and reported in &quot;success&quot; delivery status notifications (Postfix 3.0 and later). This command output is not examined for the presence of an enhanced status code.</p>
<p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8). Corrupted message files are marked so that the queue manager can move them to the <b>corrupt</b> queue for further inspection.</p> <h2>SECURITY</h2>
<pre></pre>
<p>This program needs a dual personality 1) to access the private Postfix queue and IPC mechanisms, and 2) to execute external commands as the specified user. It is therefore security sensitive.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<p>In the text below, <i>transport</i> is the first field in a <b>master.cf</b> entry.</p>
<dl> 
<dt><b>transport_time_limit ($command_time_limit)</b></dt> 
<dd>A transport-specific override for the command_time_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd>
</dl>
<p>Implemented in the <a href="/docs/linux/man/8-qmgr/">qmgr</a>(8) daemon:</p>
<dl> 
<dt><b>transport_destination_concurrency_limit ($default_destination_concurrency_limit)</b></dt> 
<dd>A transport-specific override for the default_destination_concurrency_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd> 
<dt><b>transport_destination_recipient_limit ($default_destination_recipient_limit)</b></dt> 
<dd>A transport-specific override for the default_destination_recipient_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>delay_logging_resolution_limit (2)</b></dt> 
<dd>The maximal number of digits after the decimal point when logging delay values.</dd> 
<dt><b>export_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a Postfix process will export to non-Postfix processes.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>mail_owner (postfix)</b></dt> 
<dd>The UNIX system account that owns the Postfix queue and most Postfix daemon processes.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>recipient_delimiter (empty)</b></dt> 
<dd>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>pipe_delivery_status_filter ($default_delivery_status_filter)</b></dt> 
<dd>Optional filter for the <b><a href="/docs/linux/man/8-pipe/">pipe</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries.</dd>
</dl>
<p>Available in Postfix version 3.3 and later:</p>
<dl> 
<dt><b>enable_original_recipient (yes)</b></dt> 
<dd>Enable support for the original recipient address after an address is rewritten to a different address (for example with aliasing or with canonical mapping).</dd> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl>
<p>Available in Postfix 3.5 and later:</p>
<dl> 
<dt><b>info_log_address_format (external)</b></dt> 
<dd>The email address form that will be used in non-debug logging (info, warning, etc.).</dd>
</dl> <h2>SEE ALSO</h2>
<pre>qmgr(8), queue manager
bounce(8), delivery status reports
postconf(5), configuration parameters
master(5), generic daemon options
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>LICENSE</h2>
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
