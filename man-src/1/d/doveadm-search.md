---

title: "doveadm-search(1)"
name: "doveadm-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-search/"
description: "doveadm-search – Show a list of mailbox GUIDs and message UIDs matching given search query."
---

<p><b>doveadm-search</b> - Show a list of mailbox GUIDs and message UIDs matching given search query.</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] [-f formatter] search [-S socket_path] -A search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] search [-S socket_path] -F file search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] search [-S socket_path] --no-userdb-lookup search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] search [-S socket_path] -u user search_query</p><h2>DESCRIPTION</h2>
<p>The <b>search</b> command is used to find matching messages. <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will print the mailbox's guid and the message's uid for each match.</p>
<p>When used with the <b>-A</b> or <b>-u</b> <i>wildcard</i> options, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will print the fields <b>username</b>, <b>mailbox-guid</b> and <b>uid</b> for each matching message.</p>
<p>In the first form, <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will executed the <b>search</b> action will be performed for all users.</p>
<p>In the second form, the command will be performed for all users listed in the given <i>file</i>.</p>
<p>In the third form, the command will be performed for the user contained in the <i>USER</i> environment variable.</p>
<p>In the last form, only matching mails of the given <i>user</i>(s) will be searched.</p> <h2>GLOBAL OPTIONS</h2>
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
<p><i>search_query</i></p> <p>Show messages matching this search query. See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for details.</p> 
 <h2>EXAMPLE</h2>
<p>Search in user bob's dovecot mailboxes all messages which contains the word &quot;todo&quot; in the Subject: header:</p>
 <pre>doveadm search -u bob mailbox dovecot\* subject todo</pre>  <pre>3a94c928d66ebe4bda04000015811c6a	8
3a94c928d66ebe4bda04000015811c6a	25
3a94c928d66ebe4bda04000015811c6a	45</pre> <p>The search command is mainly useful when used together with <a href="/docs/linux/man/1-doveadm-fetch/">doveadm-fetch</a>(1) command.</p>
<p>For example to save message bodies of all messages from INBOX that have &quot;todo&quot; in subject, use:</p>
 <pre>doveadm search -u bob mailbox INBOX subject todo
while read guid uid; do
  doveadm fetch -u bob body mailbox-guid $guid uid $uid &gt; msg.$uid
done</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7)</p>
