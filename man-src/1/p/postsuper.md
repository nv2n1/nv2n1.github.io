---

title: "postsuper(1)"
name: "postsuper"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postsuper/"
description: "postsuper – Postfix superintendent"
---

<p>postsuper – Postfix superintendent</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postsuper [-psSv] [-c config_dir] [-d queue_id] [-e queue_id] [-f queue_id] [-h queue_id] [-H queue_id] [-r queue_id] [directory ...]</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) command does maintenance jobs on the Postfix queue. Use of the command is restricted to the superuser. See the <b><a href="/docs/linux/man/1-postqueue/">postqueue</a></b>(1) command for unprivileged queue operations such as listing or flushing the mail queue.</p>
<p>By default, <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) performs the operations requested with the <b>-s</b> and <b>-p</b> command-line options on all Postfix queue directories - this includes the <b>incoming</b>, <b>active</b>, <b>deferred</b>, and <b>hold</b> directories with message files and the <b>bounce</b>, <b>defer</b>, <b>trace</b> and <b>flush</b> directories with log files.</p>
<p>Options:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory. See also the MAIL_CONFIG environment setting below.</dd> 
<dt><b>-d </b><i>queue_id</i></dt> 
<dd>Delete one message with the named queue ID from the named mail queue(s) (default: <b>hold</b>, <b>incoming</b>, <b>active</b> and <b>deferred</b>). <p>To delete multiple files, specify the <b>-d</b> option multiple times, or specify a <i>queue_id</i> of <b>-</b> to read queue IDs from standard input. For example, to delete all mail with exactly one recipient <b>user@example.com</b>:</p>  <pre>postqueue -j | jq -r '
    # See JSON OBJECT FORMAT section in the postqueue(1) manpage
    select(.recipients[0].address == &quot;user@example.com&quot;)
    | select(.recipients[1].address == null)
    | .queue_id
 ' | postsuper -d -</pre> <p>(note the &quot;jq -r&quot; option), or the historical form:</p>  <pre>mailq | tail -n +2 | grep -v '^ *(' | awk  'BEGIN { RS = &quot;&quot; }
    # $7=sender, $8=recipient1, $9=recipient2
    { if ($8 == &quot;user@example.com&quot; &amp;&amp; $9 == &quot;&quot;)
          print $1 }
 ' | tr -d '*!' | postsuper -d -</pre> <p>Specify &quot;<b>-d ALL</b>&quot; to remove all messages; for example, specify &quot;<b>-d ALL deferred</b>&quot; to delete all mail in the <b>deferred</b> queue. As a safety measure, the word <b>ALL</b> must be specified in upper case.</p> <p>Warning: Postfix queue IDs are reused (always with Postfix &lt;= 2.8; and with Postfix &gt;= 2.9 when enable_long_queue_ids=no). There is a very small possibility that postsuper deletes the wrong message file when it is executed while the Postfix mail system is delivering mail.</p> <p>The scenario is as follows:</p> </dd>
</dl> <dl> 
<dt>1)</dt> 
<dd>The Postfix queue manager deletes the message that <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) is asked to delete, because Postfix is finished with the message (it is delivered, or it is returned to the sender).</dd> 
<dt>2)</dt> 
<dd>New mail arrives, and the new message is given the same queue ID as the message that <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) is supposed to delete. The probability for reusing a deleted queue ID is about 1 in 2**15 (the number of different microsecond values that the system clock can distinguish within a second).</dd> 
<dt>3)</dt> 
<dd><b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) deletes the new message, instead of the old message that it should have deleted.</dd>
</dl> <dl> 
<dt><b>-e </b><i>queue_id</i></dt> 
 
<dt><b>-f </b><i>queue_id</i></dt> 
<dd>Request forced expiration for one message with the named queue ID in the named mail queue(s) (default: <b>hold</b>, <b>incoming</b>, <b>active</b> and <b>deferred</b>).</dd>
</dl> <ul> <li>The message will be returned to the sender when the queue manager attempts to deliver that message (note that Postfix will never deliver messages in the <b>hold</b> queue).</li> <li>The <b>-e</b> and <b>-f</b> options both request forced expiration. The difference is that <b>-f</b> will also release a message if it is in the <b>hold</b> queue. With <b>-e</b>, such a message would not be returned to the sender until it is released with <b>-f</b> or <b>-H</b>.</li> <li>When a deferred message is force-expired, the return message will state the reason for the delay. Otherwise, the reason will be &quot;message is administratively expired&quot;.</li>
</ul> <dl> 
 
