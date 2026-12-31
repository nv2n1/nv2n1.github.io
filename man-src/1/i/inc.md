---

title: "inc(1)"
name: "inc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inc/"
description: "inc – incorporate new mail to an nmh folder"
---

<p>inc – incorporate new mail to an nmh folder</p> <h2>SYNOPSIS</h2>
<pre><code>inc [-help] [-version] [+folder] [-audit audit-file] [-noaudit] [-changecur | -nochangecur] [-form formfile] [-format string] [-file name] [-silent | -nosilent] [-truncate | -notruncate] [-width columns] [-host hostname] [-port portname/number] [-user username] [-proxy command] [-sasl | -nosasl] [-saslmech mechanism] [-authservice service] [-tls] [-initialtls] [-notls] [-certverify | -nocertverify] [-snoop]</code></pre><h2>DESCRIPTION</h2>
<p><b>inc</b> incorporates mail from the user's incoming mail drop into an <b>nmh</b> folder. If the mail drop is a file, it can be in <b>mbox</b> or <b>MMDF</b> format. If the mail drop is a directory it is considered to be in <b>Maildir</b> format.</p>
<p>You may specify which folder to use with <i>+folder</i>. If no folder is specified, then <b>inc</b> will use either the folder given by a (non-empty) “<i>Inbox</i>” entry in the user's profile, or the folder named “<i>inbox</i>”. If the specified (or default) folder doesn't exist, the user will be queried prior to its creation.</p>
<p>When the new messages are incorporated into the folder, they are assigned numbers starting with the next highest number for the folder. As the messages are processed, a <b>scan</b> listing of the new mail is produced.</p>
<p>The newly created messages will have a mode of 0600, see <a href="/docs/linux/man/1-chmod/">chmod</a>(1), on filesystems that support it. Alternatively, a “<i>Msg-Protect: nnn</i>” profile entry gives the mode to use, in octal. For all subsequent operations on these messages, this initially assigned mode will be preserved.</p>
<p>If the switch <b>-audit</b> <i>audit-file</i> is specified (usually as a default switch in the user's profile), then <b>inc</b> will append a header line and a line per message to the specified audit-file with the format:</p>
 <pre>&lt;&lt;inc&gt;&gt; date
&lt;scan line for first message&gt;
&lt;scan line for second message&gt;
&lt;etc.&gt;</pre> <p>This is useful for keeping track of volume and source of incoming mail. Eventually, <b>repl</b>, <b>forw</b>, <b>comp</b>, and <b>dist</b> may also output audit information to this (or another) file, perhaps with “<i>Message-Id</i>” information to keep an exact correspondence history. “<i>Audit-file</i>” is assumed to be in the user's nmh directory unless a full path is specified.</p>
<p><b>inc</b> will incorporate even improperly formatted messages into the user's nmh folder, inserting a blank line prior to the offending component and printing a comment identifying the bad message.</p>
<p>In all cases, except the use of <b>-file</b> <i>name</i> (see below), the user's mail drop will be zeroed, unless the <b>-notruncate</b> switch is given.</p>
<p>If the profile entry “<i>Unseen-Sequence</i>” is present and non-empty, then <b>inc</b> will add each of the newly incorporated messages to each sequence named in the profile entry. <b>inc</b> will not zero each sequence prior to adding messages.</p>
<p>The interpretation of the <b>-form</b> <i>formatfile</i>, <b>-format</b> <i>string</i>, and <b>-width</b> <i>columns</i> switches is the same as in <i><a href="/docs/linux/man/1-scan/">scan</a></i>(1).</p>
<p>By using the <b>-file</b> <i>name</i> switch, one can direct <b>inc</b> to incorporate messages from a file other than the user's mail drop. Note that the named file will <i>not</i> be zeroed, unless the <b>-truncate</b> switch is given.</p>
<p>The <b>-file</b> switch does not support the use of standard input. Instead, the <b>rcvstore</b> command can be used to incorporate mail from the standard input stream.</p>
<p>If the environment variable <b>$MAILDROP</b> is set, then <b>inc</b> uses it as the location of the user's mail drop instead of the default (the <b>-file</b> <i>name</i> switch still overrides this, however). If this environment variable is not set, then <b>inc</b> will consult the profile entry “<i>MailDrop</i>” for this information. If the value found is not absolute, then it is interpreted relative to the user's <b>nmh</b> directory. If the value is not found, then <b>inc</b> will look in the standard system location for the user's mail drop.</p>
<p>The <b>-silent</b> switch directs <b>inc</b> to be quiet and not ask any questions at all. This is useful for putting <b>inc</b> in the background and going on to other things.</p> <h3>Using POP</h3>
<p><b>inc</b> will normally check local mail drops for mail, as covered above. But if the option “<i>pophost</i>” is set in “<i>mts.conf</i>”, or if the <b>-host</b> <i>hostname</i> switch is given, or if the <b>$MAILHOST</b> environment variable is set, then <b>inc</b> will query this POP service host for mail to incorporate. If <b>$MAILHOST</b> is set and <b>-host</b> is specified as well, the command-line switch will override the environment variable. The <b>-port</b> switch specifies the port name or number used to connect to the POP server. If unspecified, the default is “pop3”.</p>
<p>To specify a username for authentication with the POP server, use the <b>-user</b> <i>username</i> switch. The credentials profile entry in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) describes the ways to supply a username and password.</p>
<p>If passed the <b>-proxy</b> <i>command</i> switch, <b>inc</b> will use the specified command to establish the connection to the POP server. The string <i>%h</i> in the command will be substituted by the hostname to connect to.</p>
<p>For debugging purposes, you may give the switch <b>-snoop</b>, which will allow you to monitor the POP transaction. If <b>-sasl -saslmech xoauth2</b> is used, the HTTP transaction is also shown.</p>
<p>If <b>nmh</b> has been compiled with SASL support, the <b>-sasl</b> switch will enable the use of SASL authentication. Depending on the SASL mechanism used, this may require an additional password prompt from the user (but the <i>netrc</i> file can be used to store this password, as described in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5)). The <b>-saslmech</b> switch can be used to select a particular SASL mechanism.</p>
<p>If SASL authentication is successful, <b>inc</b> will attempt to negotiate a security layer for session encryption. Encrypted traffic is labelled with `(encrypted)' and `(decrypted)' when viewing the POP transaction with the <b>-snoop</b> switch; see <i><a href="/docs/linux/man/8-post/">post</a></i>(8)'s description of <b>-snoop</b> for its other features.</p>
<p>If <b>nmh</b> has been compiled with OAuth support, the <b>-sasl</b> and <b>-saslmech xoauth2</b> switches will enable OAuth authentication. The <b>-user</b> switch must be used, and the <i>user-name</i> must be an email address the user has for the service, which must be specified with the <b>-authservice</b> <i>service</i> switch. Before using this, the user must authorize nmh by running <b>mhlogin</b> and granting authorization to that account. See <i>mhlogin</i>(1) for more details.</p>
<p>If <b>nmh</b> has been compiled with TLS support, the <b>-tls</b> and <b>-initialtls</b> switches will require the negotiation of TLS when connecting to the remote POP server. The <b>-tls</b> switch will direct <b>inc</b> to negotiate TLS as part of the normal POP protocol using the STLS command. The <b>-initialtls</b> switch will direct <b>inc</b> to negotiate TLS immediately after the connection has taken place, before any POP commands are sent or received. Data encrypted by TLS is labeled `(tls-encrypted)' and `(tls-decrypted)' when viewing the POP transaction with the <b>-snoop</b> switch. The <b>-notls</b> switch will disable all attempts to negotiate TLS.</p>
<p>When using TLS the default is to verify the remote certificate and SubjectName against the local trusted certificate store. This can be controlled by the <b>-certverify</b> and <b>-nocertverify</b> switches. See your OpenSSL documentation for more information on certificate verification.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>/etc/nmh/mts.conf</dt> 
<dd>mts configuration file.</dd> 
<dt>/var/mail/$USER</dt> 
<dd>Location of the system mail drop.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Alternate-Mailboxes:</dt> 
<dd>To determine the user's mailboxes.</dd> 
<dt>Inbox:</dt> 
<dd>To determine the inbox.</dd> 
<dt>Folder-Protect:</dt> 
<dd>To set mode when creating a new folder.</dd> 
<dt>Msg-Protect:</dt> 
<dd>To set mode when creating a new message and audit-file.</dd> 
<dt>Unseen-Sequence:</dt> 
<dd>To name sequences denoting unseen messages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhmail/">mhmail</a></i>(1), <i><a href="/docs/linux/man/1-scan/">scan</a></i>(1), <i><a href="/docs/linux/man/5-mh-mail/">mh-mail</a></i>(5), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i>mhlogin</i>(1), <i><a href="/docs/linux/man/8-post/">post</a></i>(8), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>defaulted by “Inbox” above.</dd> 
<dt>-noaudit</dt> 
 
<dt>-changecur</dt> 
 
<dt>-format</dt> 
<dd>As described above.</dd> 
<dt>-nosilent</dt> 
 
<dt>-nosasl</dt> 
 
<dt>-notruncate</dt> 
<dd>Unless <b>-file</b> <i>name</i> is given.</dd> 
<dt>-width</dt> 
<dd>The width of the terminal.</dd>
</dl> <h2>CONTEXT</h2>
<p>The folder into which messages are being incorporated will become the current folder. The first message incorporated will become the current message, unless the <b>-nochangecur</b> option is specified. This leaves the context ready for a <b>show</b> of the first new message.</p>
