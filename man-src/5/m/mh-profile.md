---
title: "mh-profile(5)"
name: "mh-profile"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-profile/"
description: "mh-profile, mh_profile – user customization for nmh message handler"
---

<p>mh-profile, mh_profile – user customization for nmh message handler</p> <h2>DESCRIPTION</h2>
<p>Each user of <b>nmh</b> is expected to have a file named <i>.mh-profile</i> in their home directory. This file contains a set of user parameters used by the <b>nmh</b> family of programs. Each entry in the file is of the format</p>

<p><i>profile-component</i>: <i>value</i></p>
<p>If the text of a profile entry is long, you may extend it across several real lines by indenting the continuation lines with leading spaces or tabs. Comments may be introduced by a line starting with `#:':</p>

<p><i>#</i>: This is a comment.</p>
<p>Blank lines are not permitted in <i>.mh-profile</i>. Shell quoting conventions are not available; each token is separated by whitespace.</p> <h3>Standard Profile Entries</h3>
<p>The possible profile components are exemplified below. The only mandatory entry is `Path:'. The others are optional; some have default values if they are not present. In the notation used below, (profile, default) indicates whether the information is kept in the user's <b>nmh</b> profile or <b>nmh</b> context, and indicates what the default value is. Note that a profile component can only appear once. Multiple appearances will trigger a warning that all appearances after the first are ignored.</p>
<p>Some MH programs, including <b>mhbuild</b>, <b>mhshow</b>, and <b>mhstore</b>, have specific profile components that are described in their respective man pages. Each component name specific to these programs begins with the name of the program and is followed by a dash.</p>
<p><b>Path</b>: Mail</p>
<p>Locates <b>nmh</b> transactions in directory “Mail”. A relative Path starts from the user's home directory. This is the only mandatory profile entry. (profile, no default)</p>
<p><b>locale</b>: locale</p>
<p>Set the locale for all <b>nmh</b> programs except <b>post</b>, <b>install-mh</b>, and <b>slocal</b>. See the LC_ALL, LC_CTYPE, and LANG variables in the &quot;ENVIRONMENT&quot; section below for a reference on how the locale is set if this profile component is not used.</p>
<p><b>context</b>: context</p>
<p>Declares the location of the <b>nmh</b> context file. This can be overridden by the environment variable MHCONTEXT. See the <b>HISTORY</b> section below. (profile, default: &lt;nmh-dir&gt;/context)</p>
<p><b>Current-Folder</b>: inbox</p>
<p>Keeps track of the current open folder. (context, default: folder specified by “Inbox”)</p>
<p><b>Inbox</b>: inbox</p>
<p>Defines the name of the default inbox. (profile, default: inbox)</p>
<p><b>Previous-Sequence</b>: <i>pseq</i></p>
<p>Names the sequence or sequences which should be defined as the `msgs' or `msg' argument given to any <b>nmh</b> command. If not present or empty, no such sequences are defined. Otherwise, for each name given, the sequence is first zeroed and then each message is added to the sequence. Read <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for the details about this sequence. (profile, no default)</p>
<p><b>Sequence-Negation</b>: not</p>
<p>Defines the string which, when prefixed to a sequence name, negates that sequence. Hence, “notseen” means all those messages that are not a member of the sequence “seen”. Read <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for the details. (profile, no default)</p>
<p><b>Unseen-Sequence</b>: unseen</p>
<p>Names the sequence or sequences which should be defined as those messages which are unread. The commands <b>inc</b>, <b>rcvstore</b>, <b>mhshow</b>, and <b>show</b> will add or remove messages from these sequences when they are incorporated or read. If not present or empty, no such sequences are defined. Otherwise, each message is added to, or removed from, each sequence name given. Read <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for the details about this sequence. (profile, no default)</p>
<p><b>mh-sequences</b>: .mh-sequences</p>
<p>The name of the file in each folder which defines public sequences. To disable the use of public sequences, leave the value portion of this entry blank. (profile, default: .mh-sequences)</p>
<p><b>atr-</b><i>seq</i><b>-</b><i>folder</i><b>:</b> 172 178-181 212</p>
<p>Keeps track of the private sequence called “seq” in the specified folder. Private sequences are generally used for read-only folders. See <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for details about private sequences. (context, no default)</p>
<p><b>Editor</b>: prompter</p>
<p>Defines the editor to be used by the commands <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b>. If not set, the value will be taken from the VISUAL and EDITOR environment variables. (profile, default: prompter)</p>
<p><b>Msg-Protect</b>: 600</p>
<p>An octal number which defines the permission bits for new message files. See <i><a href="/docs/linux/man/1-chmod/">chmod</a></i>(1) for an explanation of the octal number. Note that some filesystems, such as FAT32, do not support removal of read file permissions. (profile, default: 0600)</p>
<p><b>Folder-Protect</b>: 700</p>
<p>An octal number which defines the permission bits for new folder directories. See <i><a href="/docs/linux/man/1-chmod/">chmod</a></i>(1) for an explanation of the octal number. (profile, default: 700)</p>
<p><b>datalocking</b>: fcntl</p>
<p>The locking algorithm used to lock changes to any <b>nmh</b> data files, such as sequences or context. The locking algorithm is any one of the following entries:</p> <pre>fcntl dot flock lockf</pre> <p>Available locking algorithms can vary depending on the operating system. Note: currently, transactional locking is only supported on public sequences; see <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5) for more information. (profile, default: fcntl)</p> <p><i>program</i>: <i>default switches</i></p>
<p>Sets default switches to be used whenever the mh program <i>program</i> is invoked. For example, one could override the “Editor:” profile component when replying to messages by adding a component such as:</p>
<p>repl: -editor /bin/ed</p>
<p>(profile, no defaults)</p> <p><i>lasteditor</i><b>-next:</b> <i>nexteditor</i></p>
<p>Names “nexteditor” to be the default editor after using “lasteditor”. This takes effect at the “What now?” prompt in <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b>. After editing the draft with “lasteditor”, the default editor is set to be “nexteditor”. If the user types “edit” without any arguments to “What now?”, then “nexteditor” is used. (profile, no default)</p>
<p><b>Folder-Stack</b>: <i>folders</i></p>
<p>The contents of the folder-stack for the <b>folder</b> command. (context, no default)</p>
<p><b>Local-Mailbox</b>: Your Username &lt;user@some.host&gt;</p>
<p>Tells the MH programs what your local mailbox is. If set, it will be used by the default component files by programs like <b>comp</b> and <b>repl</b> to construct your default “From:” header. The text used here will be copied exactly to your “From:” header, so it should already be RFC 822 compliant. If this is set, the <b>Signature</b> profile entry is <i>not</i> used, so it should include a signature as well. (profile, default: userid@local.hostname)</p>
<p><b>Alternate-Mailboxes</b>: mh@uci-750a, bug-mh*</p>
<p>Tells <b>repl</b> and <b>scan</b> which additional addresses are yours. In this way, <b>repl</b> knows which addresses should be included in the reply, and <b>scan</b> knows if a message originated from you. Addresses must be separated by a comma, and the hostnames listed should be the “official” hostnames for the mailboxes you indicate, as local nicknames for hosts are not replaced with their official site names. For each address, if a host is not given, then that address on any host is considered to be you. In addition, an asterisk (`*') may appear at either or both ends of the mailbox and host to indicate wild-card matching. (profile, default: your user-id)</p>
<p><b>Aliasfile</b>: aliases <i>other-aliases</i></p>
<p>Indicates alias files for <b>ali</b>, <b>whom</b>, and <b>send</b>. This may be used instead of the <b>-alias</b> <i>file</i> switch. (profile, no default)</p>
<p><b>Draft-Folder</b>: drafts</p>
<p>Indicates a default draft folder for <b>comp</b>, <b>dist</b>, <b>forw</b>, <b>refile</b>, and <b>repl</b>. Read <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for details. (profile, no default)</p>
<p><b>digest-issue-</b><i>list</i><b>:</b> 1</p>
<p>Tells <b>forw</b> the last issue of the last volume sent for the digest <i>list</i>. (context, no default)</p>
<p><b>digest-volume-</b><i>list</i><b>:</b> 1</p>
<p>Tells <b>forw</b> the last volume sent for the digest <i>list</i>. (context, no default)</p>
<p><b>MailDrop</b>: .mail</p>
<p>Tells <b>inc</b> your mail drop, if different from the default. This is superseded by the environment variable MAILDROP. (profile, default: /var/mail/$USER)</p>
<p><b>Signature</b>: RAND MH System (agent: Marshall Rose)</p>
<p>Tells front-end programs such as <b>comp</b>, <b>forw</b>, and <b>repl</b> your mail signature. (This is not to be confused with a .signature that might be appended to mails.) This is superseded by the environment variable SIGNATURE. If SIGNATURE is not set and this profile entry is not present, the “gcos” field of the <i>/etc/passwd</i> file will be used. Your signature will be added to the address <b>send</b> puts in the “From:” header; do not include an address in the signature text. The “Local-Mailbox” profile component supersedes all of this. (profile, no default)</p>
<p><b>credentials</b>: legacy</p>
<p>Indicates how the username and password credentials will be retrieved for access to external servers, such as those that provide SMTP or POP service. The supported entry values are “legacy”, “file:<i>netrc</i>”, and “file-nopermcheck:<i>netrc</i>”. With “legacy”, or if there is no credentials entry, the username is the first of:</p>
<dl> 
<dt>1)</dt> 
<dd><b>-user</b> switch to <b>inc</b>, <b>msgchk</b>, <b>post</b>, <b>send</b>, or <b>whom</b> program</dd> 
<dt>2)</dt> 
<dd>the login name on the local machine</dd>
</dl> <p>The password for SMTP services is the first of:</p> <dl> 
<dt>1)</dt> 
<dd>password value from matching entry in file named “.netrc” in the user's home directory</dd> 
<dt>2)</dt> 
<dd>password obtained by interactively prompting the user</dd>
</dl> <p>With a “file:<i>netrc</i>” <b>credentials</b> entry, the username is the first of:</p> <dl> 
<dt>1)</dt> 
<dd><b>-user</b> switch to program</dd> 
<dt>2)</dt> 
<dd>login name from matching entry in <i>netrc</i> file</dd> 
<dt>3)</dt> 
<dd>value provided by user in response to interactive query</dd>
</dl> <p>Similarly, the password is provided either in the <i>netrc</i> file or interactively. <i>netrc</i> can be any valid filename, either absolute or relative to Path or $HOME. The <i>netrc</i> file contains authentication information, for each server, using a line of the following form. (Replace <i>myserver</i>, <i>mylogin</i>, and <i>mypassword</i> with your own account information.)</p>

<p><b>machine</b> <i>myserver</i> <b>login</b> <i>mylogin</i> <b>password</b> <i>mypassword</i></p>
<p>This <i>netrc</i> file must be owned and readable only by you.</p>
<p>The “file-nopermcheck:<i>netrc</i>” <b>credentials</b> entry is identical in behavior to the “file” entry, with the exception that the permission checks done by “file” are not performed. This entry should be used with caution and only when absolutely necessary. (profile, default: legacy)</p> <p><b>Welcome</b>: disable</p>
<p>If the Welcome component is not present, or its value is not “<i>disable</i>”, a welcome message will be displayed the first time that an interactive <b>nmh</b> program is run after updating the <b>nmh</b> installation. The user must press the Enter key to continue.</p><p>If the MHCONTEXT environment variable is set and non-empty (and the Welcome component is not “<i>disable</i>”), the welcome message is only displayed if the context file contains a version reference, and that reference is older than the installed <b>nmh</b> version. The version reference is of the form:</p>
 <pre>Version: nmh-1.8</pre> <h3>Process Profile Entries</h3>
<p>The following profile elements are used whenever an <b>nmh</b> program invokes some other program, such as <b>more</b>. The <i>.mh-profile</i> can be used to select alternate programs if the user wishes. The default values are given in the examples.</p>
<p>If the profile element contains spaces, the element is split at spaces into tokens and each token is given as a separate argument to the <i>execvp</i>(2) system call. If the element contains shell metacharacters then the entire element is executed using <b>/bin/sh</b>.</p>
<p><b>buildmimeproc</b>: /usr/bin/mh/mhbuild</p>
<p>This is the program used by <b>whatnow</b> to process drafts which are MIME composition files.</p>
<p><b>fileproc</b>: /usr/bin/mh/refile</p>
<p>This program is used to refile or link a message to another folder. It is used by <b>post</b> to file a copy of a message into a folder given by a “Fcc:” field. It is used by the draft folder facility in <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> to refile a draft message into another folder. It is used to refile a draft message in response to the <b>refile</b> directive at the “What now?” prompt.</p>
<p><b>formatproc</b>:</p>
<p>Program called by <b>mhl</b> to filter a component when it is tagged with the “format” variable in the mhl filter. See <i>mhl</i>(5) for more information.</p>
<p><b>incproc</b>: /usr/bin/mh/inc</p>
<p>Program called by <b>mhmail</b> to incorporate new mail when it is invoked with no arguments.</p>
<p><b>lproc</b>: more</p>
<p>This program is used to list the contents of a message in response to the <b>list</b> directive at the “What now?” prompt. It is also used by the draft folder facility in <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> to display the draft message. (Note that the environment variable PAGER supersedes the default built-in pager command.)</p>
<p><b>mailproc</b>: /usr/bin/mh/mhmail</p>
<p>This is the program used to automatically mail various messages and notifications. It is used by <b>send</b> to post failure notices. It is used to retrieve an external-body with access-type `mail-server' (such as when storing the body with <b>mhstore</b>).</p>
<p><b>mhlproc</b>: /usr/lib/mh/mhl</p>
<p>This is the program used to filter messages in various ways. It is used by <b>mhshow</b> to filter and display the message headers of MIME messages. When the <b>-format</b> or <b>-filter</b> option is used by <b>forw</b> or <b>repl</b>, the <i>mhlproc</i> is used to filter the message that you are forwarding, or to which you are replying. When the <b>-filter</b> option is given to <b>send</b>, the <i>mhlproc</i> is used to filter the copy of the message that is sent to “Bcc:” recipients.</p>
<p><b>moreproc</b>: more</p>
<p>This is the program used by <b>mhl</b> to page the <b>mhl</b> formatted message when displaying to a terminal. It is also the default program used by <b>mhshow</b> to display message bodies (or message parts) of type text/plain. (Note that the environment variable PAGER supersedes the default built-in pager command.)</p>
<p><b>packproc</b>: /usr/bin/mh/packf</p>
<p>Currently not used.</p>
<p><b>postproc</b>: /usr/lib/mh/post</p>
<p>This is the program used by <b>send</b>, <b>mhmail</b>, <b>rcvdist</b>, and <b>viamail</b> (used by the <b>sendfiles</b> shell script) to post a message to the mail transport system. It is also called by <b>whom</b> (called with the switches <b>-whom</b> and <b>-library</b>) to do address verification.</p><p>If the profile contains a <b>post</b> component and a <b>postproc</b> component is not present, a warning message that the <b>post</b> component will be ignored will be displayed by every <b>nmh</b> program that reads the profile and has its stderr associated with a terminal.</p> <p><b>rmmproc</b>: none</p>
<p>This is the program used by <b>rmm</b>, <b>refile</b>, and <b>mhfixmsg</b> to delete a message from a folder.</p>
<p><b>sendproc</b>: /usr/bin/mh/send</p>
<p>This is the program used by <b>whatnow</b> to actually send the message</p>
<p><b>showmimeproc</b>: /usr/bin/mh/mhshow</p>
<p>This is the program used by <b>show</b> to process and display non-text (MIME) messages.</p>
<p><b>showproc</b>: /usr/lib/mh/mhl</p>
<p>This is the program used by <b>show</b> to filter and display text (non-MIME) messages.</p>
<p><b>whatnowproc</b>: /usr/bin/mh/whatnow</p>
<p>This is the program invoked by <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> to query about the disposition of a composed draft message.</p>
<p><b>whomproc</b>: /usr/bin/mh/whom</p>
<p>This is the program used by <b>whatnow</b> to determine to whom a message would be sent.</p> <h3>Profile Lookup</h3>
<p>After consulting .mh_profile, some programs read an optional profile specified by a program-specific environment variable, and then the system-wide profile /etc/nmh/mhn.defaults. These programs are <b>mhbuild</b>, <b>mhshow</b>, <b>mhstore</b>, and <b>mhn</b>. <b>mhfixmsg</b> is similar, but has no optional profile.</p>
<p>The first occurrence of a component is used, e.g. .mh_profile's trumps $MHSHOW's. A component with no value still stops further occurrences being used, but is considered absent.</p>
<p>The <i>.mh-profile</i> contains only static information, which <b>nmh</b> programs will <i>not</i> update. Changes in context are made to the <i>context</i> file kept in the users <b>nmh</b> directory. This includes, but is not limited to: the “Current-Folder” entry and all private sequence information. Public sequence information is kept in each folder in the file determined by the “mh-sequences” profile entry (default is <i>.mh-sequences</i>).</p>
<p>The <i>.mh-profile</i> may override the path of the <i>context</i> file, by specifying a “context” entry (this must be in lower-case). If the entry is not absolute (does not start with a “/”), then it is interpreted relative to the user's <b>nmh</b> directory. As a result, you can actually have more than one set of private sequences by using different context files.</p> <h2>ENVIRONMENT</h2>
<p>The operation of <b>nmh</b> and its commands it also controlled by the presence of certain environment variables.</p>
<p>Many of these environment variables are used internally by the “What now?” interface. It's amazing all the information that has to get passed via environment variables to make the “What now?” interface look squeaky clean to the <b>nmh</b> user, isn't it? The reason for all this is that the <b>nmh</b> user can select any program as the <i>whatnowproc</i>, including one of the standard shells. As a result, it's not possible to pass information via an argument list. The convention is that environment variables whose names are all upper-case are user-settable; those whose names are lower-case only are used internally by nmh and should not generally be set by the user.</p>
<dl> 
<dt>HOME</dt> 
<dd>If set and non-null, it is used as the user's home directory. If not set or null, then <a href="/docs/linux/man/3-getpwuid/">getpwuid</a>(3)'s pw_dir is used.</dd> 
<dt>LC_ALL, LC_CTYPE, and LANG</dt> 
<dd>These variables are used to set the locale, see <a href="/docs/linux/man/1-locale/">locale</a>(1). The “locale” profile entry supersedes these.</dd> 
<dt>MAILDROP</dt> 
<dd>This variable tells <b>inc</b> the default mail drop. This supersedes the “MailDrop” profile entry.</dd> 
<dt>MAILHOST</dt> 
<dd>This variable tells <b>inc</b> the POP host to query for mail to incorporate. See <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1) for more information.</dd> 
<dt>MH</dt> 
<dd>With this environment variable, you can specify a profile other than <i>.mh-profile</i> to be read by the <b>nmh</b> programs that you invoke. If the value of MH is not absolute, (i.e., does not begin with a “/”), it will be presumed to start from the current working directory. This is one of the very few exceptions in <b>nmh</b> where non-absolute pathnames are not considered relative to the user's <b>nmh</b> directory.</dd> 
<dt>MHBUILD</dt> 
<dd>With this environment variable, you can specify an additional user profile (file) to be read by <b>mhbuild</b>, in addition to the mhn.defaults profile.</dd> 
<dt>MHCONTEXT</dt> 
<dd>With this environment variable, you can specify a context other than the normal context file (as specified in the <b>nmh</b> profile). As usual, unless the value of MHCONTEXT is absolute, it will be presumed to start from your <b>nmh</b> directory.</dd> 
<dt>MHLDEBUG</dt> 
<dd>If this variable is set to a non-null value, <b>mhl</b> will emit debugging information.</dd> 
<dt>MHMTSCONF</dt> 
<dd>If this variable is set to a non-null value, it specifies the name of the mail transport configuration file to use by <b>inc</b>, <b>post</b>, and other programs that interact with the mail transport system, instead of the default. See <i><a href="/docs/linux/man/5-mh-tailor/">mh-tailor</a></i>(5).</dd> 
<dt>MHMTSUSERCONF</dt> 
<dd>If this variable is set to a non-null value, it specifies the name of a mail transport configuration file to be read in addition to the default. See <i><a href="/docs/linux/man/5-mh-tailor/">mh-tailor</a></i>(5).</dd> 
<dt>MHN</dt> 
<dd>With this environment variable, you can specify an additional user profile (file) to be read by <b>mhn</b>, in addition to the mhn.defaults profile. <b>mhn</b> is deprecated, so support for this variable will be removed from a future nmh release.</dd> 
<dt>MHSHOW</dt> 
<dd>With this environment variable, you can specify an additional user profile (file) to be read by <b>mhshow</b>, in addition to the mhn.defaults profile.</dd> 
<dt>MHSTORE</dt> 
<dd>With this environment variable, you can specify an additional user profile (file) to be read by <b>mhstore</b>, in addition to the mhn.defaults profile.</dd> 
<dt>MHTMPDIR, TMPDIR</dt> 
<dd>These variables are searched, in order, for the directory in which to create some temporary files. MHTMPDIR is deprecated and will be removed in a future release of nmh.</dd> 
<dt>MHWDEBUG</dt> 
<dd>If this variable is set to a non-null value, <b>nmh</b> commands that use the <b>Alternate-Mailboxes</b> profile entry will display debugging information about the values in that entry.</dd> 
<dt>PAGER</dt> 
<dd>If set to a non-null value, this supersedes the value of the default built-in pager command.</dd> 
<dt>SIGNATURE</dt> 
<dd>This variable tells <b>send</b> and <b>post</b> your mail signature. This supersedes the “Signature” profile entry, and is not used when the “Local-Mailbox” profile component is set.</dd> 
<dt>USER</dt> 
<dd>This variable tells <b>repl</b> your user name and <b>inc</b> your default mail drop: see the “MailDrop” profile entry.</dd> 
<dt>USERNAME_EXTENSION</dt> 
<dd>This variable is for use with username_extension masquerading. See <i><a href="/docs/linux/man/5-mh-tailor/">mh-tailor</a></i>(5).</dd> 
<dt>editalt</dt> 
<dd>This is the alternate message. This is set by <b>dist</b> and <b>repl</b> during edit sessions so you can peruse the message being distributed or replied to. The message is also available, when the <b>-atfile</b> switch is used, through a link called “@” in the current directory if your current working directory and the folder the message lives in are on the same Unix filesystem, and if your current working directory is writable.</dd> 
<dt>mhaltmsg</dt> 
<dd><b>dist</b> and <b>repl</b> set mhaltmsg to tell the <i>whatnowproc</i> about an alternate message associated with the draft (the message being distributed or replied to).</dd> 
<dt>mhannotate</dt> 
<dd>This is set by <b>dist</b>, <b>forw</b>, and <b>repl</b> if annotations are to occur.</dd> 
<dt>mhdist</dt> 
<dd><b>dist</b> sets mhdist to tell the <i>whatnowproc</i> that message re-distribution is occurring.</dd> 
<dt>mhdraft</dt> 
<dd>This is the path to the working draft. It is set by <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> to tell the <i>whatnowproc</i> which file to ask “What now?” questions about.</dd> 
<dt>mheditor</dt> 
<dd>This is set by <b>comp</b>, <b>repl</b>, <b>forw</b>, and <b>dist</b> to tell the <i>whatnowproc</i> the user's choice of editor (unless overridden by <b>-noedit</b>).</dd> 
<dt>mhfolder</dt> 
<dd>This is the folder containing the alternate message. It is set by <b>dist</b> and <b>repl</b> during edit sessions so you can peruse other messages in the current folder besides the one being distributed or replied to. The environment variable mhfolder is also set by <b>next</b>, <b>prev</b>, and <b>show</b> for use by <b>mhl</b>.</dd> 
<dt>mhinplace</dt> 
<dd>This is set by <b>dist</b>, <b>forw</b>, and <b>repl</b> if annotations are to occur.</dd> 
<dt>mhmessages</dt> 
<dd>This is set by <b>dist</b>, <b>forw</b>, and <b>repl</b> if annotations are to occur.</dd> 
<dt>mhuse</dt> 
<dd>This may be set by <b>comp</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh-profile</dt> 
<dd>The user's profile.</dd> 
<dt>&lt;mh-dir&gt;/context</dt> 
<dd>The user's context</dd> 
<dt>&lt;folder&gt;/.mh-sequences</dt> 
<dd>Public sequences for &lt;folder&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1), <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5), <i><a href="/docs/linux/man/7-nmh/">nmh</a></i>(7), <i><a href="/docs/linux/man/8-post/">post</a></i>(8)</p> <h2>BUGS</h2>
<p>There is some question as to what kind of arguments should be placed in the profile as options. In order to provide a clear answer, recall the command line semantics of all <b>nmh</b> programs: conflicting switches (e.g. <b>-header</b> and <b>-noheader</b>) may occur more than one time on the command line, with the last switch taking effect. Other arguments, such as message sequences, filenames and folders, are always remembered on the invocation line and are not superseded by following arguments of the same type. Hence, it is safe to place only switches (and their arguments) in the profile.</p>
<p>If one finds that an <b>nmh</b> program is being invoked again and again with the same arguments, and those arguments aren't switches, then there are a few possible solutions to this problem. The first is to create a (soft) link in your <i>$HOME/bin</i> directory to the <b>nmh</b> program of your choice. By giving this link a different name, you can create a new entry in your profile and use an alternate set of defaults for the <b>nmh</b> command. Similarly, you could create a small shell script which called the <b>nmh</b> program of your choice with an alternate set of invocation line switches (using links and an alternate profile entry is preferable to this solution).</p>
<p>Finally, the <b>csh</b> user could create an alias for the command of the form:</p>

<p>alias cmd 'cmd arg1 arg2 ...'</p>
<p>In this way, the user can avoid lengthy type-in to the shell, and still give <b>nmh</b> commands safely. (Recall that some <b>nmh</b> commands invoke others, and that in all cases, the profile is read, meaning that aliases are disregarded beyond an initial command invocation)</p>
