---

title: "doveadm-mailbox(1)"
name: "doveadm-mailbox"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-mailbox/"
description: "doveadm-mailbox – Commands related to handling mailboxes"
---

<p><b>doveadm-mailbox</b> - Commands related to handling mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] [-f
    formatter] mailbox_cmd [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p><b>doveadm mailbox</b> can be used to query and modify mailboxes.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><i>mailbox</i></p> <p>Is the name of a <i>mailbox</i>, as visible to IMAP clients, except in UTF-8 format. The hierarchy separator between a parent and child mailbox is commonly '<b>/</b>' or '<b>.</b>', but this depends on your selected mailbox storage format and namespace configuration. The mailbox names may also require a namespace prefix.</p> 
 <h2>COMMANDS</h2> <h3>mailbox create</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox create [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-g</b> <i>guid</i>] [<b>-s</b>] <i>mailbox</i>...</p>
<p>This command is used to create one or more mailboxes. The mailbox format of the created mailboxes depends on the <i>mail_driver</i> setting, or the user's <i>mail</i> field, returned by the userdb.</p>
<p><b>-g</b> <i>guid</i></p> <p>Create the mailbox with the specified GUID.</p> 

<p><b>-s</b></p> <p>When this option was given, the created mailboxes will be also added to the user's subscriptions.</p> 
 <h3>mailbox cryptokey</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox cryptokey <b>export|generate|list|password</b></p>
<p>This command is used to manage mail crypt plugin cryptographic keys. Please see doveadm-mailbox-cryptokey(1) for more details.</p> <h3>mailbox delete</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox delete [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] [<b>-r</b>] [<b>-e</b>] [<b>-Z</b>] <i>mailbox</i>...</p>
<p>This command deletes a mailbox and expunges all the messages it contains. If the mailbox has any children, they won't be deleted, unless <b>-r</b> is given.</p>
<p><b>-r</b></p> <p>Delete mailboxes recursively</p> 

<p><b>-s</b></p> <p>Unsubscribe deleted mailboxes.</p> 

<p><b>-e</b></p> <p>Require mailboxes to be empty before deleting.</p> 

<p><b>-Z</b></p> <p>Delete the mailbox as efficiently as possible, but the user may not be in fully consistent state afterwards. For example quota may be wrong. This option is mainly useful when deleting the entire user.</p> 
 <h3>mailbox list</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox list [<b>-7</b> | <b>-8</b>] [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] [<i>mailbox</i> ...]</p>
<p>To get an overview of existing mailboxes use this command. It's also possible to use wildcards in the <i>mailbox</i> name.</p>
<p>When the <b>-s</b> option is present, only subscribed mailboxes will be listed. Listed subscriptions may also contain mailboxes that are already deleted.</p>
<p><b>-7</b></p> <p>Lists the mailboxes with mUTF-7 encoding.</p> 

<p><b>-8</b></p> <p>Lists the mailboxes with UTF-8 encoding.</p> 
 <h3>mailbox metadata list</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox metadata list [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] [<b>-p</b>] <i>mailbox</i> [<i>key-prefix</i>]</p>
<p><b>-s</b></p> <p>Allows to specify <i>mailbox</i> &quot;&quot;, which points to the server metadata instead of mailboxes' matadata. It has no effect if mailbox is anything else than an empty string.</p> 

<p><b>-p</b></p> <p>Prepend prefix.</p> 

<p><i>mailbox</i></p> <p>The target mailbox (mandatory). If <b>-s</b> is specified, the empty string &quot;&quot; can be used to indicate access to server metadata.</p> 

<p><i>key-prefix</i></p> <p>The key prefix to look for. All keys will be listed if not provided.</p> 
 <h3>mailbox metadata get</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox metadata get [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] <i>mailbox</i> <i>key</i></p>
<p><b>-s</b></p> <p>Allows to specify <i>mailbox</i> &quot;&quot;, which points to the server metadata instead of mailboxes' matadata. It has no effect if mailbox is anything else than an empty string.</p> 

<p><i>mailbox</i></p> <p>The target mailbox (mandatory). If <b>-s</b> is specified, the empty string &quot;&quot; can be used to indicate access to server metadata.</p> 

<p><i>key</i></p> <p>The key to retrieve.</p> 
 <h3>mailbox metadata set</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox metadata set [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] <i>mailbox</i> <i>key</i> <i>value</i></p>
<p><b>-s</b></p> <p>Allows to specify <i>mailbox</i> &quot;&quot;, which points to the server metadata instead of mailboxes' matadata. It has no effect if mailbox is anything else than an empty string.</p> 

<p><i>mailbox</i></p> <p>The target mailbox (mandatory). If <b>-s</b> is specified, the empty string &quot;&quot; can be used to indicate access to server metadata.</p> 

<p><i>key</i></p> <p>The key to set.</p> 

<p><i>value</i></p> <p>The value to set.</p> 
 <h3>mailbox metadata unset</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox metadata unset [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] <i>mailbox</i> <i>key</i></p>
<p><b>-s</b></p> <p>Allows to specify <i>mailbox</i> &quot;&quot;, which points to the server metadata instead of mailboxes' matadata. It has no effect if mailbox is anything else than an empty string.</p> 

<p><i>mailbox</i></p> <p>The target mailbox (mandatory). If <b>-s</b> is specified, the empty string &quot;&quot; can be used to indicate access to server metadata.</p> 

<p><i>key</i></p> <p>The key to unset.</p> 
 <h3>mailbox mutf7</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox mutf7 [<b>-7</b> | <b>-8</b>] <i>name</i>...</p>
<p>The <b>mailbox mutf7</b> command may be used to convert the international mailbox <i>name</i> into a modified version of the UTF-7 encoding and vice versa. See RFC 3501 (Mailbox International Naming Convention).</p>
<p><b>-7</b></p> <p>Indicates that the <i>name</i>'s string representation is mUTF-7 encoded and it should be converted to UTF-8.</p> 

<p><b>-8</b></p> <p>Indicates that the <i>name</i>'s is UTF-8 encoded and should be converted to mUTF-7 (default).</p> 

<p><i>name</i></p> <p>One or more mailbox names that should be converted.</p> 
 <h3>mailbox path</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox path [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] [<b>-t</b> <i>type</i>] <i>mailbox</i></p>
<p>The <b>mailbox path</b> command returns the filesystem path for the given mailbox. By default, this is the path to the &quot;index&quot; directory.</p>
<p><b>-t</b> <i>type</i></p> <p>Output the path to this mailbox location type. One of:</p> <ul> <li><b>alt-dir</b></li> <li><b>alt-mailbox</b></li> <li><b>control</b></li> <li><b>dir</b></li> <li><b>index</b> (DEFAULT)</li> <li><b>index-cache</b></li> <li><b>index-private</b></li> <li><b>list-index</b></li> <li><b>mailbox</b></li>
</ul> 

<p><i>mailbox</i></p> <p>The mailbox to query (mandatory).</p> 
 <h3>mailbox rename</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox rename [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-s</b>] <i>old_name</i> <i>new_name</i></p>
<p>The <b>mailbox rename</b> command is used to rename the mailbox <i>old_name</i> to <i>new_name</i>.</p>
<p>When the <b>-s</b> option is given, <i>old_name</i> will be unsubscribed and <i>new_name</i> will be subscribed.</p> <h3>mailbox status</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox status [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>-t</b>] <i>fields</i> <i>mailbox</i>...</p>
<p>Show the <b>status</b> of one or more mailboxes. The <i>mailbox</i> name may also contain wildcards.</p>
<p>This command uses by default the output <i>formatter</i> <b>flow</b>.</p>
<p><b>-t</b></p> <p>Summarize the values of the status <i>fields</i> <b>messages</b>, <b>recent</b>, <b>unseen</b> and/or <b>vsize</b> of multiple mailboxes to a sum (total).</p> 

<p><b>fields</b></p> <p>Specify the status <i>fields</i> which should be shown.</p>
<p>In order to specify multiple status <i>fields</i>, enclosed them in quotes.</p> <p><b>all</b> : This is a special status field name. It means show all of the following <i>fields</i>. When the <b>-t</b> option is present, it means show only the <b>messages</b>, <b>recent</b>, <b>unseen</b> and <b>vsize</b> <i>fields</i>.</p>  <p><b>guid</b> : The <i>mailbox</i>'s globally unique identifier.</p>  <p><b>highestmodseq</b> : The highest mod-sequence value of all messages in the <i>mailbox</i>.</p>  <p><b>messages</b> : The number of messages in the <i>mailbox</i>.</p>  <p><b>deleted</b> : The number of messages with the \Deleted flag set.</p>  <p><b>recent</b> : The number of messages with the \Recent flag set.</p>  <p><b>uidnext</b> : The next unique identifier value.</p>  <p><b>uidvalidity</b> : The unique identifier validity value.</p>  <p><b>unseen</b> : The message sequence number of the first unseen message in the <i>mailbox</i>.</p>  <p><b>vsize</b> : The <i>mailbox</i>'s virtual size, computed with CRLF line terminators.</p>  <p><b>firstsaved</b> : Saved time of the first mail in the mailbox.</p> 

 <h3>mailbox subscribe</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox subscribe [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox</i> <i>...</i></p>
<p>This command is used to subscribe one or more mailboxes.</p> <h3>mailbox unsubscribe</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox unsubscribe [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox</i> <i>...</i></p>
<p>This command is used to unsubscribe one or more mailboxes.</p> <h3>mailbox update</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox update [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>--mailbox-guid</b> <i>guid</i>] [<b>--uid-validity</b> <i>uid</i>] [<b>--min-next-uid</b> <i>uid</i>] [<b>--min-first-recent-uid</b> <i>uid</i>] [<b>--min-highest-modseq</b> <i>seq</i>] [<b>--min-highest-pvt-modseq</b> <i>seq</i>] <i>mailbox</i> <i>...</i></p>
<p>This command is used to set UID validity, next UID, first recent UID and modification sequence values.</p>
<p>Usually this is only ever to be used during migration, or restoring mailbox after disaster. Settings these values is highly discouraged, and is not supported for all mail backends.</p> <h3>mailbox cache purge</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox cache purge [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>mailbox</i> <i>...</i></p>
<p>Purge the dovecot.index.cache file. Most importantly this frees up disk space from mails that were already deleted. Normally there i no need to run this command manually, because the compression is also run automatically.</p> <h3>mailbox cache decision</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox cache decision [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<b>--all</b>] [<b>--fields</b> <i>list of fields</i>] [<b>--last-used</b> <i>unix timestamp</i>] [<b>--decision</b> <i>no|temp|yes</i>] <i>mailbox</i> <i>...</i></p>
<p>This command is used to list or change caching decisions for field(s) in mailbox(es). You can list decisions by leaving out decision and last-used parameters.</p>
<p><b>--all</b></p> <p>List or change all fields.</p> 

<p><b>--fields</b></p> <p>List or change these comma/space separated fields.</p> 

<p><b>--decision</b></p> <p>Set field caching decision. Yes means it's always cached. Temp means it's provisionally cached. No means the field is not cached.</p> 

<p><b>--last-used</b></p> <p>Set field's last used timestamp.</p> 

<p>NOTE: This command cannot be used to add new fields to cache! You need to first add them to configuration. Setting caching to no will not immediately drop field from cache, it will stop adding the field to cache.</p> <h3>mailbox cache remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mailbox cache remove [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] <i>search query</i></p>
<p>Remove any matching mail(s) from cache.</p>
<p>WARNING! This command can erase ALL cached data, causing system slowness.</p>
<p>See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for the search query syntax.</p> <h2>EXAMPLE</h2>
<p>List subscribed mailboxes, beginning with 'dovecot', of user bob:</p>
 <pre>doveadm mailbox list -s -u bob dovecot\*</pre>  <pre>dovecot
dovecot/pigeonhole
dovecot/pigeonhole/2.0</pre> <p>Now have a look at the status of user bob's dovecot mailboxes:</p>
 <pre>doveadm -f table mailbox status -u bob &quot;messages vsize&quot; dovecot\*</pre>  <pre>mailbox                                    messages vsize
dovecot                                    20501    93968492
dovecot/pigeonhole                         0        0
dovecot/pigeonhole/2.0                     47       323474</pre> <p>Converting an internationalized mailbox name from mUTF-7 to UTF-8 and vice versa:</p>
 <pre>doveadm mailbox mutf7 -7 &quot;~peter/mail/&amp;U,BTFw-/&amp;ZeVnLIqe-&quot;</pre>  <pre>~peter/mail/台北/日本語</pre>  <pre>doveadm mailbox mutf7 ~peter/mail/台北/日本語</pre>  <pre>~peter/mail/&amp;U,BTFw-/&amp;ZeVnLIqe-</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
