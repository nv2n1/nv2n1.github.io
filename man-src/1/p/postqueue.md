---

title: "postqueue(1)"
name: "postqueue"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postqueue/"
description: "postqueue – Postfix queue control"
---

<p>postqueue – Postfix queue control</p> <h2>SYNOPSIS</h2>
<pre><code>To flush the mail queue:
postqueue [-v] [-c config_dir] -f
postqueue [-v] [-c config_dir] -i queue_id
postqueue [-v] [-c config_dir] -s site
To list the mail queue:
postqueue [-v] [-c config_dir] -j
postqueue [-v] [-c config_dir] -p</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postqueue/">postqueue</a></b>(1) command implements the Postfix user interface for queue management. It implements operations that are traditionally available via the <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command. See the <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) command for queue operations that require super-user privileges such as deleting a message from the queue or changing the status of a message.</p>
<p>The following options are recognized:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory. See also the MAIL_CONFIG environment setting below.</dd> 
<dt><b>-f</b></dt> 
<dd>Flush the queue: attempt to deliver all queued mail. <p>This option implements the traditional &quot;<b>sendmail -q</b>&quot; command, by contacting the Postfix <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) daemon.</p> <p>Warning: flushing undeliverable mail frequently will result in poor delivery performance of all other mail.</p> </dd> 
<dt><b>-i </b><i>queue_id</i></dt> 
<dd>Schedule immediate delivery of deferred mail with the specified queue ID. <p>This option implements the traditional <b>sendmail -qI</b> command, by contacting the <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) server.</p> <p>This feature is available with Postfix version 2.4 and later.</p> </dd> 
<dt><b>-j</b></dt> 
<dd>Produce a queue listing in JSON LINES format, based on output from the <a href="/docs/linux/man/8-showq/">showq</a>(8) daemon. See &quot;<b>JSON OBJECT</b> <b>FORMAT</b>&quot; below for details. <p>This feature is available in Postfix 3.1 and later.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Produce a traditional sendmail-style queue listing. This option implements the traditional <b>mailq</b> command, by contacting the Postfix <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) daemon. <p>Each queue entry shows the queue file ID, message size, arrival time, sender, and the recipients that still need to be delivered. If mail could not be delivered upon the last attempt, the reason for failure is shown. With Postfix &gt;= 3.11, the output may also show bounced recipients that are pending the creation of a non-delivery status notification message that will be returned to the sender.</p> <p>The queue ID string is followed by an optional status character:</p> </dd>
</dl> <dl> 
<dt><b>*</b></dt> 
<dd>The message is in the <b>active</b> queue, i.e. the message is selected for delivery.</dd> 
<dt><b>!</b></dt> 
<dd>The message is in the <b>hold</b> queue, i.e. no further delivery attempt will be made until the mail is taken off hold.</dd> 
<dt><b>#</b></dt> 
<dd>The message is forced to expire. See the <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) options <b>-e</b> or <b>-f</b>. <p>This feature is available in Postfix 3.5 and later.</p> </dd>
</dl> <dl> 
<dt><b>-s </b><i>site</i></dt> 
<dd>Schedule immediate delivery of all mail that is queued for the named <i>site</i>. A numerical site must be specified as a valid RFC 5321 address literal enclosed in [], just like in email addresses. The site must be eligible for the &quot;fast flush&quot; service. See <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) for more information about the &quot;fast flush&quot; service. <p>This option implements the traditional &quot;<b>sendmail -qR</b><i>site</i>&quot; command, by contacting the Postfix <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) daemon.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose. As of Postfix 2.3, this option is available for the super-user only.</dd>
</dl> <h2>JSON OBJECT FORMAT</h2>
<pre></pre>
<p>Each JSON object represents one queue file; it is emitted as a single text line followed by a newline character.</p>
<p>Object members have string values unless indicated otherwise. Programs should ignore object members that are not listed here; the list of members is expected to grow over time.</p>
<dl> 
<dt><b>queue_name</b></dt> 
<dd>The name of the queue where the message was found. Note that the contents of the mail queue may change while it is being listed; some messages may appear more than once, and some messages may be missed.</dd> 
<dt><b>queue_id</b></dt> 
<dd>The queue file name. The queue_id may be reused within a Postfix instance unless &quot;enable_long_queue_ids = true&quot; and time is monotonic. Even then, the queue_id is not expected to be unique between different Postfix instances. Management tools that require a unique name should combine the queue_id with the myhostname setting of the Postfix instance.</dd> 
<dt><b>arrival_time</b></dt> 
<dd>The number of seconds since the start of the UNIX epoch.</dd> 
<dt><b>message_size</b></dt> 
<dd>The number of bytes in the message header and body. This number does not include message envelope information. It is approximately equal to the number of bytes that would be transmitted via SMTP including the &lt;CR&gt;&lt;LF&gt; line endings.</dd> 
<dt><b>forced_expire</b> (Postfix &gt;= 3.5)</dt> 
<dd>The message is forced to expire (<b>true</b> or <b>false</b>). See the <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) options <b>-e</b> or <b>-f</b>.</dd> 
<dt><b>sender</b></dt> 
<dd>The envelope sender address.</dd> 
<dt><b>recipients</b></dt> 
<dd>An array containing zero or more objects with members:</dd>
</dl> <dl> 
<dt><b>address</b></dt> 
<dd>One recipient address.</dd> 
<dt><b>orig_address</b> (Postfix &gt;= 3.11)</dt> 
<dd>One original recipient address.</dd> 
<dt><b>delay_reason</b></dt> 
<dd>If present, the reason for delayed delivery. Delayed recipients may have no delay reason, for example, while delivery is in progress, or after the system was stopped before it could record the reason.</dd> 
<dt><b>bounce_reason</b> (Postfix &gt;= 3.11)</dt> 
<dd>If present, the reason why this recipient was bounced. The recipient is still pending the creation of a non-delivery status notification message that will be returned to the sender.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>This program is designed to run with set-group ID privileges, so that it can connect to Postfix daemon processes.</p> <h2>STANDARDS</h2>
<pre>RFC 7159 (JSON notation)</pre> <h2>DIAGNOSTICS</h2><p>Problems are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8), and to the standard error stream.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt>MAIL_CONFIG</dt> 
<dd>Directory with the <b>main.cf</b> file. In order to avoid exploitation of set-group ID privileges, a non-default directory is allowed only if:</dd>
</dl> <ul> <li>The name is listed in the default <b>main.cf</b> file with the <b>alternate_config_directories</b> or <b>multi_instance_directories</b> configuration parameter.</li> <li>The command is invoked by the super-user.</li>
</ul> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>alternate_config_directories (empty)</b></dt> 
<dd>A list of non-default Postfix configuration directories that may be specified with &quot;-c config_directory&quot; on the command line (in the case of <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1), with the &quot;-C&quot; option), or via the MAIL_CONFIG environment parameter.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>command_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of all postfix administrative commands.</dd> 
<dt><b>fast_flush_domains ($relay_domains)</b></dt> 
<dd>Optional list of destinations that are eligible for per-destination logfiles with mail that is queued to those destinations.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd> 
<dt><b>trigger_timeout (10s)</b></dt> 
<dd>The time limit for sending a trigger to a Postfix daemon (for example, the <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) or <b><a href="/docs/linux/man/8-qmgr/">qmgr</a></b>(8) daemon).</dd>
</dl>
<p>Available in Postfix version 2.2 and later:</p>
<dl> 
<dt><b>authorized_flush_users (static:anyone)</b></dt> 
<dd>List of users who are authorized to flush the queue.</dd> 
<dt><b>authorized_mailq_users (static:anyone)</b></dt> 
<dd>List of users who are authorized to view the queue.</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix, mail queue</pre> <h2>SEE ALSO</h2>
<pre>qmgr(8), queue manager
showq(8), list mail queue
flush(8), fast flush service
sendmail(1), Sendmail-compatible user interface
postsuper(1), privileged queue operations
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ETRN_README, Postfix ETRN howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The postqueue command was introduced with Postfix version 1.1.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
