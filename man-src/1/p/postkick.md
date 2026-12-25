---

title: "postkick(1)"
name: "postkick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postkick/"
description: "postkick – kick a Postfix service"
---

<p>postkick – kick a Postfix service</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>postkick [-c config_dir] [-v] class service request</p><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/1-postkick/">postkick</a></b>(1) command sends <i>request</i> to the specified <i>service</i> over a local transport channel. This command makes Postfix private IPC accessible for use in, for example, shell scripts.</p>
<p>Options:</p>
<dl> 
<dt><b>-c</b> <i>config_dir</i></dt> 
<dd>Read the <b>main.cf</b> configuration file in the named directory instead of the default configuration directory.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd>
</dl>
<p>Arguments:</p>
<dl> 
<dt><i>class</i></dt> 
<dd>Name of a class of local transport channel endpoints, either <b>public</b> (accessible by any local user) or <b>private</b> (administrative access only).</dd> 
<dt><i>service</i></dt> 
<dd>The name of a local transport endpoint within the named class.</dd> 
<dt><i>request</i></dt> 
<dd>A string. The list of valid requests is service-specific.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to the standard error stream.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd> 
<dt><b>MAIL_VERBOSE</b></dt> 
<dd>Enable verbose logging for debugging purposes.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program. The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>application_event_drain_time (100s)</b></dt> 
<dd>How long the <b><a href="/docs/linux/man/1-postkick/">postkick</a></b>(1) command waits for a request to enter the Postfix daemon process input buffer before giving up.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix/private, private class endpoints
/var/spool/postfix/public, public class endpoints</pre> <h2>SEE ALSO</h2>
<pre>qmgr(8), queue manager trigger protocol
pickup(8), local pickup daemon
postconf(5), configuration parameters</pre> <h2>LICENSE</h2>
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
