---

title: "doveadm-fetch(1)"
name: "doveadm-fetch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-fetch/"
description: "doveadm-fetch – Fetch partial/full messages or message information"
---

<p><b>doveadm-fetch</b> - Fetch partial/full messages or message information</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] [-f formatter] fetch [-S socket_path] -A fields search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] fetch [-S socket_path] -F file fields search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] fetch [-S socket_path] --no-userdb-lookup fields search_query</p><p>doveadm [GLOBAL OPTIONS] [-f formatter] fetch [-S socket_path] -u user fields search_query</p><h2>DESCRIPTION</h2>
<p><b>doveadm fetch</b> can be used to fetch messages' contents and metadata. This can be useful for scripts and for debugging. If you want to fetch messages one at a time, see <a href="/docs/linux/man/1-doveadm-search/">doveadm-search</a>(1).</p> <dl> 
<dt>•</dt> 
<dd>Please respect your users' privacy.</dd>
</dl>  <h2>GLOBAL OPTIONS</h2>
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

<p>This command uses by default the output formatter <b>pager</b>.</p> <h2>OPTIONS</h2>
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>ARGUMENTS</h2>
<p><i>fields</i></p> <p>One or more result field names to display, if the <i>search_query</i> matches any messages. In order to specify multiple fields, enclose them in single or double quotes.</p>
<p>Supported <i>fields</i> are:</p> <p><b>binary</b> : Message body in decoded format.</p>  <p><b>binary.&lt;section&gt;</b> : Part of the body decoded, e.g. binary.1</p>  <p><b>body</b> : The body of a message.</p>  <p><b>body.&lt;section&gt;</b> : Part of the body, e.g. body.1</p>  <p><b>body.preview</b> : Short preview of the body.</p>  <p><b>body.snippet</b> : Old alias for preview.</p>  <p><b>date.received</b> : Date and time of final delivery, when the message was delivered to a user's mailbox for the first time.</p>
<p>The internal date and time of the source message, when the message was copied by the IMAP COPY command.</p>
<p>The date-time attribute when present, otherwise the current time, when the message was saved by the IMAP APPEND command.</p>  <p><b>date.received.unixtime</b> : date.received as unix timestamp.</p>  <p><b>date.saved</b> : Date and time when the message was saved to mailbox.</p>  <p><b>date.saved.unixtime</b> : date.saved as unix timestamp.</p>  <p><b>date.sent</b> : Date and time of the message's Date: header.</p>  <p><b>date.sent.unixtime</b> : date.sent as unix timestamp.</p>  <p><b>flags</b> : A message's IMAP flags, e.g. \Seen</p>  <p><b>guid</b> : A message's globally unique identifier.</p>  <p><b>hdr</b> : The header of the message.</p>  <p><b>hdr.&lt;name&gt;</b> : Named header from the message.</p>  <p><b>imap.body</b> : IMAP BODY output of the message (see RFC 3501).</p>  <p><b>imap.bodystructure</b> : IMAP BODYSTRUCTURE output of the message (see RFC 3501).</p>  <p><b>imap.envelope</b> : IMAP ENVELOPE output of the message (see RFC 3501).</p>  <p><b>mailbox</b> : Name of the mailbox, in which the message is stored. The name is in UTF-8.</p>  <p><b>mailbox-guid</b> : The globally unique identifier of the mailbox, in which the message is located.</p>  <p><b>modseq</b> : Modification sequence number for the mail.</p>  <p><b>pop3.order</b> : A message's order number within a mailbox.</p>  <p><b>pop3.uidl</b> : A message's unique (POP3) identifier within a mailbox.</p>  <p><b>refcount</b> : Mail reference count, mdbox only.</p>  <p><b>seq</b> : A message's sequence number in a mailbox.</p>  <p><b>size.physical</b> : A message's physical size.</p>  <p><b>size.virtual</b> : A message's virtual size, computed with CRLF line terminators.</p>  <p><b>storageid</b> : Mailbox driver specific ID for the mail.</p>  <p><b>text</b> : The entire message (header and body).</p>  <p><b>text.utf8</b> : The entire message (header and body) — UTF-8 encoded.</p>  <p><b>uid</b> : A message's unique (IMAP) identifier in a mailbox.</p>  <p><b>user</b> : A message owner's login name.</p> 

<p><i>search_query</i></p> <p>Fetch messages matching this search query. See <a href="/docs/linux/man/7-doveadm-search-query/">doveadm-search-query</a>(7) for details.</p> 
 <h2>EXAMPLE</h2>
<p>This example based on the first example from <a href="/docs/linux/man/1-doveadm-search/">doveadm-search</a>(1). We are fetching the fields <b>mailbox</b> and <b>date.sent</b> from user bob's mailbox with the guid &quot;3a94c928d66ebe4bda04000015811c6a&quot; for the messages with the UIDs <b>8</b>, <b>25</b> and <b>45</b>.</p>
 <pre>doveadm fetch -u bob &quot;mailbox date.sent&quot; mailbox-guid 3a94c928d66ebe4bda04000015811c6a uid 8,25,45</pre>  <pre>mailbox: dovecot/pigeonhole/2.0
date.sent: 2010-01-19 01:17:41 (+0100)
^L
mailbox: dovecot/pigeonhole/2.0
date.sent: 2010-01-28 09:38:49 (+0100)
^L
mailbox: dovecot/pigeonhole/2.0
date.sent: 2010-03-28 18:41:14 (+0200)</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
