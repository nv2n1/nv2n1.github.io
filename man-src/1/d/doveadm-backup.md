---
title: "doveadm-backup(1)"
name: "doveadm-backup"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-backup/"
description: "doveadm-backup – Dovecot's one-way mailbox synchronization feature"
---

<p><b>doveadm-backup</b> - Dovecot's one-way mailbox synchronization feature</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] sync [-u user | -A | -F file | --no-userdb-lookup] [-S socket_path] [-1fPR] [-l secs] [-r rawlog path] [-m mailbox] [-g mailbox guid] [-n namespace | -N] [-x exclude] [-a all mailbox] [-s state] [-T secs] [-t start date] [-e end date] [-O sync flag] [-I max size] [-p setting=value] destination</p><p>doveadm [GLOBAL OPTIONS] backup [-u user | -A | -F file | --no-userdb-lookup] [-S socket_path] [-fPR] [-l secs] [-r rawlog path] [-m mailbox] [-g mailbox guid] [-n namespace | -N] [-x exclude] [-a all mailbox] [-s state] [-T secs] [-t start date] [-e end date] [-O sync flag] [-I max size] [-p setting=value] destination</p><h2>DESCRIPTION</h2>
<p>dsync (short for doveadm sync) is Dovecot's mailbox synchronization feature. It can be used for several different use cases: Two-way synchronization of mailboxes, creating backups of mails, and convert mailboxes from/to different mailbox formats. All of these can be used within the same server or between different servers (via <a href="/docs/linux/man/1-ssh/">ssh</a>(1) or tcp connections). Remote mailboxes can be accessed also via IMAP protocol, which allows using dsync for mailbox migration purposes.</p>
<p>You can run dsync in one of three modes:</p> <ul> <li><b>doveadm backup</b> performs one-way synchronization. If there are any changes in the destination they will be reverted, so the destination will look exactly like the source.</li> <li><b>doveadm sync</b> performs two-way synchronization. It merges all changes without losing anything. Both the mailboxes will end up looking identical after the synchronization is finished.</li> <li><b>doveadm sync -1</b> performs one-way synchronization. If there are any changes in the destination, they will be preserved and the new changes will be merged on top of them. This merging doesn't currently work perfectly, so its use should be limited. Its main purpose is that during mailbox migration you can run <b>doveadm backup</b> multiple times, then switch mails to be delivered to the new mailbox and run <b>doveadm sync -1</b> once more to transfer any last new mails from the old mailbox.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The one-way algorithm is the same as two-way dsync algorithm except the source account is not modified. It fetches the message's GUID (Global UID), which is used to identify any conflicting UIDs in messages. As long as the source and destination side has matching UID&lt;-&gt;GUID mapping, those emails are assumed to be synced correctly. Only after the first mismatch will changes begin.</dd>
</dl>
<p>Example: Source mailbox has messages UID 1..5; source mailbox is synchronized using <b>doveadm backup</b> to the destination. Subsequently, UID 6 is delivered to the source mailbox and UID 1 is expunged from the destination mailbox. In this example, UID 1 is kept removed (in destination) because UID 1..5 have identical Date+Message-ID headers. UID 6 is not seen in destination so it's copied.</p>
<p>If both source and destination have UID 6, but the messages are different, the headers don't match and both the messages are kept in the destination but they're given new UIDs 7 and 8 just to be sure any client didn't get confused about what UID 6 actually was. Thus, one-way sync begins to quickly diverge from the source mailbox once changes start to occur on either side; one-way sync should therefore normally only be used within a short period of time after a <b>doveadm backup</b> or <b>doveadm sync</b> command was used to synchronize the mailboxes.</p> 

