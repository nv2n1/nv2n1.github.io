---

title: "doveadm-auth(1)"
name: "doveadm-auth"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-auth/"
description: "doveadm-auth – Flush/lookup/test authentication data"
---

<p><b>doveadm-auth</b> - Flush/lookup/test authentication data</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] auth command
    [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>doveadm auth</b> <i>COMMANDS</i> can be used to perform various authentication related actions.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>OPTIONS</h2>
<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h2>ARGUMENTS</h2>
<p><i>user</i></p> <p>The <i>user</i>'s login name. Depending on the configuration, the login name may be for example <b>jane</b> or <b></b><i>⟨john@example.com⟩</i><b></b>.</p> 

<p><i>password</i></p> <p>Optionally the user's password. <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will prompt for the password, if none was given.</p> 
 <h2>COMMANDS</h2> <h3>auth cache flush</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] auth cache flush [<b>-a</b> <i>master_socket_path</i>] [<i>user-mask</i> ...]</p>
<p>Flush the authentication cache. By default the cache is flushed for all the users (which can also be done by sending SIGHUP to the auth process). You can also flush the cache for one or more users by providing a user-mask matching their usernames.</p>
<p><b>-a</b> <i>master_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-master</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h3>auth lookup</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] auth lookup [<b>-a</b> <i>userdb_socket_path</i>] [<b>-x</b> <i>auth_info</i>] [<b>-f</b> <i>field</i>] <i>user</i> [...]</p>
<p>Similar to <a href="/docs/linux/man/1-doveadm-user/">doveadm-user</a>(1) command, except it performs a <i>passdb</i> lookup (without authentication) instead of a <i>userdb</i> lookup.</p>
<p><b>-a</b> <i>userdb_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-userdb</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-f</b> <i>field</i></p> <p>When this option and the name of a userdb field is given, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will show only the value of the specified field.</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h3>auth test</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] auth test [<b>-a</b> <i>auth_socket_path</i>] [<b>-A</b> <i>sasl_mech</i>] [<b>-x</b> <i>auth_info</i>] <i>user</i> [<i>password</i>]</p>
<p>Test authentication for the given user.</p>
<p><b>-a</b> <i>auth_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-client</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-A</b> <i>sasl_mech</i></p> <p>The SASL mechanism used for the authentication. By default PLAIN is used.</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h3>auth login</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] auth login [<b>-a</b> <i>auth_socket_path</i>] [<b>-m</b> <i>auth_master_socket_path</i>] [<b>-A</b> <i>sasl_mech</i>] [<b>-x</b> <i>auth_info</i>] <i>user</i> [<i>password</i>]</p>
<p>Test full login for the given user; i.e. performing both passdb lookup (authentication) and userdb lookup (login).</p>
<p><b>-a</b> <i>auth_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-client</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-m</b> <i>auth_master_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket for the master socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-master</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-A</b> <i>sasl_mech</i></p> <p>The SASL mechanism used for the authentication. By default PLAIN is used.</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h2>EXAMPLE</h2>
<p>This example demonstrates an imap authentication test for user john, assuming the user is connected from the host with the IP address 192.0.2.143.</p>
 <pre>doveadm auth test -x service=imap -x rip=192.0.2.143 john</pre>  <pre>Password:
passdb: john auth succeeded
extra fields:
  user=john</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
