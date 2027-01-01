---
title: "alpinef(1)"
name: "alpinef"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alpinef/"
description: "alpine – an Alternatively Licensed Program for Internet News and Email"
---

<p>alpine – an Alternatively Licensed Program for Internet News and Email</p> <h2>SYNTAX</h2>
<p><b>alpine</b> [ <i>options</i> ] [ <i>address</i> , <i>address</i> ]</p>
<p><b>alpinef</b> [ <i>options</i> ] [ <i>address</i> , <i>address</i> ]</p> <h2>DESCRIPTION</h2>
<p>Alpine is a screen-oriented message-handling tool. In its default configuration, Alpine offers an intentionally limited set of functions geared toward the novice user, but it also has a large list of optional &quot;power-user&quot; and personal-preference features. <i>alpinef</i> is a variant of Alpine that uses function keys rather than mnemonic single-letter commands. Alpine's basic feature set includes:</p>
<dl> 
 
<dd>View, Save, Export, Delete, Print, Reply and Forward messages.</dd> 
 
<dd>Compose messages in a simple editor (Pico) with word-wrap and a spelling checker. Messages may be postponed for later completion.</dd> 
 
<dd>Full-screen selection and management of message folders.</dd> 
 
<dd>Address book to keep a list of long or frequently-used addresses. Personal distribution lists may be defined. Addresses may be taken into the address book from incoming mail without retyping them.</dd> 
 
<dd>New mail checking and notification occurs automatically every 2.5 minutes and after certain commands, e.g. refresh-screen (Ctrl-L).</dd> 
 
