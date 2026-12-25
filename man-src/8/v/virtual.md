---
title: "virtual(8)"
name: "virtual"
section: "8"
letter: "v"
url: "/docs/linux/man/8-virtual/"
description: "virtual – Postfix virtual domain mail delivery agent"
---

<p>virtual – Postfix virtual domain mail delivery agent</p> <h2>SYNOPSIS</h2>
<pre><code>virtual [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent is designed for virtual mail hosting services. Originally based on the Postfix <b><a href="/docs/linux/man/8-local/">local</a></b>(8) delivery agent, this agent looks up recipients with map lookups of their full recipient address, instead of using hard-coded unix password file lookups of the address local part only.</p>
<p>This delivery agent only delivers mail. Other features such as mail forwarding, out-of-office notifications, etc., must be configured via virtual_alias maps or via similar lookup mechanisms.</p> <h2>MAILBOX LOCATION</h2>
<pre></pre>
<p>The mailbox location is controlled by the <b>virtual_mailbox_base</b> and <b>virtual_mailbox_maps</b> configuration parameters (see below). The <b>virtual_mailbox_maps</b> table is indexed by the recipient address as described under TABLE SEARCH ORDER below.</p>
<p>The mailbox pathname is constructed as follows:</p>

<pre>  <b>$virtual_mailbox_base/$virtual_mailbox_maps(</b><i>recipient</i><b>)</b></pre>
<p>where <i>recipient</i> is the full recipient address.</p> <h2>UNIX MAILBOX FORMAT</h2>
<pre></pre>
<p>When the mailbox location does not end in <b>/</b>, the message is delivered in UNIX mailbox format. This format stores multiple messages in one textfile.</p>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent prepends a &quot;<b>From </b><i>sender</i> <i>time_stamp</i>&quot; envelope header to each message, prepends a <b>Delivered-To:</b> message header with the envelope recipient address, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, prepends a <b>Return-Path:</b> message header with the envelope sender address, prepends a <b>&gt;</b> character to lines beginning with &quot;<b>From </b>&quot;, and appends an empty line.</p>
<p>The mailbox is locked for exclusive access while delivery is in progress. In case of problems, an attempt is made to truncate the mailbox to its original length.</p> <h2>QMAIL MAILDIR FORMAT</h2>
<pre></pre>
<p>When the mailbox location ends in <b>/</b>, the message is delivered in qmail <b>maildir</b> format. This format stores one message per file.</p>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent prepends a <b>Delivered-To:</b> message header with the final envelope recipient address, prepends an <b>X-Original-To:</b> header with the recipient address as given to Postfix, and prepends a <b>Return-Path:</b> message header with the envelope sender address.</p>
<p>By definition, <b>maildir</b> format does not require application-level file locking during mail delivery or retrieval.</p> <h2>MAILBOX OWNERSHIP</h2>
<pre></pre>
<p>Mailbox ownership is controlled by the <b>virtual_uid_maps</b> and <b>virtual_gid_maps</b> lookup tables, which are indexed with the full recipient address. Each table provides a string with the numerical user and group ID, respectively.</p>
<p>The <b>virtual_minimum_uid</b> parameter imposes a lower bound on numerical user ID values that may be specified in any <b>virtual_uid_maps</b>.</p> <h2>CASE FOLDING</h2>
<pre></pre>
<p>All delivery decisions are made using the full recipient address, folded to lower case. See also the next section for a few exceptions with optional address extensions.</p> <h2>TABLE SEARCH ORDER</h2>
<pre></pre>
<p>Normally, a lookup table is specified as a text file that serves as input to the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command. The result, an indexed file in <b>dbm</b> or <b>db</b> format, is used for fast searching by the mail system.</p>
<p>The search order is as follows. The search stops upon the first successful lookup.</p>
<ul> <li>When the recipient has an optional address extension the <i>user+extension@domain.tld</i> address is looked up first. <p>With Postfix versions before 2.1, the optional address extension is always ignored.</p> </li> <li>The <i>user@domain.tld</i> address, without address extension, is looked up next.</li> <li>Finally, the recipient <i>@domain</i> is looked up.</li>
</ul>
<p>When the table is provided via other means such as NIS, LDAP or SQL, the same lookups are done as for ordinary indexed files.</p>
<p>Alternatively, a table can be provided as a regular-expression map where patterns are given as regular expressions. In that case, only the full recipient address is given to the regular-expression map.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent is not security sensitive, provided that the lookup tables with recipient user/group ID information are adequately protected. This program is not designed to run chrooted.</p>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent disallows regular expression substitution of $1 etc. in regular expression lookup tables, because that would open a security hole.</p>
<p>The <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent will silently ignore requests to use the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server. Instead it will open the table directly. Before Postfix version 2.2, the virtual delivery agent will terminate with a fatal error.</p> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)</pre> <h2>DIAGNOSTICS</h2><p>Mail bounces when the recipient has no mailbox or when the recipient is over disk quota. In all other problem cases, mail for an existing recipient is deferred and a warning is logged.</p>
<p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8). Corrupted message files are marked so that the queue manager can move them to the <b>corrupt</b> queue afterwards.</p>
<p>Depending on the setting of the <b>notify_classes</b> parameter, the postmaster is notified of bounces and of other trouble.</p> <h2>BUGS</h2><p>This delivery agent supports address extensions in email addresses and in lookup table keys, but does not propagate address extension information to the result of table lookup.</p>
<p>Postfix should have lookup tables that can return multiple result attributes. In order to avoid the inconvenience of maintaining three tables, use an LDAP or MYSQL database.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>MAILBOX DELIVERY CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>virtual_mailbox_base (empty)</b></dt> 
<dd>A prefix that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent prepends to all pathname results from $virtual_mailbox_maps table lookups.</dd> 
<dt><b>virtual_mailbox_maps (empty)</b></dt> 
<dd>Optional lookup tables with all valid addresses in the domains that match $virtual_mailbox_domains.</dd> 
<dt><b>virtual_minimum_uid (100)</b></dt> 
<dd>The minimum user ID value that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent accepts as a result from $virtual_uid_maps table lookup.</dd> 
<dt><b>virtual_uid_maps (empty)</b></dt> 
<dd>Lookup tables with the per-recipient user ID that the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent uses while writing to the recipient's mailbox.</dd> 
<dt><b>virtual_gid_maps (empty)</b></dt> 
<dd>Lookup tables with the per-recipient group ID for <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox delivery.</dd>
</dl>
<p>Available in Postfix version 2.0 and later:</p>
<dl> 
<dt><b>virtual_mailbox_domains ($virtual_mailbox_maps)</b></dt> 
<dd>Postfix is the final destination for the specified list of domains; mail is delivered via the $virtual_transport mail delivery transport.</dd> 
<dt><b>virtual_transport (virtual)</b></dt> 
<dd>The default mail delivery transport and next-hop destination for final delivery to domains listed with $virtual_mailbox_domains.</dd>
</dl>
<p>Available in Postfix version 2.5.3 and later:</p>
<dl> 
<dt><b>strict_mailbox_ownership (yes)</b></dt> 
<dd>Defer delivery when a mailbox file is not owned by its recipient.</dd>
</dl> <h2>LOCKING CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>virtual_mailbox_lock (see 'postconf -d' output)</b></dt> 
<dd>How to lock a UNIX-style <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox before attempting delivery.</dd> 
<dt><b>deliver_lock_attempts (20)</b></dt> 
<dd>The maximal number of attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>deliver_lock_delay (1s)</b></dt> 
<dd>The time between attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>stale_lock_time (500s)</b></dt> 
<dd>The time after which a stale exclusive mailbox lockfile is removed.</dd>
</dl> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>virtual_mailbox_limit (51200000)</b></dt> 
<dd>The maximal size in bytes of an individual <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) mailbox or maildir file, or zero (no limit).</dd>
</dl>
<p>Implemented in the <a href="/docs/linux/man/8-qmgr/">qmgr</a>(8) daemon:</p>
<dl> 
<dt><b>virtual_destination_concurrency_limit ($default_destination_concurrency_limit)</b></dt> 
<dd>The maximal number of parallel deliveries to the same destination via the virtual message delivery transport.</dd> 
<dt><b>virtual_destination_recipient_limit ($default_destination_recipient_limit)</b></dt> 
<dd>The maximal number of recipients per message for the virtual message delivery transport.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>delay_logging_resolution_limit (2)</b></dt> 
<dd>The maximal number of digits after the decimal point when logging delay values.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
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
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix version 3.0 and later:</p>
<dl> 
<dt><b>virtual_delivery_status_filter ($default_delivery_status_filter)</b></dt> 
<dd>Optional filter for the <b><a href="/docs/linux/man/8-virtual/">virtual</a></b>(8) delivery agent to change the delivery status code or explanatory text of successful or unsuccessful deliveries.</dd>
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
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README_FILES</h2>
<pre>Use &quot;<b>postconf readme_directory</b>&quot; or
&quot;<b>postconf html_directory</b>&quot; to locate this information.
VIRTUAL_README, domain hosting howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This delivery agent was originally based on the Postfix local delivery agent. Modifications mainly consisted of removing code that either was not applicable or that was not safe in this context: aliases, ~user/.forward files, delivery to &quot;|command&quot; or to /file/name.</p>
<p>The <b>Delivered-To:</b> message header appears in the <b>qmail</b> system by Daniel Bernstein.</p>
<p>The <b>maildir</b> structure appears in the <b>qmail</b> system by Daniel Bernstein.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA
Andrew McNamara
andrewm@connect.com.au
connect.com.au Pty. Ltd.
Level 3, 213 Miller St
North Sydney 2060, NSW, Australia</pre>
