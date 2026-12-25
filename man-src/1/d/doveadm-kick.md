---

title: "doveadm-kick(1)"
name: "doveadm-kick"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-kick/"
description: "doveadm-kick – Disconnect users by user name and/or IP address"
---

<p><b>doveadm-kick</b> - Disconnect users by user name and/or IP address</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] kick [-a anvil_socket_path] [-f passdb_field] [-h dest_host] user_mask</p><p>doveadm [GLOBAL OPTIONS] kick [-a anvil_socket_path] [-f passdb_field] [-h dest_host] ip [/ bits]</p><p>doveadm [GLOBAL OPTIONS] kick [-a anvil_socket_path] [-f passdb_field] [-h dest_host] user_mask ip [/ bits]</p><p>doveadm [GLOBAL OPTIONS] kick [-a anvil_socket_path] [-f passdb_field] -h dest_host</p><h2>DESCRIPTION</h2>
<p><b>doveadm</b>'s <b>kick</b> command is used to disconnect users by <i>user_mask</i> and/or the <i>ip</i> address, from which they are connected.</p>
<p>In the first form, all users, whose login name matches the <i>user_mask</i> argument, will be disconnected.</p>
<p>In the second form, all users, connected from the given IP address or network range, will be disconnected.</p>
<p>In the third form, only users connected from the given IP address or networks range and a matching login name will be disconnected.</p>
<p>In the last form, all proxy connections to the given destination host are disconnected.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><b>-a</b> <i>anvil_socket_path</i></p> <p>This option is used to specify an absolute path to an alternative UNIX domain socket.</p>
<p>By default <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will use the socket <i>/rundir/anvil</i>. The socket may be located in another directory, when the default <i>base_dir</i> setting was overridden in <i>/etc/dovecot/dovecot.conf</i>.</p> 

<p><b>-f</b> <i>passdb_field</i></p> <p>Alternative username field to use for kicking, as returned by passdb. Only the passdb fields beginning with the <i>user_</i> prefix are tracked.</p> 

<p><b>-h</b> <i>dest_host</i></p> <p>Disconnect proxy connections to the given <i>dest_host</i>.</p> 
 <h2>ARGUMENTS</h2>
<p><i>ip</i> [/<i>bits</i>]</p> <p><i>ip</i> or <i>ip</i> <b>/</b> <i>bits</i> is the host or network, from which the users are connected.</p> 

<p><i>user_mask</i></p> <p>Is a user's login name, or the alternative username (user_* field) if the <b>-f</b> parameter is used. Depending on the configuration, a login name may be for example <b>jane</b> or <b></b><i>⟨john@example.com⟩</i><b></b>. It's also possible to use '*<b></b><b>' and '</b><b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>EXAMPLE</h2>
<p>If you don't want to disconnect all users at once, you can check who's currently logged in. The first example demonstrates how to disconnect all users whose login name is 3 characters long and begins with <b>ba</b>:</p>
 <pre>doveadm who -1 ja\*</pre>  <pre>username                      service pid ip
jane                          imap   8192 ::1
jano                          imap   8196 ::2
james                         imap   8203 2001:db8:543:2::1</pre>  <pre>doveadm kick jan?
# The connections for jane and jano are kicked.</pre> <p>The next example shows how to kick user foo's connections from 192.0.2.*:</p>
 <pre>doveadm who -1 foo</pre>  <pre>username                     service pid ip
foo                          imap   8135 fd95:4eed:38ba::25
foo                          imap   9112 192.0.2.53
foo                          imap   8216 192.0.2.111</pre>  <pre>doveadm kick foo 192.0.2.0/24
doveadm who f\*</pre>  <pre>username                  # service (pids) (ips)
foo                       1 imap    (8135) (fd95:4eed:38ba::25)</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