<dd>On-line, context-sensitive help screens.</dd>
</dl>
<p>Alpine supports MIME (Multipurpose Internet Mail Extensions), an Internet Standard for representing multipart and multimedia data in email. Alpine allows you to save MIME objects to files, and in some cases, can also initiate the correct program for viewing the object. It uses the system's <i>mailcap</i> configuration file to determine what program can process a particular MIME object type. Alpine's message composer does not have integral multimedia capability, but any type of data file --including multimedia-- can be attached to a text message and sent using MIME's encoding rules. This allows any group of individuals with MIME-capable mail software (e.g. Alpine, PC-Alpine, or many other programs) to exchange formatted documents, spread-sheets, image files, etc, via Internet email.</p>
<p>Alpine uses the <i>c-client</i> messaging API to access local and remote mail folders. This library provides a variety of low-level message-handling functions, including drivers for a variety of different mail file formats, as well as routines to access remote mail and news servers, using IMAP (Internet Message Access Protocol) and NNTP (Network News Transport Protocol). Outgoing mail is usually posted directly via SMTP (Simple Mail Transfer Protocol).</p> <h2>OPTIONS</h2>
<p>The command line options/arguments are:</p>
<dl> 
<dt><i>address</i></dt> 
<dd>Send mail to <i>address.</i> This will cause Alpine to go directly into the message composer.</dd> 
<dt><b>-attach </b><i>file</i></dt> 
<dd>Send mail with the listed <i>file</i> as an attachment.</dd> 
<dt><b>-attachlist </b><i>file-list</i></dt> 
<dd>Send mail with the listed <i>file-list</i> as an attachments.</dd> 
<dt><b>-attach_and_delete </b><i>file</i></dt> 
<dd>Send mail with the listed <i>file</i> as an attachment, and remove the file after the message is sent.</dd> 
<dt><b>-aux </b><i>local_directory</i></dt> 
<dd>PC-Alpine only. When using a remote configuration (-p &lt;remote_config&gt;) this tells PC-Alpine the local directory to use for storing auxiliary files, like debug files, address books, and signature files.</dd> 
<dt><b>-bail</b></dt> 
<dd>Exit if the pinerc file does not exist. This might be useful if the config file is accessed using some remote filesystem protocol. If the remote mount is missing this will cause Alpine to quit instead of creating a new pinerc.</dd> 
<dt><b>-c </b><i>context-number</i></dt> 
<dd>context-number is the number corresponding to the folder-collection to which the <i>-f</i> command line argument should be applied. By default the <i>-f</i> argument is applied to the first defined folder-collection.</dd> 
<dt><b>-conf</b></dt> 
<dd>Produce a sample/fresh copy of the system-wide configuration file, <i>pine.conf,</i> on the standard output. This is distinct from the per-user <i>.pinerc</i> file.</dd> 
<dt><b>-convert_sigs </b><i>-p pinerc</i></dt> 
<dd>Convert signature files into literal signatures.</dd> 
<dt><b>-copy_abook &lt;</b><i>local_abook</i>&gt; &lt;<i>remote_abook</i>&gt;</dt> 
<dd>Copy the local address book file to a remote address book folder.</dd> 
<dt><b>-copy_pinerc &lt;</b><i>local_pinerc</i>&gt; &lt;<i>remote_pinerc</i>&gt;</dt> 
<dd>Copy the local pinerc file to a remote pinerc folder.</dd> 
<dt><b>-d </b><i>debug-level</i></dt> 
<dd>Output diagnostic info at <i>debug-level</i> (0-9) to the current <i>.pine-debug[1-4]</i> file. A value of 0 turns debugging off and suppresses the <i>.pine-debug</i> file.</dd> 
<dt><b>-d </b><i>key[=val]</i></dt> 
<dd>Fine tuned output of diagnostic messages where &quot;flush&quot; causes debug file writing without buffering, &quot;timestamp&quot; appends each message with a timestamp, &quot;imap=n&quot; where n is between 0 and 4 representing none to verbose IMAP telemetry reporting, &quot;numfiles=n&quot; where n is between 0 and 31 corresponding to the number of debug files to maintain, and &quot;verbose=n&quot; where n is between 0 and 9 indicating an inverse threshold for message output.</dd> 
<dt><b>-f </b><i>folder</i></dt> 
<dd>Open <i>folder</i> (in first defined folder collection, use <i>-c n</i> to specify another collection) instead of INBOX.</dd> 
<dt><b>-F </b><i>file</i></dt> 
<dd>Open named text file and view with Alpine's browser.</dd> 
<dt><b>-h</b></dt> 
<dd>Help: list valid command-line options.</dd> 
<dt><b>-i</b></dt> 
<dd>Start up in the FOLDER INDEX screen.</dd> 
<dt><b>-I </b><i>keystrokes</i></dt> 
<dd>Initial (comma separated list of) keystrokes which Alpine should execute on startup.</dd> 
<dt><b>-install</b></dt> 
<dd>For PC-Alpine only, this option causes PC-Alpine to prompt for some basic setup information, then exits.</dd> 
<dt><b>-k</b></dt> 
<dd>Use function keys for commands. This is the same as running the command <i>alpinef</i>.</dd> 
<dt><b>-n </b><i>number</i></dt> 
<dd>Start up with current message-number set to <i>number.</i></dd> 
<dt><b>-nowrite_password_cache</b></dt> 
<dd>Read from a password cache if there is one, but never offer to write a password to the cache</dd> 
<dt><b>-o</b></dt> 
<dd>Open first folder read-only.</dd> 
<dt><b>-p </b><i>config-file</i></dt> 
<dd>Use <i>config-file</i> as the personal configuration file instead of the default <i>.pinerc</i>.</dd> 
<dt><b>-P </b><i>config-file</i></dt> 
<dd>Use <i>config-file</i> as the configuration file instead of default system-wide configuration file <i>pine.conf</i>.</dd> 
<dt><b>-passfile </b><i>&lt;fully-qualified-path&gt;</i></dt> 
<dd>When password file support is compiled in, use the file specified in <i>&lt;fully-qualified-path&gt;</i> instead of the default.</dd> 
<dt><b>-pinerc </b><i>file</i></dt> 
<dd>Output fresh pinerc configuration to <i>file, preserving the settings of variables that the user has made.</i> Use <i>file</i> set to ``-'' to make output go to standard out.</dd> 
<dt><b>-pwdcertdir </b><i>&lt;fully-qualified-path&gt;</i></dt> 
<dd>When SMIME and password file support are compiled in, this variable sets the directory to store your personal key and certificate to encrypt and decrypt your password file.</dd> 
<dt><b>-r</b></dt> 
<dd>Use restricted/demo mode. <i>Alpine</i> will only send mail to itself and functions like save and export are restricted.</dd> 
<dt><b>-registry </b><i>cmd</i></dt> 
<dd>For PC-Alpine only, this option affects the values of Alpine's registry entries. Possible values for <i>cmd</i> are set, clear, and dump. <i>Set</i> will always reset Alpine's registry entries according to its current settings. <i>Clear</i> will clear the registry values. <i>Clearsilent</i> will silently clear the registry values. <i>Dump</i> will display the values of current registry settings. Note that the dump command is currently disabled. Without the -registry option, PC-Alpine will write values into the registry only if there currently aren't any values set.</dd> 
<dt><b>-smimedir </b><i>&lt;fully-qualified-path&gt;</i></dt> 
<dd>If SMIME is compiled in, this argument sets the directory where the public, private, and certificate authorities certificates and keys are stored. If not set by the command line the default is ~/.alpine-smime</dd> 
<dt><b>-sort </b><i>order</i></dt> 
<dd>Sort the FOLDER INDEX display in one of the following orders: <i>arrival, date, subject, orderedsubj, thread, from, size, score, to, cc,</i> or <i>reverse. Arrival</i> order is the default. The OrderedSubj choice simulates a threaded sort. Any sort may be reversed by adding <i>/reverse</i> to it. <i>Reverse</i> by itself is the same as <i>arrival/reverse</i>.</dd> 
<dt><b>-supported</b></dt> 
<dd>Some options may or may not be supported depending on how Alpine was compiled. This is a way to determine which options are supported in the particular copy of Alpine you are using.</dd> 
<dt><b>-uninstall</b></dt> 
<dd>For PC-Alpine only, this option causes PC-Alpine to remove references to Alpine in Windows settings.</dd> 
<dt><b>-url </b><i>url</i></dt> 
<dd>Open the given <i>url.</i> Cannot be used with <i>-f</i> or <i>-F</i> options.</dd> 
<dt><b>-v</b></dt> 
<dd>Version: Print version information.</dd> 
<dt><b>-version</b></dt> 
<dd>Version: Print version information.</dd> 
<dt><b>-x </b><i>config</i></dt> 
<dd>Use configuration exceptions in <i>config.</i> Exceptions are used to override your default pinerc settings for a particular platform, can be a local file or a remote folder.</dd> 
<dt><b>-xoauth2-server </b><i>ServerName</i></dt> 
<dd>Name of the service that XOAUTH2 authentication will be attempted. The only service supported as of this writing is Gmail. Note that all of the options -xoauth2-server, -xoauth2-client-id and -xoauth2-client-secret must be used simultaneously. Example: -xoauth2-server Gmail.</dd> 
<dt><b>-xoauth2-client-id </b><i>Client-Id</i></dt> 
<dd>String that identifies Alpine with the service provider that provides XOAUTH2 authentication. Note that all of the options -xoauth2-server, -xoauth2-client-id and -xoauth2-client-secret must be used simultaneously.</dd> 
<dt><b>-xoauth2-client-secret </b><i>Client-Secret</i></dt> 
<dd>Secret string that identifies the Alpine with the service provider that provides XOAUTH2 authentication. Note that all of the options -xoauth2-server, -xoauth2-client-id and -xoauth2-client-secret must be used simultaneously.</dd> 
<dt><b>-z</b></dt> 
<dd>Enable ^Z and SIGTSTP so alpine may be suspended.</dd> 
<dt><i>-option=</i><i>value</i></dt> 
<dd>Assign <i>value</i> to the config option <i>option</i> e.g. -signature-file=sig1 or -feature-list=signature-at-bottom (Note: feature-list values are additive)</dd>
</dl> <h2>CONFIGURATION</h2>
<p>There are several levels of Alpine configuration. Configuration values at a given level over-ride corresponding values at lower levels. In order of increasing precedence:</p>
<p> <br/> o built-in defaults. <br/> o system-wide <i>pine.conf</i> file. <br/> o personal <i>.pinerc</i> file (may be set via built-in Setup/Config menu.) <br/> o command-line options. <br/> o system-wide <i>pine.conf.fixed</i> file.</p>
<p>There is one exception to the rule that configuration values are replaced by the value of the same option in a higher-precedence file: the feature-list variable has values that are additive, but can be negated by prepending &quot;no-&quot; in front of an individual feature name. Unix Alpine also uses the following environment variables:</p>
<p> <br/> TERM <br/> DISPLAY (determines if Alpine can display IMAGE attachments.) <br/> SHELL (if not set, default is /bin/sh ) <br/> MAILCAPS (semicolon delimited list of path names to mailcap files)</p> <h2>FILES</h2>
<p>/var/spool/mail/xxxx	Default folder for incoming mail. <br/> ~/mail	Default directory for mail folders. <br/> ~/.addressbook	Default address book file. <br/> ~/.signature	File used for signature, appended to every message. <br/> ~/.pine-debug[1-4]	Diagnostic log for debugging. <br/> ~/.pinerc	Personal alpine config file. <br/> ~/.pine-crash	Debug information useful to debug a crash. <br/> ~/.newsrc	News subscription/state file. <br/> ~/.mailcap	Personal mail capabilities file. <br/> ~/.mime.types	Personal file extension to MIME type mapping <br/> /etc/mailcap	System-wide mail capabilities file. <br/> /etc/mime.types	System-wide file ext. to MIME type mapping <br/> /etc/pine.info	Local pointer to system administrator. <br/> /etc/pine.conf	System-wide configuration file. <br/> /etc/pine.conf.fixed	 Non-overridable configuration file. <br/> ~/.alpine-smime/ca	Directory that contains Certificate Authority files. <br/> ~/.alpine-smime/private	Directory that contains private key(s). <br/> ~/.alpine-smime/public	Directory that contains public key(s). <br/> /tmp/.\usr\spool\mail\xxxx	Per-folder mailbox lock files. <br/> ~/.pine-interrupted-mail	Message which was interrupted. <br/> ~/mail/postponed-msgs	For postponed messages (drafts) <br/> ~/mail/sent-mail	Outgoing message archive (FCC). <br/> ~/mail/saved-messages	Default destination for Saving messages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pico/">pico</a>(1), binmail(1), <a href="/docs/linux/man/5-aliases/">aliases</a>(5), <a href="/docs/linux/man/7-mailaddr/">mailaddr</a>(7), sendmail(8), spell(1), imapd(8)</p>
<p>Newsgroup: comp.mail.pine</p>
<p>Mailing List: <br/> Alpine-info, at https://www.washington.edu/alpine/alpine-info/</p>
<p>Main Alpine distribution site: <br/> http://repo.or.cz/alpine.git</p>
<p>Alpine Technical Notes, included in the source distribution.</p>
<p>C-Client messaging API library, included in the source distribution.</p> <h2>ACKNOWLEDGMENTS</h2>
<pre>This software is the result of the contribution of many individuals 
who have dedicated their time to support, improve and suggest ways 
to improve Alpine through the years. This software would not be 
possible without the support of the University of Washington in 
Seattle, Washington. The Alpine community extends its most sincere 
thanks to all contributors and invites everyone to join in and 
contribute to this project.</pre>