<p>There are also three different synchronization algorithms:</p> <ul> <li>Full synchronization (-f parameter) scans through all the messages in all the mailboxes. This guarantees that everything will be synchronized, but it's unnecessarily slow for incremental synchronization.</li> <li>Fast synchronization (default) first attempts to find mailboxes that have changed, and synchronize only those. This is done by checking the mailboxes' metadata (NEXTUID and HIGHESTMODSEQ). Usually this works fine, especially with one-way synchronization, but if both sides do exactly the same number of changes, the metadata may end up containing the same values even if the changes were different.</li> <li>Stateful synchronization (-s parameter) is the most efficient way to synchronize mailboxes. It relies on having the earlier dsync run's state saved somewhere and being passed to the next dsync run. Based on this state dsync can send only the changes that happened after the previous dsync run. As long as the state or the mailboxes aren't corrupted this algorithm should work perfectly.</li>
</ul> 
<p>The syncing is done as perfectly as possible: an IMAP or a POP3 client shouldn't be able to notice any differences between the two mailboxes. Two-way syncing means that it's safe to do any kind of modifications in both sides, and dsync will merge the changes without losing any changes done on either side. This is possible because dsync can access Dovecot's index logs that keep track of changes. It's of course possible to have conflicts during merging, these are resolved in a safe way. See the <i>dsync design</i> document for more information.</p>
<p>dsync uses the same configuration files as the rest of Dovecot (via <a href="/docs/linux/man/1-doveconf/">doveconf</a>(1)). The entire configuration can be changed by giving -c parameter to another configuration file, or using -o parameter to override specific settings. When executing a remote dsync program it works the same way: it uses its own local configuration.</p>
<p>dsync can be run completely standalone. It doesn't require any Dovecot server processes to be running, except when using -u parameter to do a <i>userdb</i> lookup from auth process.</p>
<p>dsync can sync either one or multiple users using the -u or -A parameters.</p> <h2>GLOBAL OPTIONS</h2>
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

<p><b>-1</b></p> <p>Do one-way synchronization instead of two-way synchronization.</p> 

<p><b>-f</b></p> <p>Do full synchronization.</p> 

<p><b>-N</b></p> <p>Synchronize all the available namespaces. By default only the inbox=yes namespace is synchronized.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-P</b></p> <p>Run a <a href="/docs/linux/man/1-doveadm-purge/">doveadm-purge</a>(1) for the destination (remote) storage after synchronization.</p> 

<p><b>-R</b></p> <p>Do a reverse sync. Normally, messages would be pushed from the local system to the destination (remote). This option reverses the flow, and will instead pull messages from the remote to the local storage.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-T</b> <i>secs</i></p> <p>Specify the time in seconds, how long <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) should wait for stalled I/O operations. The default timeout is 600 seconds.</p> 

<p><b>-p</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> for source storage.</p> 

<p><b>-g</b> <i>mailbox_guid</i></p> <p>Same as -m, but find the mailbox to be synchronized by its GUID instead of by name.</p> 

<p><b>-l</b> <i>secs</i></p> <p>Lock the dsync for this user. Wait for maximum <i>secs</i> before giving up. This parameter should be used to avoid broken synchronization if it's possible that dsync is being run concurrently for the same user.</p> 

<p><b>-m</b> <i>mailbox</i></p> <p>Synchronize only this mailbox name.</p> 

<p><b>-n</b> <i>namespace</i></p> <p>Synchronize only the specified namespace. This parameter can be used multiple times.</p> 

<p><b>-a</b> <i>all mailbox</i></p> <p>Name for the &quot;All mails&quot; virtual mailbox. If specified, mails are attempted to be copied from this mailbox instead of being saved separately. This may reduce the total disk space usage as well as disk IO.</p> 

<p><b>-t</b> <i>start date</i></p> <p>Skip any mails whose received-timestamp is older than the specified time.</p> 

<p><b>-e</b> <i>end date</i></p> <p>Skip any mails whose received-timestamp is newer than the specified time.</p> 

<p><b>-O</b> <i>sync flag</i></p> <p>Sync only mails that have the specified flag. If the flag name begins with &quot;<b>-</b>&quot;, sync all mails except the ones with the specified flag.</p> 

<p><b>-I</b> <i>max size</i></p> <p>Skip any mails larger than the specified size.</p> 

<p><b>-r</b> <i>rawlog_path</i></p> <p>Running dsync remotely, write the remote input/output traffic to the specified log file.</p> 

<p><b>-s</b> <i>previous_state</i></p> <p>Use stateful synchronization. This allows for optimized incremental synchronization by providing a &quot;sync state string&quot; from the previous dsync run. dsync will use this state to only synchronize the changes that have occurred since that state was captured, avoiding a full mailbox scan. If the previous state is unknown, use an empty string. The new state is always printed to standard output if this parameter is specified.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 

<p><b>-x</b> <i>mailbox_mask</i></p> <p>Exclude the specified mailbox name/mask. The mask may contain &quot;<b>?</b>&quot; and &quot;*****&quot; wildcards. The mask can also be a special-use name (e.g. \Trash). This parameter can be used multiple times.</p> 
 <h2>ARGUMENTS</h2>
