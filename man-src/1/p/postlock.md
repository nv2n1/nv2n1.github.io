---

title: "postlock(1)"
name: "postlock"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postlock/"
description: "postlock – lock mail folder and execute command"
---

<p>postlock – lock mail folder and execute command</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postlock [-c config_dir] [-l lock_style] [-v] file command...</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postlock/">postlock</a></b>(1) command locks <i>file</i> for exclusive access, and executes <i>command</i>. The locking method is compatible with the Postfix UNIX-style local delivery agent.</p>
<p>Options:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>Read the <b>main.cf</b> configuration file in the named directory instead of the default configuration directory.</dd> 
<dt><b>-l </b><i>lock_style</i></dt> 
<dd>Override the locking method specified via the <b>mailbox_delivery_lock</b> configuration parameter (see below).</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd>
</dl>
<p>Arguments:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A mailbox file. The user should have read/write permission.</dd> 
<dt><i>command...</i></dt> 
<dd>The command to execute while <i>file</i> is locked for exclusive access. The command is executed directly, i.e. without interpretation by a shell command interpreter.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>The result status is 75 (EX_TEMPFAIL) when <b><a href="/docs/linux/man/1-postlock/">postlock</a></b>(1) could not perform the requested operation. Otherwise, the exit status is the exit status from the command.</p> <h2>BUGS</h2><p>With remote file systems, the ability to acquire a lock does not necessarily eliminate access conflicts. Avoid file access by processes running on different machines.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd> 
<dt><b>MAIL_VERBOSE</b></dt> 
<dd>Enable verbose logging for debugging purposes.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>LOCKING CONTROLS</h2>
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
<dt><b>fork_attempts (5)</b></dt> 
<dd>The maximal number of attempts to fork() a child process.</dd> 
<dt><b>fork_delay (1s)</b></dt> 
<dd>The delay between attempts to fork() a child process.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters</pre> <h2>LICENSE</h2>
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