<dd>To expire multiple files, specify the <b>-e</b> or <b>-f</b> option multiple times, or specify a <i>queue_id</i> of <b>-</b> to read queue IDs from standard input (see the <b>-d</b> option above for an example, but be sure to replace <b>-d</b> in the example). <p>Specify &quot;<b>-e ALL</b>&quot; or &quot;<b>-f ALL</b>&quot; to expire all messages; for example, specify &quot;<b>-e ALL deferred</b>&quot; to expire all mail in the <b>deferred</b> queue. As a safety measure, the word <b>ALL</b> must be specified in upper case.</p> <p>These features are available in Postfix 3.5 and later.</p> </dd> 
<dt><b>-h </b><i>queue_id</i></dt> 
<dd>Put mail &quot;on hold&quot; so that no attempt is made to deliver it. Move one message with the named queue ID from the named mail queue(s) (default: <b>incoming</b>, <b>active</b> and <b>deferred</b>) to the <b>hold</b> queue. <p>To hold multiple files, specify the <b>-h</b> option multiple times, or specify a <i>queue_id</i> of <b>-</b> to read queue IDs from standard input.</p> <p>Specify &quot;<b>-h ALL</b>&quot; to hold all messages; for example, specify &quot;<b>-h ALL deferred</b>&quot; to hold all mail in the <b>deferred</b> queue. As a safety measure, the word <b>ALL</b> must be specified in upper case.</p> <p>Note: while mail is &quot;on hold&quot; it will not expire when its time in the queue exceeds the <b>maximal_queue_lifetime</b> or <b>bounce_queue_lifetime</b> setting. It becomes subject to expiration after it is released from &quot;hold&quot;.</p> <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>-H </b><i>queue_id</i></dt> 
<dd>Release mail that was put &quot;on hold&quot;. Move one message with the named queue ID from the named mail queue(s) (default: <b>hold</b>) to the <b>deferred</b> queue. <p>To release multiple files, specify the <b>-H</b> option multiple times, or specify a <i>queue_id</i> of <b>-</b> to read queue IDs from standard input.</p> <p>Note: specify &quot;<b>postsuper -r</b>&quot; to release mail that was kept on hold for a significant fraction of <b>$maximal_queue_lifetime</b> or <b>$bounce_queue_lifetime</b>, or longer.</p> <p>Specify &quot;<b>-H ALL</b>&quot; to release all mail that is &quot;on hold&quot;. As a safety measure, the word <b>ALL</b> must be specified in upper case.</p> <p>This feature is available in Postfix 2.0 and later.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Purge old temporary files that are left over after system or software crashes. The <b>-p</b>, <b>-s</b>, and <b>-S</b> operations are done before other operations.</dd> 
<dt><b>-r </b><i>queue_id</i></dt> 
<dd>Requeue the message with the named queue ID from the named mail queue(s) (default: <b>hold</b>, <b>incoming</b>, <b>active</b> and <b>deferred</b>). <p>To requeue multiple files, specify the <b>-r</b> option multiple times, or specify a <i>queue_id</i> of <b>-</b> to read queue IDs from standard input.</p> <p>Specify &quot;<b>-r ALL</b>&quot; to requeue all messages. As a safety measure, the word <b>ALL</b> must be specified in upper case.</p> <p>A requeued message is moved to the <b>maildrop</b> queue, from where it is copied by the <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) and <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemons to a new queue file. In many respects its handling differs from that of a new local submission.</p> </dd>
</dl> <ul> <li>The message is not subjected to the smtpd_milters or non_smtpd_milters settings. When mail has passed through an external content filter, this would produce incorrect results with Milter applications that depend on original SMTP connection state information.</li> <li>The message is subjected again to mail address rewriting and substitution. This is useful when rewriting rules or virtual mappings have changed. <p>The address rewriting context (local or remote) is the same as when the message was received.</p> </li> <li>The message is subjected to the same content_filter settings (if any) as used for new local mail submissions. This is useful when content_filter settings have changed.</li>
</ul> <dl> 
 
<dd>Warning: Postfix queue IDs are reused (always with Postfix &lt;= 2.8; and with Postfix &gt;= 2.9 when enable_long_queue_ids=no). There is a very small possibility that <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) requeues the wrong message file when it is executed while the Postfix mail system is running, but no harm should be done. <p>This feature is available in Postfix 1.1 and later.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Structure check and structure repair. This should be done once before Postfix startup. The <b>-p</b>, <b>-s</b>, and <b>-S</b> operations are done before other operations.</dd>
</dl> <ul> <li>Rename files whose name does not match the message file inode number. This operation is necessary after restoring a mail queue from a different machine or from backup, when queue files were created with Postfix &lt;= 2.8 or with &quot;enable_long_queue_ids = no&quot;.</li> <li>Move queue files that are in the wrong place in the file system hierarchy and remove subdirectories that are no longer needed. File position rearrangements are necessary after a change in the <b>hash_queue_names</b> and/or <b>hash_queue_depth</b> configuration parameters.</li> <li>Rename queue files created with &quot;enable_long_queue_ids = yes&quot; to short names, for migration to Postfix &lt;= 2.8. The procedure is as follows:  <pre># postfix stop
# postconf enable_long_queue_ids=no
# postsuper</pre> <p>Run <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) repeatedly until it stops reporting file name changes.</p> </li>
</ul> <dl> 
<dt><b>-S</b></dt> 
<dd>A redundant version of <b>-s</b> that requires that long file names also match the message file inode number. This option exists for testing purposes, and is available with Postfix 2.9 and later. The <b>-p</b>, <b>-s</b>, and <b>-S</b> operations are done before other operations.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are reported to the standard error stream and to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p>
<p><b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1) reports the number of messages deleted with <b>-d</b>, the number of messages expired with <b>-e</b>, the number of messages expired or released with <b>-f</b>, the number of messages held or released with <b>-h</b> or <b>-H</b>, the number of messages requeued with <b>-r</b>, and the number of messages whose queue file name was fixed with <b>-s</b>. The report is written to the standard error stream and to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt>MAIL_CONFIG</dt> 
<dd>Directory with the <b>main.cf</b> file.</dd>
</dl> <h2>BUGS</h2><p>Mail that is not sanitized by Postfix (i.e. mail in the <b>maildrop</b> queue) cannot be placed &quot;on hold&quot;.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>hash_queue_depth (1)</b></dt> 
<dd>The number of subdirectory levels for queue directories listed with the hash_queue_names parameter.</dd> 
<dt><b>hash_queue_names (deferred, defer)</b></dt> 
<dd>The names of queue directories that are split across multiple subdirectory levels.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix version 2.9 and later:</p>
<dl> 
<dt><b>enable_long_queue_ids (no)</b></dt> 
<dd>Enable long, non-repeating, queue IDs (queue file names).</dd>
</dl> <h2>SEE ALSO</h2>
<pre>sendmail(1), Sendmail-compatible user interface
postqueue(1), unprivileged queue operations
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