<p><i>destination</i></p> <p>This argument specifies the synchronized destination.</p>
<p>It can be one of:</p> <p><i>mail_driver:mail_path</i> : Uses the storage specified by <i>mail_driver</i> and <i>mail_path</i>. Use the <b>-p</b> parameter to specify additional settings.</p>  <p><b>remote:</b> <i>login@host</i> : Uses <i>dsync_remote_cmd</i> setting to connect to the remote host (usually via ssh)</p>  <p><i>remoteprefix:login@host</i> : This is the same as remote, except &quot;user@domain\n&quot; is sent before dsync protocol starts. This allows implementing a trusted wrapper script that runs doveadm dsync-server by reading the username from the first line.</p>  <p><b>tcp:</b> <i>host[:port]</i> : Connects to remote doveadm server via TCP. The default port is specified by <i>doveadm_port</i> setting.</p>  <p><b>tcps:</b> <i>host[:port]</i> : This is the same as tcp, but with SSL.</p>  <p><b>command [arg1 [, arg2, ...]]</b> : Runs a local command that connects its standard input &amp; output to a dsync server.</p> 

 <h2>EXIT STATUS</h2>
<p><b>dsync</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Synchronization was done perfectly.</p> 

<p><b>2</b></p> <p>Synchronization was done without errors, but some changes couldn't be done, so the mailboxes aren't perfectly synchronized. Running dsync again usually fixes this. Typically this occurs for message modification sequences with newly created mailboxes. It can also occur if one of the mailboxes change during the syncing.</p> 

<p><b>1, &gt;2</b></p> <p>Synchronization failed.</p> 

<p>See also <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) for other possible error codes.</p> <h2>EXAMPLE</h2> <h3>SYNCHRONIZATION</h3>
<p>Synchronize mailboxes with a remote server. Any errors are written to stderr:</p>
 <pre>doveadm sync -u username@example.com remote:server-replica.example.com</pre> <p>If you need more complex parameters to ssh, you can use e.g.:</p>
 <pre>doveadm sync -u username@example.com ssh -i id_dsa.dovecot \
  mailuser@example.com doveadm dsync-server -u username@example.com</pre> <h3>CONVERTING</h3>
<p>Example to convert mails from Maildir format to the format specified in the configuration file:</p>
 <pre>doveadm backup -u user maildir:~/Maildir</pre> <p>If you want to do this without any downtime, you can do the conversion one user at a time. Initially:</p> <ul> <li>Configuration uses <b>mail_driver = maildir</b> and <b>mail_path = ~/Maildir</b></li> <li>Set up the possibility of doing per-user mail location using <i>userdb</i> extra fields.</li>
</ul> 
<p>Then for each user:</p> <dl> 
<dt>1.</dt> 
<dd>Run <i>doveadm sync</i> once to do the initial conversion.</dd> 
<dt>2.</dt> 
<dd>Run <i>doveadm sync</i> again, because the initial conversion could have taken a while and new changes could have occurred during it. This second time only applies changes, so it should be fast.</dd> 
<dt>3.</dt> 
<dd>Update userdb to return the wanted new mail format configuration. For example: <b>mail_driver = mdbox</b> and <b>mail_path = ~/mdbox</b>. If you're using auth cache, you need to flush it, e.g. <b>doveadm auth cache flush</b>.</dd> 
<dt>4.</dt> 
<dd>Wait for a few seconds and then kill (doveadm kick) the user's all existing imap and pop3 sessions (that are still using maildir).</dd> 
<dt>5.</dt> 
<dd>Run <i>doveadm sync</i> once more to apply final changes that were possibly done. After this there should be no changes to Maildir, because the user's mail location has been changed and all existing processes using it have been killed.</dd>
</dl> 
<p>Once all users have been converted, you can update the global <i>mail_driver</i> and <i>mail_path</i> settings and remove the per-user mail locations from <i>userdb</i>.</p> <h2>SECURITY</h2>
<p>This command cannot be used safely by untrusted users, unless the input is heavily sanitized. The destination allows running arbitrary commands. If using <i>dsync_remote_cmd</i>, the username and hostname may contain spaces or begin with a dash, which can allow passing unsafe parameters to <b>ssh</b>. Also since <b>ssh</b> runs commands via shell, parameters containing e.g. <b>;</b> or <b>&amp;&amp;</b> can result in running multiple commands.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/1-doveadm-purge/">doveadm-purge</a>(1)</p>
