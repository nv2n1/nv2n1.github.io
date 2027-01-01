---

title: "mbsync(1)"
name: "mbsync"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbsync/"
description: "mbsync – synchronize IMAP4 and Maildir mailboxes"
---

<p>mbsync – synchronize IMAP4 and Maildir mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>mbsync [options ...] {{channel[:box[{,|\n}...]]|group} ...|-a}
mbsync --list-stores [options ...] [store ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mbsync</b> is a command line application which synchronizes mailboxes; currently Maildir and IMAP4 mailboxes are supported. New messages, message deletions and flag changes can be propagated both ways; the operation set can be selected in a fine-grained manner. <br/> Synchronization is based on unique message identifiers (UIDs), so no identification conflicts can occur (unlike with some other mail synchronizers). OTOH, <b>mbsync</b> is susceptible to UID validity changes (but will recover just fine if the change is unfounded). Synchronization state is kept in one local text file per mailbox pair; these files are protected against concurrent <b>mbsync</b> processes. Mailboxes can be safely modified while <b>mbsync</b> operates (see <b>INHERENT PROBLEMS</b> below for a minor exception). Multiple replicas of each mailbox can be maintained.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Read configuration from <i>file</i>. By default, the configuration is read from $XDG_CONFIG_HOME/isyncrc, and if that does not exist, ~/.mbsyncrc is tried in turn. $XDG_CONFIG_HOME defaults to ~/.config if not set.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Select all configured Channels. Any Channel/Group specifications on the command line are ignored.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Don't synchronize anything, but list all mailboxes in the selected Channels and exit.</dd> 
<dt><b>-ls</b>, <b>--list-stores</b></dt> 
<dd>Don't synchronize anything, but list all mailboxes in the selected Stores and exit. If no Stores are specified, all configured ones are listed. These are raw Store contents, not filtered by any Channel's <b>Patterns</b>. This option may be used to verify each Store's configuration.</dd> 
<dt><b>-C</b>[<b>f</b>][<b>n</b>], <b>--create</b>[<b>-far</b>|<b>-near</b>]</dt> 
<dd>Override any <b>Create</b> options from the config file. See below.</dd> 
<dt><b>-R</b>[<b>f</b>][<b>n</b>], <b>--remove</b>[<b>-far</b>|<b>-near</b>]</dt> 
<dd>Override any <b>Remove</b> options from the config file. See below.</dd> 
<dt><b>-X</b>[<b>f</b>][<b>n</b>], <b>--expunge</b>[<b>-far</b>|<b>-near</b>]</dt> 
<dd>Override any <b>Expunge</b> options from the config file. See below.</dd> 
<dt>{<b>-n</b>|<b>-o</b>|<b>-u</b>|<b>-g</b>|<b>-f</b>|<b>-0</b>|<b>-F</b>}, {<b>--new</b>|<b>--old</b>|<b>--upgrade</b>|<b>--gone</b>|<b>--flags</b>|<b>--noop</b>|<b>--full</b>}</dt> 
 
<dt>{<b>-L</b>|<b>-H</b>}[<b>n</b>][<b>o</b>][<b>u</b>][<b>g</b>][<b>f</b>], {<b>--pull</b>|<b>--push</b>}[<b>-new</b>|<b>-old</b>|<b>-upgrade</b>|<b>-gone</b>|<b>-flags</b>]</dt> 
<dd>Override any <b>Sync</b> options from the config file. See below.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a summary of command line options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-y</b>, <b>--dry-run</b></dt> 
<dd>Enter simulation mode: the Channel status is queried and all required operations are determined, but no modifications are actually made to either the mailboxes or the state files.</dd> 
<dt><b>-e</b>, <b>--ext-exit</b></dt> 
<dd>Return an extended exit code: Add 32 or 64 to the code if any modifications were made on the far or near side, respectively; these are not mutually exclusive, so the code may be 96 if changes were both pushed and pulled. An error may be reported at the same time, so the code may be for example 65 if some changes were successfully pulled, while others failed.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enable <i>verbose</i> mode, which displays what is currently happening.</dd> 
<dt><b>-D</b>[<b>C</b>][<b>d</b>|<b>D</b>][<b>m</b>][<b>M</b>][<b>n</b>|<b>N</b>][<b>s</b>]], <b>--debug</b>[<b>-crash</b>|<b>-driver</b>|<b>-driver-all</b>|<b>-maildir</b>|<b>-main</b>|<b>-net</b>|<b>-net-all</b>|<b>-sync</b>]</dt> 
<dd>Enable debugging categories: <br/> <b>C</b>, <b>crash</b> - use built-in crash handler <br/> <b>d</b>, <b>driver</b> - print driver calls (metadata only) <br/> <b>D</b>, <b>driver-all</b> - print driver calls (including messages) <br/> <b>m</b>, <b>maildir</b> - print maildir debug info <br/> <b>M</b>, <b>main</b> - print main debug info <br/> <b>n</b>, <b>net</b> - print network traffic (protocol only) <br/> <b>N</b>, <b>net-all</b> - print network traffic (including payloads) <br/> <b>s</b>, <b>sync</b> - print synchronization debug info <br/> All categories except <b>crash</b> implicitly enable <i>verbose</i> mode. Without category specification, all categories except net-all are enabled.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress progress counters (this is implicit if stdout is no TTY, or any debugging categories are enabled), notices, and the summary. If specified twice, suppress warning messages as well.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration file is mandatory; <b>mbsync</b> will not run without it. Lines starting with a hash mark (<b>#</b>) are comments and are ignored entirely. Configuration items are keywords followed by one or more arguments; arguments containing spaces must be enclosed in double quotes (<b>&quot;</b>), and literal double quotes and backslashes (<b>\</b>) must be backslash-escaped. All keywords (including those used as arguments) are case-insensitive. Bash-like home directory expansion using the tilde (<b>~</b>) is supported in all options which represent local paths. The reference point for relative local paths is the configuration file's containing directory. There are a few global options, the others apply to particular sections. Sections begin with a section-starting keyword and are terminated by an empty line or end of file. Every section defines an object with an identifier unique within that object class.</p>
<p>There are two basic object classes: Stores and Channels. A Store defines a collection of mailboxes; basically a folder, either local or remote. A Channel connects two Stores, describing the way the two are synchronized. <br/> There are two auxiliary object classes: Accounts and Groups. An Account describes the connection part of network Stores, so server configurations can be shared between multiple Stores. A Group aggregates multiple Channels to save typing on the command line.</p>
<p>File system locations (in particular, <b>Path</b> and <b>Inbox</b>) use the Store's internal path separators, which may be slashes, periods, etc., or even combinations thereof. <br/> Mailbox names, OTOH, always use canonical path separators, which are Unix-like forward slashes.</p> <h3>All Stores</h3>
<p>These options can be used in all supported Store types. <br/> The term &quot;opposite Store&quot; refers to the other Store within a Channel. <br/> The special mailbox <b>INBOX</b> exists in every Store; its physical location in the file system is Store type specific.</p>
<dl> 
<dt><b>Path</b> <i>path</i></dt> 
<dd>The location of the Store in the (server's) file system. If this is no absolute path, the reference point is Store type specific. This string is prepended to the mailbox names addressed in this Store, but is not considered part of them; this is important for <b>Patterns</b> and <b>Create</b> in the Channels section. Note that you <b>must</b> append a slash if you want to specify an entire directory. (Default: none)</dd> 
<dt><b>MaxSize</b> <i>size</i>[<b>k</b>|<b>m</b>][<b>b</b>]</dt> 
<dd>Messages larger than <i>size</i> will have only a small placeholder message propagated into this Store. This is useful for avoiding downloading messages with large attachments unless they are actually needed. To upgrade the placeholder to the full message, it must be flagged, and the <b>Upgrade</b> operation executed. Caveats: Setting a size limit on a Store you never read directly (which is typically the case for servers) is not recommended, as you may never notice that affected messages were not propagated to it. Also, as flagging is (ab-)used to request an upgrade, changes to the message's flagging state will not be propagated in either direction until after the placeholder is upgraded. <br/> <b>K</b> and <b>M</b> can be appended to the size to specify KiBytes resp. MeBytes instead of bytes. <b>B</b> is accepted but superfluous. If <i>size</i> is 0, the maximum message size is <b>unlimited</b>. (Default: <i>0</i>)</dd> 
<dt><b>MapInbox</b> <i>mailbox</i></dt> 
<dd>Create a virtual mailbox (relative to <b>Path</b>) which aliases the <b>INBOX</b>. Makes sense in conjunction with <b>Patterns</b> in the Channels section, though with a Maildir near side, you probably want to place <b>Inbox</b> under <b>Path</b> instead. This virtual mailbox does not support subfolders.</dd> 
<dt><b>Flatten</b> <i>delim</i></dt> 
<dd>Flatten the hierarchy within this Store by substituting the canonical hierarchy delimiter <b>/</b> with <i>delim</i>. This can be useful when the MUA used to access the Store provides suboptimal handling of hierarchical mailboxes, as is the case with <b>Mutt</b>. A common choice for the delimiter is <b>.</b>. <br/> Note that flattened sub-folders of the <b>INBOX</b> always end up under <b>Path</b>, including the &quot;INBOX<i>delim</i>&quot; prefix.</dd> 
<dt><b>Trash</b> <i>mailbox</i></dt> 
<dd>Specifies a mailbox (relative to <b>Path</b>) to copy deleted messages to prior to expunging. See <b>RECOMMENDATIONS</b> and <b>INHERENT PROBLEMS</b> below. (Default: none)</dd> 
<dt><b>TrashNewOnly</b> <b>yes</b>|<b>no</b></dt> 
<dd>When trashing, copy only not yet propagated messages. This makes sense if the opposite Store has a <b>Trash</b> as well (with <b>TrashNewOnly</b> <b>no</b>). (Default: <b>no</b>)</dd> 
<dt><b>TrashRemoteNew</b> <b>yes</b>|<b>no</b></dt> 
<dd>When expunging the opposite Store, copy not yet propagated messages to this Store's <b>Trash</b>. When using this, the opposite Store does not need an own <b>Trash</b> at all, yet all messages are archived. (Default: <b>no</b>)</dd>
</dl> <h3>Maildir Stores</h3>
<p>The reference point for relative <b>Path</b>s is the configuration file's containing directory.</p>
<p>As <b>mbsync</b> needs UIDs, but no standardized UID storage scheme exists for Maildir, <b>mbsync</b> supports two schemes, each with its pros and cons. <br/> The <b>native</b> scheme is stolen from the latest Maildir patches to <b>c-client</b> and is therefore compatible with <b>pine</b>. The UID validity is stored in a file named .uidvalidity; the UIDs are encoded in the file names of the messages. <br/> The <b>alternative</b> scheme is based on the UID mapping used by <b>isync</b> versions 0.8 and 0.9.x. The invariant parts of the file names of the messages are used as keys into a Berkeley database named .isyncuidmap.db, which holds the UID validity as well. <br/> The <b>native</b> scheme is faster, more space efficient, endianness independent and &quot;human readable&quot;, but will be disrupted if a message is copied from another mailbox without getting a new file name; this would result in duplicated UIDs sooner or later, which in turn results in a UID validity change, making synchronization fail. The <b>alternative</b> scheme would fail if a MUA changed a message's file name in a part <b>mbsync</b> considers invariant; this would be interpreted as a message deletion and a new message, resulting in unnecessary traffic. <br/> <b>Mutt</b> is known to work fine with both schemes. <br/> Use <b>mdconvert</b> to convert mailboxes from one scheme to the other.</p>
<dl> 
<dt><b>MaildirStore</b> <i>name</i></dt> 
<dd>Define the Maildir Store <i>name</i>, opening a section for its parameters.</dd> 
<dt><b>AltMap</b> <b>yes</b>|<b>no</b></dt> 
<dd>Use the <b>alternative</b> UID storage scheme for mailboxes in this Store. This does not affect mailboxes that do already have a UID storage scheme; use <b>mdconvert</b> to change it. See <b>RECOMMENDATIONS</b> below. (Default: <b>no</b>)</dd> 
<dt><b>Inbox</b> <i>path</i></dt> 
<dd>The location of the <b>INBOX</b>. This is <i>not</i> relative to <b>Path</b>, but it is allowed to place the <b>INBOX</b> inside the <b>Path</b>. (Default: <i>~/Maildir</i>)</dd> 
<dt><b>InfoDelimiter</b> <i>delim</i></dt> 
<dd>The character used to delimit the info field from a message's basename. The Maildir standard defines this to be the colon, but this is incompatible with DOS/Windows file systems. (Default: the value of <b>FieldDelimiter</b>)</dd> 
<dt><b>SubFolders</b> <b>Verbatim</b>|<b>Maildir++</b>|<b>Legacy</b></dt> 
<dd>The on-disk folder naming style used for hierarchical mailboxes. This option has no effect when <b>Flatten</b> is used. <br/> Suppose mailboxes with the canonical paths <b>top/sub/subsub</b> and <b>INBOX/sub/subsub</b>, the styles will yield the following on-disk paths: <br/> <b>Verbatim</b> - <i>Path</i><b>/top/sub/subsub</b> and <i>Inbox</i><b>/sub/subsub</b> (this is the style you probably want to use) <br/> <b>Maildir++</b> - <i>Inbox</i><b>/.top.sub.subsub</b> and <i>Inbox</i><b>/..sub.subsub</b> (this style is compatible with Courier and Dovecot - but note that the mailbox metadata format is <i>not</i> compatible). Note that attempts to set <b>Path</b> are rejected in this mode. <br/> <b>Legacy</b> - <i>Path</i><b>/top/.sub/.subsub</b> and <i>Inbox</i><b>/.sub/.subsub</b> (this is <b>mbsync</b>'s historical style) <br/> (Default: unset; will error out when sub-folders are encountered)</dd>
</dl> <h3>IMAP4 Accounts</h3>
<dl> 
<dt><b>IMAPAccount</b> <i>name</i></dt> 
<dd>Define the IMAP4 Account <i>name</i>, opening a section for its parameters.</dd> 
<dt><b>Host</b> <i>host</i></dt> 
<dd>Specify the DNS name or IP address of the IMAP server. <br/> If <b>Tunnel</b> is used, this setting is needed only if <b>TLSType</b> is not <b>None</b> and <b>CertificateFile</b> is not used, in which case the host name is used for certificate subject verification.</dd> 
<dt><b>Port</b> <i>port</i></dt> 
<dd>Specify the TCP port number of the IMAP server. (Default: 143 for IMAP, 993 for IMAPS) <br/> If <b>Tunnel</b> is used, this setting is ignored.</dd> 
<dt><b>Timeout</b> <i>timeout</i></dt> 
<dd>Specify the connect and data timeout for the IMAP server in seconds. Zero means unlimited. (Default: <i>20</i>)</dd> 
<dt><b>User</b> <i>username</i></dt> 
<dd>Specify the login name on the IMAP server.</dd> 
<dt><b>UserCmd</b> [<b>+</b>]<i>command</i></dt> 
<dd>Specify a shell command to obtain a user rather than specifying a user directly. This allows you to script retrieving user names. <br/> The command must produce exactly one line on stdout; the trailing newline is optional. Prepend <b>+</b> to the command to indicate that it produces TTY output (e.g., a prompt); failure to do so will merely produce messier output. Remember to backslash-escape double quotes and backslashes embedded into the command.</dd> 
<dt><b>Pass</b> <i>password</i></dt> 
<dd>Specify the password for <i>username</i> on the IMAP server. Note that this option is <i>not</i> required. If neither a password nor a password command is specified in the configuration file, <b>mbsync</b> will prompt you for a password.</dd> 
<dt><b>PassCmd</b> [<b>+</b>]<i>command</i></dt> 
<dd>Specify a shell command to obtain a password rather than specifying a password directly. This allows you to use password files and agents. <br/> See <b>UserCmd</b> above for details.</dd> 
<dt><b>UseKeychain</b> <b>yes</b>|<b>no</b></dt> 
<dd>Whether to use the macOS Keychain to obtain the password. (Default: <b>no</b>)</dd>
<dd>The necessary keychain item can be created this way:</dd><dd><b>security add-internet-password -r imap -s</b> <i>Host</i> <b>-a</b> <i>User</i> <b>-w</b> <i>password</i> [ <b>-T</b> <i>/path/to/mbsync</i> ]</dd></dl> <dl> 
<dt><b>Tunnel</b> <i>command</i></dt> 
<dd>Specify a command to run to establish a connection rather than opening a TCP socket. This allows you to run an IMAP session over an SSH tunnel, for example.</dd> 
<dt><b>AuthMechs</b> <i>type</i> ...</dt> 
<dd>The list of acceptable authentication mechanisms. In addition to the mechanisms listed in the SASL registry (link below), the legacy IMAP <b>LOGIN</b> mechanism is known. The wildcard <b>*</b> represents all mechanisms that are deemed secure enough for the current <b>TLSType</b> setting. The actually used mechanism is the most secure choice from the intersection of this list, the list supplied by the server, and the installed SASL modules. (Default: <b>*</b>)</dd> 
<dt><b>TLSType</b> {<b>None</b>|<b>STARTTLS</b>|<b>IMAPS</b>}</dt> 
<dd>Select the connection security/encryption method: <br/> <b>None</b> - no security. This is the default when <b>Tunnel</b> is set, as tunnels are usually secure. <br/> <b>STARTTLS</b> - security is established via the STARTTLS extension after connecting the regular IMAP port 143. Most servers support this, so it is the default (unless a tunnel is used). <br/> <b>IMAPS</b> - security is established by starting TLS negotiation right after connecting the secure IMAP port 993.</dd> 
<dt><b>TLSVersions</b> {<b>+</b>|<b>-</b>}{<b>1.0</b>|<b>1.1</b>|<b>1.2</b>|<b>1.3</b>} ...</dt> 
<dd>Add/remove the specified TLS versions to/from the set of acceptable choices. Use old versions only when the server has problems with newer ones. Note that new versions are automatically enabled as soon as OpenSSL supports them, even if <b>mbsync</b> does not recognize them yet. (Default: All starting with 1.2).</dd> 
<dt><b>SystemCertificates</b> <b>yes</b>|<b>no</b></dt> 
<dd>Whether the system's default CA (certificate authority) certificate store should be used to verify certificate trust chains. Disable this if you want to trust only hand-picked certificates. (Default: <b>yes</b>)</dd> 
<dt><b>CertificateFile</b> <i>path</i></dt> 
<dd>File containing additional X.509 certificates used to verify server identities. It may contain two types of certificates:</dd>
</dl> <dl> 
<dt>Host</dt> 
<dd>These certificates are matched only against the received server certificate itself. They are always trusted, regardless of validity. A typical use case would be forcing acceptance of an expired certificate. <br/> These certificates may be obtained using the <b>mbsync-get-cert</b> tool; make sure to verify their fingerprints before trusting them, or transfer them securely from the server's network (if it can be trusted beyond the server itself).</dd> 
<dt>CA</dt> 
<dd>These certificates are used as trust anchors when building the certificate chain for the received server certificate. They are used to supplant or supersede the system's trust store, depending on the <b>SystemCertificates</b> setting; it is not necessary and not recommended to specify the system's trust store itself here. The trust chains are fully validated.</dd>
</dl> <dl> 
<dt><b>ClientCertificate</b> <i>path</i></dt> 
<dd>File containing a client certificate to send to the server. <b>ClientKey</b> should also be specified. <br/> Note that client certificate verification is usually not required, so it is unlikely that you need this option.</dd> 
<dt><b>ClientKey</b> <i>path</i></dt> 
<dd>File containing the private key corresponding to <b>ClientCertificate</b>.</dd> 
<dt><b>CipherString</b> <i>string</i></dt> 
<dd>Specify OpenSSL cipher string for connections secured with TLS up to version 1.2 (but not 1.3 and above). The format is described in <b>ciphers</b>(1). (Default: empty, which implies system wide policy).</dd> 
<dt><b>PipelineDepth</b> <i>depth</i></dt> 
<dd>Maximum number of IMAP commands which can be simultaneously in flight. Setting this to <i>1</i> disables pipelining. This is mostly a debugging option, but may also be used to limit average bandwidth consumption (GMail may require this if you have a very fast connection), or to spare flaky servers like M$ Exchange. (Default: <i>unlimited</i>)</dd> 
<dt><b>DisableExtension</b>[<b>s</b>] <i>extension</i> ...</dt> 
<dd>Disable the use of specific IMAP extensions. This can be used to work around bugs in servers (and possibly <b>mbsync</b> itself). (Default: empty)</dd>
</dl> <h3>IMAP Stores</h3>
<p>The reference point for relative <b>Path</b>s is whatever the server likes it to be; probably the user's $HOME or $HOME/Mail on that server. The location of <b>INBOX</b> is up to the server as well and is usually irrelevant.</p>
<dl> 
<dt><b>IMAPStore</b> <i>name</i></dt> 
<dd>Define the IMAP4 Store <i>name</i>, opening a section for its parameters.</dd> 
<dt><b>Account</b> <i>account</i></dt> 
<dd>Specify which IMAP4 Account to use. Instead of defining an Account and referencing it here, it is also possible to specify all the Account options directly in the Store's section - this makes sense if an Account is used for one Store only anyway.</dd> 
<dt><b>UseNamespace</b> <b>yes</b>|<b>no</b></dt> 
<dd>Selects whether the server's first &quot;personal&quot; NAMESPACE should be prefixed to mailbox names. Disabling this makes sense for some broken IMAP servers. This option is meaningless if a <b>Path</b> was specified. (Default: <b>yes</b>)</dd> 
<dt><b>PathDelimiter</b> <i>delim</i></dt> 
<dd>Specify the server's hierarchy delimiter. (Default: taken from the server's first &quot;personal&quot; NAMESPACE) <br/> Do <i>not</i> abuse this to re-interpret the hierarchy. Use <b>Flatten</b> instead.</dd> 
<dt><b>SubscribedOnly</b> <b>yes</b>|<b>no</b></dt> 
<dd>Selects whether to synchronize only mailboxes that are subscribed to on the IMAP server. In technical terms, if this option is set, <b>mbsync</b> will use the IMAP command LSUB instead of LIST to look for mailboxes in this Store. This option make sense only in conjunction with <b>Patterns</b>. (Default: <b>no</b>)</dd>
</dl> <h3>Channels</h3>
<dl> 
<dt><b>Channel</b> <i>name</i></dt> 
<dd>Define the Channel <i>name</i>, opening a section for its parameters.</dd> 
<dt>{<b>Far</b>|<b>Near</b>} <b>:</b><i>store</i><b>:</b>[<i>mailbox</i>]</dt> 
<dd>Specify the far resp. near side Store to be connected by this Channel. If <b>Patterns</b> are specified, <i>mailbox</i> is interpreted as a prefix which is not matched against the patterns, and which is not affected by mailbox list overrides. Otherwise, if <i>mailbox</i> is omitted, <b>INBOX</b> is assumed.</dd> 
<dt><b>Pattern</b>[<b>s</b>] [<b>!</b>]<i>pattern</i> ...</dt> 
<dd>Instead of synchronizing only one mailbox pair, synchronize all mailboxes that match the <i>pattern</i>(s). The mailbox names are the same on the far and near side. Patterns are IMAP4 patterns, i.e., <b>*</b> matches anything and <b>%</b> matches anything up to the next hierarchy delimiter. Prepending <b>!</b> to a pattern makes it an exclusion. Multiple patterns can be specified (either by supplying multiple arguments or by using <b>Pattern</b> multiple times); later matches take precedence. <br/> Note that <b>INBOX</b> is not matched by wildcards, unless it lives under <b>Path</b>. <br/> The mailbox list selected by <b>Patterns</b> can be overridden by a mailbox list in a Channel reference (a <b>Group</b> specification or the command line). <br/> Example: &quot;<b>Patterns</b> <i>% !Trash</i>&quot;</dd> 
<dt><b>MaxSize</b> <i>size</i>[<b>k</b>|<b>m</b>][<b>b</b>]</dt> 
<dd>Analogous to the homonymous option in the Stores section, but applies equally to Far and Near. Note that this actually modifies the Stores, so take care not to provide conflicting settings if you use the Stores in multiple Channels.</dd> 
<dt><b>MaxMessages</b> <i>count</i></dt> 
<dd>Sets the maximum number of messages to keep in each near side mailbox. This is useful for mailboxes where you keep a complete archive on the server, but want to mirror only the last messages (for instance, for mailing lists). The messages that were the first to arrive in the mailbox (independently of the actual date of the message) will be deleted first. Messages that are flagged (marked as important) and (by default) unread messages will not be automatically deleted. If <i>count</i> is 0, the maximum number of messages is <b>unlimited</b> (Global default: <i>0</i>).</dd> 
<dt><b>ExpireUnread</b> <b>yes</b>|<b>no</b></dt> 
<dd>Selects whether unread messages should be affected by <b>MaxMessages</b>. Normally, unread messages are considered important and thus never expired. This ensures that you never miss new messages even after an extended absence. However, if your archive contains large amounts of unread messages by design, treating them as important would practically defeat <b>MaxMessages</b>. In this case you need to enable this option. (Global default: <b>no</b>).</dd> 
<dt><b>ExpireSide</b> <b>Far</b>|<b>Near</b></dt> 
<dd>Selects on which side messages should be expired when <b>MaxMessages</b> is configured. (Global default: <b>Near</b>).</dd> 
<dt><b>Sync</b> {<b>None</b>|[<b>Pull</b>] [<b>Push</b>] [<b>New</b>] [<b>Old</b>] [<b>Upgrade</b>] [<b>Gone</b>] [<b>Flags</b>] [<b>Full</b>]}</dt> 
<dd>Select the synchronization operation(s) to perform: <br/> <b>Pull</b> - propagate changes from far to near side. <br/> <b>Push</b> - propagate changes from near to far side. <br/> <b>New</b> - propagate newly appeared messages. <br/> <b>Old</b> - propagate previously skipped, failed, and expired messages. This has a (relatively) high cost and may repeatedly produce error messages, so it always must be specified explicitly. <br/> <b>Upgrade</b> - upgrade placeholders to full messages. Useful only with a configured <b>MaxSize</b>. <br/> <b>Gone</b> - propagate message disappearances. This applies only to messages that are actually gone, i.e., were expunged. The affected messages in the opposite Store are marked as deleted only, i.e., they won't be really deleted until that Store is expunged. <br/> <b>Flags</b> - propagate flag changes. Note that Deleted/Trashed is a flag as well; this is particularly interesting if you use <b>mutt</b> with the maildir_trash option. <br/> <b>Full</b> - alias for &quot;<b>New</b> <b>Upgrade</b> <b>Gone</b> <b>Flags</b>&quot;. This is the global default. <br/> <b>None</b> (<b>--noop</b> on the command line) - don't propagate anything. Useful if you want to expunge only.</dd>
<dd><b>Pull</b> and <b>Push</b> are direction flags, while <b>New</b>, <b>Old</b>, <b>Upgrade</b>, <b>Gone</b>, and <b>Flags</b> are type flags. The two flag classes make up a two-dimensional matrix (a table). Its cells are the individual actions to perform. There are two styles of asserting the cells: <br/> In the first style, the flags select entire rows/colums in the matrix. Only the cells which are selected both horizontally and vertically are asserted. Specifying no direction is like specifying both directions, and specifying no type is like specifying <b>Full</b>. For example, &quot;<b>Sync</b> <b>Pull</b> <b>New</b> <b>Flags</b>&quot; will propagate new messages and flag changes from the far side to the near side, &quot;<b>Sync</b> <b>New</b> <b>Gone</b>&quot; will propagate message arrivals and deletions both ways, and &quot;<b>Sync</b> <b>Push</b>&quot; will propagate all changes from the near side to the far side. <br/> In the second style, direction flags are concatenated with type flags; every compound flag immediately asserts a cell in the matrix. In addition to at least one compound flag, the individual flags can be used as well, but as opposed to the first style, they immediately assert all cells in their respective row/column (with the exception of <b>Old</b>). For example, &quot;<b>Sync</b> <b>PullNew</b> <b>PullGone</b> <b>Push</b>&quot; will propagate message arrivals and deletions from the far side to the near side and any changes (except old messages) from the near side to the far side. <br/> Note that it is not allowed to assert a cell in two ways, e.g. &quot;<b>Sync</b> <b>PullNew</b> <b>Pull</b>&quot; and &quot;<b>Sync</b> <b>PullNew</b> <b>Gone</b> <b>Push</b>&quot; induce error messages. <br/> <b>None</b> may not be combined with any other operation.</dd></dl>
<dl> 
<dt><b>Create</b> {<b>None</b>|<b>Far</b>|<b>Near</b>|<b>Both</b>}</dt> 
<dd>Automatically create missing mailboxes [on the far/near side]. Otherwise print an error message and skip that mailbox pair if a mailbox and the corresponding sync state does not exist. (Global default: <b>None</b>)</dd> 
<dt><b>Remove</b> {<b>None</b>|<b>Far</b>|<b>Near</b>|<b>Both</b>}</dt> 
<dd>Propagate mailbox deletions [to the far/near side]. Otherwise print an error message and skip that mailbox pair if a mailbox does not exist but the corresponding sync state does. <br/> For MailDir mailboxes it is sufficient to delete the cur/ subdirectory to mark them as deleted. This ensures compatibility with <b>SyncState *</b>. <br/> Note that for safety, non-empty mailboxes are never deleted. <br/> (Global default: <b>None</b>)</dd> 
<dt><b>Expunge</b> {<b>None</b>|<b>Far</b>|<b>Near</b>|<b>Both</b>}</dt> 
<dd>Permanently remove all messages [on the far/near side] which are marked for deletion. Mutually exclusive with <b>ExpungeSolo</b> for the same side. See <b>RECOMMENDATIONS</b> below. (Global default: <b>None</b>)</dd> 
<dt><b>ExpungeSolo</b> {<b>None</b>|<b>Far</b>|<b>Near</b>|<b>Both</b>}</dt> 
<dd>Permanently remove all messages [on the far/near side] which are both marked for deletion and have no corresponding message in the opposite Store. Together with <b>Sync Gone</b>, this allows actual mirroring of expunges. Note, however, that this makes sense only if nothing else expunges the other messages which are marked for deletion. Also note that this does not work for IMAP Stores which do not support the UIDPLUS extension. Mutually exclusive with <b>Expunge</b> for the same side. (Global default: <b>None</b>)</dd> 
<dt><b>CopyArrivalDate</b> {<b>yes</b>|<b>no</b>}</dt> 
<dd>Selects whether their arrival time should be propagated together with the messages. Enabling this makes sense in order to keep the time stamp based message sorting intact. Note that IMAP does not guarantee that the time stamp (termed <b>internal</b> <b>date</b>) is actually the arrival time, but it is usually close enough. (Global default: <b>no</b>)</dd>
</dl>
<p><b>Sync</b>, <b>Create</b>, <b>Remove</b>, <b>Expunge</b>, <b>ExpungeSolo</b>, <b>MaxMessages</b>, <b>ExpireUnread</b>, <b>ExpireSide</b>, and <b>CopyArrivalDate</b> can be used before any section for a global effect. The global settings are overridden by Channel-specific options, which in turn are overridden by command line switches.</p>
<dl> 
<dt><b>SyncState</b> {<b>*</b>|<i>path</i>}</dt> 
<dd>Set the location of this Channel's synchronization state files. <b>*</b> means that the state should be saved in a file named .mbsyncstate in the near side mailbox itself; this has the advantage that you do not need to handle the state file separately if you delete the mailbox, but it works only with Maildir mailboxes, obviously. Otherwise this is interpreted as a string to prepend to the near side mailbox name to make up a complete path. Note that you <b>must</b> append a slash if you want to specify a directory. <br/> This option can be used outside any section for a global effect. In this case the appended string is made up according to the pattern <b>:</b><i>far-store</i><b>:</b><i>far-box</i><b>_:</b><i>near-store</i><b>:</b><i>near-box</i> (see also <b>FieldDelimiter</b> below). <br/> (Global default: <i>$XDG_STATE_HOME/isync/</i>, with a fallback to <i>~/.mbsync/</i> if only that exists. $XDG_STATE_HOME defaults to ~/.local/state if not set.)</dd>
</dl> <h3>Groups</h3>
<dl> 
<dt><b>Group</b> <i>name</i> [<i>channel</i>[<b>:</b><i>box</i>[<b>,</b>...]]] ...</dt> 
<dd>Define the Group <i>name</i>, opening a section for its parameters. Note that even though Groups have an own namespace, they will &quot;hide&quot; Channels with the same name on the command line. <br/> One or more Channels can be specified on the same line. <br/> If you supply one or more <i>box</i>es to a <i>channel</i>, they will be used instead of what is specified in the Channel's Patterns. The same can be done on the command line, except that there newlines can be used as mailbox name separators as well.</dd> 
<dt><b>Channel</b>[<b>s</b>] <i>channel</i>[<b>:</b><i>box</i>[<b>,</b>...]] ...</dt> 
<dd>Add the specified Channels to the Group. This option can be specified multiple times within a Group.</dd>
</dl> <h3>Global Options</h3>
<dl> 
<dt><b>FSync</b> <b>yes</b>|<b>no</b></dt> 
<dd>Selects whether <b>mbsync</b> performs forced flushing, which determines the level of data safety after system crashes and power outages. Disabling it is reasonably safe for file systems which are mounted with data=ordered mode. Enabling it is a wise choice for file systems mounted with data=writeback, in particular modern systems like ext4, btrfs and xfs. The performance impact on older file systems may be disproportionate. (Default: <b>yes</b>)</dd> 
<dt><b>FieldDelimiter</b> <i>delim</i></dt> 
<dd>The character to use to delimit fields in the string appended to a global <b>SyncState</b>. <b>mbsync</b> prefers to use the colon, but this is incompatible with DOS/Windows file systems. This option is meaningless for <b>SyncState</b> if the latter is <b>*</b>, obviously. However, it also determines the default of <b>InfoDelimiter</b>. (Global default: <i>;</i> on Windows, <i>:</i> everywhere else)</dd> 
<dt><b>BufferLimit</b> <i>size</i>[<b>k</b>|<b>m</b>][<b>b</b>]</dt> 
<dd>The per-Channel, per-direction instantaneous memory usage above which <b>mbsync</b> will refrain from using more memory. Note that this is no absolute limit, as even a single message can consume more memory than this. (Default: <i>10M</i>)</dd>
</dl> <h2>CONSOLE OUTPUT</h2>
<p>If <b>mbsync</b>'s output is connected to a console, it will print progress counters by default. The output will look like this:</p>
<p> <br/> C: 1/2 B: 3/4 F: +13/13 *23/42 #0/0 -0/0 N: +0/7 *0/0 #0/0 -0/0 <br/>
</p>
<p>This represents the cumulative progress over Channels, boxes, and messages affected on the far and near side, respectively. The message counts represent added messages, messages with updated flags, trashed messages, and expunged messages, respectively. No attempt is made to calculate the totals in advance, so they grow over time as more information is gathered.</p>
<p>Irrespective of output redirection, <b>mbsync</b> will print a summary of the above upon completion, except in quiet mode.</p> <h2>RECOMMENDATIONS</h2>
<p>Make sure your IMAP server does not auto-expunge deleted messages - it is slow, and semantically somewhat questionable. Specifically, Gmail needs to be configured not to do it.</p>
<p>By default, <b>mbsync</b> will not delete any messages - expunges are propagated by marking the messages as deleted in the opposite Store. Once you have verified that your setup works, you will typically want to set <b>Expunge</b> to <b>Both</b>, so that deletions become effective.</p>
<p><b>mbsync</b>'s built-in trash functionality relies on <b>mbsync</b> doing the expunging of deleted messages. This is the case when it propagates deletions of previously propagated messages, and the trash is on the target Store (typically your IMAP server). <br/> However, when you intend <b>mbsync</b> to trash messages which were not propagated yet, the MUA must mark the messages as deleted without expunging them (e.g., <b>Mutt</b>'s <b>maildir_trash</b> option). Note that most messages are propagated a long time before they are deleted, so this is a corner case you probably do not want to optimize for. This also implies that the <b>TrashNewOnly</b> and <b>TrashRemoteNew</b> options are typically not very useful.</p>
<p>If your server supports auto-trashing (as Gmail does), it is probably a good idea to rely on that instead of <b>mbsync</b>'s trash functionality. If you do that, and intend to synchronize the trash like other mailboxes, you should not use <b>mbsync</b>'s <b>Trash</b> option at all.</p>
<p>Use of the <b>Trash</b> option with M$ Exchange 2013 requires the use of <b>DisableExtension MOVE</b> due to a server bug.</p>
<p>When using the more efficient default UID mapping scheme, it is important that the MUA renames files when moving them between Maildir folders. Mutt always does that, while mu4e needs to be configured to do it: <br/> <br/> (setq mu4e-change-filenames-when-moving t) <br/> <br/> The general expectation is that a completely new filename is generated as if the message was new, but stripping the <b>,U=</b><i>xxx</i> infix is sufficient as well.</p> <h2>INHERENT PROBLEMS</h2>
<p>Changes done after <b>mbsync</b> has retrieved the message list will not be synchronised until the next time <b>mbsync</b> is invoked.</p>
<p>Using <b>Trash</b> on IMAP Stores without the UIDPLUS extension (notably, M$ Exchange up to at least 2010) bears a race condition: messages will be lost if they are marked as deleted after the message list was retrieved but before the mailbox is expunged. There is no risk as long as the IMAP mailbox is accessed by only one client (including <b>mbsync</b>) at a time.</p> <h2>FILES</h2>
<dl> 
<dt><b>$XDG_CONFIG_HOME/isyncrc</b> (usually <b>~/.config/isyncrc</b>)</dt> 
<dd>Default configuration file. See also the example file in the documentation directory.</dd> 
<dt><b>$XDG_STATE_HOME/isync/</b> (usually <b>~/.local/state/isync/</b>)</dt> 
<dd>Directory containing synchronization state files.</dd> 
<dt><b>~/.mbsyncrc</b></dt> 
<dd>Legacy configuration file.</dd> 
<dt><b>~/.mbsync/</b></dt> 
<dd>Legacy directory containing synchronization state files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mdconvert/">mdconvert</a>(1), <a href="/docs/linux/man/1-mutt/">mutt</a>(1), <a href="/docs/linux/man/5-maildir/">maildir</a>(5)</p>
<p>Up to date information on <b>mbsync</b> can be found at http://isync.sf.net/</p>
<p>SASL mechanisms are listed at http://www.iana.org/assignments/sasl-mechanisms/sasl-mechanisms.xhtml</p> <h2>AUTHORS</h2>
<p>Originally written by Michael R. Elkins, rewritten and currently maintained by Oswald Buddenhagen, contributions by many others; see the AUTHORS file for details.</p>
