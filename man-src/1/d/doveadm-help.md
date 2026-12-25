---

title: "doveadm-help(1)"
name: "doveadm-help"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-help/"
description: "doveadm-help – Show information about doveadm commands"
---

<p><b>doveadm-help</b> - Show information about doveadm commands</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] help
    [command]</code></pre><h2>DESCRIPTION</h2>
<p>With no <i>command</i> argument given, <b>doveadm help</b> will print:</p> <ul> <li>the synopsis for the most of the <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) commands,</li> <li>groups of commands, e.g. <b>log</b> or <b>mailbox</b>.</li>
</ul> 
<p>When the name of a <i>command</i> (or a group) was given, it will show the man page for that command.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
