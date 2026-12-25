---

title: "doveadm-who(1)"
name: "doveadm-who"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-who/"
description: "doveadm-who – Show who is logged into the Dovecot server"
---

<p><b>doveadm-who</b> - Show who is logged into the Dovecot server</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] who [-1]
    [-f passdb_field] [-a anvil_socket_path]
    [user_mask] [ip [/ bits]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>who</b> command is used to show which users from which hosts are currently connected to which service.</p> <h2>GLOBAL OPTIONS</h2>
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

<p>This command uses by default the output formatter <b>table</b>.</p> <h2>OPTIONS</h2>
<p><b>-1</b></p> <p>Print one line per user and connection. Otherwise the connections are grouped by the username.</p> 

<p><b>-a</b> <i>anvil_socket_path</i></p> <p>This option is used to specify an alternative socket. The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/anvil</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-f</b> <i>passdb_field</i></p> <p>Alternative username field to use for querying, as returned by passdb. Only the passdb fields beginning with the <i>user_</i> prefix are tracked.</p> 
 <h2>ARGUMENTS</h2>
<p><i>ip</i> [<b>/</b> <i>bits</i>]</p> <p>Specify an <i>ip</i> address or network range, in CIDR notation, to reduce the result to matching connections.</p> 

<p><i>user_mask</i></p> <p>List only users whose login name matches the <i>user_mask</i>, or the alternative username (user_* field) if the <b>-f</b> parameter is used. It's also possible to use wildcards in the <i>user</i> name.</p> 
 <h2>EXAMPLE</h2>
<p>Show authenticated sessions, filtered by the client's IP address:</p>
 <pre>doveadm who ::1</pre>  <pre>username                       # proto (pids)        (ips)
jane                           2 imap  (30155 30412) (::1)
$ doveadm who 192.0.2.0/24
username                        # proto (pids)  (ips)
john@example.com                1 imap  (30257) (192.0.2.34)</pre> <p>Show authenticated sessions, filtered by username:</p>
 <pre>doveadm who pvo</pre>  <pre>username         # proto (pids)                    (ips)
pvo              1 sieve (30343)                   (fd95:4eed:38ba::25)
pvo              4 imap  (25693 25686 25679 25669) (fd95:4eed:38ba::25)
$ doveadm who ja\*
username                    # proto (pids)        (ips)
james                       1 imap  (30091)       (127.0.0.1)
jane                        2 imap  (30155 30412) (::1)</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
