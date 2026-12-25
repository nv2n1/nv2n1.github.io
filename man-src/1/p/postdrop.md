---

title: "postdrop(1)"
name: "postdrop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postdrop/"
description: "postdrop – Postfix mail posting utility"
---

<p>postdrop – Postfix mail posting utility</p> <h2>SYNOPSIS</h2>
<pre><code>postdrop [-rv] [-c config_dir]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1) command creates a file in the <b>maildrop</b> directory and copies its standard input to the file.</p>
<p>Options:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory. See also the MAIL_CONFIG environment setting below.</dd> 
<dt><b>-r</b></dt> 
<dd>Use a Postfix-internal protocol for reading the message from standard input, and for reporting status information on standard output. This is currently the only supported method.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose. As of Postfix 2.3, this option is available for the super-user only.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The command is designed to run with set-group ID privileges, so that it can write to the <b>maildrop</b> queue directory and so that it can connect to Postfix daemon processes.</p> <h2>DIAGNOSTICS</h2><p>Fatal errors: malformed input, I/O error, out of memory. Problems are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8) and to the standard error stream. When the input is incomplete, or when the process receives a HUP, INT, QUIT or TERM signal, the queue file is deleted.</p> <h2>ENVIRONMENT</h2>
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
<dt><b>authorized_submit_users (static:anyone)</b></dt> 
<dd>List of users who are authorized to submit mail with the <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command (and with the privileged <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1) helper command).</dd>
</dl>
<p>Available in Postfix version 3.6 and later:</p>
<dl> 
<dt><b>local_login_sender_maps (static:*)</b></dt> 
<dd>A list of lookup tables that are searched by the UNIX login name, and that return a list of allowed envelope sender patterns separated by space or comma.</dd> 
<dt><b>empty_address_local_login_sender_maps_lookup_key (&lt;&gt;)</b></dt> 
<dd>The lookup key to be used in local_login_sender_maps tables, instead of the null sender address.</dd> 
<dt><b>recipient_delimiter (empty)</b></dt> 
<dd>The set of characters that can separate an email address localpart, user name, or a .forward file name from its extension.</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix/maildrop, maildrop queue</pre> <h2>SEE ALSO</h2>
<pre>sendmail(1), compatibility interface
postconf(5), configuration parameters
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
