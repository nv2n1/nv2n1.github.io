---
title: "doveadm-acl(1)"
name: "doveadm-acl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-acl/"
description: "doveadm-acl – Manage Access Control List (ACL)"
---

<p><b>doveadm-acl</b> - Manage Access Control List (ACL)</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] acl command
    [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>doveadm acl</b> <i>COMMANDS</i> can be used to execute various Access Control List related actions.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>id</i></p> <p>The id (identifier) is one of:</p> <ul> <li><b>group-override</b> = <i>group_name</i></li> <li><b>user</b> = <i>user_name</i></li> <li><b>owner</b></li> <li><b>group</b> = <i>group_name</i></li> <li><b>authenticated</b></li> <li><b>anyone</b></li> <li><b>anonymous</b>, which is an alias for anyone</li>
</ul> 
<p>The ACLs are processed in the precedence given above, so for example if you have given read-access to a group, you can still remove that from specific users inside the group.</p>
<p>Group-override identifier allows you to override users' ACLs. Probably the most useful reason to do this is to temporarily disable access for some users. For example:</p>
 <pre>user=timo rw
group-override=tempdisabled</pre> 

<p>Now if timo is a member of the tempdisabled group, he has no access to the mailbox. This wouldn't be possible with a normal group identifier, because the <b>user=timo</b> would override it.</p>
<p><i>mailbox</i></p> <p>The name of the mailbox, for which the ACL manipulation should be done. It's also possible to use the wildcard characters &quot;*<b></b><b>&quot; and/or &quot;</b><b>?</b>&quot; in the mailbox name.</p> 

<p><i>right</i></p> <p>Dovecot ACL right name. This isn't the same as the IMAP ACL letters, which aren't currently supported.</p>
<p>Here is a mapping of the IMAP ACL letters to Dovecot ACL names:</p> <p><b>l -&gt; lookup</b> : <i>Mailbox</i> is visible in mailbox list. <i>Mailbox</i> can be subscribed to.</p>  <p><b>r -&gt; read</b> : <i>Mailbox</i> can be opened for reading.</p>  <p><b>w -&gt; write</b> : Message flags and keywords can be changed, except <b>\Seen</b> and <b>\Deleted</b>.</p>  <p><b>s -&gt; write-seen</b> : <b>\Seen</b> flag can be changed.</p>  <p><b>t -&gt; write-deleted</b> : <b>\Deleted</b> flag can be changed.</p>  <p><b>i -&gt; insert</b> : Messages can be written or copied to the <i>mailbox</i>.</p>  <p><b>p -&gt; post</b> : Messages can be posted to the <i>mailbox</i> by <b>dovecot-lda</b>, e.g. from Sieve scripts.</p>  <p><b>e -&gt; expunge</b> : Messages can be expunged.</p>  <p><b>k -&gt; create</b> : Mailboxes can be created/renamed directly under this <i>mailbox</i> (but not necessarily under its children, see acl_inheritance. Note: Renaming also requires the delete right.</p>  <p><b>x -&gt; delete</b> : <i>Mailbox</i> can be deleted.</p>  <p><b>a -&gt; admin</b> : Administration rights to the <i>mailbox</i> (currently: ability to change ACLs for <i>mailbox</i>).</p> 

 <h2>COMMANDS</h2> <h3>acl add</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl add [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox id</i> <i>right</i> [<i>right</i> ...]</p>
<p>Add ACL rights to the <i>mailbox</i>/<i>id</i>. If the <i>id</i> already exists, the existing rights are preserved.</p> <h3>acl debug</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl debug [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox</i></p>
<p>This command can be used to debug why a shared mailbox isn't accessible to the user. It will list exactly what the problem is.</p> <h3>acl delete</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl delete [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox id</i></p>
<p>Remove the whole ACL entry for the <i>mailbox</i>/<i>id</i>.</p> <h3>acl get</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl get [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-m</b>] <i>mailbox</i></p>
<p>Show all the ACLs for the <i>mailbox</i>.</p>
<p><b>-m</b></p> <p>Only show ACLs that match the mailbox.</p> 
 <h3>acl recalc</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl recalc [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>]</p>
<p>Make sure the <i>user</i>'s shared mailboxes exist correctly in the <i>acl_sharing_map</i>.</p> <h3>acl remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl remove [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox id</i> <i>right</i> [<i>right</i> ...]</p>
<p>Remove the specified ACL rights from the <i>mailbox</i>/<i>id</i>. If all rights are removed, the entry still exists without any rights.</p> <h3>acl rights</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl rights [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox</i></p>
<p>Show the <i>user</i>'s current ACL rights for the <i>mailbox</i>.</p> <h3>acl set</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] acl set [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox id</i> <i>right</i> [<i>right</i> ...]</p>
<p>Set ACL rights to the <i>mailbox</i>/<i>id</i>. If the <i>id</i> already exists, the existing rights are replaced.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
<p>Additional resources:</p> <dl> 
<dt>•</dt> 
<dd>acl_inheritance</dd>
</dl>
