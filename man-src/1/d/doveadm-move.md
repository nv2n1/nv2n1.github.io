---

title: "doveadm-move(1)"
name: "doveadm-move"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-move/"
description: "doveadm-move – Move messages matching the given search query into another mailbox"
---

<p><b>doveadm-move</b> - Move messages matching the given search query into another mailbox</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] move [-S socket_path] -A destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] move [-S socket_path] -F file destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] move [-S socket_path] --no-userdb-lookup destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] move [-S socket_path] -u user destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] copy [-S socket_path] -A destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] copy [-S socket_path] -F file destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] copy [-S socket_path] --no-userdb-lookup destination [user source_user] search_query</p><p>doveadm [GLOBAL OPTIONS] copy [-S socket_path] -u user destination [user source_user] search_query</p><h2>DESCRIPTION</h2>
<p><b>doveadm move</b> can be used for moving mails between mailboxes for one or more users. The <i>search_query</i> is used to restrict which messages are moved into the <i>destination</i> mailbox.</p>
<p><b>doveadm copy</b> behaves the same as <b>doveadm move</b>, except that copied messages will not be expunged after copying.</p>
<p>In the first form, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will iterate over all users, found in the configured <i>user_db</i> (s), and move or copy each user's messages, matching the given <i>search_query</i>, into the user's <i>destination</i> mailbox.</p>
<p>In the second form, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will iterate over all users, found in the given <i>file</i>, and move or copy each user's messages, matching the given <i>search_query</i>, into the user's <i>destination</i> mailbox.</p>
<p>In the third form, matching mails will be moved or copied only for given <i>user</i>(s).</p> <h2>GLOBAL OPTIONS</h2>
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
<p><i>destination</i></p> <p>The name of the destination mailbox, into which the mails should be moved or copied. The <i>destination</i> mailbox must exist, otherwise this command will fail.</p> 

<p><i>search_query</i></p> <p>Move/copy messages matching the given search query. See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for details.</p>
<p>For the <i>move</i> command, the <b>mailbox</b> parameter is REQUIRED.</p>
<p>For the <i>move</i> command, a message range limiter is REQUIRED. In other words, you must have at least one query parameter that limits the message range. If all messages are needed, the &quot;all&quot; query parameter can be used.</p> 

<p><b>user</b> <i>source_user</i></p> <p>The keyword <b>user</b> followed by a valid user name. When this argument is present, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will apply the <i>search_query</i> to the <i>source_user</i>'s mail location.</p>
<p><b>Limitation:</b> Currently the users, specified by <b>-u</b> <i>user</i> and <b>user</b> <i>source_user</i>, must share the same system UID and GID.</p> 
 <h2>EXAMPLE</h2>
<p>Move jane's messages - received in September 2011 - from her INBOX into her archive:</p>
 <pre>doveadm move -u jane Archive/2011/09 mailbox INBOX BEFORE \
  2011-10-01 SINCE 01-Sep-2011</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
