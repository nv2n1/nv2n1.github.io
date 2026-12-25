---
title: "local(8)"
name: "local"
section: "8"
letter: "l"
url: "/docs/linux/man/8-local/"
description: "local – Postfix local mail delivery"
---

<p>local – Postfix local mail delivery</p> <h2>SYNOPSIS</h2>
<pre><code>local [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon processes delivery requests from the Postfix queue manager to deliver mail to local recipients. Each delivery request specifies a queue file, a sender address, a domain or host to deliver to, and one or more recipients. This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon updates queue files and marks recipients as finished, or it informs the queue manager that delivery should be tried again at a later time. Delivery status reports are sent to the <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8), <b><a href="/docs/linux/man/8-defer/">defer</a></b>(8) or <b><a href="/docs/linux/man/8-trace/">trace</a></b>(8) daemon as appropriate.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>All delivery decisions are made using the bare recipient name (i.e. the address localpart), folded to lower case. See also under ADDRESS EXTENSION below for a few exceptions.</p> <h2>SYSTEM-WIDE AND USER-LEVEL ALIASING</h2>
<pre></pre>
<p>The system administrator can set up one or more system-wide <b>sendmail</b>-style alias databases. Users can have <b>sendmail</b>-style ~/.<b>forward</b> files. Mail for <i>name</i> is delivered to the alias <i>name</i>, to destinations in ~<i>name</i>/.<b>forward</b>, to the mailbox owned by the user <i>name</i>, or it is sent back as undeliverable.</p>
<p>The system administrator can specify a comma/space separated list of ~/.<b>forward</b> like files through the <b>forward_path</b> configuration parameter. Upon delivery, the local delivery agent tries each pathname in the list until a file is found.</p>
<p>Delivery via ~/.<b>forward</b> files is done with the privileges of the recipient. Thus, ~/.<b>forward</b> like files must be readable by the recipient, and their parent directory needs to have &quot;execute&quot; permission for the recipient.</p>
<p>The <b>forward_path</b> parameter is subject to interpolation of <b>$user</b> (recipient username), <b>$home</b> (recipient home directory), <b>$shell</b> (recipient shell), <b>$recipient</b> (complete recipient address), <b>$extension</b> (recipient address extension), <b>$domain</b> (recipient domain), <b>$local</b> (entire recipient address localpart) and <b>$recipient_delimiter.</b> The forms <i>${name?value}</i> and <i>${name?{value}}</i> (Postfix 3.0 and later) expand conditionally to <i>value</i> when <i>$name</i> is defined, and the forms <i>${name:value}</i> <i>${name:{value}}</i> (Postfix 3.0 and later) expand conditionally to <i>value</i> when <i>$name</i> is not defined. The form <i>${name?{value1}:{value2}}</i> (Postfix 3.0 and later) expands conditionally to <i>value1</i> when <i>$name</i> is defined, or <i>value2</i> otherwise. Characters that may have special meaning to the shell or file system are replaced with underscores. The list of acceptable characters is specified with the <b>forward_expansion_filter</b> configuration parameter.</p>
<p>An alias or ~/.<b>forward</b> file may list any combination of external commands, destination file names, <b>:include:</b> directives, or mail addresses. See <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) for a precise description. Each line in a user's .<b>forward</b> file has the same syntax as the right-hand part of an alias.</p>
<p>When an address is found in its own alias expansion, delivery is made to the user instead. When a user is listed in the user's own ~/.<b>forward</b> file, delivery is made to the user's mailbox instead. An empty ~/.<b>forward</b> file means do not forward mail.</p>
<p>In order to prevent the mail system from using up unreasonable amounts of memory, input records read from <b>:include:</b> or from ~/.<b>forward</b> files are broken up into chunks of length <b>line_length_limit</b>.</p>
<p>While expanding aliases, ~/.<b>forward</b> files, and so on, the program attempts to avoid duplicate deliveries. The <b>duplicate_filter_limit</b> configuration parameter limits the number of remembered recipients.</p> <h2>MAIL FORWARDING</h2>
<pre></pre>
<p>For the sake of reliability, forwarded mail is re-submitted as a new message, so that each recipient has a separate on-file delivery status record.</p>
<p>In order to stop mail forwarding loops early, the software adds an optional <b>Delivered-To:</b> header with the final envelope recipient address. If mail arrives for a recipient that is already listed in a <b>Delivered-To:</b> header, the message is bounced.</p> <h2>MAILBOX DELIVERY</h2>
<pre></pre>
<p>The default per-user mailbox is a file in the UNIX mail spool directory (<b>/var/mail/</b><i>user</i> or <b>/var/spool/mail/</b><i>user</i>); the location can be specified with the <b>mail_spool_directory</b> configuration parameter. Specify a name ending in <b>/</b> for <b>qmail</b>-compatible <b>maildir</b> delivery.</p>
<p>Alternatively, the per-user mailbox can be a file in the user's home directory with a name specified via the <b>home_mailbox</b> configuration parameter. Specify a relative path name. Specify a name ending in <b>/</b> for <b>qmail</b>-compatible <b>maildir</b> delivery.</p>
<p>Mailbox delivery can be delegated to an external command specified with the <b>mailbox_command_maps</b> and <b>mailbox_command</b> configuration parameters. The command executes with the privileges of the recipient user (exceptions: secondary groups are not enabled; in case of delivery as root, the command executes with the privileges of <b>default_privs</b>).</p>
<p>Mailbox delivery can be delegated to alternative message transports specified in the <b>master.cf</b> file. The <b>mailbox_transport_maps</b> and <b>mailbox_transport</b> configuration parameters specify an optional message transport that is to be used for all local recipients, regardless of whether they are found in the UNIX passwd database. The <b>fallback_transport_maps</b> and <b>fallback_transport</b> parameters specify an optional message transport for recipients that are not found in the <a href="/docs/linux/man/5-aliases/">aliases</a>(5) or UNIX passwd database.</p>
<p>In the case of UNIX-style mailbox delivery, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon prepends a &quot;<b>From </b><i>sender time_stamp</i>&quot; envelope header to each message, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, prepends an optional <b>Delivered-To:</b> header with the final envelope recipient address, prepends a <b>Return-Path:</b> header with the envelope sender address, prepends a <b>&gt;</b> character to lines beginning with &quot;<b>From </b>&quot;, and appends an empty line. The mailbox is locked for exclusive access while delivery is in progress. In case of problems, an attempt is made to truncate the mailbox to its original length.</p>
<p>In the case of <b>maildir</b> delivery, the local daemon prepends an optional <b>Delivered-To:</b> header with the final envelope recipient address, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, and prepends a <b>Return-Path:</b> header with the envelope sender address.</p> <h2>EXTERNAL COMMAND DELIVERY</h2>
<pre></pre>
<p>The <b>allow_mail_to_commands</b> configuration parameter restricts delivery to external commands. The default setting (<b>alias,</b> <b>forward</b>) forbids command destinations in <b>:include:</b> files.</p>
<p>Optionally, the process working directory is changed to the path specified with <b>command_execution_directory</b> (Postfix 2.2 and later). Failure to change directory causes mail to be deferred.</p>
<p>The <b>command_execution_directory</b> parameter value is subject to interpolation of <b>$user</b> (recipient username), <b>$home</b> (recipient home directory), <b>$shell</b> (recipient shell), <b>$recipient</b> (complete recipient address), <b>$extension</b> (recipient address extension), <b>$domain</b> (recipient domain), <b>$local</b> (entire recipient address localpart) and <b>$recipient_delimiter.</b> The forms <i>${name?value}</i> and <i>${name?{value}}</i> (Postfix 3.0 and later) expand conditionally to <i>value</i> when <i>$name</i> is defined, and the forms <i>${name:value}</i> and <i>${name:{value}}</i> (Postfix 3.0 and later) expand conditionally to <i>value</i> when <i>$name</i> is not defined. The form <i>${name?{value1}:{value2}}</i> (Postfix 3.0 and later) expands conditionally to <i>value1</i> when <i>$name</i> is defined, or <i>value2</i> otherwise. Characters that may have special meaning to the shell or file system are replaced with underscores. The list of acceptable characters is specified with the <b>execution_directory_expansion_filter</b> configuration parameter.</p>
<p>The command is executed directly where possible. Assistance by the shell (<b>/bin/sh</b> on UNIX systems) is used only when the command contains shell magic characters, or when the command invokes a shell built-in command.</p>
<p>A limited amount of command output (standard output and standard error) is captured for inclusion with non-delivery status reports. A command is forcibly terminated if it does not complete within <b>command_time_limit</b> seconds. Command exit status codes are expected to follow the conventions defined in &lt;<b>sysexits.h</b>&gt;. Exit status 0 means normal successful completion.</p>
<p>Postfix version 2.3 and later support RFC 3463-style enhanced status codes. If a command terminates with a non-zero exit status, and the command output begins with an enhanced status code, this status code takes precedence over the non-zero exit status.</p>
<p>A limited amount of message context is exported via environment variables. Characters that may have special meaning to the shell are replaced with underscores. The list of acceptable characters is specified with the <b>command_expansion_filter</b> configuration parameter.</p>
<dl> 
<dt><b>SHELL</b></dt> 
<dd>The envelope recipient user's login shell.</dd> 
<dt><b>HOME</b></dt> 
<dd>The envelope recipient user's home directory.</dd> 
<dt><b>USER</b></dt> 
<dd>The bare envelope recipient name.</dd> 
<dt><b>EXTENSION</b></dt> 
<dd>The optional envelope recipient address extension.</dd> 
<dt><b>DOMAIN</b></dt> 
<dd>The envelope recipient address domain part.</dd> 
<dt><b>LOGNAME</b></dt> 
<dd>The bare envelope recipient name.</dd> 
<dt><b>LOCAL</b></dt> 
<dd>The entire envelope recipient address localpart (text to the left of the rightmost @ character).</dd> 
<dt><b>ORIGINAL_RECIPIENT</b></dt> 
<dd>The entire envelope recipient address, before any address rewriting or aliasing (Postfix 2.5 and later).</dd> 
<dt><b>RECIPIENT</b></dt> 
<dd>The entire envelope recipient address.</dd> 
<dt><b>SENDER</b></dt> 
<dd>The entire envelope sender address.</dd> 
<dt><b>ENVID</b></dt> 
<dd>The optional RFC 3461 envelope ID. Available as of Postfix 3.9.</dd>
</dl>
<p>Additional remote client information is made available via the following environment variables:</p>
<dl> 
<dt><b>CLIENT_ADDRESS</b></dt> 
<dd>Remote client network address. Available as of Postfix 2.2.</dd> 
<dt><b>CLIENT_HELO</b></dt> 
<dd>Remote client EHLO command parameter. Available as of Postfix 2.2.</dd> 
<dt><b>CLIENT_HOSTNAME</b></dt> 
<dd>Remote client hostname. Available as of Postfix 2.2.</dd> 
<dt><b>CLIENT_PROTOCOL</b></dt> 
<dd>Remote client protocol. Available as of Postfix 2.2.</dd> 
<dt><b>SASL_METHOD</b></dt> 
<dd>SASL authentication method specified in the remote client AUTH command. Available as of Postfix 2.2.</dd> 
<dt><b>SASL_SENDER</b></dt> 
<dd>SASL sender address specified in the remote client MAIL FROM command. Available as of Postfix 2.2.</dd> 
<dt><b>SASL_USERNAME</b></dt> 
<dd>SASL username specified in the remote client AUTH command. Available as of Postfix 2.2.</dd>
</dl>
<p>The <b>PATH</b> environment variable is always reset to a system-dependent default path, and environment variables whose names are blessed by the <b>export_environment</b> configuration parameter are exported unchanged.</p>
<p>The current working directory is the mail queue directory.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon prepends a &quot;<b>From </b><i>sender time_stamp</i>&quot; envelope header to each message, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, prepends an optional <b>Delivered-To:</b> header with the final recipient envelope address, prepends a <b>Return-Path:</b> header with the sender envelope address, and appends no empty line.</p> <h2>EXTERNAL FILE DELIVERY</h2>
<pre></pre>
<p>The delivery format depends on the destination filename syntax. The default is to use UNIX-style mailbox format. Specify a name ending in <b>/</b> for <b>qmail</b>-compatible <b>maildir</b> delivery.</p>
<p>The <b>allow_mail_to_files</b> configuration parameter restricts delivery to external files. The default setting (<b>alias,</b> <b>forward</b>) forbids file destinations in <b>:include:</b> files.</p>
<p>In the case of UNIX-style mailbox delivery, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon prepends a &quot;<b>From </b><i>sender time_stamp</i>&quot; envelope header to each message, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, prepends an optional <b>Delivered-To:</b> header with the final recipient envelope address, prepends a <b>&gt;</b> character to lines beginning with &quot;<b>From </b>&quot;, and appends an empty line. The envelope sender address is available in the <b>Return-Path:</b> header. When the destination is a regular file, it is locked for exclusive access while delivery is in progress. In case of problems, an attempt is made to truncate a regular file to its original length.</p>
<p>In the case of <b>maildir</b> delivery, the local daemon prepends an optional <b>Delivered-To:</b> header with the final envelope recipient address, and prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix. The envelope sender address is available in the <b>Return-Path:</b> header.</p> <h2>ADDRESS EXTENSION</h2>
<pre></pre>
<p>The optional <b>recipient_delimiter</b> configuration parameter specifies how to separate address extensions from local recipient names.</p>
<p>For example, with &quot;<b>recipient_delimiter = +</b>&quot;, mail for <i>name</i>+<i>foo</i> is delivered to the alias <i>name</i>+<i>foo</i> or to the alias <i>name</i>, to the destinations listed in ~<i>name</i>/.<b>forward</b>+<i>foo</i> or in ~<i>name</i>/.<b>forward</b>, to the mailbox owned by the user <i>name</i>, or it is sent back as undeliverable.</p> <h2>DELIVERY RIGHTS</h2>
<pre></pre>
<p>Deliveries to external files and external commands are made with the rights of the receiving user on whose behalf the delivery is made. In the absence of a user context, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) daemon uses the owner rights of the <b>:include:</b> file or alias database. When those files are owned by the superuser, delivery is made with the rights specified with the <b>default_privs</b> configuration parameter.</p> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)
RFC 3463 (Enhanced status codes)</pre> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8). Corrupted message files are marked so that the queue manager can move them to the <b>corrupt</b> queue afterwards.</p>
<p>Depending on the setting of the <b>notify_classes</b> parameter, the postmaster is notified of bounces and of other trouble.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent needs a dual personality 1) to access the private Postfix queue and IPC mechanisms, 2) to impersonate the recipient and deliver to recipient-specified files or commands. It is therefore security sensitive.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in <b>alias_maps</b>, because that would open a security hole.</p>
<p>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server within <b>alias_maps</b>. Instead it will open the table directly. Before Postfix version 2.2, the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent will terminate with a fatal error.</p> <h2>BUGS</h2><p>For security reasons, the message delivery status of external commands or of external files is never checkpointed to file. As a result, the program may occasionally deliver more than once to a command or external file. Better safe than sorry.</p>
<p>Mutually-recursive aliases or ~/.<b>forward</b> files are not detected early. The resulting mail forwarding loop is broken by the use of the <b>Delivered-To:</b> message header.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-local/">local</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>COMPATIBILITY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>biff (yes)</b></dt> 
<dd>Whether or not to use the local biff service.</dd> 
<dt><b>expand_owner_alias (no)</b></dt> 
<dd>When delivering to an alias &quot;<i>aliasname</i>&quot; that has an &quot;owner-<i>aliasname</i>&quot; companion alias, set the envelope sender address to the expansion of the &quot;owner-<i>aliasname</i>&quot; alias.</dd> 
<dt><b>owner_request_special (yes)</b></dt> 
<dd>Enable special treatment for owner-<i>listname</i> entries in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) file, and don't split owner-<i>listname</i> and <i>listname</i>-request address localparts when the recipient_delimiter is set to &quot;-&quot;.</dd> 
<dt><b>sun_mailtool_compatibility (no)</b></dt> 
<dd>Obsolete SUN mailtool compatibility feature.</dd>
</dl>
<p>Available in Postfix version 2.3 and later:</p>
<dl> 
<dt><b>frozen_delivered_to (yes)</b></dt> 
<dd>Update the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent's idea of the Delivered-To: address (see prepend_delivered_header) only once, at the start of a delivery attempt; do not update the Delivered-To: address while expanding aliases or .forward files.</dd>
</dl>
<p>Available in Postfix version 2.5.3 and later:</p>
<dl> 
<dt><b>strict_mailbox_ownership (yes)</b></dt> 
<dd>Defer delivery when a mailbox file is not owned by its recipient.</dd> 
<dt><b>reset_owner_alias (no)</b></dt> 
<dd>Reset the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent's idea of the owner-alias attribute, when delivering mail to a child alias that does not have its own owner alias.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>local_delivery_status_filter ($default_delivery_status_filter)</b></dt> 
<dd>Optional filter for the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent to change the status code or explanatory text of successful or unsuccessful deliveries.</dd>
</dl> <h2>DELIVERY METHOD CONTROLS</h2>
<pre></pre>
<p>The precedence of <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery methods from high to low is: aliases, .forward files, mailbox_transport_maps, mailbox_transport, mailbox_command_maps, mailbox_command, home_mailbox, mail_spool_directory, fallback_transport_maps, fallback_transport, and luser_relay.</p>
<dl> 
<dt><b>alias_maps (see 'postconf -d' output)</b></dt> 
<dd>Optional lookup tables that are searched only with an email address localpart (no domain) and that apply only to <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients; this is unlike virtual_alias_maps that are often searched with a full email address (including domain) and that apply to all recipients: <b><a href="/docs/linux/man/8-local/">local</a></b>(8), virtual, and remote.</dd> 
<dt><b>forward_path (see 'postconf -d' output)</b></dt> 
<dd>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent search list for finding a .forward file with user-specified delivery methods.</dd> 
<dt><b>mailbox_transport_maps (empty)</b></dt> 
<dd>Optional lookup tables with per-recipient message delivery transports to use for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox delivery, whether or not the recipients are found in the UNIX passwd database.</dd> 
<dt><b>mailbox_transport (empty)</b></dt> 
<dd>Optional message delivery transport that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for mailbox delivery to all local recipients, whether or not they are found in the UNIX passwd database.</dd> 
<dt><b>mailbox_command_maps (empty)</b></dt> 
<dd>Optional lookup tables with per-recipient external commands to use for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox delivery.</dd> 
<dt><b>mailbox_command (empty)</b></dt> 
<dd>Optional external command that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for mailbox delivery.</dd> 
<dt><b>home_mailbox (empty)</b></dt> 
<dd>Optional pathname of a mailbox file relative to a <b><a href="/docs/linux/man/8-local/">local</a></b>(8) user's home directory.</dd> 
<dt><b>mail_spool_directory (see 'postconf -d' output)</b></dt> 
<dd>The directory where <b><a href="/docs/linux/man/8-local/">local</a></b>(8) UNIX-style mailboxes are kept.</dd> 
<dt><b>fallback_transport_maps (empty)</b></dt> 
<dd>Optional lookup tables with per-recipient message delivery transports for recipients that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent could not find in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or UNIX password database.</dd> 
<dt><b>fallback_transport (empty)</b></dt> 
<dd>Optional message delivery transport that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent should use for names that are not found in the <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or UNIX password database.</dd> 
<dt><b>luser_relay (empty)</b></dt> 
<dd>Optional catch-all destination for unknown <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipients.</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>command_execution_directory (empty)</b></dt> 
<dd>The <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent working directory for delivery to external commands.</dd>
</dl> <h2>MAILBOX LOCKING CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>deliver_lock_attempts (20)</b></dt> 
<dd>The maximal number of attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>deliver_lock_delay (1s)</b></dt> 
<dd>The time between attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>stale_lock_time (500s)</b></dt> 
<dd>The time after which a stale exclusive mailbox lockfile is removed.</dd> 
<dt><b>mailbox_delivery_lock (see 'postconf -d' output)</b></dt> 
<dd>How to lock a UNIX-style <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mailbox before attempting delivery.</dd>
</dl> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>command_time_limit (1000s)</b></dt> 
<dd>Time limit for delivery to external commands.</dd> 
<dt><b>duplicate_filter_limit (1000)</b></dt> 
<dd>The maximal number of addresses remembered by the address duplicate filter for <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias expansion, or for <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) queue displays.</dd> 
<dt><b>mailbox_size_limit (51200000)</b></dt> 
<dd>The maximal size of any <b><a href="/docs/linux/man/8-local/">local</a></b>(8) individual mailbox or maildir file, or zero (no limit).</dd>
</dl>
<p>Implemented in the <a href="/docs/linux/man/8-qmgr/">qmgr</a>(8) daemon:</p>
<dl> 
<dt><b>local_destination_concurrency_limit (2)</b></dt> 
<dd>The maximal number of parallel deliveries via the local mail delivery transport to the same recipient (when &quot;local_destination_recipient_limit = 1&quot;) or the maximal number of parallel deliveries to the same local domain (when &quot;local_destination_recipient_limit &gt; 1&quot;).</dd> 
<dt><b>local_destination_recipient_limit (1)</b></dt> 
<dd>The maximal number of recipients per message delivery via the local mail delivery transport.</dd>
</dl> <h2>SECURITY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>allow_mail_to_commands (alias, forward)</b></dt> 
<dd>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external commands.</dd> 
<dt><b>allow_mail_to_files (alias, forward)</b></dt> 
<dd>Restrict <b><a href="/docs/linux/man/8-local/">local</a></b>(8) mail delivery to external files.</dd> 
<dt><b>command_expansion_filter (see 'postconf -d' output)</b></dt> 
<dd>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $mailbox_command and $command_execution_directory.</dd> 
<dt><b>default_privs (nobody)</b></dt> 
<dd>The default rights used by the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent for delivery to an external file or command.</dd> 
<dt><b>forward_expansion_filter (see 'postconf -d' output)</b></dt> 
<dd>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $forward_path.</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>execution_directory_expansion_filter (see 'postconf -d' output)</b></dt> 
<dd>Restrict the characters that the <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent allows in $name expansions of $command_execution_directory.</dd>
</dl>
<p>Available in Postfix version 2.5.3 and later:</p>
<dl> 
<dt><b>strict_mailbox_ownership (yes)</b></dt> 
<dd>Defer delivery when a mailbox file is not owned by its recipient.</dd>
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
<dt><b>local_command_shell (empty)</b></dt> 
<dd>Optional shell program for <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery to non-Postfix commands.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>prepend_delivered_header (command, file, forward)</b></dt> 
<dd>The message delivery contexts where the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent prepends a Delivered-To: message header with the address that the mail was delivered to.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>propagate_unmatched_extensions (canonical, virtual)</b></dt> 
<dd>What address lookup tables copy an address extension from the lookup key to the lookup result.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>recipient_delimiter (empty)</b></dt> 
<dd>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension.</dd> 
<dt><b>require_home_directory (no)</b></dt> 
<dd>Require that a <b><a href="/docs/linux/man/8-local/">local</a></b>(8) recipient's home directory exists before mail delivery is attempted.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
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
</dl> <h2>FILES</h2>
<pre>The following are examples; details differ between systems.
$HOME/.forward, per-user aliasing
/etc/aliases, system-wide alias database
/var/spool/mail, system mailboxes</pre> <h2>SEE ALSO</h2>
<pre>qmgr(8), queue manager
bounce(8), delivery status reports
newaliases(1), create/update alias database
postalias(1), create/update alias database
aliases(5), format of alias database
postconf(5), configuration parameters
master(5), generic daemon options
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The <b>Delivered-To:</b> message header appears in the <b>qmail</b> system by Daniel Bernstein.</p>
<p>The <i>maildir</i> structure appears in the <b>qmail</b> system by Daniel Bernstein.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA
Wietse Venema
porcupine.org</pre>
