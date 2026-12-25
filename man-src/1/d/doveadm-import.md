---

title: "doveadm-import(1)"
name: "doveadm-import"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-import/"
description: "doveadm-import – Import messages matching given search query"
---

<p><b>doveadm-import</b> - Import messages matching given search query</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] import [-S socket_path] [-U source_user] [-s] -A source_mail_driver:source_mail_path</p><p>doveadm [GLOBAL OPTIONS] import [-S socket_path] [-U source_user] [-s] -F file source_mail_driver:source_mail_path</p><p>doveadm [GLOBAL OPTIONS] import [-S socket_path] [-U source_user] [-s] -u user source_mail_driver:source_mail_path</p><h2>DESCRIPTION</h2>
<p>This command can be used to import mails from another mail storage specified by <i>source_mail_driver</i>, <i>source_mail_path</i>, and other settings specified via <b>-p</b> parameters to one or more user's mailboxes. All the mailboxes are imported under the given <i>dest_parent</i> mailbox, or to root level if <i>dest_parent</i> is empty (&quot;&quot;). The <i>search_query</i> can be used to restrict which mailboxes or messages are imported. By default the import is done in destination user's context, you can use -U to change this.</p>
<p>In the first form, the mails will be imported for all users.</p>
<p>In the second form, the mails will be imported for all users listed in the given <i>file</i>.</p>
<p>In the final form, the mails will be imported only for given <i>user</i> (s).</p> <h2>GLOBAL OPTIONS</h2>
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

<p><b>-p</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> for source storage.</p> 

<p><b>-s</b></p> <p>When the <b>-s</b> option is present, <i>dest_parent</i> and all new mailboxes under it will be subscribed to.</p> 

<p><b>-U username</b></p> <p>When the <b>-U</b> option is present, the source box is opened with given username.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>dest_parent</i></p> <p>The name of the destination mailbox, under which the mails should be imported. <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will create the <i>dest_parent</i> mailbox if it doesn't exist.</p> 

<p><i>search_query</i></p> <p>Copy messages matching this search query. See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for details.</p> 

<p><i>source_mail_driver</i>:<i>source_mail_path</i></p> <p>This argument specifies the <i>mail_driver</i> and <i>mail_path</i> settings for the source location. The <b>-p</b> parameter can optionally be used to specify additional settings. For example: <b>maildir:/backup/20101126/jane.doe/Maildir</b> or <b>-p mail_alt_path=/nfsmount/john.doe/mdbox mdbox:/srv/mail/john.doe/mdbox</b></p> 
 <h2>EXAMPLE</h2>
<p>This example imports all mails from a backup under a <i>backup-20101026</i> mailbox:</p>
 <pre>doveadm import -u jane.doe@example.org \
  mdbox:/backup/20101026/jane.doe/mdbox backup-20101026 all</pre> <p>Another example that imports only messages from <i>⟨foo@example.org⟩</i> in the backup mdbox's INBOX to jane's INBOX:</p>
 <pre>doveadm import -u jane.doe@example.org \
  mdbox:~/mdbox-backup &quot;&quot; mailbox INBOX from foo@example.org</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7)</p>
