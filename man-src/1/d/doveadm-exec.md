---

title: "doveadm-exec(1)"
name: "doveadm-exec"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-exec/"
description: "doveadm-exec – Easily execute commands from Dovecot's libexec directory."
---

<p><b>doveadm-exec</b> - Easily execute commands from Dovecot's libexec directory.</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] exec binary
    [binary arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows administrators and local users to simply execute commands from within <i>/usr/libexec/dovecot</i>. So for example a logged in system user could start a pre-authenticated imap session, using the command: <b>doveadm exec imap</b>. An administrator would use the command <b>doveadm exec imap -u</b> <i>username</i>.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>ARGUMENTS</h2>
<p><i>binary</i></p> <p>the name of an executable located in <i>/usr/libexec/dovecot</i>.</p> 

<p><i>binary arguments</i></p> <p>options and arguments, which will be passed through to the <i>binary</i>.</p> 
 <h2>EXAMPLE</h2>
<p>This example demonstrates how to deliver a message from a file to a user's mailbox.</p>
 <pre>doveadm exec dovecot-lda -d user@example.net -f admin@example.net &lt; ~/stuff/welcome.msg</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p>
<p>SEE ALSO</p>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
