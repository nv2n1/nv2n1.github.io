---

title: "doveadm-flags(1)"
name: "doveadm-flags"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-flags/"
description: "doveadm-flags – Add, remove or replace messages' flags"
---

<p><b>doveadm-flags</b> - Add, remove or replace messages' flags</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] flags [-S socket_path] -A command flags search_query</p><p>doveadm [GLOBAL OPTIONS] flags [-S socket_path] -F file command flags search_query</p><p>doveadm [GLOBAL OPTIONS] flags [-S socket_path] --no-userdb-lookup command flags search_query</p><p>doveadm [GLOBAL OPTIONS] flags [-S socket_path] -u user command flags search_query</p><h2>DESCRIPTION</h2>
<p>This command is used to manipulate flags of messages.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>flags</i></p> <p>Message flags as described in RFC 3501, section 2.3.2 (Flags Message Attribute): <b>\Answered</b>, <b>\Deleted</b>, <b>\Draft</b>, <b>\Flagged</b>, <b>\Recent</b> and <b>\Seen</b>. And the IMAP keywords <b>$Forwarded</b>, <b>$MDNSent</b>, <b>$SubmitPending</b> and <b>$Submitted</b> or user-defined keywords, e.g. <b>Junk</b>, <b>$NonSpam</b> or <b>$Label1</b>.</p>
<p>One or multiple flags and/or keywords can be specified.</p> 

<p><i>search_query</i></p> <p>Manipulate the flags of messages matching the given search query. See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for details.</p> 
 <h2>COMMANDS</h2> <h3>flags add</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] flags add [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>flags search_query</i></p>
<p>This command is used to extend the current set of flags with the given <i>flags</i>.</p> <h3>flags remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] flags remove [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>flags search_query</i></p>
<p>In order to remove the given <i>flags</i> from the current set of flags, use this command.</p> <h3>flags replace</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] flags replace [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>flags search_query</i></p>
<p>This command is used to replace ALL current flags with the given <i>flags</i>.</p> <h2>EXAMPLE</h2>
<p>List and manipulate the message flags of the message with uid 81563:</p>
 <pre>doveadm fetch -u bob 'uid flags' mailbox dovecot uid 81563</pre>  <pre>uid: 81563
flags: \Answered \Seen NonJunk</pre>  <pre>doveadm flags remove -u bob NonJunk mailbox dovecot uid 81563
doveadm flags add -u bob '\Flagged $Forwarded' mailbox dovecot uid 81563</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
