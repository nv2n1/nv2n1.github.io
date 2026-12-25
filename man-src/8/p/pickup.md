---
title: "pickup(8)"
name: "pickup"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pickup/"
description: "pickup – Postfix local mail pickup"
---

<p>pickup – Postfix local mail pickup</p> <h2>SYNOPSIS</h2>
<pre><code>pickup [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon waits for hints that new mail has been dropped into the <b>maildrop</b> directory, and feeds it into the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon. Ill-formatted files are deleted without notifying the originator. This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p> <h2>STANDARDS</h2>
<pre></pre>
<p>None. The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon does not interact with the outside world.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon is moderately security sensitive. It runs with fixed low privilege and can run in a chrooted environment. However, the program reads files from potentially hostile users. The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon opens no files for writing, is careful about what files it opens for reading, and does not actually touch any data that is sent to its public service endpoint.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>The <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon copies mail from file to the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon. It could avoid message copying overhead by sending a file descriptor instead of file data, but then the already complex <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon would have to deal with unfiltered user data.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>As the <b><a href="/docs/linux/man/8-pickup/">pickup</a></b>(8) daemon is a relatively long-running process, up to an hour may pass before a <b>main.cf</b> change takes effect. Use the command &quot;<b>postfix reload</b>&quot; command to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>CONTENT INSPECTION CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>content_filter (empty)</b></dt> 
<dd>After the message is queued, send the entire message to the specified <i>transport:destination</i>.</dd> 
<dt><b>receive_override_options (empty)</b></dt> 
<dd>Enable or disable recipient validation, built-in content filtering, or address mapping.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>line_length_limit (2048)</b></dt> 
<dd>Upon input, long lines are chopped up into pieces of at most this length; upon delivery, long lines are reconstructed.</dd> 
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
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl>
<p>Available in Postfix 3.5 and later:</p>
<dl> 
<dt><b>info_log_address_format (external)</b></dt> 
<dd>The email address form that will be used in non-debug logging (info, warning, etc.).</dd>
</dl> <h2>SEE ALSO</h2>
<pre>cleanup(8), message canonicalization
sendmail(1), Sendmail-compatible interface
postdrop(1), mail posting agent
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
