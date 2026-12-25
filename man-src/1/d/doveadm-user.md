---

title: "doveadm-user(1)"
name: "doveadm-user"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-user/"
description: "doveadm-user – Perform a user lookup in Dovecot's userdbs"
---

<p><b>doveadm-user</b> - Perform a user lookup in Dovecot's userdbs</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] user [-a
    userdb_socket_path] [-e template] [-f
    field] [-u] [-x auth_info] user...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>user</b> command is used to perform a user lookup - to show what information Dovecot sees about the <i>user</i> (s), or if it exists at all in the configured <i>userdb</i> (s).</p>
<p>The <i>auth_info</i> may be useful when the userdb is for example a SQL database and you are using %variables, like <b>%{protocol}</b> or <b>%{local_ip}</b>, in the <i>userdb_sql_query</i> setting. Or when you have configured the userdb in a way like this:</p>
 <pre>userdb passwd-file {
  passwd_file_path = /etc/%{protocol}.passwd
}</pre> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 
 <h2>OPTIONS</h2>
<p><b>-a</b> <i>userdb_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/auth-userdb</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-e</b> <i>template</i></p> <p>When this option and a string with %variables is given, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will show the expanded string for the user. This option can't be used together with the <b>-f</b> or <b>-u</b> options.</p> 

<p><b>-f</b> <i>field</i></p> <p>When this option and the name of a userdb field is given, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will show only the value of the specified field. This option can't be used together with the <b>-e</b> or <b>-u</b> options.</p> 

<p><b>-u</b></p> <p>When this option is given, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will only show values from the <i>userdb</i>. Without <b>-u</b> parameter if any of the <i>uid</i>, <i>gid</i>, <i>home</i> or <i>mail_path</i> fields are missing, their defaults are taken from configuration file. This option can't be used together with the <b>-e</b> or <b>-f</b> options.</p> 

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
<p><i>user</i></p> <p>Is a <i>user</i>'s login name. Depending on the configuration, a login name may be for example <b>jane</b> or <b></b><i>⟨john@example.com⟩</i><b></b>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. <b>-u</b> <b>\*@example.org</b>).</p> 
 <h2>EXAMPLE</h2>
<p>Perform a user lookup for the users jane and <i>⟨john@example.com⟩</i>:</p>
 <pre>doveadm user jane john@example.com</pre>  <pre>userdb: jane
  uid       : 8001
  gid       : 8001
  home      : /home/jane
  mail_path : ~/sdbox
  plugins   : sieve
  quota_storage_size: 150M
userdb: john@example.com
  home      : /srv/mail/8/70312/79832
  uid       : 79832
  gid       : 70312
  mail_path : ~/mdbox</pre> <p>User lookup, using wildcards:</p>
 <pre>doveadm user \*.?oe@example.net</pre>  <pre>jane.doe@example.net
judy.roe@example.net
john.doe@example.net</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
