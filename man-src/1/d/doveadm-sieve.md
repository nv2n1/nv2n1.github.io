---
title: "doveadm-sieve(1)"
name: "doveadm-sieve"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-sieve/"
description: "doveadm-sieve – Commands related to handling Sieve scripts"
---

<p><b>doveadm-sieve</b> - Commands related to handling Sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] sieve_cmd
    [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>doveadm sieve</b> commands are part of Pigeonhole (<a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)), which adds Sieve (RFC 5228) and ManageSieve (RFC 5804) support to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>The <b>doveadm sieve</b> commands can be used to manage Sieve filtering.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>scriptname</i></p> <p>Is the name of a <i>Sieve script</i>, as visible to ManageSieve clients.</p>
<p>For Sieve scripts that are stored on disk, this is the filename without the &quot;.sieve&quot; extension.</p> 
 <h2>COMMANDS</h2> <h3>sieve put</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve put [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-a</b>] <i>scriptname</i></p>
<p>This command puts one new Sieve script in the script storage. The script is read from standard input. If the script compiles successfully, it is stored under the provided <i>scriptname .</i> If the <b>-a</b> option is present, the Sieve script is subsequently marked as the active script for execution at delivery.</p> <h3>sieve get</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve get [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>scriptname</i></p>
<p>This command retrieves the Sieve script named <i>scriptname</i>.</p> <h3>sieve delete</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve delete [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-a</b>] <i>scriptname</i> ...</p>
<p>This command deletes one or more Sieve scripts. The deleted script may not be the active script, unless the <b>-a</b> option is present.</p> <h3>sieve list</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve list [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>]</p>
<p>List existing Sieve scripts, and their active state.</p> <h3>sieve rename</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve rename [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>old_name</i> <i>new_name</i></p>
<p>The <b>sieve rename</b> command is used to rename the Sieve script <i>old_name</i> to <i>new_name</i>.</p> <h3>sieve activate</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve activate [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>scriptname</i></p>
<p>This command marks the Sieve script named <i>scriptname</i> as the active script for execution at delivery.</p> <h3>sieve deactivate</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] sieve deactivate [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>scriptname</i></p>
<p>This command deactivates Sieve processing.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)</p>
