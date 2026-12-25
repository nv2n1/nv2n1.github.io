---

title: "doveadm-log(1)"
name: "doveadm-log"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-log/"
description: "doveadm-log – Locate, test or reopen Dovecot's log files"
---

<p><b>doveadm-log</b> - Locate, test or reopen Dovecot's log files</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] log errors [-s min_timestamp]</p><p>doveadm [GLOBAL OPTIONS] log find [directory]</p><p>doveadm [GLOBAL OPTIONS] log reopen</p><p>doveadm [GLOBAL OPTIONS] log test</p><h2>DESCRIPTION</h2>
<p>The <b>doveadm log</b> <i>commands</i> are used to locate and reopen the log files of <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1). It's also possible to test the configured targets of the <i>log_path</i> settings.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>COMMANDS</h2> <h3>log errors</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] log errors [<b>-s</b> <i>min_timestamp</i>]</p>
<p>The <b>log errors</b> command is used to show the last - up to 1,000 - errors and warnings. If no output is generated, no errors have occurred since the last start.</p>
<p><b>-s</b> <i>min_timestamp</i></p> <p>An integer value, representing seconds since the epoch - also known as Unix timestamp. When a min_timestamp was given, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will only show errors occurred since that point in time.</p> 
 <h3>log find</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] log find [<i>directory</i>]</p>
<p>The <b>log find</b> command is used to show the location of the log files, to which <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1) logs its messages through <b>syslogd</b> (8) and <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) could not find any log files, you can specify the <i>directory</i> where your syslogd writes its log files.</p> <h3>log reopen</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] log reopen</p>
<p>This command causes <b>doveadm</b> to send a SIGUSR1 signal to master process, which causes it to reopen all log files configured in the <i>log_path</i>, <i>info_log_path</i> and <i>debug_log_path</i> settings. These settings are configured in <i>/etc/dovecot/conf.d/10-logging.conf</i>.</p>
<p>The master process also signals the log process to do the same. This is mainly useful after manually rotating the log files.</p> <h3>log test</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] log test</p>
<p>This command causes <b>doveadm</b> to write the message &quot;This is Dovecot's <i>priority</i> log (<i>timestamp</i>)&quot; to the configured log files. The used priorities are: <b>debug</b>, <b>info</b>, <b>warning</b>, <b>error</b> and <b>fatal</b>.</p> <h2>EXAMPLE</h2>
<p>This example shows how to locate the log files used by <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1):</p>
 <pre>doveadm log find</pre>  <pre>Looking for log files from /var/log
Debug: /var/log/dovecot.debug
Info: /var/log/mail.log
Warning: /var/log/mail.log
Error: /var/log/mail.log
Fatal: /var/log/mail.log</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
