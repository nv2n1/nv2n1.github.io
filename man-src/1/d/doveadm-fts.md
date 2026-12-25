---
title: "doveadm-fts(1)"
name: "doveadm-fts"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-fts/"
description: "doveadm-fts – Manipulate the Full Text Search (FTS) index"
---

<p><b>doveadm-fts</b> - Manipulate the Full Text Search (FTS) index</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [GLOBAL OPTIONS] fts command
    [OPTIONS] [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p>The doveadm fts <i>COMMANDS</i> can be used to manipulate the Full Text Search (FTS) index.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p>This command uses by default the output formatter <b>flow</b> (without the <i>key</i>=prefix).</p> <h2>OPTIONS</h2>
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>namespace</i></p> <p>The name of a namespace, e.g. the name of the shared namespace. When no namespace was given, the user's private namespace will be used.</p> 
 <h2>COMMANDS</h2> <h3>fts optimize</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts optimize [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>namespace</i>]</p>
<p>Optimize the full text search index. This is also done automatically by the full text search engines, but this enforces it to happen.</p> <h3>fts rescan</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts rescan [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>namespace</i>]</p>
<p>Scan what mails exist in the full text search index and compare those to what actually exist in mailboxes. This removes mails from the index that have already been expunged and makes sure that the next <b>doveadm index</b> will index all the missing mails (if any). Note that currently most FTS drivers do not implement this properly, but instead they delete all the FTS indexes. This may change in the future versions.</p> <h3>fts flatcurve check</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts flatcurve check [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>mailbox</i> ...]</p>
<p>Run a simple check on Dovecot Xapian databases, and attempt to fix basic errors (it is the same checking done by the xapian-check command with the <b>-F</b> command-line option).</p>
<p><i>mailbox</i> is the list of mailboxes to process. It is possible to use wildcards (* and ?) in this value.</p>
<p>For each mailbox that has FTS data, it outputs the following key/value fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Key</b></td> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td>mailbox</td> <td>The human-readable mailbox name. (key is hidden)</td> </tr> <tr> <td>guid</td> <td>The GUID of the mailbox.</td> </tr> <tr> <td>errors</td> <td>The number of errors reported by the Xapian library.</td> </tr> <tr> <td>shards</td> <td>The number of index shards processed.</td> </tr>
</table> <h3>fts flatcurve remove</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts flatcurve remove [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>mailbox</i> ...]</p>
<p>Removes all FTS data for a mailbox.</p>
<p><i>mailbox</i> is the list of mailboxes to process. It is possible to use wildcards (* and ?) in this value.</p>
<p>For each mailbox removed, it outputs the following key/value fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Key</b></td> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td>mailbox</td> <td>The human-readable mailbox name. (key is hidden)</td> </tr> <tr> <td>guid</td> <td>The GUID of the mailbox.</td> </tr>
</table> <h3>fts flatcurve rotate</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts flatcurve rotate [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>mailbox</i> ...]</p>
<p>Triggers an index rotation for a mailbox.</p>
<p><i>mailbox</i> is the list of mailboxes to process. It is possible to use wildcards (* and ?) in this value.</p>
<p>For each mailbox rotated, it outputs the following key/value fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Key</b></td> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td>mailbox</td> <td>The human-readable mailbox name. (key is hidden)</td> </tr> <tr> <td>guid</td> <td>The GUID of the mailbox.</td> </tr>
</table> <h3>fts flatcurve stats</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fts flatcurve stats [<b>-u</b> <i>user</i> | <b>-A</b> | <b>-F</b> <i>file</i> | <b>--no-userdb-lookup</b>] [<b>-S</b> <i>socket_path</i>] [<i>mailbox</i> ...]</p>
<p>Returns FTS data for a mailbox.</p>
<p><i>mailbox</i> is the list of mailboxes to process. It is possible to use wildcards (* and ?) in this value.</p>
<p>For each mailbox that has FTS data, it outputs the following key/value fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Key</b></td> <td style="text-align: center;"><b>Value</b></td> </tr> <tr> <td>mailbox</td> <td>The human-readable mailbox name. (key is hidden)</td> </tr> <tr> <td>guid</td> <td>The GUID of the mailbox.</td> </tr> <tr> <td>last_uid</td> <td>The last UID indexed in the mailbox.</td> </tr> <tr> <td>messages</td> <td>The number of messages indexed in the mailbox.</td> </tr> <tr> <td>shards</td> <td>The number of index shards.</td> </tr> <tr> <td>version</td> <td>The (Dovecot internal) version of the FTS data.</td> </tr>
</table> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7)</p>
<p>Additional resources:</p> <dl> 
<dt>•</dt> 
<dd>fts plugin documentation</dd>
</dl>
