---

title: "postlog(1)"
name: "postlog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postlog/"
description: "postlog – Postfix-compatible logging utility"
---

<p>postlog – Postfix-compatible logging utility</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postlog [-iv] [-c config_dir] [-p priority] [-t tag] [text...]</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) command implements a Postfix-compatible logging interface for use in, for example, shell scripts.</p>
<p>By default, <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) logs the <i>text</i> given on the command line as one record. If no <i>text</i> is specified on the command line, <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) reads from standard input and logs each input line as one record.</p>
<p>Logging is sent to <b>syslogd</b>(8) or <b>postlogd</b>(8), and to the standard error stream (with Postfix &lt; 3.8, <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) writes to the standard error stream only if that stream is connected to a terminal).</p>
<p>The following options are implemented:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory. See also the MAIL_CONFIG environment setting below.</dd> 
<dt><b>-i</b> (obsolete)</dt> 
<dd>Include the process ID in the logging tag. This flag is ignored as of Postfix 3.4, where the PID is always included.</dd> 
<dt><b>-p </b><i>priority</i> (default: <b>info</b>)</dt> 
<dd>Specifies the logging severity: <b>info</b>, <b>warn</b>, <b>error</b>, <b>fatal</b>, or <b>panic</b>. With Postfix 3.1 and later, the program will pause for 1 second after reporting a <b>fatal</b> or <b>panic</b> condition, just like other Postfix programs.</dd> 
<dt><b>-t </b><i>tag</i></dt> 
<dd>Specifies the logging tag, that is, the identifying name that appears at the beginning of each logging record. A default tag is used when none is specified.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) command is designed to run with set-groupid privileges, so that it can connect to the <b>postlogd</b>(8) daemon process (Postfix 3.7 and later; earlier implementations of this command must not have set-groupid or set-userid permissions).</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt>MAIL_CONFIG</dt> 
<dd>Directory with the <b>main.cf</b> file. In order to avoid exploitation of set-group ID privileges, a non-default directory is allowed only if:</dd>
</dl> <ul> <li>The name is listed in the default <b>main.cf</b> file with the <b>alternate_config_directories</b> or <b>multi_instance_directories</b> configuration parameter.</li> <li>The command is invoked by the super-user.</li>
</ul> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix 3.4 and later:</p>
<dl> 
<dt><b>maillog_file (empty)</b></dt> 
<dd>The name of an optional logfile that is written by the Postfix <b>postlogd</b>(8) service.</dd> 
<dt><b>postlog_service_name (postlog)</b></dt> 
<dd>The name of the <b>postlogd</b>(8) service entry in master.cf.</dd>
</dl>
<p>Available in Postfix 3.9 and later:</p>
<dl> 
<dt><b>maillog_file_permissions (0600)</b></dt> 
<dd>The file access permissions that will be set when the file $maillog_file is created for the first time, or when the file is created after an existing file is rotated.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1) command was introduced with Postfix version 3.4.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
