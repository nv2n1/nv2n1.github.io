---

title: "s-nail(1)"
name: "s-nail"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s-nail/"
description: "S-nail [v14.9.25] – send and receive Internet mail"
---

<p><code>S-nail [v14.9.25]</code> – send and receive Internet mail</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>s-nail</code></td> <td>[<code>-DdEFinv~#</code>] [<code>-:</code> <var>spec</var>] [<code>-A</code> <var>account</var>] [:<code>-a</code> <var>attachment</var>:] [:<code>-b</code> <var>bcc-addr</var>:] [:<code>-C</code> <var>&quot;field: body&quot;</var>:] [:<code>-c</code> <var>cc-addr</var>:] [<code>-M</code> <var>type</var> | <code>-m</code> <var>file</var> | <code>-q</code> <var>file</var> | <code>-t</code>] [<code>-r</code> <var>from-addr</var>] [:<code>-S </code><var>var</var>[=<var>value</var>]:] [<code>-s</code> <var>subject</var>] [:<code>-T</code> <var>&quot;field: addr&quot;</var>:] [:<code>-X</code> <var>cmd</var>:] [:<code>-Y</code> <var>cmd</var>:] [<code>-.</code>] :<var>to-addr</var>: [<code>-- </code>:<var>mta-option</var>:]</td> </tr>
</table><table> <tr> <td><code>s-nail</code></td> <td>[<code>-DdEeHiNnRv~#</code>] [<code>-:</code> <var>spec</var>] [<code>-A</code> <var>account</var>] [:<code>-C</code> <var>&quot;field: body&quot;</var>:] [<code>-L</code> <var>spec</var>] [<code>-r</code> <var>from-addr</var>] [:<code>-S </code><var>var</var>[=<var>value</var>]:] [<code>-u</code> <var>user</var>] [:<code>-X</code> <var>cmd</var>:] [:<code>-Y</code> <var>cmd</var>:] [<code>-- </code>:<var>mta-option</var>:]</td> </tr>
</table><table> <tr> <td><code>s-nail</code></td> <td>[<code>-DdEeHiNnRv~#</code>] [<code>-:</code> <var>spec</var>] [<code>-A</code> <var>account</var>] [:<code>-C</code> <var>&quot;field: body&quot;</var>:] <code>-f</code> [<code>-L</code> <var>spec</var>] [<code>-r</code> <var>from-addr</var>] [:<code>-S </code><var>var</var>[=<var>value</var>]:] [:<code>-X</code> <var>cmd</var>:] [:<code>-Y</code> <var>cmd</var>:] [<var>file</var>] [<code>-- </code>:<var>mta-option</var>:]</td> </tr>
</table><table> <tr> <td><code>s-nail</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><table> <tr> <td><code>s-nail</code></td> <td><code>-V</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>Note:</b> S-nail (S-nail) will see major changes in v15.0 (circa 2022). Some backward incompatibilities cannot be avoided. COMMANDS change to Shell-style argument quoting, and shell metacharacters will become (more) meaningful. Some commands accept new syntax today via <code>wysh</code> (Command modifiers). Behaviour is flagged [v15-compat] and [no v15-compat], <code>set</code>ting <var>v15-compat</var> (INTERNAL VARIABLES) will choose new behaviour when applicable; giving it a value makes <code>wysh</code> an implied default. [Obsolete] flags what will vanish.</p><p><b>Warning!</b> <var>v15-compat</var> (with value) will be a default in v14.10.0!</p> <p>S-nail provides a simple and friendly environment for sending and receiving mail. It is intended to provide the functionality of the POSIX <a href="/docs/linux/man/1-mailx/">mailx</a>(1) command, but is MIME capable and optionally offers extensions for line editing, S/MIME, SMTP and POP3, among others. S-nail divides incoming mail into its constituent messages and allows the user to deal with them in any order. It offers many COMMANDS and INTERNAL VARIABLES for manipulating messages and sending mail. It provides the user simple editing capabilities to ease the composition of outgoing messages, and increasingly powerful and reliable non-interactive scripting capabilities.</p> <h3>Options</h3>
<dl> 
<dt><code>-:</code> <var>spec</var>, <code>--resource-files</code>=..</dt> 
<dd>Controls loading of (as via <code>source</code>) Resource files: <var>spec</var> is parsed case-insensitively, the letter ‘<code>s</code>’ corresponds to the system wide s-nail.rc, ‘<code>u</code>’ the user's personal file ~/.mailrc. The (original) system wide resource is also compiled-in, accessible via ‘<code>x</code>’. The letters ‘<code>-</code>’ and ‘<code>/</code>’ disable usage of resource files. Order matters, default is ‘<code>su</code>’. This option overrides <code>-n</code>.</dd> 
<dt><code>-A</code> <var>name</var>, <code>--account</code>=..</dt> 
<dd>Activate user <code>account</code> <var>name</var> after program startup is complete (resource files loaded, only <code>-X</code> commands are to be executed), and switch to its primary system mailbox (most likely the <var>inbox</var>). If activation fails the program e<code>xit</code>s if used non-interactively, or if any of <var>errexit</var> or <var>posix</var> are set.</dd> 
<dt><code>-a</code> <var>file</var>[<var>=input-charset</var>[<var>#output-charset</var>]], <code>--attach</code>=..</dt> 
<dd>(Send mode) Attach <var>file</var>. For (Compose mode) opportunities refer to <code>~@</code> and <code>~^</code>. <var>file</var> is subject to tilde expansion (see Filename transformations and <code>folder</code>); if it is not accessible but contains a ‘<code>=</code>’ character, anything before the last ‘<code>=</code>’ will be used as the filename, anything thereafter as a character set specification, as shown. <p>If only an input character set is specified, the input side is fixed, and no character set conversion will be applied; an empty or the special string hyphen-minus ‘<code>-</code>’ is taken for <var>ttycharset</var> (the default). If an output character set has also been specified the desired conversion is performed immediately, not considering file type and content, except for an empty string or hyphen-minus ‘<code>-</code>’, which select the default conversion algorithm (see Character sets): no immediate conversion is performed, <var>file</var> and its contents will be MIME-classified (HTML mail and MIME attachments, The mime.types files) first — only the latter mode is available unless <var>features</var> includes ‘<code>,+iconv,</code>’.</p> </dd> 
<dt><code>-B</code></dt> 
<dd>([Obsolete]: S-nail will always use line-buffered output, to gain line-buffered input even in batch mode enable batch mode via <code>-#</code>.)</dd> 
<dt><code>-b</code> <var>addr</var>, <code>--bcc</code>=..</dt> 
<dd>(Send mode) Send a blind carbon copy to recipient <var>addr</var>. The option may be used multiple times. Also see the section On sending mail, and non-interactive mode.</dd> 
<dt><code>-C</code> <var>&quot;field: body&quot;</var>, <code>--custom-header</code>=..</dt> 
<dd>Create a custom header which persists for an entire session. A custom header consists of the field name followed by a colon ‘<code>:</code>’ and the field content body, for example ‘<code>-C &quot;Blah: Neminem laede; imo omnes, quantum potes, juva&quot;</code>’. Standard header field names cannot be overwritten by custom headers. Runtime adjustable custom headers are available via the variable <var>customhdr</var>, and in (Compose mode) <code>~^</code>, one of the COMMAND ESCAPES, as well as <code>digmsg</code> are the most flexible and powerful options to manage message headers. This option may be used multiple times.</dd> 
<dt><code>-c</code> <var>addr</var>, <code>--cc</code>=..</dt> 
<dd>(Send mode) Just like <code>-b</code>, except it places the argument in the list of carbon copies.</dd> 
<dt><code>-D</code>, <code>--disconnected</code></dt> 
<dd>[Option] Startup with <var>disconnected</var> <code>set</code>.</dd> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Enter a debug-only sandbox mode by setting the internal variable <var>debug</var>; the same can be achieved via ‘<code><code>-S</code> <var>debug</var></code>’ or ‘<code><code>set</code> <var>debug</var></code>’. Also see <code>-v</code>.</dd> 
<dt><code>-E</code>, <code>--discard-empty-messages</code></dt> 
<dd>(Send mode) <code>set</code> <var>skipemptybody</var> and thus discard messages with an empty message part body, successfully.</dd> 
<dt><code>-e</code>, <code>--check-and-exit</code></dt> 
<dd>Just check if mail is present (in the system <var>inbox</var> or the one specified via <code>-f</code>): if yes, return an exit status of zero, a non-zero value otherwise. To restrict the set of mails to consider in this evaluation a message specification can be added with the option <code>-L</code>. Quickrun: does not open an interactive session.</dd> 
<dt><code>-F</code></dt> 
<dd>(Send mode) Save the message to send in a file named after the local part of the first recipient's address (instead of in <var>record</var>).</dd> 
<dt><code>-f</code>, <code>--file</code></dt> 
<dd>Read in the contents of the user's secondary mailbox <code>MBOX</code> (or the specified file) for processing; when S-nail is quit, it writes undeleted messages back to this file (but be aware of the <var>hold</var> option). The optional <var>file</var> argument will undergo some special Filename transformations (as via <code>folder</code>). Note that <var>file</var> is not an argument to the flag <code>-f</code>, but is instead taken from the command line after option processing has been completed. In order to use a <var>file</var> that starts with a hyphen-minus, prefix with a relative path, as in ‘<code>./-hyphenbox.mbox</code>’.</dd> 
<dt><code>-H</code>, <code>--header-summary</code></dt> 
<dd>Display a summary of <code>headers</code> for the given <code>folder</code> (depending on <code>-u</code>, <var>inbox</var> or <code>MAIL</code>, or as specified via <code>-f</code>), then exit. A configurable summary view is available via the option <code>-L</code>. This mode does not honour <var>showlast</var>. Quickrun: does not open an interactive session.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show a brief usage summary; use <code>--long-help</code> for a list long options.</dd> 
<dt><code>-i</code></dt> 
<dd><code>set</code> <var>ignore</var> to ignore tty interrupt signals.</dd> 
<dt><code>-L</code> <var>spec</var>, <code>--search</code>=..</dt> 
<dd>Display a summary of <code>headers</code> of all messages that match the given <var>spec</var> in the <code>folder</code> found by the same algorithm used by <code>-H</code>, then exit. See the section Specifying messages for the format of <var>spec</var>. This mode does not honour <var>showlast</var>. <p>If the <code>-e</code> option has been given in addition no header summary is produced, but S-nail will instead indicate via its exit status whether <var>spec</var> matched any messages (‘<code>0</code>’) or not (‘<code>1</code>’); note that any verbose output is suppressed in this mode and must instead be enabled explicitly (see <code>-v</code>). Quickrun: does not open an interactive session.</p> </dd> 
<dt><code>-M</code> <var>type</var></dt> 
<dd>(Send mode) Will flag standard input with the MIME ‘<code>Content-Type:</code>’ set to the given known <var>type</var> (HTML mail and MIME attachments, The mime.types files) and use it as the main message body. [v15 behaviour may differ] Using this option will bypass processing of <var>message-inject-head</var> and <var>message-inject-tail</var>. Also see <code>-q</code>, <code>-m</code>, <code>-t</code>.</dd> 
<dt><code>-m</code> <var>file</var></dt> 
<dd>(Send mode) MIME classify the specified <var>file</var> and use it as the main message body. [v15 behaviour may differ] Using this option will bypass processing of <var>message-inject-head</var> and <var>message-inject-tail</var>. Also see <code>-q</code>, <code>-M</code>, <code>-t</code>.</dd> 
<dt><code>-N</code>, <code>--no-header-summary</code></dt> 
<dd>inhibit the initial display of message headers when reading mail or editing a mailbox <code>folder</code> by calling <code>unset</code> for the internal variable <var>header</var>.</dd> 
<dt><code>-n</code></dt> 
<dd>Standard flag that inhibits reading the system wide s-nail.rc upon startup. The option <code>-:</code> allows more control over the startup sequence; also see Resource files.</dd> 
<dt><code>-q</code> <var>file</var>, <code>--quote-file</code>=..</dt> 
<dd>(Send mode) Initialize the message body with the contents of <var>file</var>, which may be standard input ‘<code>-</code>’ only in non-interactive context. Also see <code>-M</code>, <code>-m</code>, <code>-t</code>.</dd> 
<dt><code>-R</code>, <code>--read-only</code></dt> 
<dd>Any mailbox <code>folder</code> aka <code>folder</code> opened will be in read-only mode.</dd> 
<dt><code>-r</code> <var>from-addr</var>, <code>--from-address</code>=..</dt> 
<dd>The RFC 5321 reverse-path used for relaying and delegating messages to its destination(s), for example to report delivery errors, is normally derived from the address which appears in the <var>from</var> header (or, if that contains multiple addresses, in <var>sender</var>). A file-based aka local executable <var>mta</var> (Mail-Transfer-Agent), however, instead uses the local identity of the initiating user. <p>When this command line option is used the given single addressee <var>from-addr</var> will be assigned to the internal variable <var>from</var>, but in addition the command line option <code>-f</code> <var>from-addr</var> will be passed to a file-based <var>mta</var> whenever a message is sent. Shall <var>from-addr</var> include a user name the address components will be separated and the name part will be passed to a file-based <var>mta</var> individually via <code>-F</code> <var>name</var>. Even though not a recipient the ‘<code>shquote</code>’ <var>expandaddr</var> flag is supported.</p> <p>If an empty string is passed as <var>from-addr</var> then the content of the variable <var>from</var> (or, if that contains multiple addresses, <var>sender</var>) will be evaluated and used for this purpose whenever the file-based <var>mta</var> is contacted. By default, without <code>-r</code> that is, neither <code>-f</code> nor <code>-F</code> command line options are used when contacting a file-based MTA, unless this automatic deduction is enforced by <code>set</code>ting the internal variable <var>r-option-implicit</var>.</p> <p>Remarks: many default installations and sites disallow overriding the local user identity like this unless either the MTA has been configured accordingly or the user is member of a group with special privileges. Passing an invalid address will cause an error.</p> </dd> 
<dt><code>-S</code> <var>var</var>[=value], <code>--set</code>=..</dt> 
<dd><code>set</code> (or, with a prefix string ‘<code>no</code>’, as documented in INTERNAL VARIABLES, <code>unset</code>) <var>var</var>iable and optionally assign <var>value</var>, if supported; [v15 behaviour may differ] the entire expression is evaluated as if specified within dollar-single-quotes (see Shell-style argument quoting) if the internal variable <var>v15-compat</var> is set. If the operation fails the program will exit if any of <var>errexit</var> or <var>posix</var> are set. Settings established via <code>-S</code> cannot be changed from within Resource files or an account switch initiated by <code>-A</code>. They will become mutable again before commands registered via <code>-X</code> are executed.</dd> 
<dt><code>-s</code> <var>subject</var>, <code>--subject</code>=..</dt> 
<dd>(Send mode) Specify the subject of the message to be sent. Newline (NL) and carriage-return (CR) bytes are invalid and will be normalized to space (SP) characters.</dd> 
<dt><code>-T</code> <var>&quot;field: addr&quot;</var>, <code>--target</code>=..</dt> 
<dd>(Send mode) Add <var>addr</var> to the list of receivers targeted by <var>field</var>, for now supported are only ‘<code>bcc</code>’, ‘<code>cc</code>’, ‘<code>fcc</code>’, and ‘<code>to</code>’. Field and body (address) are separated by a colon ‘<code>:</code>’ and optionally blank (space, tabulator) characters. The ‘<code>shquote</code>’ <var>expandaddr</var> flag is supported. <var>addr</var> is parsed like a message header address line, as if it would be part of a template message fed in via <code>-t</code>, and the same modifier suffix is supported. This option may be used multiple times.</dd> 
<dt><code>-t</code>, <code>--template</code></dt> 
<dd>(Send mode) The text message given (on standard input) is expected to contain, separated from the message body by an empty line, one or multiple plain text message headers. [v15 behaviour may differ] Readily prepared MIME mail messages cannot be passed. Headers can span multiple consecutive lines if follow lines start with any amount of whitespace. A line starting with the number sign ‘<code>#</code>’ in the first column is ignored. Message recipients can be given via the message headers ‘<code>To:</code>’, ‘<code>Cc:</code>’, ‘<code>Bcc:</code>’ (the ‘<code>?single</code>’ modifier enforces treatment as a single addressee, for example ‘<code>To?single: exa, &lt;m@ple&gt;</code>’) or ‘<code>Fcc:</code>’, they will be added to any recipients specified on the command line, and are likewise subject to <var>expandaddr</var> validity checks. If a message subject is specified via ‘<code>Subject:</code>’ then it will be used in favour of one given on the command line. <p>More optional headers are ‘<code>Reply-To:</code>’ (possibly overriding <var>reply-to</var>), ‘<code>Sender:</code>’ (<var>sender</var>), ‘<code>From:</code>’ (<var>from</var> and / or option <code>-r</code>). ‘<code>Message-ID:</code>’, ‘<code>In-Reply-To:</code>’, ‘<code>References:</code>’ and ‘<code>Mail-Followup-To:</code>’, by default created automatically dependent on message context, will be used if specified (a special address massage will however still occur for the latter). Any other custom header field (also see <code>-C</code>, <var>customhdr</var> and <code>~^</code>) is passed through entirely unchanged, and in conjunction with the options <code>-~</code> or <code>-#</code> it is possible to embed COMMAND ESCAPES. Also see <code>-M</code>, <code>-m</code>, <code>-q</code>.</p> </dd> 
<dt><code>-u</code> <var>user</var>, <code>--inbox-of</code>=..</dt> 
<dd>Initially read the primary system mailbox of <var>user</var>, appropriate privileges presumed; effectively identical to ‘<code><code>-f</code> %user</code>’.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Show S-nails <var>version</var> and exit. The command <code>version</code> will also show the list of <var>features</var>: ‘<code>$ s-nail -:/ -Xversion -Xx</code>’.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd><code>set</code>s the internal variable <var>verbose</var> to enable logging of informational context messages. (Increases level of verbosity when used multiple times.) Also see <code>-d</code>.</dd> 
<dt><code>-X</code> <var>cmd</var>, <code>--startup-cmd</code>=..</dt> 
<dd>Add the given (or multiple for a multiline argument) <var>cmd</var> to a list of commands to be executed before normal operation starts. The commands will be evaluated as a unit, just as via <code>source</code>. Correlates with <code>-#</code> and <var>errexit</var>.</dd> 
<dt><code>-Y</code> <var>cmd</var>, <code>--cmd</code>=..</dt> 
<dd>Add the given (or multiple for a multiline argument) <var>cmd</var> to a list of commands to be executed after normal operation has started. The commands will be evaluated successively in the given order, and as if given on the program's standard input — before interactive prompting begins in interactive mode, after standard input has been consumed otherwise.</dd> 
<dt><code>-~</code>, <code>--enable-cmd-escapes</code></dt> 
<dd>Enable COMMAND ESCAPES in (Compose mode) even in non-interactive use cases. This can for example be used to automatically format the composed message text before sending the message: <pre>$ ( echo 'line    one. Word.     Word2.';\
    echo '~| /usr/bin/fmt -tuw66' ) |\
  LC_ALL=C s-nail -d~:/ -Sttycharset=utf-8 bob@exam.ple</pre> </dd> 
<dt><code>-#</code>, <code>--batch-mode</code></dt> 
<dd>Enables batch mode: standard input is made line buffered, the complete set of (interactive) commands is available, processing of COMMAND ESCAPES is enabled in Compose mode, and diverse INTERNAL VARIABLES are adjusted for batch necessities, exactly as if done via <code>-S</code>: <var>emptystart</var>, no<var>errexit</var>, no<var>header</var>, no<var>posix</var>, <var>quiet</var>, <var>sendwait</var>, <var>typescript-mode</var> as well as <code>MAIL</code>, <code>MBOX</code> and <var>inbox</var> (the latter three to /dev/null). Also, the values of <code>COLUMNS</code> and <code>LINES</code> are looked up, and acted upon. The following prepares an email message in a batched dry run: <pre>$ for name in bob alice@exam.ple lisa@exam.ple; do
    printf 'mail %s\n~s ubject\nText\n~.\n' &quot;${name}&quot;
  done |
  LC_ALL=C s-nail -#:x -Smta=test \
    -X'alias bob bob@exam.ple'</pre> </dd> 
<dt><code>-.</code>, <code>--end-options</code></dt> 
<dd>This flag forces termination of option processing in order to prevent “option injection” (attacks). It also forcefully puts S-nail into send mode, see On sending mail, and non-interactive mode.</dd>
</dl>
<p>If the setting of <var>expandargv</var> allows their recognition all <var>mta-option</var> arguments given at the end of the command line after a ‘<code>--</code>’ separator will be passed through to a file-based <var>mta</var> (Mail-Transfer-Agent) and persist for the entire session. <var>expandargv</var> constraints do not apply to the content of <var>mta-arguments</var>. Command line receiver address handling supports the ‘<code>shquote</code>’ constraint of <var>expandaddr</var>, for more please see On sending mail, and non-interactive mode.</p> <pre>$ s-nail -#:/ -X 'addrcodec enc Hey, ho &lt;silver@go&gt;' -Xx</pre> <h3>A starter</h3>
<p>S-nail is a direct descendant of BSD Mail, itself a successor to the Research UNIX mail which “was there from the start” according to HISTORY. It thus represents the user side of the UNIX mail system, whereas the system side (Mail-Transfer-Agent, MTA) was traditionally taken by sendmail(8) (and most MTAs provide a binary of this name for compatibility reasons). If the [Option]al SMTP <var>mta</var> is included in the <var>features</var> of S-nail then the system side is not a mandatory precondition for mail delivery.</p>
<p>S-nail strives for compliance with the POSIX <a href="/docs/linux/man/1-mailx/">mailx</a>(1) standard, but <var>posix</var>, one of the INTERNAL VARIABLES, or its ENVIRONMENTal equivalent <code>POSIXLY_CORRECT</code>, needs to be set to adjust behaviour to be almost on par. Almost, because there is one important difference: POSIX Shell-style argument quoting is ([v15 behaviour may differ] increasingly) used instead of the Old-style argument quoting that the standard documents, which is believed to be a feature. The builtin as well as the (default) global s-nail.rc Resource files already bend the standard imposed settings a bit.</p>
<p>For example, <var>hold</var> and <var>keepsave</var> are <code>set</code> in order to suppress the automatic moving of messages to the secondary mailbox <code>MBOX</code> that would otherwise occur (see Message states), and <var>keep</var> to not remove empty system MBOX mailbox files (or all empty such files in <var>posix</var> mode) to avoid mangling of file permissions when files eventually get recreated.</p>
<p>To enter interactive mode even if the initial mailbox is empty <var>emptystart</var> is set, <var>editheaders</var> to allow editing of headers as well as <var>fullnames</var> to not strip down addresses in Compose mode, and <var>quote</var> to include the message that is being responded to when <code>reply</code>ing, which is indented by an <var>indentprefix</var> that also deviates from standard imposed settings. <var>mime-counter-evidence</var> is fully enabled, too. It sets <var>followup-to-honour</var> and <var>reply-to-honour</var> to comply with reply address desires.</p>
<p>Credentials and other settings are easily addressable by grouping them via <code>account</code>. The file mode creation mask can be managed with <var>umask</var>. Files and shell pipe output can be <code>source</code>d for <code>eval</code>uation, also during startup from within the Resource files. Informational context can be available by <code>set</code>ting <var>verbose</var> or <var>debug</var> (as via <code>-v</code>, <code>-d</code>).</p> <h3>On sending mail, and non-interactive mode</h3>
<p>To send a message to one or more people, using a local or built-in <var>mta</var> (Mail-Transfer-Agent) transport to actually deliver the generated mail message, S-nail can be invoked with arguments which are the names of people to whom the mail will be sent, and the command line options <code>-b</code> and <code>-c</code> can be used to add (blind) carbon copy receivers:</p> <pre># Via test MTA
$ echo Hello, world | s-nail -:/ -Smta=test -s test $LOGNAME

# Via sendmail(1) MTA
$ &lt;/dev/null s-nail -:x -s test $LOGNAME

# Debug dry-run mode:
$ &lt;/dev/null LC_ALL=C s-nail -d -:/ \
   -Sttycharset=utf8 -Sfullnames \
   -b bcc@exam.ple -c cc@exam.ple -. \
   '(Lovely) Bob &lt;bob@exam.ple&gt;' eric@exam.ple

# With SMTP (no real sending due to -d debug dry-run)
$ LC_ALL=C s-nail -d -:/ -Sv15-compat -Sttycharset=utf8 \
    -S mta=smtps://mylogin@exam.ple:465 -Ssmtp-auth=none \
    -S from=scriptreply@exam.ple \
    -a /etc/mail.rc --end-options \
    eric@exam.ple &lt; /tmp/letter.txt</pre> <p>Email addresses and plain user names are subject to <code>alternates</code> filtering, names only are first expanded through <code>alias</code> and <var>mta-aliases</var>. An address in angle brackets consisting only of a valid local user ‘<code>&lt;name&gt;</code>’ will be converted to a fully qualified address if either <var>hostname</var> is not set, or set to a non-empty value; if set to the empty value the conversion is left up to the <var>mta</var>. By setting <var>expandaddr</var> fine-grained control of recipient address types other than user names and network addresses is possible. Recipients are classified as follows: any name that starts with a vertical bar ‘<code>|</code>’ character specifies a command pipe – the command string following the ‘<code>|</code>’ is executed and the message is sent to its standard input; likewise, any name that consists only of hyphen-minus ‘<code>-</code>’ or starts with the character solidus ‘<code>/</code>’ or the character sequence dot solidus ‘<code>./</code>’ is treated as a file, regardless of the remaining content. Any other name which contains a commercial at ‘<code>@</code>’ character is a network address; Any other name which starts with a plus sign ‘<code>+</code>’ character is a mailbox name; Any other name which contains a solidus ‘<code>/</code>’ character but no exclamation mark ‘<code>!</code>’ or percent sign ‘<code>%</code>’ character before is also a mailbox name; What remains is treated as a network address. This classification can be avoided by using a ‘<code>Fcc:</code>’ header, see Compose mode.</p> <pre>$ echo bla | s-nail -Sexpandaddr -s test ./mbox.mbox
$ echo bla | s-nail -Sexpandaddr -s test '|cat &gt;&gt; ./mbox.mbox'
$ echo safe | LC_ALL=C \
    s-nail -:/ -Smta=test -Sv15-compat -Sttycharset=utf8 \
      --set mime-force-sendout --set fullnames \
      -S expandaddr=fail,-all,+addr,failinvaddr -s test \
      --end-options 'Imagine John &lt;cold@turk.ey&gt;'</pre> <p>Before messages are sent they undergo editing in Compose mode. But many settings are static and can be set more generally. The envelope sender address for example is defined by <var>from</var>, explicitly defining an originating <var>hostname</var> may be desirable, especially with the built-in SMTP Mail-Transfer-Agent <var>mta</var>. Character sets for outgoing message and MIME part content are configurable via <var>sendcharsets</var>, whereas input data is assumed to be in <var>ttycharset</var>. Message data will be passed over the wire in a <var>mime-encoding</var>, and MIME parts aka attachments need a <code>mimetype</code>, usually taken out of The mime.types files. Saving copies of sent messages in a <var>record</var> mailbox may be desirable – as for most mailbox <code>folder</code> targets Filename transformations will be performed.</p>
<p>For the purpose of arranging a complete environment of settings that can be switched to with a single command or command line option there are <code>account</code>s. Alternatively a flat configuration could be possible, making use of so-called variable chains which automatically pick ‘<code>USER@HOST</code>’ or ‘<code>HOST</code>’ context-dependent variants some variables support: for example addressing ‘<code><code>Folder</code> pop3://yaa@exam.ple</code>’ would find <var>pop3-no-apop-yaa@exam.ple</var>, <var>pop3-no-apop-exam.ple</var> and <var>pop3-no-apop</var> in order. For more please see On URL syntax and credential lookup and INTERNAL VARIABLES.</p>
<p>To avoid environmental noise scripts should create a script-local environment, ideally with the command line options <code>-:</code> to disable configuration files in conjunction with repetitions of <code>-S</code> to specify variables:</p> <pre>$ env LC_ALL=C s-nail -:/ \
    -Sv15-compat \
    -Sttycharset=utf-8 -Smime-force-sendout \
    -Sexpandaddr=fail,-all,failinvaddr \
    -S mta=smtps://mylogin@exam.ple:465 -Ssmtp-auth=login \
    -S from=scriptreply@exam.ple \
    -s 'Subject to go' -a attachment_file \
    -Sfullnames -. \
    'Recipient 1 &lt;rec1@exam.ple&gt;' rec2@exam.ple \
    &lt; content_file</pre> <p>As shown, scripts producing messages can “fake” a locale environment, the above specifies the all-compatible 7-bit clean <code>LC_ALL</code> “C”, but will nonetheless take and send UTF-8 in the message text by using <var>ttycharset</var>. If character set conversion is compiled in (<var>features</var> includes the term ‘<code>,+iconv,</code>’) invalid (according to <var>ttycharset</var>) character input data would normally cause errors; setting <var>mime-force-sendout</var> will instead, as a last resort, classify the input as binary data, and therefore allow message creation to be successful. (Such content can then be inspected either by installing a <var>pipe-TYPE/SUBTYPE</var> handler for ‘<code>application/octet-stream</code>’, or possibly automatically through <var>mime-counter-evidence</var>).</p>
<p>In interactive mode, introduced soon, messages can be sent by calling the <code>mail</code> command with a list of recipient addresses:</p> <pre>$ s-nail -:/ -Squiet -Semptystart -Sfullnames -Smta=test
&quot;/var/spool/mail/user&quot;: 0 messages
? mail &quot;Recipient 1 &lt;rec1@exam.ple&gt;&quot;, rec2@exam.ple
...
? # Will do the right thing (tm)
? m rec1@exam.ple rec2@exam.ple</pre> <h3>Compose mode</h3>
<p>If standard input is a terminal rather than the message to be sent, the user is expected to type in the message contents. In compose mode lines beginning with the character ‘<code>~</code>’ (in fact the value of <var>escape</var>) are special – these are so-called COMMAND ESCAPES which can be used to read in files, process shell commands, add and edit attachments and more. For example <code>~v</code> or <code>~e</code> will start the <code>VISUAL</code> text <code>EDITOR</code>, respectively, to revise the message in its current state, <code>~h</code> allows editing of the most important message headers, with the potent <code>~^</code> custom headers can be created, for example (more specifically than with <code>-C</code> and <var>customhdr</var>). [Option]ally <code>~?</code> gives an overview of most other available command escapes.</p>
<p>To create file-carbon-copies the special recipient header ‘<code>Fcc:</code>’ may be used as often as desired, for example via <code>~^</code>. Its entire value (or body in standard terms) is interpreted as a <code>folder</code> target, after having been subject to Filename transformations: this is the only way to create a file-carbon-copy without introducing an ambiguity regarding the interpretation of the address, file names with leading vertical bars or commercial ats can be used. Like all other recipients ‘<code>Fcc:</code>’ is subject to the checks of <var>expandaddr</var>. Any local file and pipe command addressee honours the setting of <var>mbox-fcc-and-pcc</var>.</p>
<p>Once finished with editing the command escape <code>~.</code> (see there) will call hooks, insert automatic injections and receivers, leave compose mode and send the message once it is completed. Aborting letter composition is possible with either of <code>~x</code> or <code>~q</code>, the latter of which will save the message in the file denoted by <code>DEAD</code> unless no<var>save</var> is set. And unless <var>ignoreeof</var> is set the effect of <code>~.</code> can also be achieved by typing end-of-transmission (EOT) via ‘<code>control-D</code>’ (‘<code>^D</code>’) at the beginning of an empty line, and <code>~q</code> is always reachable by typing end-of-text (ETX) twice via ‘<code>control-C</code>’ (‘<code>^C</code>’).</p>
<p>The compose mode hooks <var>on-compose-enter</var>, <var>on-compose-splice</var>, <var>on-compose-leave</var> and <var>on-compose-cleanup</var> may be set to <code>define</code>d macros and provide reliable and increasingly powerful mechanisms to perform automated message adjustments dependent on message context, for example addition of message signatures (<var>message-inject-head</var>, <var>message-inject-tail</var>) or creation of additional receiver lists (also by setting <var>autocc</var>, <var>autobcc</var>). To achieve that the command <code>digmsg</code> may be used in order to query and adjust status of message(s). The splice hook can also make use of COMMAND ESCAPES. ([v15 behaviour may differ] The compose mode hooks work for <code>forward</code>, <code>mail</code>, <code>reply</code> and variants; <code>resend</code> and <code>Resend</code> only provide the hooks <var>on-resend-enter</var> and <var>on-resend-cleanup</var>, which are pretty restricted due to the nature of the operation.)</p> <h3>On reading mail, and more on interactive mode</h3>
<p>When invoked without addressees S-nail enters interactive mode in which mails may be read. When used like that the user's system <var>inbox</var> (for more on mailbox types please see the command <code>folder</code>) is read in and a one line header of each message therein is displayed if the variable <var>header</var> is set. The visual style of this summary of <code>headers</code> can be adjusted through the variable <var>headline</var> and the possible sorting criterion via <var>autosort</var>. Scrolling through <var>screen</var>fuls of <code>headers</code> can be performed with the command <code>z</code>. If the initially opened mailbox is empty S-nail will instead exit immediately (after displaying a message) unless the variable <var>emptystart</var> is set.</p>
<p>At the <var>prompt</var> the command <code>list</code> will give a listing of all available commands and <code>help</code> will [Option]ally give a summary of some common ones. If the [Option]al documentation strings are available (see <var>features</var>) one can type ‘<code>help X</code>’ (or ‘<code>?X</code>’) and see the actual expansion of ‘<code>X</code>’ and what its purpose is, i.e., commands can be abbreviated (note that POSIX defines some abbreviations, so that the alphabetical order of commands does not necessarily relate to the abbreviations; it is however possible to define overwrites with <code>commandalias</code>). These commands can also produce a more <var>verbose</var> output.</p>
<p>Messages are given numbers (starting at 1) which uniquely identify messages; the current message – the “dot” – will either be the first new message, or the first unread message, or the first message of the mailbox; the internal variable <var>showlast</var> will instead cause usage of the last message for this purpose. The command <code>headers</code> will display a <var>screen</var>ful of header summaries containing the “dot”, whereas <code>from</code> will display only the summaries of the given messages, defaulting to the “dot”.</p>
<p>Message content can be displayed with the command <code>type</code> (‘<code>t</code>’, alias <code>print</code>). Here the variable <var>crt</var> controls whether and when S-nail will use the configured <code>PAGER</code> for display instead of directly writing to the user terminal <var>screen</var>, the sole difference to the command <code>more</code>, which will always use the <code>PAGER</code>. The command <code>top</code> will instead only show the first <var>toplines</var> of a message (maybe even compressed if <var>topsqueeze</var> is set). Message display experience may improve by setting and adjusting <var>mime-counter-evidence</var>, and also see HTML mail and MIME attachments.</p>
<p>By default the current message (“dot”) is displayed, but like with many other commands it is possible to give a fancy message specification (see Specifying messages), for example ‘<code>t:u</code>’ will display all unread messages, ‘<code>t.</code>’ will display the “dot”, ‘<code>t 1 5</code>’ will type the messages 1 and 5, ‘<code>t 1-5</code>’ will type the messages 1 through 5, and ‘<code>t-</code>’ and ‘<code>t+</code>’ will display the previous and the next message, respectively. The command <code>search</code> (a more substantial alias for <code>from</code>) will display a header summary of the given message specification list instead of their content; the following will search for subjects:</p>

<p><code>? from '@Some subject to search for'</code></p>
<p>In the default setup all header fields of a message will be <code>type</code>d, but fields can be white- or blacklisted for a variety of applications by using the command <code>headerpick</code>, e.g., to restrict their display to a very restricted set for <code>type</code>: ‘<code><code>headerpick</code> <code>type retain</code> <var>from to cc subject</var></code>’. In order to display all header fields of a message regardless of currently active ignore or retain lists, use the commands <code>Type</code> and <code>Top</code>; <code>Show</code> will show the raw message content. Note that historically the global s-nail.rc not only adjusts the list of displayed headers, but also sets <var>crt</var>. ([v15 behaviour may differ] A yet somewhat restricted) Reliable scriptable message inspection is available via <code>digmsg</code>.</p>
<p>Dependent upon the configuration a line editor (see the section On terminal control and line editor) aims at making the user experience with the many COMMANDS a bit nicer. When reading the system <var>inbox</var>, or when <code>-f</code> (or <code>folder</code>) specified a mailbox explicitly prefixed with the special ‘<code>%:</code>’ modifier (to propagate it to a primary system mailbox), then messages which have been read (see Message states) will be automatically moved to a secondary mailbox, the user's <code>MBOX</code> file, when the mailbox is left, either by changing the active mailbox or by quitting S-nail – this automatic moving from a system- or primary- to the secondary mailbox is not performed when the variable <var>hold</var> is set. Messages can also be explicitly <code>move</code>d to other mailboxes, whereas <code>copy</code> keeps the original message. <code>write</code> can be used to write out data content of specific parts of messages.</p>
<p>After examining a message the user can <code>reply</code> ‘<code>r</code>’ to the sender and all recipients (which will also be placed in ‘<code>To:</code>’ unless <var>recipients-in-cc</var> is set), or <code>Reply</code> ‘<code>R</code>’ exclusively to the sender(s). To comply with with the receivers desired reply address the quadoptions <var>followup-to-honour</var> and <var>reply-to-honour</var> should usually be set. The commands <code>Lreply</code> and <code>Lfollowup</code> know how to apply a special addressee massage, see Mailing lists. Dependent on the presence and value of <var>quote</var> the message being replied to will be included in a quoted form. <code>forward</code>ing a message will allow editing the new message: the original message will be contained in the message body, adjusted according to <code>headerpick</code>. It is possible to <code>resend</code> or <code>Resend</code> messages: the former will add a series of ‘<code>Resent-</code>’ headers, whereas the latter will not; different to newly created messages editing is not possible and no copy will be saved even with <var>record</var> unless the additional variable <var>record-resent</var> is set. When sending, replying or forwarding messages comments and full names will be stripped from recipient addresses unless the internal variable <var>fullnames</var> is set.</p>
<p>Of course messages can be <code>delete</code> ‘<code>d</code>’, and they can spring into existence again via <code>undelete</code>, or when the S-nail session is ended via the <code>exit</code> or <code>xit</code> commands to perform a quick program termation. To end a mail processing session regularly and perform a full program exit one may issue the command <code>quit</code>. It will, among others, move read messages to the secondary mailbox <code>MBOX</code> as necessary, discard deleted messages in the current mailbox, and update the [Option]al (see <var>features</var>) line editor <var>history-file</var>. By the way, whenever the main event loop is about to look out for the next input line it will trigger the hook <var>on-main-loop-tick</var>.</p> <h3>HTML mail and MIME attachments</h3>
<p>HTML-only messages become more and more common, and many messages come bundled with a bouquet of MIME (Multipurpose Internet Mail Extensions) parts and attachments. To get a notion of MIME types there is a built-in default set, onto which the content of The mime.types files will be added (as configured and allowed by <var>mimetypes-load-control</var>). Types can also become registered and listed with the command <code>mimetype</code>. To improve interaction with the faulty MIME part declarations of real life <var>mime-counter-evidence</var> will allow verification of the given assertion, and the possible provision of an alternative, better MIME type. Note plain text parts will always be preferred in ‘<code>multipart/alternative</code>’ MIME messages unless <var>mime-alternative-favour-rich</var> is set.</p>
<p>Whereas a simple HTML-to-text filter for displaying HTML messages is [Option]ally supported (indicated by ‘<code>,+filter-html-tagsoup,</code>’ in <var>features</var>), MIME types other than plain text cannot be handled directly. To deal with specific non-text MIME types or file extensions programs need to be registered which either prepare (re-)integrable plain text versions of their input (a mode which is called <code>copiousoutput</code>), or display the content externally, for example in a graphical window: the latter type is only considered by and for the command <code>mimeview</code>.</p>
<p>To install a handler program for a MIME type an according <var>pipe-TYPE/SUBTYPE</var> variable needs to be set; to define a handler for a file extension <var>pipe-EXTENSION</var> can be used – these handlers take precedence. [Option]ally mail user agent configuration is supported (see The Mailcap files), and will be queried for display or quote handlers after the former ones. Type-markers registered via <code>mimetype</code> are the last possible source for information how to handle a MIME type.</p>
<p>For example, to display HTML messages integrated via the text browsers <a href="/docs/linux/man/1-lynx/">lynx</a>(1) or <a href="/docs/linux/man/1-elinks/">elinks</a>(1), register a MathML MIME type and enable its plain text display, and to open PDF attachments in an external PDF viewer, asynchronously and with some other magic attached:</p> <pre>? if &quot;$features&quot; !% ,+filter-html-tagsoup,
?   #set pipe-text/html='?* elinks -force-html -dump 1'
?   set pipe-text/html='?* lynx -stdin -dump -force_html'
?   # Display HTML as plain text instead
?   #set pipe-text/html=?t
? endif

? mimetype ?t application/mathml+xml mathml

? wysh set pipe-application/pdf='?&amp;=? \
    trap &quot;rm -f \&quot;${MAILX_FILENAME_TEMPORARY}\&quot;&quot; EXIT;\
    trap &quot;trap \&quot;\&quot; INT QUIT TERM; exit 1&quot; INT QUIT TERM;\
    mupdf &quot;${MAILX_FILENAME_TEMPORARY}&quot;'

? define showhtml {
?   \localopts yes
?   \set mime-alternative-favour-rich pipe-text/html=?h?
?   \type &quot;$@&quot;
? }
? \commandalias html \\call showhtml</pre> <h3>Mailing lists</h3>
<p>Known or subscribed-to mailing lists may be flagged in the summary of <code>headers</code> (<var>headline</var> format character ‘<code>%L</code>’), and will gain special treatment when sending mails: the variable <var>followup-to-honour</var> will ensure that a ‘<code>Mail-Followup-To:</code>’ header is honoured when a message is being replied to (<code>reply</code>, <code>followup</code>, <code>Lreply</code>, <code>Lfollowup</code>), and <var>followup-to</var> controls creation of this header when creating <code>mail</code>s, if the necessary user setup (from, sender); is available; then, it may also be created automatically, for example when list-replying via <code>Lreply</code> or <code>Lfollowup</code>, when <code>followup</code> or <code>reply</code> is used and the messages ‘<code>Mail-Followup-To:</code>’ is honoured etc.</p>
<p>The commands <code>mlist</code> and <code>mlsubscribe</code> manage S-nails notion of which addresses are mailing lists. With the [Option]al regular expression support any address which contains any of the magic regular expression characters (‘<code>^[*+?|$</code>’; see <a href="/docs/linux/man/7-re_format/">re_format</a>(7) or <a href="/docs/linux/man/7-regex/">regex</a>(7), dependent on the host system) will be compiled and used as one, possibly matching many addresses. It is not possible to escape the “magic”: in order to match special characters as-is, bracket expressions must be used, for example ‘<code><code>search</code> <code>@subject@'[[]open bracket'</code></code>’.</p> <pre>? set followup-to followup-to-honour=ask-yes \
    reply-to-honour=ask-yes
? mlist a1@b1.c1 a2@b2.c2 '.*@lists\.c3$'
? mlsubscribe a4@b4.c4 exact@lists.c3</pre> <p>Known and subscribed lists differ in that for the latter the <var>user</var>s address is not part of a generated ‘<code>Mail-Followup-To:</code>’. There are exceptions, for example if multiple lists are addressed and not all have the subscription attribute. When replying to a message its list address (‘<code>List-Post:</code>’ header) is automatically and temporarily treated like a known <code>mlist</code>; dependent on the variable <var>reply-to-honour</var> an existing ‘<code>Reply-To:</code>’ is used instead (if it is a single address on the same domain as ‘<code>List-Post:</code>’) in order to accept a list administrator's wish that is supposed to have been manifested like that.</p>
<p>For convenience and compatibility with mail programs that do not honour the non-standard M-F-T, an automatic user entry in the carbon-copy ‘<code>Cc:</code>’ address list of generated message can be created by setting <var>followup-to-add-cc</var>. This entry will be added whenever the user will be placed in the ‘<code>Mail-Followup-To:</code>’ list, and is not a regular addressee already. <var>reply-to-swap-in</var> tries to deal with the address rewriting that many mailing-lists nowadays perform to work around DKIM / DMARC etc. standard imposed problems.</p> <h3>Signed and encrypted messages with S/MIME</h3>
<p>[Option] S/MIME provides two central mechanisms: message signing and message encryption. A signed message contains some data in addition to the regular text. The data can be used to verify that the message has been sent using a valid certificate, that the sender address matches that in the certificate, and that the message text has not been altered. Signing a message does not change its regular text; it can be read regardless of whether the recipients software is able to handle S/MIME. It is thus usually possible to sign all outgoing messages if so desired.</p>
<p>Encryption, in contrast, makes the message text invisible for all people except those who have access to the secret decryption key. To encrypt a message, the specific recipients public encryption key must be known. It is therefore not possible to send encrypted mail to people unless their key has been retrieved from either previous communication or public key directories. Because signing is performed with private keys, and encryption with public keys, messages should always be signed before being encrypted.</p>
<p>A central concept to S/MIME is that of the certification authority (CA). A CA is a trusted institution that issues certificates. For each of these certificates it can be verified that it really originates from the CA, provided that the CA's own certificate is previously known. A set of CA certificates is usually delivered and installed together with the cryptographical library that is used on the local system. Therefore reasonable security for S/MIME on the Internet is provided if the source that provides that library installation is trusted. It is also possible to use a specific pool of trusted certificates. If this is desired, <var>smime-ca-no-defaults</var> should be set to avoid using the default certificate pool, and <var>smime-ca-file</var> and/or <var>smime-ca-dir</var> should be pointed to a trusted pool of certificates. A certificate cannot be more secure than the method its CA certificate has been retrieved with.</p>
<p>This trusted pool of certificates is used by the command <code>verify</code> to ensure that the given S/MIME messages can be trusted. If so, verified sender certificates that were embedded in signed messages can be saved locally with the command <code>certsave</code>, and used by S-nail to encrypt further communication with these senders:</p> <pre>? certsave FILENAME
? set smime-encrypt-USER@HOST=FILENAME \
    smime-cipher-USER@HOST=AES256</pre> <p>To sign outgoing messages, in order to allow receivers to verify the origin of these messages, a personal S/MIME certificate is required. S-nail supports password-protected personal certificates (and keys), see <var>smime-sign-cert</var>. The section On URL syntax and credential lookup gives an overview of the possible sources of user credentials, and S/MIME step by step shows examplarily how a private S/MIME certificate can be obtained. In general, if such a private key plus certificate “pair” is available, all that needs to be done is to set some variables:</p> <pre>? set smime-sign-cert=ME@exam.ple.paired \
    smime-sign-digest=SHA512 \
    smime-sign from=myname@my.host</pre> <p>Variables of interest for S/MIME in general are <var>smime-ca-dir</var>, <var>smime-ca-file</var>, <var>smime-ca-flags</var>, <var>smime-ca-no-defaults</var>, <var>smime-crl-dir</var>, <var>smime-crl-file</var>. For S/MIME signing of interest are <var>smime-sign</var>, <var>smime-sign-cert</var>, <var>smime-sign-include-certs</var> and <var>smime-sign-digest</var>. Additional variables of interest for S/MIME en- and decryption: <var>smime-cipher</var> and <var>smime-encrypt-USER@HOST</var>. Variables of secondary interest may be <var>content-description-smime-message</var> and <var>content-description-smime-signature</var>. S/MIME is available if ‘<code>,+smime,</code>’ is included in <var>features</var>.</p>
<p>[v15 behaviour may differ] Note that neither S/MIME signing nor encryption applies to message subjects or other header fields yet. Thus they may not contain sensitive information for encrypted messages, and cannot be trusted even if the message content has been verified. When sending signed messages, it is recommended to repeat any important header information in the message text.</p> <h3>On URL syntax and credential lookup</h3>
<p>For accessing protocol-specific resources Uniform Resource Locators (URL, RFC 3986) have become omnipresent. Here they are expected in a “normalized” variant, not used in data exchange, but only meant as a compact, easy-to-use way of defining and representing information in a well-known notation; as such they do not conform to any real standard. Optional parts are placed in brackets ‘<code>[]</code>’, optional either because there also exist other ways to define the information, or because the part is protocol specific. ‘<code>/path</code>’ for example is used by the [Option]al Maildir <code>folder</code> type and the IMAP protocol, but not by POP3. If ‘<code>USER</code>’ and ‘<code>PASSWORD</code>’ are included in an URL server specification, URL percent encoded (RFC 3986) forms are needed, generable with <code>urlcodec</code>.</p>

<p><code>PROTOCOL://[USER[:PASSWORD]@]server[:port][/path]</code></p>
<p>Often INTERNAL VARIABLES exist in multiple versions, called “variable chains” in this document: the plain ‘<code>variable</code>’ as well as ‘<code>variable-HOST</code>’ and ‘<code>variable-USER@HOST</code>’. If a port was specified ‘<code>HOST</code>’ really means ‘<code>server:port</code>’, not ‘<code>server</code>’. And this ‘<code>USER</code>’ is never in URL percent encoded form. For example, whether the hypothetical ‘<code>smtp://wings%3Aof@a.dove</code>’ including user and password was used, or whether it was ‘<code>smtp://a.dove</code>’ and it came from a different source, to lookup the chain <var>tls-config-pairs</var> first ‘<code>tls-config-pairs-wings:of@a.dove</code>’ is looked up, then ‘<code>tls-config-pairs-a.dove</code>’, before finally looking up the plain variable.</p>
<p>The logic to collect (an <code>account</code>s) credential information is as follows:</p>
<ul> <li>A user is always required. If no ‘<code>USER</code>’ has been given in the URL the variables <var>user-HOST</var> and <var>user</var> are looked up. Afterwards, when enforced by the [Option]al variables <var>netrc-lookup-HOST</var> or <var>netrc-lookup</var>, The .netrc file of the user will be searched for a ‘<code>HOST</code>’ specific entry which provides a ‘<code>login</code>’ name: only unambiguous entries are used (one possible matching entry for ‘<code>HOST</code>’). <p>If there is still no ‘<code>USER</code>’ then the verified <code>LOGNAME</code>, known to be a valid user on the current host, is used.</p> </li> <li>Authentication: unless otherwise noted the chain <var>PROTOCOL-auth-USER@HOST</var>, <var>PROTOCOL-auth-HOST</var>, <var>PROTOCOL-auth</var> is checked, falling back to a protocol-specific default as necessary.</li> <li>If no ‘<code>PASSWORD</code>’ has been given in the URL, then if the ‘<code>USER</code>’ has been found through the [Option]al <var>netrc-lookup</var>, that may have also provided the password. Otherwise the chain <var>password-USER@HOST</var>, <var>password-HOST</var>, <var>password</var> is looked up. <p>Thereafter the (now complete) [Option]al chain <var>netrc-lookup-USER@HOST</var>, <var>netrc-lookup-HOST</var>, <var>netrc-lookup</var> is checked, if set the <code>netrc</code> cache is searched for a password only (multiple user accounts for a single machine may exist as well as a fallback entry without user but with a password).</p> <p>If at that point there is still no password available, but the (protocols') chosen authentication type requires a password, then in interactive mode the user will be prompted on the terminal.</p> </li>
</ul>
<p><b>Note:</b> S/MIME verification works relative to the values found in the ‘<code>From:</code>’ (or ‘<code>Sender:</code>’) header field(s), which means the values of <var>smime-sign</var>, <var>smime-sign-cert</var>, <var>smime-sign-include-certs</var> and <var>smime-sign-digest</var> will not be looked up using the ‘<code>USER</code>’ and ‘<code>HOST</code>’ chains from above, but instead use the corresponding values from the message that is being worked on. If no address matches we assume and use the setting of <var>from</var>. In unusual cases multiple and different ‘<code>USER</code>’ and ‘<code>HOST</code>’ combinations may therefore be involved – on the other hand those unusual cases become possible. The usual case is as short as:</p> <pre>set mta=smtp://USER:PASS@HOST smtp-use-starttls \
    smime-sign smime-sign-cert=+smime.pair \
    from=myname@my.host</pre> <p>The section EXAMPLES contains complete example configurations.</p> <h3>Encrypted network communication</h3>
<p>[Option] SSL (Secure Sockets Layer) aka its successor TLS (Transport Layer Security) are protocols which aid in securing communication by providing a safely initiated and encrypted network connection. A central concept of TLS are certificates: as part of each network connection setup a (set of) certificates will be exchanged through which the identity of the network peer can be cryptographically verified; if possible the TLS/SNI (ServerNameIndication) extension will be enabled to allow servers fine-grained control over the certificates being used. A locally installed pool of trusted certificates will then be inspected, and verification will succeed if it contains a(n in)direct signer of the presented certificate(s).</p>
<p>The local pool of trusted so-called CA (Certification Authority) certificates is usually delivered with and used along the TLS library. A custom pool of trusted certificates can be selected by pointing <var>tls-ca-file</var> and/or (with special preparation) <var>tls-ca-dir</var> to the desired location; setting <var>tls-ca-no-defaults</var> in addition will avoid additional inspection of the default pool. A certificate cannot be more secure than the method its CA certificate has been retrieved with. For inspection or other purposes, the certificate of a server (as seen when connecting to it) can be fetched with the command <code>tls</code> (port can usually be the protocol name, too, and <var>tls-verify</var> is taken into account here):</p> <pre>$ s-nail -vX 'tls certchain SERVER-URL[:PORT]; x'</pre> <p>A local pool of CA certificates is not strictly necessary, however, server certificates can also be verified via their fingerprint. For this a message digest will be calculated and compared against the variable chain <var>tls-fingerprint</var>, and verification will succeed if the fingerprint matches. The message digest (algorithm) can be configured via the variable chain <var>tls-fingerprint-digest</var>; <code>tls</code> can again be used:</p> <pre>$ s-nail -X 'wysh set verbose; tls fingerprint SERVER-URL[:PORT]; x'</pre> <p>It depends on the used protocol whether encrypted communication is possible, and which configuration steps have to be taken to enable it. Some protocols, like POP3S, are implicitly encrypted, others, like POP3, can upgrade a plain text connection if so requested. For example, to use the ‘<code>STLS</code>’ that POP3 offers (a member of) the variable (chain) <var>pop3-use-starttls</var> needs to be set, with convenience via <code>shortcut</code>:</p> <pre>shortcut encpop1 pop3s://pop1.exam.ple

shortcut encpop2 pop3://pop2.exam.ple
set pop3-use-starttls-pop2.exam.ple

set mta=smtps://smtp.exam.ple:465
set mta=smtp://smtp.exam.ple smtp-use-starttls</pre> <p>Normally that is all there is to do, given that TLS libraries try to provide safe defaults, plenty of knobs however exist to adjust settings. For example certificate verification settings can be fine-tuned via <var>tls-ca-flags</var>, and the TLS configuration basics are accessible via <var>tls-config-pairs</var>, for example to control protocol versions or cipher lists. In the past hints on how to restrict the set of protocols to highly secure ones were indicated, but as of the time of this writing the list of protocols or ciphers may need to become relaxed in order to be able to connect to some servers; the following example allows connecting to a “Lion” that uses OpenSSL 0.9.8za from June 2014 (refer to INTERNAL VARIABLES for more on variable chains):</p> <pre>wysh set tls-config-pairs-lion@exam.ple='MinProtocol=TLSv1.1,\
    CipherString=TLSv1.2:!aNULL:!eNULL:\
      ECDHE-RSA-AES256-SHA:ECDHE-ECDSA-AES256-SHA:\
      DHE-RSA-AES256-SHA:@STRENGTH'</pre> <p>The OpenSSL program ciphers(1) should be referred to when creating a custom cipher list. Variables of interest for TLS in general are <var>tls-ca-dir</var>, <var>tls-ca-file</var>, <var>tls-ca-flags</var>, <var>tls-ca-no-defaults</var>, <var>tls-config-file</var>, <var>tls-config-module</var>, <var>tls-config-pairs</var>, <var>tls-crl-dir</var>, <var>tls-crl-file</var>, <var>tls-rand-file</var> as well as <var>tls-verify</var>. Also see <var>tls-features</var>. TLS is available if ‘<code>+tls</code>’ is included in <var>features</var>.</p> <h3>Character sets</h3>
<p>[Option] The user's locale environment is detected by looking at the <code>LC_ALL</code> environment variable. The internal variable <var>ttycharset</var> will be set to the detected terminal character set accordingly, and will thus show up in the output of commands like <code>set</code> and <code>varshow</code>. This character set will be targeted when trying to display data, and user input data is expected to be in this character set, too.</p>
<p>When creating messages their character input data is classified. 7-bit clean text data and attachments will be classified as <var>charset-7bit</var>. 8-bit data will [Option]ally be converted into members of <var>sendcharsets</var> until a character set conversion succeeds. <var>charset-8bit</var> is the implied default last member of this list. If no 8-bit character set is capable to represent input data, no message will be sent, and its text will optionally be <var>save</var>d in <code>DEAD</code>. If that is not acceptable, for example in script environments, <var>mime-force-sendout</var> can be set to force sending of non-convertible data as ‘<code>application/octet-stream</code>’ classified binary content instead: like this receivers still have the option to inspect message content (for example via <var>mime-counter-evidence</var>). If the [Option]al character set conversion is not available (<var>features</var> misses ‘<code>,+iconv,</code>’), <var>ttycharset</var> is the only supported character set for non 7-bit clean data, and it is simply assumed it can be used to exchange 8-bit messages.</p>
<p><var>ttycharset</var> may also be given an explicit value to send mail in a completely “faked” locale environment, which can be used to generate and send for example 8-bit UTF-8 input data in a pure 7-bit US-ASCII ‘<code>LC_ALL=C</code>’ environment (an example of this can be found in the section On sending mail, and non-interactive mode). Due to lack of programming interfaces reading mail will not really work as expected in a faked environment: whereas <var>ttycharset</var> might be addressable, any output will be made safely printable, as via <code>vexpr</code> <code>makeprint</code>, according to the actual locale environment, which is not affected by <var>ttycharset.</var></p>
<p>Classifying 7-bit clean data as <var>charset-7bit</var> is a problem if the input character set (<var>ttycharset</var>) is a multibyte character set that is itself 7-bit clean. For example, the Japanese character set ISO-2022-JP is, but is capable to encode the rich set of Japanese Kanji, Hiragana and Katakana characters: in order to notify receivers of this character set the mail message must be MIME encoded so that the character set ISO-2022-JP can be advertised, otherwise an invalid email message would result! To achieve this, the variable <var>charset-7bit</var> can be set to ISO-2022-JP. (Today a better approach regarding email is the usage of UTF-8, which uses 8-bit bytes for non-US-ASCII data.)</p>
<p>When replying to a message and the variable <var>reply-in-same-charset</var> is set, the character set of the message being replied to is tried first as a target character set (still being a subject of <code>charsetalias</code> filtering, however). Another opportunity is <var>sendcharsets-else-ttycharset</var> to reflect the user's locale environment automatically, it will treat <var>ttycharset</var> as an implied member of (an unset) <var>sendcharsets</var>.</p>
<p>[Option] When reading messages, their text data is converted into <var>ttycharset</var> as necessary in order to display them on the user's terminal. Unprintable characters and invalid byte sequences are detected and replaced by substitution characters. Character set mappings for source character sets can be established with <code>charsetalias</code>, which may be handy to work around faulty or incomplete character set catalogues (one could for example add a missing LATIN1 to ISO-8859-1 mapping), or to enforce treatment of one character set as another one (“interpret LATIN1 as CP1252”). Also see <var>charset-unknown-8bit</var> to deal with another hairy aspect of message interpretation.</p>
<p>In general, if a message saying “cannot convert from a to b” appears, either some characters are not appropriate for the currently selected (terminal) character set, or the needed conversion is not supported by the system. In the first case, it is necessary to set an appropriate <code>LC_CTYPE</code> locale and/or the variable <var>ttycharset</var>. The best results are usually achieved when running in a UTF-8 locale on a UTF-8 capable terminal, in which case the full Unicode spectrum of characters is available. In this setup characters from various countries can be displayed, while it is still possible to use more simple character sets for sending to retain maximum compatibility with older mail clients.</p>
<p>On the other hand the POSIX standard defines a locale-independent 7-bit “portable character set” that should be used when overall portability is an issue, the even more restricted subset named “portable filename character set” consists of A-Z, a-z, 0-9, period ‘<code>.</code>’, underscore ‘<code>_</code>’ and hyphen-minus ‘<code>-</code>’.</p> <h3>Message states</h3>
<p>S-nail differentiates in between several message states; the current state will be reflected in the summary of <code>headers</code> if the <var>attrlist</var> of the configured <var>headline</var> allows, and Specifying messages dependent on their state is possible. When operating on the system <var>inbox</var>, or in any other primary system mailbox, special actions, like the automatic moving of messages to the secondary mailbox <code>MBOX</code>, may be applied when the mailbox is left (also implicitly by program termination, unless the command <code>exit</code> was used) – however, because this may be irritating to users which are used to “more modern” mail-user-agents, the provided global s-nail.rc template sets the internal <var>hold</var> and <var>keepsave</var> variables in order to suppress this behaviour.</p>
<dl> 
<dt>‘<code>new</code>’</dt> 
<dd>Message has neither been viewed nor moved to any other state. Such messages are retained even in the primary system mailbox.</dd> 
<dt>‘<code>unread</code>’</dt> 
<dd>Message has neither been viewed nor moved to any other state, but the message was present already when the mailbox has been opened last: Such messages are retained even in the primary system mailbox.</dd> 
<dt>‘<code>read</code>’</dt> 
<dd>The message has been processed by one of the following commands: <code>~f</code>, <code>~m</code>, <code>~F</code>, <code>~M</code>, <code>copy</code>, <code>mbox</code>, <code>next</code>, <code>pipe</code>, <code>Print</code>, <code>print</code>, <code>top</code>, <code>Type</code>, <code>type</code>, <code>undelete</code>. The commands <code>dp</code> and <code>dt</code> will always try to automatically “step” and <code>type</code> the “next” logical message, and may thus mark multiple messages as read, the <code>delete</code> command will do so if the internal variable <var>autoprint</var> is set. <p>Except when the <code>exit</code> command is used, messages that are in a primary system mailbox and are in ‘<code>read</code>’ state when the mailbox is left will be saved in the secondary mailbox <code>MBOX</code> unless the internal variable <var>hold</var> it set.</p> </dd> 
<dt>‘<code>deleted</code>’</dt> 
<dd>The message has been processed by one of the following commands: <code>delete</code>, <code>dp</code>, <code>dt</code>. Only <code>undelete</code> can be used to access such messages.</dd> 
<dt>‘<code>preserved</code>’</dt> 
<dd>The message has been processed by a <code>preserve</code> command and it will be retained in its current location.</dd> 
<dt>‘<code>saved</code>’</dt> 
<dd>The message has been processed by one of the following commands: <code>save</code> or <code>write</code>. Unless when the <code>exit</code> command is used, messages that are in a primary system mailbox and are in ‘<code>saved</code>’ state when the mailbox is left will be deleted; they will be saved in the secondary mailbox <code>MBOX</code> when the internal variable <var>keepsave</var> is set.</dd>
</dl>
<p>In addition to these message states, flags which otherwise have no technical meaning in the mail system except allowing special ways of addressing them when Specifying messages can be set on messages. These flags are saved with messages and are thus persistent, and are portable between a set of widely used MUAs.</p>
<dl> 
<dt><code>answered</code></dt> 
<dd>Mark messages as having been answered.</dd> 
<dt><code>draft</code></dt> 
<dd>Mark messages as being a draft.</dd> 
<dt><code>flag</code></dt> 
<dd>Mark messages which need special attention.</dd>
</dl> <h3>Specifying messages</h3>
<p>[Only new quoting rules] <code>COMMANDS</code> which take Message list arguments, such as <code>search</code>, <code>type</code>, <code>copy</code>, and <code>delete</code>, can perform actions on a number of messages at once. Specifying invalid messages, or using illegal syntax, will cause errors to be reported through the INTERNAL VARIABLES <var>!</var>, <var>^ERR</var> and companions, as well as the command exit status <var>?</var>.</p>
<p>For example, ‘<code>delete 1 2</code>’ deletes the messages 1 and 2, whereas ‘<code>delete 1-5</code>’ will delete the messages 1 through 5. In sorted or threaded mode (see the <code>sort</code> command), ‘<code>delete 1-5</code>’ will delete the messages that are located between (and including) messages 1 through 5 in the sorted/threaded order, as shown in the <code>headers</code> summary.</p>
<p>Errors can for example be <var>^ERR</var>-BADMSG when requesting an invalid message, <var>^ERR</var>-NOMSG if no applicable message can be found, <var>^ERR</var>-CANCELED for missing informational data (mostly thread-related). <var>^ERR</var>-INVAL for invalid syntax as well as <var>^ERR</var>-IO for input/output errors can happen. The following special message names exist:</p>
<dl> 
<dt><var>.</var></dt> 
<dd>The current message, the so-called “dot”.</dd> 
<dt><var>;</var></dt> 
<dd>The message that was previously the current message; needs to be quoted.</dd> 
<dt><var>,</var></dt> 
<dd>The parent message of the current message, that is the message with the Message-ID given in the ‘<code>In-Reply-To:</code>’ field or the last entry of the ‘<code>References:</code>’ field of the current message.</dd> 
<dt><var>-</var></dt> 
<dd>The previous undeleted message, or the previous deleted message for the <code>undelete</code> command; In <code>sort</code>ed or ‘<code>thread</code>’ed mode, the previous such message in the according order.</dd> 
<dt><var>+</var></dt> 
<dd>The next undeleted message, or the next deleted message for the <code>undelete</code> command; In <code>sort</code>ed or ‘<code>thread</code>’ed mode, the next such message in the according order.</dd> 
<dt><var>^</var></dt> 
<dd>The first undeleted message, or the first deleted message for the <code>undelete</code> command; In <code>sort</code>ed or ‘<code>thread</code>’ed mode, the first such message in the according order.</dd> 
<dt><var>$</var></dt> 
<dd>The last message; In <code>sort</code>ed or ‘<code>thread</code>’ed mode, the last such message in the according order. Needs to be quoted.</dd> 
<dt><var>&amp;</var><var>x</var></dt> 
<dd>In ‘<code>thread</code>’ed <code>sort</code> mode, selects the message addressed with <var>x</var>, where <var>x</var> is any other message specification, and all messages from the thread that begins at it. Otherwise it is identical to <var>x</var>. If <var>x</var> is omitted, the thread beginning with the current message is selected.</dd> 
<dt><var>*</var></dt> 
<dd>All messages.</dd> 
<dt><var>`</var></dt> 
<dd>All messages that were included in the Message list arguments of the previous command; needs to be quoted. (A convenient way to read all new messages is to select them via ‘<code>from :n</code>’, as below, and then to read them in order with the default command — <code>next</code> — simply by successively typing ‘<code>`</code>’; for this to work <var>showlast</var> must be set.)</dd> 
<dt><var>x-y</var></dt> 
<dd>An inclusive range of message numbers. Selectors that may also be used as endpoints include any of <var>.;-+^$</var>.</dd> 
<dt><var>address</var></dt> 
<dd>A case-insensitive “any substring matches” search against the ‘<code>From:</code>’ header, which will match addresses (too) even if <var>showname</var> is set (and POSIX says “any address as shown in a header summary shall be matchable in this form”); However, if the <var>allnet</var> variable is set, only the local part of the address is evaluated for the comparison, not ignoring case, and the setting of <var>showname</var> is completely ignored. For finer control and match boundaries use the ‘<code>@</code>’ search expression.</dd> 
<dt><var>/</var><var>string</var></dt> 
<dd>All messages that contain <var>string</var> in the subject field (case ignored according to locale). See also the <var>searchheaders</var> variable. If <var>string</var> is empty, the string from the previous specification of that type is used again.</dd> 
<dt>[<var>@</var><var>name-list</var>]<var>@</var><var>expr</var></dt> 
<dd>All messages that contain the given case-insensitive search <var>expr</var>ession; If the [Option]al regular expression support is available <var>expr</var> will be interpreted as (an extended) one if any of the magic regular expression characters is seen. If the optional <var>@</var><var>name-list</var> part is missing the search is restricted to the subject field body, but otherwise <var>name-list</var> specifies a comma-separated list of header fields to search, for example  <p><code>'@to,from,cc@Someone i ought to know'</code></p> <p>In order to search for a string that includes a ‘<code>@</code>’ (commercial at) character the <var>name-list</var> is effectively non-optional, but may be given as the empty string. Also, specifying an empty search <var>expr</var>ession will effectively test for existence of the given header fields. Some special header fields may be abbreviated: ‘<code>f</code>’, ‘<code>t</code>’, ‘<code>c</code>’, ‘<code>b</code>’ and ‘<code>s</code>’ will match ‘<code>From</code>’, ‘<code>To</code>’, ‘<code>Cc</code>’, ‘<code>Bcc</code>’ and ‘<code>Subject</code>’, respectively and case-insensitively. [Option]ally, and just like <var>expr</var>, <var>name-list</var> will be interpreted as (an extended) regular expression if any of the magic regular expression characters is seen.</p> <p>The special names ‘<code>header</code>’ or ‘<code>&lt;</code>’ can be used to search in (all of) the header(s) of the message, and the special names ‘<code>body</code>’ or ‘<code>&gt;</code>’ and ‘<code>text</code>’ or ‘<code>=</code>’ will perform full text searches – whereas the former searches only the body, the latter also searches the message header ([v15 behaviour may differ] this mode yet brute force searches over the entire decoded content of messages, including administrativa strings).</p> <p>This specification performs full text comparison, but even with regular expression support it is almost impossible to write a search expression that safely matches only a specific address domain. To request that the body content of the header is treated as a list of addresses, and to strip those down to the plain email address which the search expression is to be matched against, prefix the effective <var>name-list</var> with a tilde ‘<code>~</code>’:</p>  <p><code>'@~f,c@@a\.safe\.domain\.match$'</code></p> </dd> 
<dt><var>:c</var></dt> 
<dd>All messages of state or with matching condition ‘<code>c</code>’, where ‘<code>c</code>’ is one or multiple of the following colon modifiers:  <dl> 
<dt><var>a</var></dt> 
<dd><code>answered</code> messages (cf. the variable <var>markanswered</var>).</dd> 
<dt><var>d</var></dt> 
<dd>‘<code>deleted</code>’ messages (for the <code>undelete</code> and <code>from</code> commands only).</dd> 
<dt><var>f</var></dt> 
<dd><code>flag</code>ged messages.</dd> 
<dt><var>L</var></dt> 
<dd>Messages with receivers that match <code>mlsubscribe</code>d addresses.</dd> 
<dt><var>l</var></dt> 
<dd>Messages with receivers that match <code>mlist</code>ed addresses.</dd> 
<dt><var>n</var></dt> 
<dd>‘<code>new</code>’ messages.</dd> 
<dt><var>o</var></dt> 
<dd>Old messages (any not in state ‘<code>read</code>’ or ‘<code>new</code>’).</dd> 
<dt><var>r</var></dt> 
<dd>‘<code>read</code>’ messages.</dd> 
<dt><var>S</var></dt> 
<dd>[Option] Messages with unsure spam classification (see Handling spam).</dd> 
<dt><var>s</var></dt> 
<dd>[Option] Messages classified as spam.</dd> 
<dt><var>t</var></dt> 
<dd>Messages marked as <code>draft</code>.</dd> 
<dt><var>u</var></dt> 
<dd>‘<code>unread</code>’ messages.</dd> </dl> </dd>
</dl>
<p>[Option] IMAP-style SEARCH expressions may also be used. These consist of keywords and criterions, and because Message list arguments are split into tokens according to Shell-style argument quoting it is necessary to quote the entire IMAP search expression in order to ensure that it remains a single token. This addressing mode is available with all types of mailbox <code>folder</code>s; S-nail will perform the search locally as necessary. Strings must be enclosed by double quotation marks ‘<code>&quot;</code>’ in their entirety if they contain whitespace or parentheses; within the quotes, only reverse solidus ‘<code>\</code>’ is recognized as an escape character. All string searches are case-insensitive. When the description indicates that the “envelope” representation of an address field is used, this means that the search string is checked against both a list constructed as</p> <pre>'(&quot;name&quot; &quot;source&quot; &quot;local-part&quot; &quot;domain-part&quot;)'</pre> <p>for each address, and the addresses without real names from the respective header field. These search expressions can be nested using parentheses, see below for examples.</p>

<dl> 
<dt>(<var>criterion</var>)</dt> 
<dd>All messages that satisfy the given <var>criterion</var>.</dd> 
<dt>(<var>criterion1 criterion2 ... criterionN</var>)</dt> 
<dd>All messages that satisfy all of the given criteria.</dd> 
<dt>(<var>or criterion1 criterion2</var>)</dt> 
<dd>All messages that satisfy either <var>criterion1</var> or <var>criterion2</var>, or both. To connect more than two criteria using ‘<code>or</code>’ specifications have to be nested using additional parentheses, as with ‘<code>(or a (or b c))</code>’, since ‘<code>(or a b c)</code>’ really means ‘<code>((a or b) and c)</code>’. For a simple ‘<code>or</code>’ operation of independent criteria on the lowest nesting level, it is possible to achieve similar effects by using three separate criteria, as with ‘<code>(a) (b) (c)</code>’.</dd> 
<dt>(<var>not criterion</var>)</dt> 
<dd>All messages that do not satisfy <var>criterion</var>.</dd> 
<dt>(<var>bcc &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the envelope representation of the ‘<code>Bcc:</code>’ field.</dd> 
<dt>(<var>cc &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the envelope representation of the ‘<code>Cc:</code>’ field.</dd> 
<dt>(<var>from &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the envelope representation of the ‘<code>From:</code>’ field.</dd> 
<dt>(<var>subject &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the ‘<code>Subject:</code>’ field.</dd> 
<dt>(<var>to &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the envelope representation of the ‘<code>To:</code>’ field.</dd> 
<dt>(<var>header name &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in the specified ‘<code>Name:</code>’ field.</dd> 
<dt>(<var>body &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in their body.</dd> 
<dt>(<var>text &quot;</var><var>string</var><var>&quot;</var>)</dt> 
<dd>All messages that contain <var>string</var> in their header or body.</dd> 
<dt>(<var>larger size</var>)</dt> 
<dd>All messages that are larger than <var>size</var> (in bytes).</dd> 
<dt>(<var>smaller size</var>)</dt> 
<dd>All messages that are smaller than <var>size</var> (in bytes).</dd> 
<dt>(<var>before date</var>)</dt> 
<dd>All messages that were received before <var>date</var>, which must be in the form ‘<code>d[d]-mon-yyyy</code>’, where ‘<code>d</code>’ denotes the day of the month as one or two digits, ‘<code>mon</code>’ is the name of the month – one of ‘<code>Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec</code>’, and ‘<code>yyyy</code>’ is the year as four digits, for example ‘<code>28-Dec-2012</code>’.</dd> 
<dt>(<var>on date</var>)</dt> 
<dd>All messages that were received on the specified date.</dd> 
<dt>(<var>since date</var>)</dt> 
<dd>All messages that were received since the specified date.</dd> 
<dt>(<var>sentbefore date</var>)</dt> 
<dd>All messages that were sent on the specified date.</dd> 
<dt>(<var>senton date</var>)</dt> 
<dd>All messages that were sent on the specified date.</dd> 
<dt>(<var>sentsince date</var>)</dt> 
<dd>All messages that were sent since the specified date.</dd> 
<dt><var>()</var></dt> 
<dd>The same criterion as for the previous search. This specification cannot be used as part of another criterion. If the previous command line contained more than one independent criterion then the last of those criteria is used.</dd>
</dl> <h3>On terminal control and line editor</h3>
<p>[Option] Terminal control through one of the standard UNIX libraries, Termcap Access Library (libtermcap, -ltermcap) or Terminal Information Library (libterminfo, -lterminfo), may be available. For the <code>TERM</code>inal defined in the environment interactive usage aspects, for example Coloured display, and insight of cursor and function keys for the Mailx-Line-Editor (MLE), will be enhanced or enabled. Library interaction can be disabled on a per-invocation basis via <var>termcap-disable</var>, whereas the internal variable <var>termcap</var> is always used as a preferred source of terminal capabilities. (For a usage example see the FAQ entry Not &quot;defunctional&quot;, but the editor key does not work.)</p>
<p>[Option] The built-in Mailx-Line-Editor (MLE) should work in all environments which comply to the ISO C standard ISO/IEC 9899/AMD1:1995 (“ISO C90, Amendment 1”), and will support wide glyphs if possible (the necessary functionality had been removed from ISO C, but was included in X/Open Portability Guide Issue 4 (“XPG4”)). Usage of a line editor in interactive mode can be prevented by setting <var>line-editor-disable</var>. Especially if the [Option]al terminal control support is missing setting entries in <var>termcap</var> will help shall the MLE misbehave, see there for more. The MLE can support a little bit of <code>colour</code>.</p>
<p>[Option] If the <code>history</code> feature is available then input from line editor prompts will be saved in a history list that can be searched in and be expanded from. Such saving can be prevented by prefixing input with any amount of whitespace. Aspects of history, like allowed content and maximum size, as well as whether history shall be saved persistently, can be configured with the internal variables <var>history-file</var>, <var>history-gabby</var>, <var>history-gabby-persist</var> and <var>history-size</var>. There also exists the macro hook <var>on-history-addition</var> which can be used to apply finer control on what enters history.</p>
<p>The MLE supports a set of editing and control commands. By default (as) many (as possible) of these will be assigned to a set of single-letter control codes, which should work on any terminal (and can be generated by holding the “control” key while pressing the key of desire, for example ‘<code>control-D</code>’). If the [Option]al <code>bind</code> command is available then the MLE commands can also be accessed freely by assigning the command name, which is shown in parenthesis in the list below, to any desired key-sequence, and the MLE will instead and also use <code>bind</code> to establish its built-in key bindings (more of them if the [Option]al terminal control is available), an action which can then be suppressed completely by setting <var>line-editor-no-defaults</var>. Shell-style argument quoting notation is used in the following:</p>

<dl> 
<dt>‘<code>\cA</code>’</dt> 
<dd>Go to the start of the line (<code>mle-go-home</code>).</dd> 
<dt>‘<code>\cB</code>’</dt> 
<dd>Move the cursor backward one character (<code>mle-go-bwd</code>).</dd> 
<dt>‘<code>\cC</code>’</dt> 
<dd><a href="/docs/linux/man/3-raise/">raise</a>(3) ‘<code>SIGINT</code>’ (<code>mle-raise-int</code>).</dd> 
<dt>‘<code>\cD</code>’</dt> 
<dd>Forward delete the character under the cursor; quits S-nail if used on the empty line unless the internal variable <var>ignoreeof</var> is set (<code>mle-del-fwd</code>).</dd> 
<dt>‘<code>\cE</code>’</dt> 
<dd>Go to the end of the line (<code>mle-go-end</code>).</dd> 
<dt>‘<code>\cF</code>’</dt> 
<dd>Move the cursor forward one character (<code>mle-go-fwd</code>).</dd> 
<dt>‘<code>\cG</code>’</dt> 
<dd>Cancel current operation, full reset. If there is an active history search or tabulator expansion then this command will first reset that, reverting to the former line content; thus a second reset is needed for a full reset in this case (<code>mle-reset</code>).</dd> 
<dt>‘<code>\cH</code>’</dt> 
<dd>Backspace: backward delete one character (<code>mle-del-bwd</code>).</dd> 
<dt>‘<code>\cI</code>’</dt> 
<dd>[Only new quoting rules] Horizontal tabulator: try to expand the word before the cursor, supporting the usual Filename transformations (<code>mle-complete</code>; this is affected by <code>mle-quote-rndtrip</code> and <var>line-editor-cpl-word-breaks</var>).</dd> 
<dt>‘<code>\cJ</code>’</dt> 
<dd>Newline: commit the current line (<code>mle-commit</code>).</dd> 
<dt>‘<code>\cK</code>’</dt> 
<dd>Cut all characters from the cursor to the end of the line (<code>mle-snarf-end</code>).</dd> 
<dt>‘<code>\cL</code>’</dt> 
<dd>Repaint the line (<code>mle-repaint</code>).</dd> 
<dt>‘<code>\cN</code>’</dt> 
<dd>[Option] Go to the next history entry (<code>mle-hist-fwd</code>).</dd> 
<dt>‘<code>\cO</code>’</dt> 
<dd>([Option]ally context-dependent) Invokes the command <code>dt</code>.</dd> 
<dt>‘<code>\cP</code>’</dt> 
<dd>[Option] Go to the previous history entry (<code>mle-hist-bwd</code>).</dd> 
<dt>‘<code>\cQ</code>’</dt> 
<dd>Toggle roundtrip mode shell quotes, where produced, on and off (<code>mle-quote-rndtrip</code>). This setting is temporary, and will be forgotten once the command line is committed; also see <code>shcodec</code>.</dd> 
<dt>‘<code>\cR</code>’</dt> 
<dd>[Option] Complete the current line from (the remaining) older history entries (<code>mle-hist-srch-bwd</code>).</dd> 
<dt>‘<code>\cS</code>’</dt> 
<dd>[Option] Complete the current line from (the remaining) newer history entries (<code>mle-hist-srch-fwd</code>).</dd> 
<dt>‘<code>\cT</code>’</dt> 
<dd>Paste the snarf buffer (<code>mle-paste</code>).</dd> 
<dt>‘<code>\cU</code>’</dt> 
<dd>The same as ‘<code>\cA</code>’ followed by ‘<code>\cK</code>’ (<code>mle-snarf-line</code>).</dd> 
<dt>‘<code>\cV</code>’</dt> 
<dd>Prompts for a Unicode character (hexadecimal number without prefix, see <code>vexpr</code>) to be inserted (<code>mle-prompt-char</code>). Note this command needs to be assigned to a single-letter control code in order to become recognized and executed during input of a key-sequence (only three single-letter control codes can be used for that shortcut purpose); this control code is then special-treated and thus cannot be part of any other sequence (because it will trigger the <code>mle-prompt-char</code> function immediately).</dd> 
<dt>‘<code>\cW</code>’</dt> 
<dd>Cut the characters from the one preceding the cursor to the preceding word boundary (<code>mle-snarf-word-bwd</code>).</dd> 
<dt>‘<code>\cX</code>’</dt> 
<dd>Move the cursor forward one word boundary (<code>mle-go-word-fwd</code>).</dd> 
<dt>‘<code>\cY</code>’</dt> 
<dd>Move the cursor backward one word boundary (<code>mle-go-word-bwd</code>).</dd> 
<dt>‘<code>\cZ</code>’</dt> 
<dd><a href="/docs/linux/man/3-raise/">raise</a>(3) ‘<code>SIGTSTP</code>’ (<code>mle-raise-tstp</code>).</dd> 
<dt>‘<code>\c[</code>’</dt> 
<dd>Escape: reset a possibly used multibyte character input state machine and [Option]ally a lingering, incomplete key binding (<code>mle-cancel</code>). This command needs to be assigned to a single-letter control code in order to become recognized and executed during input of a key-sequence (only three single-letter control codes can be used for that shortcut purpose). This control code may also be part of a multi-byte sequence, but if a sequence is active and the very control code is currently also an expected input, then the active sequence takes precedence and will consume the control code.</dd> 
<dt>‘<code>\c\</code>’</dt> 
<dd>([Option]ally context-dependent) Invokes the command ‘<code><code>z</code>+</code>’.</dd> 
<dt>‘<code>\c]</code>’</dt> 
<dd>([Option]ally context-dependent) Invokes the command ‘<code><code>z</code>$</code>’.</dd> 
<dt>‘<code>\c^</code>’</dt> 
<dd>([Option]ally context-dependent) Invokes the command ‘<code><code>z</code>0</code>’.</dd> 
<dt>‘<code>\c_</code>’</dt> 
<dd>Cut the characters from the one after the cursor to the succeeding word boundary (<code>mle-snarf-word-fwd</code>).</dd> 
<dt>‘<code>\c?</code>’</dt> 
<dd>Backspace: <code>mle-del-bwd</code>.</dd> 
<dt>–</dt> 
<dd><code>mle-bell</code>: ring the audible bell.</dd> 
<dt>–</dt> 
<dd>[Option] <code>mle-clear-screen</code>: move the cursor home and clear the screen.</dd> 
<dt>–</dt> 
<dd><code>mle-fullreset</code>: different to <code>mle-reset</code> this will immediately reset a possibly active search etc.</dd> 
<dt>–</dt> 
<dd><code>mle-go-screen-bwd</code>: move the cursor backward one screen width.</dd> 
<dt>–</dt> 
<dd><code>mle-go-screen-fwd</code>: move the cursor forward one screen width.</dd> 
<dt>–</dt> 
<dd><code>mle-raise-quit:</code> <a href="/docs/linux/man/3-raise/">raise</a>(3) ‘<code>SIGQUIT</code>’.</dd>
</dl> <h3>Coloured display</h3>
<p>[Option] Colours and font attributes through ANSI a.k.a. ISO 6429 SGR (select graphic rendition) escape sequences are optionally supported. Usage of colours and font attributes solely depends upon the capability of the detected terminal type (<code>TERM</code>), and as fine-tuned through <var>termcap</var>. Colours and font attributes can be managed with the multiplexer command <code>colour</code>, and <code>uncolour</code> removes the given mappings. Setting <var>colour-disable</var> suppresses usage of colour and font attribute sequences, while leaving established mappings unchanged.</p>
<p>Whether actually applicable colour and font attribute sequences should also be generated when output is going to be paged through the external <code>PAGER</code> (also see <var>crt</var>) depends upon the setting of <var>colour-pager</var>, because pagers usually need to be configured in order to support ISO escape sequences. Knowledge of some widely used pagers is however built-in, and in a clean environment it is often enough to simply set <var>colour-pager</var>; please refer to that variable for more on this topic.</p>
<p>It might make sense to conditionalize colour setup on interactive mode via <code>if</code> (‘<code>terminal</code>’ indeed means “interactive”):</p> <pre>if terminal &amp;&amp; &quot;$features&quot; =% ,+colour,
  colour iso view-msginfo ft=bold,fg=green
  colour iso view-header ft=bold,fg=red (from|subject) # regex
  colour iso view-header fg=red

  uncolour iso view-header from,subject
  colour iso view-header ft=bold,fg=magenta,bg=cyan
  colour 256 view-header ft=bold,fg=208,bg=230 &quot;subject,from&quot;
  colour mono view-header ft=bold
  colour mono view-header ft=bold,ft=reverse subject,from
endif</pre> <h3>Handling spam</h3>
<p>[Option] S-nail can make use of several spam interfaces for the purpose of identification of, and, in general, dealing with spam messages. A precondition of most commands in order to function is that the <var>spam-interface</var> variable is set to one of the supported interfaces. Specifying messages that have been identified as spam is possible via their (volatile) ‘<code>is-spam</code>’ state by using the ‘<code><var>:s</var></code>’ and ‘<code><var>:S</var></code>’ specifications, and their <var>attrlist</var> entries will be used when displaying the <var>headline</var> in the summary of <code>headers</code>.</p>
<ul> <li><code>spamrate</code> rates the given messages and sets their ‘<code>is-spam</code>’ flag accordingly. If the spam interface offers spam scores these can be shown in <var>headline</var> by using the format ‘<code>%$</code>’.</li> <li><code>spamham</code>, <code>spamspam</code> and <code>spamforget</code> will interact with the Bayesian filter of the chosen interface and learn the given messages as “ham” or “spam”, respectively; the last command can be used to cause “unlearning” of messages; it adheres to their current ‘<code>is-spam</code>’ state and thus reverts previous teachings.</li> <li><code>spamclear</code> and <code>spamset</code> will simply set and clear, respectively, the mentioned volatile ‘<code>is-spam</code>’ message flag, without any interface interaction.</li>
</ul>
<p>The <a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1) based <var>spam-interface</var> ‘<code>spamc</code>’ requires a running instance of the <a href="/docs/linux/man/1-spamd/">spamd</a>(1) server in order to function, started with the option <code>--allow-tell</code> shall Bayesian filter learning be possible.</p> <pre>$ spamd -i localhost:2142 -i /tmp/.spamsock -d [-L] [-l]
$ spamd --listen=localhost:2142 --listen=/tmp/.spamsock \
    --daemonize [--local] [--allow-tell]</pre> <p>Thereafter S-nail can make use of these interfaces:</p> <pre>$ s-nail -Sspam-interface=spamc -Sspam-maxsize=500000 \
    -Sspamc-command=/usr/local/bin/spamc \
    -Sspamc-arguments=&quot;-U /tmp/.spamsock&quot; -Sspamc-user=
or
$ s-nail -Sspam-interface=spamc -Sspam-maxsize=500000 \
    -Sspamc-command=/usr/local/bin/spamc \
    -Sspamc-arguments=&quot;-d localhost -p 2142&quot; -Sspamc-user=</pre> <p>Using the generic filter approach allows usage of programs like <a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1). Here is an example, requiring it to be accessible via <code>PATH</code>:</p> <pre>$ s-nail -Sspam-interface=filter -Sspam-maxsize=500000 \
    -Sspamfilter-ham=&quot;bogofilter -n&quot; \
    -Sspamfilter-noham=&quot;bogofilter -N&quot; \
    -Sspamfilter-nospam=&quot;bogofilter -S&quot; \
    -Sspamfilter-rate=&quot;bogofilter -TTu 2&gt;/dev/null&quot; \
    -Sspamfilter-spam=&quot;bogofilter -s&quot; \
    -Sspamfilter-rate-scanscore=&quot;1;^(.+)$&quot;</pre> <p>Because messages must exist on local storage in order to be scored (or used for Bayesian filter training), it is possibly a good idea to perform the local spam check last. Spam can be checked automatically when opening specific folders by setting a specialized form of the internal variable <var>folder-hook</var>.</p> <pre>define spamdelhook {
  # Server side DCC
  spamset (header x-dcc-brand-metrics &quot;bulk&quot;)
  # Server-side spamassassin(1)
  spamset (header x-spam-flag &quot;YES&quot;)
  del :s # TODO we HAVE to be able to do `spamrate :u ! :sS'
  move :S +maybe-spam
  spamrate :u
  del :s
  move :S +maybe-spam
}
set folder-hook-SOMEFOLDER=spamdelhook</pre> <p>See also the documentation for the variables <var>spam-interface</var>, <var>spam-maxsize</var>, <var>spamc-command</var>, <var>spamc-arguments</var>, <var>spamc-user</var>, <var>spamfilter-ham</var>, <var>spamfilter-noham</var>, <var>spamfilter-nospam</var>, <var>spamfilter-rate</var> and <var>spamfilter-rate-scanscore</var>.</p> <h2>COMMANDS</h2>
<p>S-nail reads input in lines. An unquoted reverse solidus ‘<code>\</code>’ at the end of a command line “escapes” the newline character: it is discarded and the next line of input is used as a follow-up line, with all leading whitespace removed; once an entire line is completed, the whitespace characters <code>space</code>, <code>tabulator</code>, <code>newline</code> as well as those defined by the variable <var>ifs</var> are removed from the beginning and end. Placing any whitespace characters at the beginning of a line will prevent a possible addition of the command line to the [Option]al <code>history</code>.</p>
<p>The beginning of such input lines is then scanned for the name of a known command: command names may be abbreviated, in which case the first command that matches the given prefix will be used. Command modifiers may prefix a command in order to modify its behaviour. A name may also be a <code>commandalias</code>, which will become expanded until no more expansion is possible. Once the command that shall be executed is known, the remains of the input line will be interpreted according to command-specific rules, documented in the following.</p>
<p>This behaviour is different to the <a href="/docs/linux/man/1-sh/">sh</a>(1)ell, which is a programming language with syntactic elements of clearly defined semantics, and therefore capable to sequentially expand and evaluate individual elements of a line. ‘<code>? set one=value two=$one</code>’ for example will never possibly assign value to one, because the variable assignment is performed no sooner but by the command (<code>set</code>), long after the expansion happened.</p>
<p>A list of all commands in lookup order is dumped by the command <code>list</code>. [Option]ally the command <code>help</code> (or <code>?</code>), when given an argument, will show a documentation string for the command matching the expanded argument, as in ‘<code>?t</code>’, which should be a shorthand of ‘<code>?type</code>’; with these documentation strings both commands support a more <var>verbose</var> listing mode which includes the argument type of the command and other information which applies; a handy suggestion might thus be:</p> <pre>? define __xv {
  # Before v15: need to enable sh(1)ell-style on _entire_ line!
  localopts yes;wysh set verbose;ignerr eval &quot;${@}&quot;;return ${?}
}
? commandalias xv '\call __xv'
? xv help set</pre> <h3>Command modifiers</h3>
<p>Commands may be prefixed by none to multiple command modifiers. Some command modifiers can be used with a restricted set of commands only, the <var>verbose</var> version of <code>list</code> will ([Option]ally) show which modifiers apply.</p>
<ul> <li>The modifier reverse solidus <code>\</code>, to be placed first, prevents <code>commandalias</code> expansions on the remains of the line, for example ‘<code>\echo</code>’ will always evaluate the command <code>echo</code>, even if an (command)alias of the same name exists. <code>commandalias</code> content may itself contain further command modifiers, including an initial reverse solidus to prevent further expansions.</li> <li>The modifier <code>ignerr</code> indicates that any error generated by the following command should be ignored by the state machine and not cause a program exit with enabled <var>errexit</var> or for the standardized exit cases in <var>posix</var> mode. <var>?</var>, one of the INTERNAL VARIABLES, will be set to the real exit status of the command regardless.</li> <li><code>local</code> will alter the called command to apply changes only temporarily, local to block-scope, and can thus only be used inside of a <code>define</code>d macro or an <code>account</code> definition. Specifying it implies the modifier <code>wysh</code>. Local variables will not be inherited by macros deeper in the <code>call</code> chain, and all local settings will be garbage collected once the local scope is left. To record and unroll changes in the global scope use the command <code>localopts</code>.</li> <li><code>scope</code> does yet not implement any functionality.</li> <li><code>u</code> does yet not implement any functionality.</li> <li>Some commands support the <code>vput</code> modifier: if used, they expect the name of a variable, which can itself be a variable, i.e., shell expansion is applied, as their first argument, and will place their computation result in it instead of the default location (it is usually written to standard output). <p>The given name will be tested for being a valid <a href="/docs/linux/man/1-sh/">sh</a>(1) variable name, and may therefore only consist of upper- and lowercase characters, digits, and the underscore; the hyphen-minus may be used as a non-portable extension; digits may not be used as first, hyphen-minus may not be used as last characters. In addition the name may either not be one of the known INTERNAL VARIABLES, or must otherwise refer to a writable (non-boolean) value variable. The actual put operation may fail nonetheless, for example if the variable expects a number argument only a number will be accepted. Any error during these operations causes the command as such to fail, and the error number <var>!</var> will be set to <var>^ERR</var>-NOTSUP, the exit status <var>?</var> should be set to ‘<code>-1</code>’, but some commands deviate from the latter, which is documented.</p> </li> <li>Last, but not least, the modifier <code>wysh</code> can be used for some old and established commands to choose the new Shell-style argument quoting rules over the traditional Old-style argument quoting. This modifier is implied if <var>v15-compat</var> is set to a non-empty value.</li>
</ul> <h3>Old-style argument quoting</h3>
<p>[v15 behaviour may differ] This section documents the traditional and POSIX standardized style of quoting non-message list arguments to commands which expect this type of arguments: whereas still used by the majority of such commands, the new Shell-style argument quoting may be available even for those via <code>wysh</code>, one of the Command modifiers. Nonetheless care must be taken, because only new commands have been designed with all the capabilities of the new quoting rules in mind, which can, for example generate control characters.</p>
<ul> <li>An argument can be enclosed between paired double-quotes ‘<code>&quot;argument&quot;</code>’ or single-quotes ‘<code>'argument'</code>’; any whitespace, shell word expansion, or reverse solidus characters (except as described next) within the quotes are treated literally as part of the argument. A double-quote will be treated literally within single-quotes and vice versa. Inside such a quoted string the actually used quote character can be used nonetheless by escaping it with a reverse solidus ‘<code>\</code>’, as in ‘<code>&quot;y\&quot;ou&quot;</code>’.</li> <li>An argument that is not enclosed in quotes, as above, can usually still contain space characters if those spaces are reverse solidus escaped, as in ‘<code>you\ are</code>’.</li> <li>A reverse solidus outside of the enclosing quotes is discarded and the following character is treated literally as part of the argument.</li>
</ul> <h3>Shell-style argument quoting</h3>
<p><a href="/docs/linux/man/1-sh/">sh</a>(1)ell-style, and therefore POSIX standardized, argument parsing and quoting rules are used by most commands. [v15 behaviour may differ] Most new commands only support these new rules and are flagged [Only new quoting rules], some elder ones can use them with the command modifier <code>wysh</code>; in the future only this type of argument quoting will remain.</p>
<p>A command line is parsed from left to right and an input token is completed whenever an unquoted, otherwise ignored, metacharacter is seen. Metacharacters are vertical bar <code>|</code>, ampersand <code>&amp;</code>, semicolon <code>;</code>, as well as all characters from the variable <var>ifs</var>, and / or <code>space</code>, <code>tabulator</code>, <code>newline</code>. The additional metacharacters left and right parenthesis <code>(</code>, <code>)</code> and less-than and greater-than signs <code>&lt;</code>, <code>&gt;</code> that the <a href="/docs/linux/man/1-sh/">sh</a>(1) supports are not used, and are treated as ordinary characters: for one these characters are a vivid part of email addresses, and it seems highly unlikely that their function will become meaningful to S-nail.</p>
<p><b>Compatibility note:</b> [v15 behaviour may differ] Please note that even many new-style commands do not yet honour <var>ifs</var> to parse their arguments: whereas the <a href="/docs/linux/man/1-sh/">sh</a>(1)ell is a language with syntactic elements of clearly defined semantics, S-nail parses entire input lines and decides on a per-command base what to do with the rest of the line. This also means that whenever an unknown command is seen all that S-nail can do is cancellation of the processing of the remains of the line.</p><p>It also often depends on an actual subcommand of a multiplexer command how the rest of the line should be treated, and until v15 we are not capable to perform this deep inspection of arguments. Nonetheless, at least the following commands which work with positional parameters fully support <var>ifs</var> for an almost shell-compatible field splitting: <code>call</code>, <code>call_if</code>, <code>read</code>, <code>vpospar</code>, <code>xcall</code>.</p> <p>Any unquoted number sign ‘<code>#</code>’ at the beginning of a new token starts a comment that extends to the end of the line, and therefore ends argument processing. An unquoted dollar sign ‘<code>$</code>’ will cause variable expansion of the given name, which must be a valid <a href="/docs/linux/man/1-sh/">sh</a>(1)ell-style variable name (see <code>vput</code>): INTERNAL VARIABLES as well as ENVIRONMENT (shell) variables can be accessed through this mechanism, brace enclosing the name is supported (i.e., to subdivide a token).</p>
<p>Whereas the metacharacters <code>space</code>, <code>tabulator</code>, <code>newline</code> only complete an input token, vertical bar <code>|</code>, ampersand <code>&amp;</code> and semicolon <code>;</code> also act as control operators and perform control functions. For now supported is semicolon <code>;</code>, which terminates a single command, therefore sequencing the command line and making the remainder of the line a subject to reevaluation. With sequencing, multiple command argument types and quoting rules may therefore apply to a single line, which can become problematic before v15: e.g., the first of the following will cause surprising results.</p>

<p><code>? echo one; set verbose; echo verbose=$verbose.</code></p>
<p><code>? echo one; wysh set verbose; echo verbose=$verbose.</code></p>
<p>Quoting is a mechanism that will remove the special meaning of metacharacters and reserved words, and will prevent expansion. There are four quoting mechanisms: the escape character, single-quotes, double-quotes and dollar-single-quotes:</p>
<ul> <li>The literal value of any character can be preserved by preceding it with the escape character reverse solidus ‘<code>\</code>’.</li> <li>Arguments which are enclosed in ‘<code>'single-quotes'</code>’ retain their literal value. A single-quote cannot occur within single-quotes.</li> <li>The literal value of all characters enclosed in ‘<code>&quot;double-quotes&quot;</code>’ is retained, with the exception of dollar sign ‘<code>$</code>’, which will cause variable expansion, as above, backquote (grave accent) ‘<code>`</code>’, (which not yet means anything special), reverse solidus ‘<code>\</code>’, which will escape any of the characters dollar sign ‘<code>$</code>’ (to prevent variable expansion), backquote (grave accent) ‘<code>`</code>’, double-quote ‘<code>&quot;</code>’ (to prevent ending the quote) and reverse solidus ‘<code>\</code>’ (to prevent escaping, i.e., to embed a reverse solidus character as-is), but has no special meaning otherwise.</li> <li>Arguments enclosed in ‘<code>$'dollar-single-quotes'</code>’ extend normal single quotes in that reverse solidus escape sequences are expanded as follows:  <dl> 
<dt>‘<code>\a</code>’</dt> 
<dd>bell control character (ASCII and ISO-10646 BEL).</dd> 
<dt>‘<code>\b</code>’</dt> 
<dd>backspace control character (ASCII and ISO-10646 BS).</dd> 
<dt>‘<code>\E</code>’</dt> 
<dd>escape control character (ASCII and ISO-10646 ESC).</dd> 
<dt>‘<code>\e</code>’</dt> 
<dd>the same.</dd> 
<dt>‘<code>\f</code>’</dt> 
<dd>form feed control character (ASCII and ISO-10646 FF).</dd> 
<dt>‘<code>\n</code>’</dt> 
<dd>line feed control character (ASCII and ISO-10646 LF).</dd> 
<dt>‘<code>\r</code>’</dt> 
<dd>carriage return control character (ASCII and ISO-10646 CR).</dd> 
<dt>‘<code>\t</code>’</dt> 
<dd>horizontal tabulator control character (ASCII and ISO-10646 HT).</dd> 
<dt>‘<code>\v</code>’</dt> 
<dd>vertical tabulator control character (ASCII and ISO-10646 VT).</dd> 
<dt>‘<code>\\</code>’</dt> 
<dd>emits a reverse solidus character.</dd> 
<dt>‘<code>\'</code>’</dt> 
<dd>single quote.</dd> 
<dt>‘<code>\&quot;</code>’</dt> 
<dd>double quote (escaping is optional).</dd> 
<dt>‘<code>\NNN</code>’</dt> 
<dd>eight-bit byte with the octal value ‘<code>NNN</code>’ (one to three octal digits), optionally prefixed by an additional ‘<code>0</code>’. A 0 byte will suppress further output for the quoted argument.</dd> 
<dt>‘<code>\xHH</code>’</dt> 
<dd>eight-bit byte with the hexadecimal value ‘<code>HH</code>’ (one or two hexadecimal characters, no prefix, see <code>vexpr</code>). A 0 byte will suppress further output for the quoted argument.</dd> 
<dt>‘<code>\UHHHHHHHH</code>’</dt> 
<dd>the Unicode / ISO-10646 character with the hexadecimal codepoint value ‘<code>HHHHHHHH</code>’ (one to eight hexadecimal characters) — note that Unicode defines the maximum codepoint ever to be supported as ‘<code>0x10FFFF</code>’ (in planes of ‘<code>0xFFFF</code>’ characters each). This escape is only supported in locales that support Unicode (see Character sets), in other cases the sequence will remain unexpanded unless the given code point is ASCII compatible or (if the [Option]al character set conversion is available) can be represented in the current locale. The character NUL will suppress further output for the quoted argument.</dd> 
<dt>‘<code>\uHHHH</code>’</dt> 
<dd>Identical to ‘<code>\UHHHHHHHH</code>’ except it takes only one to four hexadecimal characters.</dd> 
<dt>‘<code>\cX</code>’</dt> 
<dd>Emits the non-printable (ASCII and compatible) C0 control codes 0 (NUL) to 31 (US), and 127 (DEL). Printable representations of ASCII control codes can be created by mapping them to a different, visible part of the ASCII character set. Adding the number 64 achieves this for the codes 0 to 31, here 7 (BEL): ‘<code>7 + 64 = 71 = G</code>’. The real operation is a bitwise logical XOR with 64 (bit 7 set, see <code>vexpr</code>), thus also covering code 127 (DEL), which is mapped to 63 (question mark): ‘<code>? vexpr ^ 127 64</code>’. <p>Whereas historically circumflex notation has often been used for visualization purposes of control codes, as in ‘<code>^G</code>’, the reverse solidus notation has been standardized: ‘<code>\cG</code>’. Some control codes also have standardized (ISO-10646, ISO C) aliases, as shown above (‘<code>\a</code>’, ‘<code>\n</code>’, ‘<code>\t</code>’ etc) : whenever such an alias exists it will be used for display purposes. The control code NUL (‘<code>\c@</code>’, a non-standard extension) will suppress further output for the remains of the token (which may extend beyond the current quote), or, depending on the context, the remains of all arguments for the current command.</p> </dd> 
<dt>‘<code>\$NAME</code>’</dt> 
<dd>Non-standard extension: expand the given variable name, as above. Brace enclosing the name is supported.</dd> 
<dt>‘<code>\`{command}</code>’</dt> 
<dd>Not yet supported, just to raise awareness: Non-standard extension.</dd> </dl> </li>
</ul>
<p>Caveats:</p> <pre>? echo 'Quotes '${HOME}' and 'tokens&quot; differ!&quot;# no comment
? echo Quotes ${HOME} and tokens differ! # comment
? echo Don&quot;'&quot;t you worry$'\x21' The sun shines on us. $'\u263A'</pre> <h3>Message list arguments</h3>
<p>Many commands operate on message list specifications, as documented in Specifying messages. The argument input is first split into individual tokens via Shell-style argument quoting, which are then interpreted as the mentioned specifications. If no explicit message list has been specified, many commands will search for and use the next message forward that satisfies the commands' requirements, and if there are no messages forward of the current message, the search proceeds backwards; if there are no good messages at all to be found, an error message is shown and the command is aborted. The <var>verbose</var> output of the command <code>list</code> will indicate whether a command searches for a default message, or not.</p> <h3>Raw data arguments for codec commands</h3>
<p>A special set of commands, which all have the string “codec” in their name, like <code>addrcodec</code>, <code>shcodec</code>, <code>urlcodec</code>, take raw string data as input, which means that the content of the command input line is passed completely unexpanded and otherwise unchanged: like this the effect of the actual codec is visible without any noise of possible shell quoting rules etc., i.e., the user can input one-to-one the desired or questionable data. To gain a level of expansion, the entire command line can be <code>eval</code>uated first, for example</p> <pre>? vput shcodec res encode /usr/Schönes Wetter/heute.txt
? echo $res
$'/usr/Sch\u00F6nes Wetter/heute.txt'
? shcodec d $res
$'/usr/Sch\u00F6nes Wetter/heute.txt'
? eval shcodec d $res
/usr/Schönes Wetter/heute.txt</pre> <h3>Filename transformations</h3>
<p>Filenames, where expected, and unless documented otherwise, are subsequently subject to the following filename transformations, in sequence:</p>
<ul> <li>If the given name is a registered <code>shortcut</code>, it will be replaced with the expanded shortcut. This step is mostly taken for <code>folder</code>s only.</li> <li>The filename is matched against the following patterns or strings. But for plus <var>+file</var> <var>folder</var> expansion this step is mostly taken for <code>folder</code>s only.  <dl> 
<dt><var>#</var></dt> 
<dd>(Number sign) is expanded to the previous file.</dd> 
<dt><var>%</var></dt> 
<dd>(Percent sign) is replaced by the invoking user's primary system mailbox, which either is the (itself expandable) <var>inbox</var> if that is set, the standardized absolute pathname indicated by <code>MAIL</code> if that is set, or a built-in compile-time default otherwise. When opening a <code>folder</code> the used name is actively checked for being a primary mailbox, first against <var>inbox</var>, then against <code>MAIL</code>.</dd> 
<dt><var>%user</var></dt> 
<dd>Expands to the primary system mailbox of <var>user</var> (and never the value of <var>inbox</var>, regardless of its actual setting).</dd> 
<dt><var>&amp;</var></dt> 
<dd>(Ampersand) is replaced with the invoking user's secondary mailbox, the <code>MBOX</code>.</dd> 
<dt><var>+file</var></dt> 
<dd>Refers to a <var>file</var> in the <var>folder</var> directory (if that variable is set).</dd> 
<dt><var>%:filespec</var></dt> 
<dd>Expands to the same value as <var>filespec</var>, but has special meaning when used with, for example, the command <code>folder</code>: the file will be treated as a primary system mailbox by, among others, the <code>mbox</code> and <code>save</code> commands, meaning that messages that have been read in the current session will be moved to the <code>MBOX</code> mailbox instead of simply being flagged as read.</dd> </dl> </li> <li>Meta expansions may be applied to the resulting filename, as allowed by the operation and applicable to the resulting access protocol (also see On URL syntax and credential lookup). For the file-protocol, a leading tilde ‘<code>~</code>’ character will be replaced by the expansion of <code>HOME</code>, except when followed by a valid user name, in which case the home directory of the given user is used instead. <p>A shell expansion as if specified in double-quotes (see Shell-style argument quoting) may be applied, so that any occurrence of ‘<code>$VARIABLE</code>’ (or ‘<code>${VARIABLE}</code>’) will be replaced by the expansion of the variable, if possible; INTERNAL VARIABLES as well as ENVIRONMENT (shell) variables can be accessed through this mechanism.</p> <p>Shell pathname wildcard pattern expansions (<a href="/docs/linux/man/7-glob/">glob</a>(7)) may be applied as documented. If the fully expanded filename results in multiple pathnames and the command is expecting only one file, an error results.</p> <p>In interactive context, in order to allow simple value acceptance (via “ENTER”), arguments will usually be displayed in a properly quoted form, so a file ‘<code>diet\ is \curd.txt</code>’ may be displayed as ‘<code>'diet\ is \curd.txt'</code>’.</p> </li>
</ul> <h3>Commands</h3>
<p>The following commands are available:</p>
<dl> 
<dt><code>!</code></dt> 
<dd>Executes the <code>SHELL</code> command which follows, replacing unescaped exclamation marks with the previously executed command if the internal variable <var>bang</var> is set. This command supports <code>vput</code> as documented in Command modifiers, and manages the error number <var>!</var>. A 0 or positive exit status <var>?</var> reflects the exit status of the command, negative ones that an error happened before the command was executed, or that the program did not exit cleanly, but maybe due to a signal: the error number is <var>^ERR</var>-CHILD, then. <p>In conjunction with the <code>vput</code> modifier the following special cases exist: a negative exit status occurs if the collected data could not be stored in the given variable, which is a <var>^ERR</var>-NOTSUP error that should otherwise not occur. <var>^ERR</var>-CANCELED indicates that no temporary file could be created to collect the command output at first glance. In case of catchable out-of-memory situations <var>^ERR</var>-NOMEM will occur and S-nail will try to store the empty string, just like with all other detected error conditions.</p> </dd> 
<dt><code>#</code></dt> 
<dd>The comment-command causes the entire line to be ignored. <b>Note:</b> this really is a normal command which' purpose is to discard its arguments, not a “comment-start” indicating special character, which means that for example trailing comments on a line are not possible (except for commands which use Shell-style argument quoting).</dd> 
<dt><code>+</code></dt> 
<dd>Goes to the next message in sequence and types it (like “ENTER”).</dd> 
<dt><code>-</code></dt> 
<dd>Display the preceding message, or the n'th previous message if given a numeric argument n.</dd> 
<dt><code>=</code></dt> 
<dd>Shows the message number of the current message (the “dot”) when used without arguments, that of the given list otherwise. Output numbers will be separated from each other with the first character of <var>ifs</var>, and followed by the first character of <var>if-ws</var>, if that is not empty and not identical to the first. If that results in no separation at all a <code>space</code> character is used. This command supports <code>vput</code> (see Command modifiers), and manages the error number <var>!</var>.</dd> 
<dt><code>?</code></dt> 
<dd>[Option] Show a brief summary of commands. [Option] Given an argument a synopsis for the command in question is shown instead; commands can be abbreviated in general and this command can be used to see the full expansion of an abbreviation including the synopsis, try, for example ‘<code>?h</code>’, ‘<code>?hel</code>’ and ‘<code>?help</code>’ and see how the output changes. To avoid that aliases are resolved the modifier <code>\</code> can be prepended to the argument, but note it must be quoted. This mode also supports a more <var>verbose</var> output, which will provide the information documented for <code>list</code>.</dd> 
<dt><code>|</code></dt> 
<dd>A synonym for the <code>pipe</code> command.</dd> 
<dt><code>account</code>, <code>unaccount</code></dt> 
<dd>(ac, una) Creates, selects or lists (an) account(s). Accounts are special incarnations of <code>define</code>d macros and group commands and variable settings which together usually arrange the environment for the purpose of creating an email account. Different to normal macros settings which are covered by <code>localopts</code> – here by default enabled! – will not be reverted before the <code>account</code> is changed again. The special account ‘<code>null</code>’ (case-insensitive) always exists, and all but it can be deleted by the latter command, and in one operation with the special name ‘<code>*</code>’. Also for all but it a possibly set <var>on-account-cleanup</var> hook is called once they are left, also for program exit. <p>Without arguments a listing of all defined accounts is shown. With one argument the given account is activated: the system <var>inbox</var> of that account will be activated (as via <code>folder</code>), a possibly installed <var>folder-hook</var> will be run, and the internal variable <var>account</var> will be updated. The two argument form behaves identical to defining a macro as via <code>define</code>. Important settings for accounts include <var>folder</var>, <var>from</var>, <var>hostname</var>, <var>inbox</var>, <var>mta</var>, <var>password</var> and <var>user</var> (On URL syntax and credential lookup), as well as things like <var>tls-config-pairs</var> (Encrypted network communication), and protocol specifics like <var>imap-auth</var>, <var>pop3-auth</var>, <var>smtp-auth</var>.</p> <pre>account myisp {
  set folder=~/mail inbox=+syste.mbox record=+sent.mbox
  set from='(My Name) myname@myisp.example'
  set mta=smtp://mylogin@smtp.myisp.example
}</pre> </dd> 
<dt><code>addrcodec</code></dt> 
<dd>Perform email address codec transformations on raw-data argument, rather according to email standards (RFC 5322; [v15 behaviour may differ] will furtherly improve). Supports <code>vput</code> (see Command modifiers), and manages the error number <var>!</var>. The first argument must be either <var>[+[+[+]]]e[ncode]</var>, <var>d[ecode]</var>, <var>s[kin]</var> or <var>skinl[ist]</var> and specifies the operation to perform on the rest of the line. <p>Decoding will show how a standard-compliant MUA will display the given argument, which should be an email address. Please be aware that most MUAs have difficulties with the address standards, and vary wildly when (comments) in parenthesis, “double-quoted” strings, or quoted-pairs, as below, become involved. [v15 behaviour may differ] S-nail currently does not perform decoding when displaying addresses.</p> <p>Skinning is identical to decoding but only outputs the plain address, without any string, comment etc. components. Another difference is that it may fail with the error number <var>!</var> set to <var>^ERR</var>-INVAL if decoding fails to find a(n) (valid) email address, in which case the unmodified input will be output again.</p> <p><var>skinlist</var> first performs a skin operation, and thereafter checks a valid address for whether it is a registered mailing list (see <code>mlist</code> and <code>mlsubscribe</code>), eventually reporting that state in the error number <var>!</var> as <var>^ERR</var>-EXIST. (This state could later become overwritten by an I/O error, though.)</p> <p>Encoding supports four different modes, lesser automated versions can be chosen by prefixing one, two or three plus signs: the standard imposes a special meaning on some characters, which thus have to be transformed to so-called quoted-pairs by pairing them with a reverse solidus ‘<code>\</code>’ in order to remove the special meaning; this might change interpretation of the entire argument from what has been desired, however! Specify one plus sign to remark that parenthesis shall be left alone, two for not turning double quotation marks into quoted-pairs, and three for also leaving any user-specified reverse solidus alone. The result will always be valid, if a successful exit status is reported ([v15 behaviour may differ] the current parser fails this assertion for some constructs). [v15 behaviour may differ] Addresses need to be specified in between angle brackets ‘<code>&lt;</code>’, ‘<code>&gt;</code>’ if the construct becomes more difficult, otherwise the current parser will fail; it is not smart enough to guess right.</p> <pre>? addrc enc &quot;Hey, you&quot;,&lt;diet@exam.ple&gt;\ out\ there
&quot;\&quot;Hey, you\&quot;, \\ out\\ there&quot; &lt;diet@exam.ple&gt;
? addrc d &quot;\&quot;Hey, you\&quot;, \\ out\\ there&quot; &lt;diet@exam.ple&gt;
&quot;Hey, you&quot;, \ out\ there &lt;diet@exam.ple&gt;
? addrc s &quot;\&quot;Hey, you\&quot;, \\ out\\ there&quot; &lt;diet@exam.ple&gt;
diet@exam.ple</pre> </dd> 
<dt><code>alias</code>, <code>unalias</code></dt> 
<dd>[Only new quoting rules](a, una) Define or list, and remove, respectively, address aliases, which are a method of creating personal distribution lists that map a single name to none to multiple receivers, to be expanded after Compose mode is left; the expansion correlates with <var>metoo</var>. The latter command removes all given aliases, the special name asterisk ‘<code>*</code>’ will remove all existing aliases. When used without arguments the former shows a list of all currently known aliases, with one argument only the target(s) of the given one. When given two arguments, hyphen-minus ‘<code>-</code>’ being the first, the target(s) of the second is/are expanded recursively. <p>In all other cases the given alias is newly defined, or will be appended to: arguments must either be themselves valid alias names, or any other address type (see On sending mail, and non-interactive mode). Recursive expansion of aliases can be prevented by prefixing the desired argument with the modifier reverse solidus <code>\</code>. A valid alias name conforms to <var>mta-aliases</var> syntax, but follow-up characters can also be the number sign ‘<code>#</code>’, colon ‘<code>:</code>’, commercial at ‘<code>@,</code>’ exclamation mark ‘<code>!</code>’, period ‘<code>.</code>’ as well as “any character that has the high bit set”. The dollar sign ‘<code>$</code>’ may be the last character. The number sign ‘<code>#</code>’ may need Shell-style argument quoting.</p> <p>[v15 behaviour may differ] Unfortunately the colon is currently not supported, as it interferes with normal address parsing rules. [v15 behaviour may differ] Such high bit characters will likely cause warnings at the moment for the same reasons why colon is unsupported; also, in the future locale dependent character set validity checks will be performed.</p> <pre>? alias cohorts  bill jkf mark kridle@ucbcory ~/cohorts.mbox
? alias mark  mark@exam.ple
? set mta-aliases=/etc/aliases</pre> </dd> 
<dt><code>alternates</code>, <code>unalternates</code></dt> 
<dd>[Only new quoting rules] (alt) Manage a list of alternate addresses or names of the active user, members of which will be removed from recipient lists (except one). There is a set of implicit alternates which is formed of the values of <code>LOGNAME</code>, <var>from</var>, <var>sender</var> and <var>reply-to</var>. <var>from</var> will not be used if <var>sender</var> is set. The latter command removes the given list of alternates, the special name ‘<code>*</code>’ will discard all existing alternate names. <p>The former command manages the error number <var>!</var>. It shows the current set of alternates when used without arguments; in this mode only it also supports <code>vput</code> (see Command modifiers). Otherwise the given arguments (after being checked for validity) are appended to the list of alternate names; in <var>posix</var> mode they replace that list instead.</p> </dd> 
<dt><code>answered</code>, <code>unanswered</code></dt> 
<dd>Take a message lists and mark each message as (not) having been answered. Messages will be marked answered when being <code>reply</code>d to automatically if the <var>markanswered</var> variable is set. See the section Message states.</dd> 
<dt><code>bind</code>, <code>unbind</code></dt> 
<dd>[Option][Only new quoting rules] The bind command extends the MLE (see On terminal control and line editor) with freely configurable key bindings. The latter command removes from the given context the given key binding, both of which may be specified as a wildcard ‘<code>*</code>’, so that ‘<code>unbind * *</code>’ will remove all bindings of all contexts. Due to initialization order unbinding will not work for built-in key bindings upon program startup, however: please use <var>line-editor-no-defaults</var> for this purpose instead. <p>With zero arguments, or with a context name the former command shows all key bindings (of the given context; an asterisk ‘<code>*</code>’ will iterate over all contexts); a more verbose listing will be produced if either of <var>debug</var> or <var>verbose</var> are set. With two or more arguments a specific binding is shown, or (re)established: the first argument is the context to which the binding shall apply, the second argument is a comma-separated list of the “keys” which form the binding. Further arguments will be joined to form the expansion, and cause the binding to be created or updated. To indicate that a binding shall not be auto-committed, but that the expansion shall instead be furtherly editable by the user, a commercial at ‘<code>@</code>’ (that will be removed) can be placed last in the expansion, from which leading and trailing whitespace will finally be removed. Reverse solidus cannot be used as the last character of expansion. An empty expansion will be rejected.</p> <p>Contexts define when a binding applies, i.e., a binding will not be seen unless the context for which it is defined for is currently active. This is not true for the shared binding ‘<code>base</code>’, which is the foundation for all other bindings and as such always applies, its bindings, however, only apply secondarily. The available contexts are the shared ‘<code>base</code>’, the ‘<code>default</code>’ context which is used in all not otherwise documented situations, and ‘<code>compose</code>’, which applies only to Compose mode.</p> <p>Bindings are specified as a comma-separated list of byte-sequences, where each list entry corresponds to one “key” (press). Byte sequence boundaries will be forcefully terminated after <var>bind-inter-byte-timeout</var> milliseconds, whereas key sequences can be timed out via <var>bind-inter-key-timeout</var>. A list entry may, indicated by a leading colon character ‘<code>:</code>’, also refer to the name of a terminal capability; several dozen names are compiled in and may be specified either by their <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5), or, if existing, by their <a href="/docs/linux/man/5-termcap/">termcap</a>(5) name, regardless of the actually used [Option]al terminal control library. But any capability may be used, as long as the name is resolvable by the [Option]al control library, or was defined via the internal variable <var>termcap</var>. Input sequences are not case-normalized, an exact match is required to update or remove a binding. It is advisable to use an initial escape or other control character (like ‘<code>\cA</code>’) for user (as opposed to purely terminal capability based) bindings in order to avoid ambiguities; it also reduces search time. Examples:</p> <pre>? bind base a,b echo one
? bind base $'\E',d mle-snarf-word-fwd # Esc(ape)
? bind base $'\E',$'\c?' mle-snarf-word-bwd # Esc,Delete
? bind default $'\cA',:khome,w 'echo Editable binding@'
? bind default a,b,c rm -irf / @  # Also editable
? bind default :kf1 File %
? bind compose :kf1 ~v</pre> <p>Note that the entire comma-separated list is first parsed (over) as a shell-token with whitespace as the field separator, then parsed and expanded for real with comma as the field separator, therefore whitespace needs to be properly quoted, see Shell-style argument quoting. Using Unicode reverse solidus escape sequences renders a binding defunctional if the locale does not support Unicode (see Character sets), and using terminal capabilities does so if no (corresponding) terminal control support is (currently) available. Adding, deleting or modifying a key binding invalidates the internal prebuilt lookup tree, it will be recreated as necessary: this process will be visualized in most <var>verbose</var> as well as in <var>debug</var> mode.</p> <p>The following terminal capability names are built-in and can be used in <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) or (if available) the two-letter <a href="/docs/linux/man/5-termcap/">termcap</a>(5) notation. See the respective manual for a list of capabilities. The program <a href="/docs/linux/man/1-infocmp/">infocmp</a>(1) can be used to show all the capabilities of <code>TERM</code> or the given terminal type; using the <code>-x</code> flag will also show supported (non-standard) extensions.</p>  <dl> 
<dt><code>kbs</code> or <code>kb</code></dt> 
<dd>Backspace.</dd> 
<dt><code>kdch1</code> or <code>kD</code></dt> 
<dd>Delete character.</dd> 
<dt><code>kDC</code> or <code>*4</code></dt> 
<dd>— shifted variant.</dd> 
<dt><code>kel</code> or <code>kE</code></dt> 
<dd>Clear to end of line.</dd> 
<dt><code>kext</code> or <code>@9</code></dt> 
<dd>Exit.</dd> 
<dt><code>kich1</code> or <code>kI</code></dt> 
<dd>Insert character.</dd> 
<dt><code>kIC</code> or <code>#3</code></dt> 
<dd>— shifted variant.</dd> 
<dt><code>khome</code> or <code>kh</code></dt> 
<dd>Home.</dd> 
<dt><code>kHOM</code> or <code>#2</code></dt> 
<dd>— shifted variant.</dd> 
<dt><code>kend</code> or <code>@7</code></dt> 
<dd>End.</dd> 
<dt><code>knp</code> or <code>kN</code></dt> 
<dd>Next page.</dd> 
<dt><code>kpp</code> or <code>kP</code></dt> 
<dd>Previous page.</dd> 
<dt><code>kcub1</code> or <code>kl</code></dt> 
<dd>Left cursor (with more modifiers: see below).</dd> 
<dt><code>kLFT</code> or <code>#4</code></dt> 
<dd>— shifted variant.</dd> 
<dt><code>kcuf1</code> or <code>kr</code></dt> 
<dd>Right cursor (ditto).</dd> 
<dt><code>kRIT</code> or <code>%i</code></dt> 
<dd>— shifted variant.</dd> 
<dt><code>kcud1</code> or <code>kd</code></dt> 
<dd>Down cursor (ditto).</dd> 
<dt><code>kDN</code></dt> 
<dd>— shifted variant (only terminfo).</dd> 
<dt><code>kcuu1</code> or <code>ku</code></dt> 
<dd>Up cursor (ditto).</dd> 
<dt><code>kUP</code></dt> 
<dd>— shifted variant (only terminfo).</dd> 
<dt><code>kf0</code> or <code>k0</code></dt> 
<dd>Function key 0. Add one for each function key up to <code>kf9</code> and <code>k9</code>, respectively.</dd> 
<dt><code>kf10</code> or <code>k;</code></dt> 
<dd>Function key 10.</dd> 
<dt><code>kf11</code> or <code>F1</code></dt> 
<dd>Function key 11. Add one for each function key up to <code>kf19</code> and <code>F9</code>, respectively.</dd> </dl> <p>Some terminals support key-modifier combination extensions, e.g., ‘<code>Alt+Shift+xy</code>’. For example, the delete key, <code>kdch1</code>: in its shifted variant, the name is mutated to <code>kDC</code>, then a number is appended for the states ‘<code>Alt</code>’ (<code>kDC3</code>), ‘<code>Shift+Alt</code>’ (<code>kDC4</code>), ‘<code>Control</code>’ (<code>kDC5</code>), ‘<code>Shift+Control</code>’ (<code>kDC6</code>), ‘<code>Alt+Control</code>’ (<code>kDC7</code>), finally ‘<code>Shift+Alt+Control</code>’ (<code>kDC8</code>). The same for the left cursor key, <code>kcub1</code>: <code>KLFT</code>, <code>KLFT3</code>, <code>KLFT4</code>, <code>KLFT5</code>, <code>KLFT6</code>, <code>KLFT7</code>, <code>KLFT8</code>.</p> </dd> 
<dt><code>call</code></dt> 
<dd>[Only new quoting rules] Calls the given macro, which must have been created via <code>define</code> (see there for more), otherwise an <var>^ERR</var>-NOENT error occurs. Calling macros recursively will at some time excess the stack size limit, causing a hard program abortion; if recursively calling a macro is the last command of the current macro, consider to use the command <code>xcall</code>, which will first release all resources of the current macro before replacing the current macro with the called one.</dd> 
<dt><code>call_if</code></dt> 
<dd>Identical to <code>call</code> if the given macro has been created via <code>define</code>, but does not fail nor warn if the macro does not exist.</dd> 
<dt><code>cd</code></dt> 
<dd>Synonym for <code>chdir</code>.</dd> 
<dt><code>certsave</code></dt> 
<dd>[Option] Only applicable to S/MIME signed messages. Takes an optional message list and a filename and saves the certificates contained within the message signatures to the named file in both human-readable and PEM format. The certificates can later be used to send encrypted messages to the respective message senders by setting <var>smime-encrypt-USER@HOST</var> variables.</dd> 
<dt><code>charsetalias</code>, <code>uncharsetalias</code></dt> 
<dd>[Only new quoting rules] Manage alias mappings for (conversion of) Character sets. Alias processing is not performed for INTERNAL VARIABLES, for example <var>charset-8bit</var>, and mappings are ineffective if character set conversion is not available (<var>features</var> does not announce ‘<code>,+iconv,</code>’). Expansion happens recursively for cases where aliases point to other aliases (built-in loop limit: 8). <p>The latter command deletes all aliases given as arguments, or all at once when given the asterisk ‘<code>*</code>’. The former shows the list of all currently defined aliases if used without arguments, or the target of the given single argument; when given two arguments, hyphen-minus ‘<code>-</code>’ being the first, the second is instead expanded recursively. In all other cases the given arguments are treated as pairs of character sets and their desired target alias name, creating new or updating already existing aliases.</p> </dd> 
<dt><code>chdir</code></dt> 
<dd>[Only new quoting rules](ch) Change the working directory to <code>HOME</code> or the given argument. Synonym for <code>cd</code>.</dd> 
<dt><code>collapse</code>, <code>uncollapse</code></dt> 
<dd>Only applicable to ‘<code>thread</code>’ed <code>sort</code> mode. Takes a message list and makes all replies to these messages invisible in header summaries, except for ‘<code>new</code>’ messages and the “dot”. Also when a message with collapsed replies is displayed, all of these are automatically uncollapsed. The latter command undoes collapsing.</dd> 
<dt><code>colour</code>, <code>uncolour</code></dt> 
<dd>[Option][Only new quoting rules] Manage colour mappings of and for a Coloured display. Without arguments the former shows all currently defined mappings. Otherwise a colour type is expected (case-insensitively), it must be one of ‘<code>256</code>’ for 256-colour terminals, ‘<code>8</code>’, ‘<code>ansi</code>’ or ‘<code>iso</code>’ for the standard 8-colour ANSI / ISO 6429 colour palette, and ‘<code>1</code>’ or ‘<code>mono</code>’ for monochrome terminals, which only support (some) font attributes. Without further arguments the list of all currently defined mappings of the given type is shown (here the special ‘<code>all</code>’ or ‘<code>*</code>’ also show all currently defined mappings). <p>Otherwise the second argument defines the mappable slot, the third argument a (comma-separated list of) colour and font attribute specification(s), and the optionally supported fourth argument can be used to specify a precondition: if conditioned mappings exist they are tested in (creation) order unless a (case-insensitive) match has been found, and the default mapping (if any has been established) will only be chosen as a last resort. The types of available preconditions depend on the mappable slot, the following of which exist:</p> <p>Mappings prefixed with ‘<code>mle-</code>’ are used for the [Option]al built-in Mailx-Line-Editor (MLE, see On terminal control and line editor) and do not support preconditions.</p>  <dl> 
<dt><var>mle-position</var></dt> 
<dd>This mapping is used for the position indicator that is visible when a line cannot be fully displayed on the screen.</dd> 
<dt><var>mle-prompt</var></dt> 
<dd>Used for the <var>prompt</var>.</dd> 
<dt><var>mle-error</var></dt> 
<dd>Used for the occasionally appearing error indicator that is joined onto <var>prompt</var>. [v15 behaviour may differ] Also used for error messages written on standard error .</dd> </dl> <p>Mappings prefixed with ‘<code>sum-</code>’ are used in header summaries, and they all understand the preconditions ‘<code>dot</code>’ (the current message) and ‘<code>older</code>’ for elder messages (only honoured in conjunction with <var>datefield-markout-older</var>).</p>  <dl> 
<dt><var>sum-dotmark</var></dt> 
<dd>This mapping is used for the “dotmark” that can be created with the ‘<code>%&gt;</code>’ or ‘<code>%&lt;</code>’ formats of the variable <var>headline</var>.</dd> 
<dt><var>sum-header</var></dt> 
<dd>For the complete header summary line except the “dotmark” and the thread structure.</dd> 
<dt><var>sum-thread</var></dt> 
<dd>For the thread structure which can be created with the ‘<code>%i</code>’ format of the variable <var>headline</var>.</dd> </dl> <p>Mappings prefixed with ‘<code>view-</code>’ are used when displaying messages.</p>  <dl> 
<dt><var>view-from_</var></dt> 
<dd>This mapping is used for so-called ‘<code>From_</code>’ lines, which are MBOX file format specific header lines (also see <var>mbox-rfc4155</var>).</dd> 
<dt><var>view-header</var></dt> 
<dd>For header lines. A comma-separated list of headers to which the mapping applies may be given as a precondition; if the [Option]al regular expression support is available then if any of the magic regular expression characters is seen the precondition will be evaluated as (an extended) one.</dd> 
<dt><var>view-msginfo</var></dt> 
<dd>For the introductional message info line.</dd> 
<dt><var>view-partinfo</var></dt> 
<dd>For MIME part info lines.</dd> </dl> <p>The following (case-insensitive) colour definitions and font attributes are understood, multiple of which can be specified in a comma-separated list:</p> <dl> 
<dt><var>ft=</var></dt> 
<dd>a font attribute: ‘<code>bold</code>’, ‘<code>reverse</code>’ or ‘<code>underline</code>’. It is possible (and often applicable) to specify multiple font attributes for a single mapping.</dd> 
<dt><var>fg=</var></dt> 
<dd>foreground colour attribute, in order (numbers 0 - 7) ‘<code>black</code>’, ‘<code>red</code>’, ‘<code>green</code>’, ‘<code>brown</code>’, ‘<code>blue</code>’, ‘<code>magenta</code>’, ‘<code>cyan</code>’ or ‘<code>white</code>’. To specify a 256-colour mode a decimal number colour specification in the range 0 to 255, inclusive, is supported, and interpreted as follows:  <dl> 
<dt>0 - 7</dt> 
<dd>the standard ISO 6429 colours, as above.</dd> 
<dt>8 - 15</dt> 
<dd>high intensity variants of the standard colours.</dd> 
<dt>16 - 231</dt> 
<dd>216 colours in tuples of 6.</dd> 
<dt>232 - 255</dt> 
<dd>grayscale from black to white in 24 steps.</dd> </dl> <pre>#!/bin/sh -
fg() { printf &quot;\033[38;5;${1}m($1)&quot;; }
bg() { printf &quot;\033[48;5;${1}m($1)&quot;; }
i=0
while [ $i -lt 256 ]; do fg $i; i=$(($i + 1)); done
printf &quot;\033[0m\n&quot;
i=0
while [ $i -lt 256 ]; do bg $i; i=$(($i + 1)); done
printf &quot;\033[0m\n&quot;</pre> </dd> 
<dt><var>bg=</var></dt> 
<dd>background colour attribute (see <code>fg=</code> for possible values).</dd> </dl> <p>The command <code>uncolour</code> will remove for the given colour type (the special type ‘<code>*</code>’ selects all) the given mapping; if the optional precondition argument is given only the exact tuple of mapping and precondition is removed. The special name ‘<code>*</code>’ will remove all mappings (no precondition allowed), thus ‘<code>uncolour * *</code>’ will remove all established mappings.</p> </dd> 
<dt><code>commandalias</code>, <code>uncommandalias</code></dt> 
<dd>[Only new quoting rules] Define or list, and remove, respectively, command aliases. An (command)alias can be used everywhere a normal command can be used, but always takes precedence: any arguments that are given to the command alias are joined onto the alias expansion, and the resulting string forms the command line that is, in effect, executed. The latter command removes all given aliases, the special name asterisk ‘<code>*</code>’ will remove all existing aliases. When used without arguments the former shows a list of all currently known aliases, with one argument only the expansion of the given one. <p>With two or more arguments a command alias is defined or updated: the first argument is the name under which the remaining command line should be accessible, the content of which can be just about anything. An alias may itself expand to another alias, but to avoid expansion loops further expansion will be prevented if an alias refers to itself or if an expansion depth limit is reached. Explicit expansion prevention is available via reverse solidus <code>\</code>, one of the Command modifiers.</p> <pre>? commandalias xx
s-nail: `commandalias': no such alias: xx
? commandalias xx echo hello,
? commandalias xx
commandalias xx 'echo hello,'
? xx
hello,
? xx world
hello, world</pre> </dd> 
<dt><code>Copy</code></dt> 
<dd>(C) Similar to <code>copy</code>, but copy the messages to a file named after the local part of the sender of the first message instead of taking a filename argument; <var>outfolder</var> is inspected to decide on the actual storage location.</dd> 
<dt><code>copy</code></dt> 
<dd>(c) Copy messages to the named file and do not mark them as being saved; otherwise identical to <code>save</code>.</dd> 
<dt><code>csop</code></dt> 
<dd>[Only new quoting rules] A multiplexer command which provides C-style string operations on 8-bit bytes without a notion of locale settings and character sets, effectively assuming ASCII data. For numeric and other operations refer to <code>vexpr</code>. <code>vput</code>, one of the Command modifiers, is supported. The error result is ‘<code>-1</code>’ for usage errors and numeric results, the empty string otherwise; missing data errors, as for unsuccessful searches, result in the <var>!</var> error number being set to <var>^ERR</var>-NODATA. Where the question mark ‘<code>?</code>’ modifier suffix is supported, a case-insensitive (ASCII mapping) operation mode is supported; the keyword ‘<code>case</code>’ is optional so that ‘<code>find?</code>’ and ‘<code>find?case</code>’ are identical. <dl> 
<dt><code>length</code></dt> 
<dd>Queries the length of the given argument.</dd> 
<dt><code>hash</code>, <code>hash32</code></dt> 
<dd>Calculates a hash value of the given argument. The latter will return a 32-bit result regardless of host environment. ‘<code>?</code>’ modifier suffix is supported. These use Chris Torek's hash algorithm, the resulting hash value is bit mixed as shown by Bret Mulvey.</dd> 
<dt><code>find</code></dt> 
<dd>Search for the second in the first argument. Shows the resulting 0-based offset shall it have been found. ‘<code>?</code>’ modifier suffix is supported.</dd> 
<dt><code>substring</code></dt> 
<dd>Creates a substring of its first argument. The optional second argument is the 0-based starting offset, a negative one counts from the end; the optional third argument specifies the length of the desired result, a negative length leaves off the given number of bytes at the end of the original string; by default the entire string is used. This operation tries to work around faulty arguments (set <var>verbose</var> for error logs), but reports them via the error number <var>!</var> as <var>^ERR</var>-OVERFLOW.</dd> 
<dt><code>trim</code></dt> 
<dd>Trim away whitespace characters from both ends of the argument.</dd> 
<dt><code>trim-front</code></dt> 
<dd>Trim away whitespace characters from the begin of the argument.</dd> 
<dt><code>trim-end</code></dt> 
<dd>Trim away whitespace characters from the end of the argument.</dd> </dl> </dd> 
<dt><code>cwd</code></dt> 
<dd>Show the name of the current working directory, as reported by <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3). Supports <code>vput</code> (see Command modifiers). The return status is tracked via <var>?</var>.</dd> 
<dt><code>Decrypt</code></dt> 
<dd>[Option] For unencrypted messages this command is identical to <code>Copy</code>; Encrypted messages are first decrypted, if possible, and then copied.</dd> 
<dt><code>decrypt</code></dt> 
<dd>[Option] For unencrypted messages this command is identical to <code>copy</code>; Encrypted messages are first decrypted, if possible, and then copied.</dd> 
<dt><code>define</code>, <code>undefine</code></dt> 
<dd>The latter command deletes the given macro, the special name ‘<code>*</code>’ will discard all existing macros. Deletion of (a) macro(s) can be performed from within running (a) macro(s), including self-deletion. Without arguments the former command prints the current list of macros, including their content, otherwise it defines a macro, replacing an existing one of the same name as applicable. <p>A defined macro can be invoked explicitly by using the <code>call</code>, <code>call_if</code> and <code>xcall</code> commands, or implicitly if a macro hook is triggered, for example a <var>folder-hook</var>. Execution of a macro body can be stopped from within by calling <code>return</code>.</p> <p>Temporary macro block-scope variables can be created or deleted with the <code>local</code> command modifier in conjunction with the commands <code>set</code> and <code>unset</code>, respectively. To enforce unrolling of changes made to (global) INTERNAL VARIABLES the command <code>localopts</code> can be used instead; its covered scope depends on how (i.e., “as what”: normal macro, folder hook, hook, <code>account</code> switch) the macro is invoked.</p> <p>Inside a <code>call</code>ed macro, the given positional parameters are implicitly local to the macro's scope, and may be accessed via the variables <var>*</var>, <var>@</var>, <var>#</var> and <var>1</var> and any other positive unsigned decimal number less than or equal to <var>#</var>. Positional parameters can be <code>shift</code>ed, or become completely replaced, removed etc. via <code>vpospar</code>. A helpful command for numeric computation and string evaluations is <code>vexpr</code>, <code>csop</code> offers C-style byte string operations.</p> <pre>define name {
  command1
  command2
  ...
  commandN
}

define exmac {
  echo Parameter 1 of ${#} is ${1}, all: ${*} / ${@}
  return 1000 0
}
call exmac Hello macro exmac!
echo ${?}/${!}/${^ERRNAME}</pre> </dd> 
<dt><code>delete</code>, <code>undelete</code></dt> 
<dd>(d, u) Marks the given message list as being or not being ‘<code>deleted</code>’, respectively; if no argument has been specified then the usual search for a visible message is performed, as documented for Message list arguments, showing only the next input prompt if the search fails. Deleted messages will neither be saved in the secondary mailbox <code>MBOX</code> nor will they be available for most other commands. If the <var>autoprint</var> variable is set, the new “dot” or the last message restored, respectively, is automatically <code>type</code>d; also see <code>dp</code>, <code>dt</code>.</dd> 
<dt><code>digmsg</code></dt> 
<dd>[Only new quoting rules] Digging (information out of) messages is possible through <code>digmsg</code> objects, which can be <code>create</code>d for the given message number; in Compose mode the hyphen-minus ‘<code>-</code>’ will instead open the message that is being composed. If a hyphen-minus is given as the optional third argument then output will be generated on the standard output channel instead of being subject to consumption by the <code>readall</code> (or <code>read</code> and <code>readsh</code>) command(s). Note: output must be consumed before normal processing can continue; for <code>digmsg</code> objects this means each command output has to be read until the end of file (EOF) state occurs. <p>The objects may be <code>remove</code>d again by giving the same identifier used for creation; this step could be omitted: objects will be automatically closed when the active <code>folder</code> (mailbox) or the compose mode is left, respectively. In all other use cases the second argument is an object identifier, and the third and all following arguments are interpreted as via <code>~^</code> (see COMMAND ESCAPES):</p> <pre>? vput = msgno; digmsg create $msgno
? digmsg $msgno header list;   readall x;   echon $x
210 Subject From To Message-ID References In-Reply-To
? digmsg $msgno header show Subject;readall x;echon $x
212 Subject
'Hello, world'

? digmsg remove $msgno</pre> </dd> 
<dt><code>discard</code></dt> 
<dd>(di) Identical to <code>ignore</code>. Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>dp</code>, <code>dt</code></dt> 
<dd>Delete the given messages and automatically <code>type</code> the new “dot” if one exists, regardless of the setting of <var>autoprint</var>.</dd> 
<dt><code>dotmove</code></dt> 
<dd>Move the “dot” up or down by one message when given ‘<code>+</code>’ or ‘<code>-</code>’ argument, respectively.</dd> 
<dt><code>draft</code>, <code>undraft</code></dt> 
<dd>Take message lists and mark each given message as being draft, or not being draft, respectively, as documented in the section Message states.</dd> 
<dt><code>echo</code></dt> 
<dd>[Only new quoting rules](ec) Print the given strings, equivalent to the shell utility <a href="/docs/linux/man/1-echo/">echo</a>(1), that is, Shell-style argument quoting expansion is performed and, different to the otherwise identical <code>echon</code>, a trailing newline is echoed. <code>vput</code> as documented in Command modifiers is supported, and the error number <var>!</var> is managed: if data is stored in a variable then the return value reflects the length of the result string in case of success and is ‘<code>-1</code>’ on error. <p><b>Remarks:</b> this command traditionally (in BSD Mail) also performed Filename transformations, which is standard incompatible and hard to handle because quoting transformation patterns is not possible; the subcommand <code>file-expand</code> of <code>vexpr</code> can be used to expand filenames.</p> </dd> 
<dt><code>echoerr</code></dt> 
<dd>[Only new quoting rules] Identical to <code>echo</code>, but the message is written to standard error, and prefixed by <var>log-prefix</var>. Also see <code>echoerrn</code>. In interactive sessions the [Option]al message ring queue for <code>errors</code> will be used instead, if available and <code>vput</code> was not used.</dd> 
<dt><code>echon</code></dt> 
<dd>[Only new quoting rules] Identical to <code>echo</code>, but does not write or store a trailing newline.</dd> 
<dt><code>echoerrn</code></dt> 
<dd>[Only new quoting rules] Identical to <code>echoerr</code>, but does not write or store a trailing newline.</dd> 
<dt><code>edit</code></dt> 
<dd>(e) Point the text <code>EDITOR</code> at each message from the given list in turn. Modified contents are discarded unless the <var>writebackedited</var> variable is set, and are not used unless the mailbox can be written to and the editor returns a successful exit status. <code>visual</code> can be used instead for a more display oriented editor.</dd> 
<dt><code>elif</code></dt> 
<dd>Part of the <code>if</code> (see there for more), <code>elif</code>, <code>else</code>, <code>endif</code> conditional — if the condition of a preceding <code>if</code> was false, check the following condition and execute the following block if it evaluates true.</dd> 
<dt><code>else</code></dt> 
<dd>(el) Part of the <code>if</code> (see there for more), <code>elif</code>, <code>else</code>, <code>endif</code> conditional — if none of the conditions of the preceding <code>if</code> and <code>elif</code> commands was true, the <code>else</code> block is executed.</dd> 
<dt><code>endif</code></dt> 
<dd>(en) Marks the end of an <code>if</code> (see there for more), <code>elif</code>, <code>else</code>, <code>endif</code> conditional execution block.</dd> 
<dt><code>environ</code></dt> 
<dd>[Only new quoting rules] There is a strict separation in between INTERNAL VARIABLES and the program ENVIRONMENT, which is inherited by child processes. Some variables of the latter are however vivid for program operation, their purpose is known, therefore they have been integrated transparently into handling of the former, as accessible via <code>set</code> and <code>unset</code>. To integrate any other environment variable, and/or to export internal variables into the process environment where they normally are not, a <code>link</code> needs to become established with this command, for example  <p><code>environ link PERL5LIB TZ</code></p> <p>Afterwards changing such variables with <code>set</code> will cause automatic updates of the environment, too. Sufficient system support provided (it was in BSD as early as 1987, and is standardized since Y2K) removing such variables with <code>unset</code> will remove them also from the environment, but in any way the knowledge they ever have been <code>link</code>ed will be lost. This implies that <code>localopts</code> may cause loss of such links.</p> <p>The subcommand <code>unlink</code> removes an existing link without otherwise touching variables, the <code>set</code> and <code>unset</code> subcommands are identical to <code>set</code> and <code>unset</code>, but additionally update the program environment accordingly; removing a variable breaks any freely established <code>link</code>.</p> </dd> 
<dt><code>errors</code></dt> 
<dd>[Option] As console user interfaces at times scroll error messages by too fast and/or out of scope, data can additionally be sent to an error queue manageable by this command: <var>show</var> or no argument will display and clear the queue, <var>clear</var> will only clear it. As the queue becomes filled with <var>errors-limit</var> entries the eldest entries are being dropped. There are also the variables <var>^ERRQUEUE-COUNT</var> and <var>^ERRQUEUE-EXISTS</var>.</dd> 
<dt><code>eval</code></dt> 
<dd>[Only new quoting rules] Construct a command by concatenating the arguments, separated with a single space character, and then evaluate the result. This command passes through the exit status <var>?</var> and error number <var>!</var> of the evaluated command; also see <code>call</code>. <pre>define xxx {
  echo &quot;xxx arg &lt;$1&gt;&quot;
  shift
  if $# -gt 0
    \xcall xxx &quot;$@&quot;
  endif
}
define yyy {
  eval &quot;$@ ' ball&quot;
}
call yyy '\call xxx' &quot;b\$'\t'u ' &quot;
call xxx arg &lt;b      u&gt;
call xxx arg &lt;  &gt;
call xxx arg &lt;ball&gt;</pre> </dd> 
<dt><code>exit</code></dt> 
<dd>(ex or x) Exit from S-nail without changing the active mailbox and skip any saving of messages in the secondary mailbox <code>MBOX</code>, as well as a possibly tracked line editor <var>history-file</var>. A possibly set <var>on-account-cleanup</var> will be invoked, however. The optional status number argument will be passed through to <a href="/docs/linux/man/3-exit/">exit</a>(3). [v15 behaviour may differ] For now it can happen that the given status will be overwritten, later this will only occur if a later error needs to be reported onto an otherwise success indicating status.</dd> 
<dt><code>File</code></dt> 
<dd>(Fi) Like <code>folder</code>, but open the mailbox read-only.</dd> 
<dt><code>file</code></dt> 
<dd>(fi) See <code>folder</code>.</dd> 
<dt><code>filetype</code>, <code>unfiletype</code></dt> 
<dd>[Only new quoting rules] Define, list, and remove, respectively, file handler hooks, which provide (shell) commands that enable S-nail to load and save MBOX files from and to files with the registered file extensions, as shown and described for <code>folder</code>. The extensions are used case-insensitively, yet the auto-completion feature of for example <code>folder</code> will only work case-sensitively. An intermediate temporary file will be used to store the expanded data. The latter command will remove hooks for all given extensions, asterisk ‘<code>*</code>’ will remove all existing handlers. <p>When used without arguments the former shows a list of all currently defined file hooks, with one argument the expansion of the given alias. Otherwise three arguments are expected, the first specifying the file extension for which the hook is meant, and the second and third defining the load- and save commands to deal with the file type, respectively, both of which must read from standard input and write to standard output. Changing hooks will not affect already opened mailboxes ([v15 behaviour may differ] except below). [v15 behaviour may differ] For now too much work is done, and files are oftened read in twice where once would be sufficient: this can cause problems if a filetype is changed while such a file is opened; this was already so with the built-in support of .gz etc. in Heirloom, and will vanish in v15. [v15 behaviour may differ] For now all handler strings are passed to the <code>SHELL for evaluation purposes; in the future a</code> ‘<code>!</code>’ prefix to load and save commands may mean to bypass this shell instance: placing a leading space will avoid any possible misinterpretations.</p> <pre>? filetype bz2 'bzip2 -dc' 'bzip2 -zc' \
    gz 'gzip -dc' 'gzip -c'  xz 'xz -dc' 'xz -zc' \
    zst 'zstd -dc' 'zstd -19 -zc' \
    zst.pgp 'gpg -d | zstd -dc' 'zstd -19 -zc | gpg -e'
? set record=+sent.zst.pgp</pre> </dd> 
<dt><code>flag</code>, <code>unflag</code></dt> 
<dd>Take message lists and mark the messages as being flagged, or not being flagged, respectively, for urgent/special attention. See the section Message states.</dd> 
<dt><code>Folder</code></dt> 
<dd>(Fold) Like <code>folder</code>, but open the mailbox read-only.</dd> 
<dt><code>folder</code></dt> 
<dd>(fold) Open a new, or show status information of the current mailbox. If an argument is given, changes (such as deletions) will be written out, a new mailbox will be opened, the internal variables <var>mailbox-resolved</var> and <var>mailbox-display</var> will be updated, a set according <var>folder-hook</var> is executed, and optionally a summary of <code>headers</code> is displayed if the variable <var>header</var> is set. <p>Filename transformations will be applied to the <var>name</var> argument, and ‘<code>protocol://</code>’ prefixes are, i.e., URL (see On URL syntax and credential lookup) syntax is understood, as in ‘<code>mbox:///tmp/somefolder</code>’. If a protocol prefix is used the mailbox type is fixated, otherwise opening none-existing <code>folders</code> uses the protocol defined in <var>newfolders</var>.</p> <p>For the protocols <var>mbox</var> and <var>file</var> (MBOX database), as well as <var>eml</var> (electronic mail message [v15 behaviour may differ] read-only) the list of all registered <code>filetype</code>s is traversed to check whether hooks shall be used to load (and save) data from (and to) the given <var>name</var>. Changing hooks will not affect already opened mailboxes. For example, the following creates hooks for the <a href="/docs/linux/man/1-gzip/">gzip</a>(1) compression tool and a combined compressed and encrypted format:</p> <pre>? filetype \
    gzip 'gzip -dc' 'gzip -c' \
    zst.pgp 'gpg -d | zstd -dc' 'zstd -19 -zc | gpg -e'</pre> <p>For historic reasons <code>filetype</code>s provide limited (case-sensitive) auto-completion capabilities. For example ‘<code>mbox.gz</code>’ will be found for ‘<code>? file mbox</code>’, provided that corresponding handlers are installed. It will neither find ‘<code>mbox.GZ</code>’ nor ‘<code>mbox.Gz</code>’ however, but an explicit ‘<code>? file mbox.GZ</code>’ will find and use the handler for ‘<code>gz</code>’. [v15 behaviour may differ] The latter mode can only be used for MBOX files.</p> <p>EML files consist of only one mail message, [v15 behaviour may differ] and can only be opened read-only. When reading MBOX files tolerant POSIX rules are used by default. Invalid message boundaries that can be found quite often in historic MBOX files will be complained about (even more with <var>debug</var>): in this case the method described for <var>mbox-rfc4155</var> can be used to create a valid MBOX database from the invalid input.</p> <p>MBOX databases and EML files will always be protected via file-region locks (<a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)) during file operations to protect against concurrent modifications. [Option] An MBOX <var>inbox</var> (<code>MAIL</code>) or primary system mailbox will also be protected by so-called dotlock files, the traditional way of mail spool file locking: for any file ‘<code>x</code>’ a lock file ‘<code>x.lock</code>’ will be created during the synchronization, in the same directory and with the same user and group identities as the file of interest — as necessary created by an external privileged dotlock helper. <var>dotlock-disable</var> disables dotlock files. Also see FAQ: Howto handle stale dotlock files.</p> <p>[Option] If no protocol has been fixated, and <var>name</var> refers to a directory with the subdirectories ‘<code>tmp</code>’, ‘<code>new</code>’ and ‘<code>cur</code>’, then it is treated as a folder in “Maildir” format. The maildir format stores each message in its own file, and has been designed so that file locking is not necessary when reading or writing files.</p> <p>[Option]ally URLs can be used to access network resources, securely via Encrypted network communication, if so supported. Network communication socket timeouts are configurable via <var>socket-connect-timeout</var>. All network traffic may be proxied over a SOCKS server via <var>socks-proxy</var>.</p>  <p><code>[v15-compat] protocol://[user[:password]@]host[:port][/path]</code></p> <p><code>[no v15-compat] protocol://[user@]host[:port][/path]</code></p> <p>[Option]ally supported network protocols are <var>pop3</var> (POP3) and <var>pop3s</var> (POP3 with TLS encrypted transport), <var>imap</var> and <var>imaps</var>. The <var>[/path]</var> part is valid only for IMAP; there it defaults to <var>INBOX</var>. Network URLs require a special encoding as documented in the section On URL syntax and credential lookup.</p> </dd> 
<dt><code>folders</code></dt> 
<dd>Lists the names of all folders below the given argument or <var>folder</var>. For file-based protocols <code>LISTER</code> will be used for display purposes.</dd> 
<dt><code>Followup</code>, <code>followup</code></dt> 
<dd>(Compose mode)(F,fo) Similar to <code>Reply</code>, and <code>reply</code>, respectively, but save the message in a file named after the local part of the (first) recipient's address, possibly overwriting <var>record</var>, and honouring <var>outfolder</var>. Also see <code>Copy</code> and <code>Save</code>.</dd> 
<dt><code>Forward</code></dt> 
<dd>(Compose mode) Similar to <code>forward</code>, but saves the message in a file named after the local part of the recipient's address (instead of in <var>record</var>).</dd> 
<dt><code>forward</code></dt> 
<dd>(Compose mode) Take a message list and the address of a recipient, subject to <var>fullnames</var>, to whom the messages are sent. The text of the original message is included in the new one, enclosed by the values of <var>forward-inject-head</var> and <var>forward-inject-tail</var>. <var>content-description-forwarded-message</var> is inspected. The list of included headers can be filtered with the ‘<code>forward</code>’ slot of the white- and blacklisting command <code>headerpick</code>. Only the first part of a multipart message is included but for <var>forward-as-attachment</var>. <p>This may generate the errors <var>^ERR</var>-DESTADDRREQ if no receiver has been specified, or was rejected by <var>expandaddr</var> policy, <var>^ERR</var>-IO if an I/O error occurs, <var>^ERR</var>-NOTSUP if a necessary character set conversion fails, and <var>^ERR</var>-INVAL for other errors. It can also fail with errors of Specifying messages. Any error stops processing of further messages.</p> </dd> 
<dt><code>from</code></dt> 
<dd>(f) Takes a list of message specifications and displays a summary of their message headers, exactly as via <code>headers</code>, making the first message of the result the new “dot” (the last message if <var>showlast</var> is set). An alias of this command is <code>search</code>. Also see Specifying messages.</dd> 
<dt><code>Fwd</code></dt> 
<dd>[Obsolete] Alias for <code>Forward</code>.</dd> 
<dt><code>fwd</code></dt> 
<dd>[Obsolete] Alias for <code>forward</code>.</dd> 
<dt><code>fwdignore</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>fwdretain</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>ghost</code>, <code>unghost</code></dt> 
<dd>[Obsolete] Replaced by <code>commandalias</code>, <code>uncommandalias</code>.</dd> 
<dt><code>headerpick</code>, <code>unheaderpick</code></dt> 
<dd>[Only new quoting rules] Multiplexer command to manage white- and blacklisting selections of header fields for a variety of applications. Without arguments the set of contexts that have settings is displayed. When given arguments, the first argument is the context to which the command applies, one of (case-insensitive) ‘<code>type</code>’ for display purposes (for example <code>type</code>), ‘<code>save</code>’ for selecting which headers shall be stored persistently when <code>save</code>, <code>copy</code>, <code>move</code> or even <code>decrypt</code>ing messages (note that MIME related etc. header fields should not be ignored in order to not destroy usability of the message in this case), ‘<code>forward</code>’ for stripping down messages when <code>forward</code>ing message (has no effect if <var>forward-as-attachment</var> is set), and ‘<code>top</code>’ for defining user-defined set of fields for the command <code>top</code>. <p>The current settings of the given context are displayed if it is the only argument. A second argument denotes the type of restriction that is to be chosen, it may be (a case-insensitive prefix of) ‘<code>retain</code>’ or ‘<code>ignore</code>’ for white- and blacklisting purposes, respectively. Establishing a whitelist suppresses inspection of the corresponding blacklist.</p> <p>If no further argument is given the current settings of the given type will be displayed, otherwise the remaining arguments specify header fields, which [Option]ally may be given as regular expressions, to be added to the given type. The special wildcard field (asterisk, ‘<code>*</code>’) will establish a (fast) shorthand setting which covers all fields.</p> <p>The latter command always takes three or more arguments and can be used to remove selections, i.e., from the given context, the given type of list, all the given headers will be removed, the special argument ‘<code>*</code>’ will remove all headers.</p> </dd> 
<dt><code>headers</code></dt> 
<dd>(h) Show the current group of headers, the size of which depends on the variable <var>screen</var> in interactive mode, and the format of which can be defined with <var>headline</var>. If a message-specification is given the group of headers containing the first message therein is shown and the message at the top of the screen becomes the new “dot”; the last message is targeted if <var>showlast</var> is set.</dd> 
<dt><code>help</code></dt> 
<dd>(hel) A synonym for <code>?</code>.</dd> 
<dt><code>history</code></dt> 
<dd>[Option] Without arguments or when given <code>show</code> all history entries are shown (this mode also supports a more <var>verbose</var> output). <code>load</code> will replace the list of entries with the content of <var>history-file</var>, and <code>save</code> will dump all entries to said file, replacing former content, and <code>clear</code> will delete all entries. The argument can also be a signed decimal <var>NUMBER</var>, which will select and evaluate the respective history entry, and move it to the top of the history; a negative number is used as an offset to the current command so that ‘<code>-1</code>’ will select the last command, the history top, whereas <code>delete</code> will delete all given entries (<var>:NUMBER:</var>). Also see On terminal control and line editor.</dd> 
<dt><code>hold</code></dt> 
<dd>(ho, also <code>preserve</code>) Takes a message list and marks each message therein to be saved in the user's system <var>inbox</var> instead of in the secondary mailbox <code>MBOX</code>. Does not override the <code>delete</code> command. S-nail deviates from the POSIX standard with this command, because a <code>next</code> command issued after <code>hold</code> will display the following message, not the current one.</dd> 
<dt><code>if</code></dt> 
<dd>(i) Part of the <code>if</code>, <code>elif</code>, <code>else</code>, <code>endif</code> conditional execution construct — if the given condition is true then the encapsulated block is executed. The POSIX standard only supports the (case-insensitive) conditions ‘<code>r</code>’eceive and ‘<code>s</code>’end, the remaining are non-portable extensions. [v15 behaviour may differ] In conjunction with the <code>wysh</code> command prefix(es) Shell-style argument quoting and more test operators are available. <pre>if receive
  commands ...
else
  commands ...
endif</pre> <p>Further (case-insensitive) one-argument conditions are ‘<code>t</code>’erminal which evaluates to true in interactive terminal sessions (running with standard input or standard output attached to a terminal, and none of the “quickrun” command line options <code>-e</code>, <code>-H</code> and <code>-L</code> have been used), as well as any boolean value (see INTERNAL VARIABLES for textual boolean representations) to mark an enwrapped block as “never execute” or “always execute”. (Remarks: condition syntax errors skip all branches until <code>endif</code>.)</p> <p>[no v15-compat] and without <code>wysh</code>: It is possible to check INTERNAL VARIABLES as well as ENVIRONMENT variables for existence or compare their expansion against a user given value or another variable by using the ‘<code>$</code>’ (“variable next”) conditional trigger character; a variable on the right hand side may be signalled using the same mechanism. Variable names may be enclosed in a pair of matching braces. When this mode has been triggered, several operators are available ([v15-compat] and <code>wysh</code>: they are always available, and there is no trigger: variables will have been expanded by the shell-compatible parser before the <code>if</code> etc. command sees them).</p> <p>[v15-compat] Two argument conditions. Variables can be tested for existence and expansion: ‘<code>-N</code>’ will test whether the given variable exists, so that ‘<code>-N editalong</code>’ will evaluate to true when <var>editalong</var> is set, whereas ‘<code>-Z editalong</code>’ will if it is not. ‘<code>-n &quot;$editalong&quot;</code>’ will be true if the variable is set and expands to a non-empty string, ‘<code>-z $'\$editalong'</code>’ only if the expansion is empty, whether the variable exists or not. The remaining conditions take three arguments.</p> <p>Integer operators treat the arguments on the left and right hand side of the operator as integral numbers and compare them arithmetically. It is an error if any of the operands is not a valid integer, an empty argument (which implies it had been quoted) is treated as if it were 0. Via the question mark ‘<code>?</code>’ modifier suffix a saturated operation mode is available where numbers will linger at the minimum or maximum possible value, instead of overflowing (or trapping), the keyword ‘<code>saturated</code>’ is optional, ‘<code>==?</code>’, ‘<code>==?satu</code>’ and ‘<code>==?saturated</code>’ are therefore identical. Available operators are ‘<code>-lt</code>’ (less than), ‘<code>-le</code>’ (less than or equal to), ‘<code>-eq</code>’ (equal), ‘<code>-ne</code>’ (not equal), ‘<code>-ge</code>’ (greater than or equal to), and ‘<code>-gt</code>’ (greater than).</p> <p>String and regular expression data operators compare the left and right hand side according to their textual content. Unset variables are treated as the empty string. Via the question mark ‘<code>?</code>’ modifier suffix a case-insensitive operation mode is available, the keyword ‘<code>case</code>’ is optional, ‘<code>==?</code>’ and ‘<code>==?case</code>’ are identical.</p> <p>Available string operators are ‘<code>&lt;</code>’ (less than), ‘<code>&lt;=</code>’ (less than or equal to), ‘<code>==</code>’ (equal), ‘<code>!=</code>’ (not equal), ‘<code>&gt;=</code>’ (greater than or equal to), ‘<code>&gt;</code>’ (greater than), ‘<code>=%</code>’ (is substring of) and ‘<code>!%</code>’ (is not substring of). By default these operators work on bytes and (therefore) do not take into account character set specifics. If the case-insensitivity modifier has been used, case is ignored according to the rules of the US-ASCII encoding, i.e., bytes are still compared.</p> <p>When the [Option]al regular expression support is available, the additional string operators ‘<code>=~</code>’ and ‘<code>!~</code>’ can be used. They treat the right hand side as an extended regular expression that is matched according to the active locale (see Character sets), i.e., character sets should be honoured correctly.</p> <p>Conditions can be joined via AND-OR lists (where the AND operator is ‘<code>&amp;&amp;</code>’ and the OR operator is ‘<code>||</code>’), which have equal precedence and will be evaluated with left associativity, thus using the same syntax that is known for the <a href="/docs/linux/man/1-sh/">sh</a>(1). It is also possible to form groups of conditions and lists by enclosing them in pairs of brackets ‘<code>[ ... ]</code>’, which may be interlocked within each other, and also be joined via AND-OR lists.</p> <p>The results of individual conditions and entire groups may be modified via unary operators: the unary operator ‘<code>!</code>’ will reverse the result.</p> <pre>wysh set v15-compat=yes # with value: automatic &quot;wysh&quot;!
if -N debug;echo *debug* set;else;echo not;endif
if &quot;$ttycharset&quot; == UTF-8 || &quot;$ttycharset&quot; ==?cas UTF8
  echo ttycharset is UTF-8, the former case-sensitive!
endif
set t1=one t2=one
if [ &quot;${t1}&quot; == &quot;${t2}&quot; ]
  echo These two variables are equal
endif
if &quot;$features&quot; =% ,+regex, &amp;&amp; &quot;$TERM&quot; =~?case ^xterm.*
  echo ..in an X terminal
endif
if [ [ true ] &amp;&amp; [ [ &quot;${debug}&quot; != '' ] || \
    [ &quot;$verbose&quot; != '' ] ] ]
  echo Noisy, noisy
endif
if true &amp;&amp; [ -n &quot;$debug&quot; || -n &quot;${verbose}&quot; ]
  echo Left associativity, as is known from the shell
endif</pre> </dd> 
<dt><code>ignore</code></dt> 
<dd>(ig) Identical to <code>discard</code>. Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>list</code></dt> 
<dd>Shows the names of all available commands, in command lookup order. [Option] In conjunction with a set variable <var>verbose</var> additional information will be provided for each command: the argument type will be indicated, the documentation string will be shown, and the set of command flags will show up:  <dl> 
<dt>‘<code>`local'</code>’</dt> 
<dd>command supports the command modifier <code>local</code>.</dd> 
<dt>‘<code>`vput'</code>’</dt> 
<dd>command supports the command modifier <code>vput</code>.</dd> 
<dt>‘<code>*!*</code>’</dt> 
<dd>the error number is tracked in <var>!</var>.</dd> 
<dt>‘<code>needs-box</code>’</dt> 
<dd>whether the command needs an active mailbox, a <code>folder</code>.</dd> 
<dt>‘<code>ok:</code>’</dt> 
<dd>indicators whether command is ... <dl> 
<dt>‘<code>batch/interactive</code>’</dt> 
<dd>usable in interactive or batch mode (<code>-#</code>).</dd> 
<dt>‘<code>send-mode</code>’</dt> 
<dd>usable in send mode.</dd> 
<dt>‘<code>subprocess</code>’</dt> 
<dd>allowed to be used when running in a subprocess instance, for example from within a macro that is called via <var>on-compose-splice</var>.</dd> </dl> </dd> 
<dt>‘<code>not ok:</code>’</dt> 
<dd>indicators whether command is not ... <dl> 
<dt>‘<code>compose mode</code>’</dt> 
<dd>available in Compose mode.</dd> 
<dt>‘<code>startup</code>’</dt> 
<dd>available during program startup, like in Resource files.</dd> </dl> </dd> 
<dt>‘<code>gabby</code>’</dt> 
<dd>The command produces <var>history-gabby</var> <code>history</code> entries.</dd> </dl> </dd> 
<dt><code>localopts</code></dt> 
<dd>Enforce change localization of <code>environ</code> (linked) ENVIRONMENT as well as (global) INTERNAL VARIABLES, meaning that their state will be reverted to the former one once the “covered scope” is left. Just like the command modifier <code>local</code>, which provides block-scope localization for some commands (instead), it can only be used inside of macro definition blocks introduced by <code>account</code> or <code>define</code>. The covered scope of an <code>account</code> is left once a different account is activated, and some macros, notably <var>folder-hook</var>s, use their own specific notion of covered scope, here it will be extended until the folder is left again. <p>This setting stacks up: i.e., if ‘<code>macro1</code>’ enables change localization and calls ‘<code>macro2</code>’, which explicitly resets localization, then any value changes within ‘<code>macro2</code>’ will still be reverted when the scope of ‘<code>macro1</code>’ is left. (Caveats: if in this example ‘<code>macro2</code>’ changes to a different <code>account</code> which sets some variables that are already covered by localizations, their scope will be extended, and in fact leaving the <code>account</code> will (thus) restore settings in (likely) global scope which actually were defined in a local, macro private context!)</p> <p>This command takes one or two arguments, the optional first one specifies an attribute that may be one of <code>scope</code>, which refers to the current scope and is thus the default, <code>call</code>, which causes any macro that is being <code>call</code>ed to be started with localization enabled by default, as well as <code>call-fixate</code>, which (if enabled) disallows any called macro to turn off localization: like this it can be ensured that once the current scope regains control, any changes made in deeper levels have been reverted. The latter two are mutually exclusive, and neither affects <code>xcall</code>. The (second) argument is interpreted as a boolean (string, see INTERNAL VARIABLES) and states whether the given attribute shall be turned on or off.</p> <pre>define temporary_settings {
  set possibly_global_option1
  localopts on
  set localized_option1
  set localized_option2
  localopts scope off
  set possibly_global_option2
}</pre> </dd> 
<dt><code>Lfollowup</code>, <code>Lreply</code></dt> 
<dd>(Compose mode) Reply to messages that come in via known (<code>mlist</code>) or subscribed (<code>mlsubscribe</code>) mailing lists, or pretend to do so (see Mailing lists): on top of the usual <code>followup</code> and <code>reply</code>, respectively, functionality this will actively resort and even remove message recipients in order to generate a message that is supposed to be sent to a mailing list. For example it will also implicitly generate a ‘<code>Mail-Followup-To:</code>’ header if that seems useful, regardless of the setting of the variable <var>followup-to</var>. For more documentation please refer to On sending mail, and non-interactive mode. <p>This may generate the errors <var>^ERR</var>-DESTADDRREQ if no receiver has been specified, <var>^ERR</var>-PERM if some addressees where rejected by <var>expandaddr</var>, <var>^ERR</var>-IO if an I/O error occurs, <var>^ERR</var>-NOTSUP if a necessary character set conversion fails, and <var>^ERR</var>-INVAL for other errors. It can also fail with errors of Specifying messages. Occurrence of some of the errors depend on the value of <var>expandaddr</var>. Any error stops processing of further messages.</p> </dd> 
<dt><code>Mail</code></dt> 
<dd>(Compose mode) Similar to <code>mail</code>, but saves the message in a file named after the local part of the first recipient's address (instead of in <var>record</var>).</dd> 
<dt><code>mail</code></dt> 
<dd>(Compose mode)(m) Takes a (list of) recipient address(es) as (an) argument(s), or asks on standard input if none were given; then collects the remaining mail content and sends it out. Unless the internal variable <var>fullnames</var> is set recipient addresses will be stripped from comments, names etc. For more documentation please refer to On sending mail, and non-interactive mode. <p>This may generate the errors <var>^ERR</var>-DESTADDRREQ if no receiver has been specified, <var>^ERR</var>-PERM if some addressees where rejected by <var>expandaddr</var>, <var>^ERR</var>-NOTSUP if multiple messages have been specified, <var>^ERR</var>-IO if an I/O error occurs, <var>^ERR</var>-NOTSUP if a necessary character set conversion fails, and <var>^ERR</var>-INVAL for other errors. It can also fail with errors of Specifying messages. Occurrence of some of the errors depend on the value of <var>expandaddr</var>.</p> </dd> 
<dt><code>mailcap</code></dt> 
<dd>[Option] When used without arguments or if <var>show</var> has been given the content of The Mailcap files cache is shown, (re-)initializing it first (as necessary. If the argument is <var>load</var> then the cache will only be (re-)initialized, and <var>clear</var> will remove its contents. Note that S-nail will try to load the files only once, use ‘<code><code>mailcap</code> clear</code>’ to unlock further attempts. Loading and parsing can be made more <var>verbose</var>.</dd> 
<dt><code>mbox</code></dt> 
<dd>(mb) The given message list is to be sent to the secondary mailbox <code>MBOX</code> when S-nail is quit; this is the default action unless the variable <var>hold</var> is set. [v15 behaviour may differ] This command can only be used in a primary system mailbox.</dd> 
<dt><code>mimetype</code>, <code>unmimetype</code></dt> 
<dd>[Only new quoting rules] Without arguments the content of the MIME type cache will displayed; a more verbose listing will be produced if either of <var>debug</var> or <var>verbose</var> are set. When given arguments they will be joined, interpreted as shown in The mime.types files (also see HTML mail and MIME attachments), and the resulting entry will be added (prepended) to the cache. In any event MIME type sources are loaded first as necessary – <var>mimetypes-load-control</var> can be used to fine-tune which sources are actually loaded. <p>The latter command deletes all specifications of the given MIME type, thus ‘<code>? unmimetype text/plain</code>’ will remove all registered specifications for the MIME type ‘<code>text/plain</code>’. The special name ‘<code>*</code>’ will discard all existing MIME types, just as will ‘<code>reset</code>’, but which also reenables cache initialization via <var>mimetypes-load-control</var>.</p> </dd> 
<dt><code>mimeview</code></dt> 
<dd>[v15 behaviour may differ] Only available in interactive mode, this command allows execution of external MIME type handlers which do not integrate into the normal <code>type</code> output (see HTML mail and MIME attachments). ([v15 behaviour may differ] No syntax to directly address parts, this restriction may vanish.) The user will be asked for each non-text part of the given message in turn whether the registered handler shall be used to display the part.</dd> 
<dt><code>mlist</code>, <code>unmlist</code></dt> 
<dd>[Only new quoting rules] Manage the list of known Mailing lists; subscriptions are controlled via <code>mlsubscribe</code>. The latter command deletes all given arguments, or all at once when given the asterisk ‘<code>*</code>’. The former shows the list of all currently known lists if used without arguments, otherwise the given arguments will become known. [Option] In the latter case, arguments which contain any of the magic regular expression characters will be interpreted as one, possibly matching many addresses; these will be sequentially matched via linked lists instead of being looked up in a dictionary.</dd> 
<dt><code>mlsubscribe</code>, <code>unmlsubscribe</code></dt> 
<dd>Building upon the command pair <code>mlist</code>, <code>unmlist</code>, but only managing the subscription attribute of mailing lists. (The former will also create not yet existing mailing lists.)</dd> 
<dt><code>Move</code></dt> 
<dd>Similar to <code>move</code>, but move the messages to a file named after the local part of the sender of the first message instead of taking a filename argument; <var>outfolder</var> is inspected to decide on the actual storage location.</dd> 
<dt><code>move</code></dt> 
<dd>Acts like <code>copy</code> but marks the messages for deletion if they were transferred successfully.</dd> 
<dt><code>More</code></dt> 
<dd>Like <code>more</code>, but also displays header fields which would not pass the <code>headerpick</code> selection, and all MIME parts. Identical to <code>Page</code>.</dd> 
<dt><code>more</code></dt> 
<dd>Invokes the <code>PAGER</code> on the given messages, even in non-interactive mode and as long as the standard output is a terminal. Identical to <code>page</code>.</dd> 
<dt><code>mtaaliases</code></dt> 
<dd>[Option] When used without arguments or if <var>show</var> has been given the content of the <var>mta-aliases</var> cache is shown, (re-)initializing it first (as necessary). If the argument is <var>load</var> then the cache will only be (re-)initialized, and <var>clear</var> will remove its contents.</dd> 
<dt><code>netrc</code></dt> 
<dd>[Option] When used without arguments, or when the argument was <var>show</var> the content of the ~/.netrc cache is shown, initializing it as necessary. If the argument is <var>load</var> then the cache will be (re)loaded, whereas <var>clear</var> removes it. Loading and parsing can be made more <var>verbose</var>. <var>lookup</var> will query the cache for the URL given as the second argument (‘<code>[USER@]HOST</code>’). See <var>netrc-lookup</var>, <var>netrc-pipe</var> and the section On URL syntax and credential lookup; the section The .netrc file documents the file format in detail.</dd> 
<dt><code>newmail</code></dt> 
<dd>Checks for new mail in the current folder without committing any changes before. If new mail is present, a message is shown. If the <var>header</var> variable is set, the headers of each new message are also shown. This command is not available for all mailbox types.</dd> 
<dt><code>next</code></dt> 
<dd>(n) (like ‘<code>+</code>’ or “ENTER”) Goes to the next message in sequence and types it. With an argument list, types the next matching message.</dd> 
<dt><code>New</code></dt> 
<dd>Same as <code>Unread</code>.</dd> 
<dt><code>new</code></dt> 
<dd>Same as <code>unread</code>.</dd> 
<dt><code>noop</code></dt> 
<dd>If the current folder is accessed via a network connection, a “NOOP” command is sent, otherwise no operation is performed.</dd> 
<dt><code>Page</code></dt> 
<dd>Like <code>page</code>, but also displays header fields which would not pass the <code>headerpick</code> selection, and all MIME parts. Identical to <code>More</code>.</dd> 
<dt><code>page</code></dt> 
<dd>Invokes the <code>PAGER</code> on the given messages, even in non-interactive mode and as long as the standard output is a terminal. Identical to <code>more</code>.</dd> 
<dt><code>Pipe</code></dt> 
<dd>Like <code>pipe</code> but also pipes header fields which would not pass the <code>headerpick</code> selection, and all parts of MIME ‘<code>multipart/alternative</code>’ messages.</dd> 
<dt><code>pipe</code></dt> 
<dd>(pi) Takes an optional message list and shell command (that defaults to <var>cmd</var>), and pipes the messages through the command. If the <var>page</var> variable is set, every message is followed by a formfeed character.</dd> 
<dt><code>preserve</code></dt> 
<dd>(pre) A synonym for <code>hold</code>.</dd> 
<dt><code>Print</code></dt> 
<dd>(P) Alias for <code>Type</code>.</dd> 
<dt><code>print</code></dt> 
<dd>(p) Research UNIX equivalent of <code>type</code>.</dd> 
<dt><code>quit</code></dt> 
<dd>(q) Terminates the session, saving all undeleted, unsaved messages in the current secondary mailbox <code>MBOX</code>, preserving all messages marked with <code>hold</code> or <code>preserve</code> or never referenced in the system <var>inbox</var>, and removing all other messages from the primary system mailbox. If new mail has arrived during the session, the message “You have new mail” will be shown. If given while editing a mailbox file with the command line option <code>-f</code>, then the edit file is rewritten. A return to the shell is effected, unless the rewrite of edit file fails, in which case the user can escape with the exit command. The optional status number argument will be passed through to <a href="/docs/linux/man/3-exit/">exit</a>(3). [v15 behaviour may differ] For now it can happen that the given status will be overwritten, later this will only occur if a later error needs to be reported onto an otherwise success indicating status.</dd> 
<dt><code>read</code></dt> 
<dd>[Only new quoting rules] Read a line from standard input, or the channel set active via <code>readctl</code>, and assign the data, which will be split as indicated by <var>ifs</var>, to the given variables. The variable names are checked by the same rules as documented for <code>vput</code>, and the same error codes will be seen in <var>!</var>; the exit status <var>?</var> indicates the number of bytes read, it will be ‘<code>-1</code>’ with the error number <var>!</var> set to <var>^ERR</var>-BADF in case of I/O errors, or <var>^ERR</var>-NONE upon End-Of-File. If there are more fields than variables, assigns successive fields to the last given variable. If there are less fields than variables, assigns the empty string to the remains. <pre>? read a b c
   H  e  l  l  o
? echo &quot;&lt;$a&gt; &lt;$b&gt; &lt;$c&gt;&quot;
&lt;H&gt; &lt;e&gt; &lt;l  l  o&gt;
? wysh set ifs=:; read a b c;unset ifs
hey2.0,:&quot;'you    &quot;,:world!:mars.:
? echo $?/$^ERRNAME / &lt;$a&gt;&lt;$b&gt;&lt;$c&gt;
0/NONE / &lt;hey2.0,&gt;&lt;&quot;'you    &quot;,&gt;&lt;world!:mars.:&gt;&lt;&gt;&lt;&gt;</pre> </dd> 
<dt><code>readsh</code></dt> 
<dd>[Only new quoting rules] Like <code>read</code>, but splits on shell token boundaries (see Shell-style argument quoting) rather than at <var>ifs</var>. [v15 behaviour may differ] Could become a <code>commandalias</code>, maybe ‘<code>read --tokenize --</code>’.</dd> 
<dt><code>readall</code></dt> 
<dd>[Only new quoting rules] Read anything from standard input, or the channel set active via <code>readctl</code>, and assign the data to the given variable. The variable name is checked by the same rules as documented for <code>vput</code>, and the same error codes will be seen in <var>!</var>; the exit status <var>?</var> indicates the number of bytes read, it will be ‘<code>-1</code>’ with the error number <var>!</var> set to <var>^ERR</var>-BADF in case of I/O errors, or <var>^ERR</var>-NONE upon End-Of-File. [v15 behaviour may differ] The input data length is restricted to 31-bits.</dd> 
<dt><code>readctl</code></dt> 
<dd>[Only new quoting rules] Manages input channels for <code>read</code>, <code>readsh</code> and <code>readall</code>, to be used to avoid complicated or impracticable code, like calling <code>read</code> from within a macro in non-interactive mode. Without arguments, or when the first argument is <code>show</code>, a listing of all known channels is printed. Channels can otherwise be <code>create</code>d, and existing channels can be <code>set</code> active and <code>remove</code>d by giving the string used for creation. <p>The channel name is expected to be a file descriptor number, or, if parsing the numeric fails, an input file name that undergoes minimal Filename transformations (no meta expansion are performed). For example (this example requires a modern shell):</p> <pre>$ printf 'echon &quot;hey, &quot;\nread a\nyou\necho $a' |\
  s-nail -R#
hey, you
$ LC_ALL=C printf 'echon &quot;hey, &quot;\nread a\necho $a' |\
  LC_ALL=C 6&lt;&lt;&lt; 'you' s-nail -R#X'readctl create 6'
hey, you</pre> </dd> 
<dt><code>remove</code></dt> 
<dd>[Only new quoting rules] Removes the named files or directories. If a name refers to a mailbox, say a Maildir mailbox, then a mailbox type specific removal will be performed, deleting the complete mailbox. In interactive mode the user is asked for confirmation.</dd> 
<dt><code>rename</code></dt> 
<dd>[Only new quoting rules] Takes the name of an existing folder and the name for the new folder and renames the first to the second one. Filename transformations including shell pathname wildcard pattern expansions (<a href="/docs/linux/man/7-glob/">glob</a>(7)) are performed on both arguments. Both folders must be of the same type.</dd> 
<dt><code>Reply</code>, <code>Respond</code></dt> 
<dd>(Compose mode)(R) Identical to <code>reply</code> except that it replies to only the sender of each message of the given list, by using the first message as the template to quote, for the ‘<code>Subject:</code>’ etc.; setting <var>flipr</var> will exchange this command with <code>reply</code>.</dd> 
<dt><code>reply</code>, <code>respond</code></dt> 
<dd>(Compose mode)(r) Take a message (list) and group-respond (to each in turn) by addressing the sender and all recipients, subject to <var>fullnames</var> and <code>alternates</code> processing. <var>followup-to</var>, <var>followup-to-honour</var>, <var>reply-to-honour</var> as well as <var>recipients-in-cc</var> influence response behaviour. <var>quote</var> as well as <var>quote-as-attachment</var> configure whether responded-to message shall be quoted etc., <var>content-description-quote-attachment</var> may be used. Setting <var>flipr</var> will exchange this command with <code>Reply</code>. The command <code>Lreply</code> offers special support for replying to mailing lists. For more documentation please refer to On sending mail, and non-interactive mode. <p>This may generate the errors <var>^ERR</var>-DESTADDRREQ if no receiver has been specified, or was rejected by <var>expandaddr</var> policy, <var>^ERR</var>-IO if an I/O error occurs, <var>^ERR</var>-NOTSUP if a necessary character set conversion fails, and <var>^ERR</var>-INVAL for other errors. It can also fail with errors of Specifying messages. Any error stops processing of further messages.</p> </dd> 
<dt><code>Resend</code></dt> 
<dd>Like <code>resend</code>, but does not add any header lines. This is not a way to hide the sender's identity, but useful for sending a message again to the same recipients.</dd> 
<dt><code>resend</code></dt> 
<dd>Takes a list of messages and a name, and sends each message to the given addressee, which is subject to <var>fullnames</var>. ‘<code>Resent-From:</code>’ and related header fields are prepended to the new copy of the message. Saving in <var>record</var> is only performed if <var>record-resent</var> is set. [v15 behaviour may differ](Compose mode) is not entered, the only supported hooks are <var>on-resend-enter</var> and <var>on-resend-cleanup</var>. <p>This may generate the errors <var>^ERR</var>-DESTADDRREQ if no receiver has been specified, or was rejected by <var>expandaddr</var> policy, <var>^ERR</var>-IO if an I/O error occurs, <var>^ERR</var>-NOTSUP if a necessary character set conversion fails, and <var>^ERR</var>-INVAL for other errors. It can also fail with errors of Specifying messages. Any error stops processing of further messages.</p> </dd> 
<dt><code>retain</code></dt> 
<dd>(ret) Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>return</code></dt> 
<dd>Only available inside of a <code>define</code>d macro or an <code>account</code>, this command returns control of execution to the outer scope. The two optional parameters are positive decimal numbers and default to 0: the first specifies the 32-bit return value (stored in <var>?</var> [v15 behaviour may differ] and later extended to 64-bit), the second the 32-bit error number (stored in <var>!</var>). As documented for <var>?</var> a non-0 exit status may cause the program to exit.</dd> 
<dt><code>Save</code></dt> 
<dd>(S) Similar to <code>save,</code> but saves the messages in a file named after the local part of the sender of the first message instead of taking a filename argument; <var>outfolder</var> is inspected to decide on the actual storage location.</dd> 
<dt><code>save</code></dt> 
<dd>(s) Takes a message list and a filename and appends each message in turn to the end of the file. Filename transformations including shell pathname wildcard pattern expansions (<a href="/docs/linux/man/7-glob/">glob</a>(7)) is performed on the filename. If no filename is given, the secondary mailbox <code>MBOX</code> is used. The filename in quotes, followed by the generated character count is echoed on the user's terminal. If editing a primary system mailbox the messages are marked for deletion. To filter the saved header fields to the desired subset use the ‘<code>save</code>’ slot of the white- and blacklisting command <code>headerpick</code>. Also see <code>Copy</code>.</dd> 
<dt><code>savediscard</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>saveignore</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>saveretain</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>search</code></dt> 
<dd>Takes a message specification (list) and displays a header summary of all matching messages, as via <code>headers</code>. This command is an alias of <code>from</code>. Also see Specifying messages.</dd> 
<dt><code>seen</code></dt> 
<dd>Takes a message list and marks all messages as having been read.</dd> 
<dt><code>set</code>, <code>unset</code></dt> 
<dd>(se, [Only new quoting rules] uns) The latter command will delete all given global variables, or only block-scope local ones if the <code>local</code> command modifier has been used. The former, when used without arguments, will show all currently known variables, being more verbose if either of <var>debug</var> or <var>verbose</var> is set. Remarks: this list mode will not automatically link-in (known) ENVIRONMENT variables, this only happens for explicit addressing, examples are <code>varshow</code>, using a variable in an <code>if</code> condition or a string passed to <code>echo</code>, explicit <code>set</code>ting, as well as some program-internal use cases (look-ups). <p>Otherwise the given variables (and arguments) are set or adjusted. Arguments are of the form ‘<code>name=value</code>’ (no space before or after ‘<code>=</code>’), or plain ‘<code>name</code>’ if there is no value, i.e., a boolean variable. If a name begins with ‘<code>no</code>’, as in ‘<code>set nosave</code>’, the effect is the same as invoking the <code>unset</code> command with the remaining part of the variable (‘<code>unset save</code>’). [v15 behaviour may differ] In conjunction with the <code>wysh</code> (or <code>local</code>) command prefix(es) Shell-style argument quoting can be used to quote arguments as necessary. [v15 behaviour may differ] Otherwise quotation marks may be placed around any part of the assignment statement to quote blanks or tabs.</p> <p>When operating in global scope any ‘<code>name</code>’ that is known to map to an environment variable will automatically cause updates in the program environment (unsetting a variable in the environment requires corresponding system support) — use the command <code>environ</code> for further environmental control. If the command modifier <code>local</code> has been used to enforce local scoping then the given user variables will be garbage collected when the local scope is left; for INTERNAL VARIABLES, however, <code>local</code> behaves the same as if <code>localopts</code> would have been set (temporarily), which means that changes are inherited by deeper scopes. Also see <code>varshow</code> and the sections INTERNAL VARIABLES and ENVIRONMENT.</p> <pre>? wysh set indentprefix=' -&gt; '
? wysh set atab=$'' aspace=' ' zero=0</pre> </dd> 
<dt><code>shcodec</code></dt> 
<dd>Apply shell quoting rules to the given raw-data arguments. Supports <code>vput</code> (see Command modifiers). The first argument specifies the operation: <var>[+]e[ncode]</var> or <var>d[ecode]</var> cause shell quoting to be applied to the remains of the line, and expanded away thereof, respectively. If the former is prefixed with a plus-sign, the quoted result will not be roundtrip enabled, and thus can be decoded only in the very same environment that was used to perform the encode; also see <code>mle-quote-rndtrip</code>. If the coding operation fails the error number <var>!</var> is set to <var>^ERR</var>-CANCELED, and the unmodified input is used as the result; the error number may change again due to output or result storage errors.</dd> 
<dt><code>shell</code></dt> 
<dd>[Only new quoting rules] (sh) Invokes an interactive version of the shell, and returns its exit status.</dd> 
<dt><code>shortcut</code>, <code>unshortcut</code></dt> 
<dd>[Only new quoting rules] Manage the file- or pathname shortcuts as documented for <code>folder</code>. The latter command deletes all shortcuts given as arguments, or all at once when given the asterisk ‘<code>*</code>’. The former shows the list of all currently defined shortcuts if used without arguments, the target of the given with a single argument. Otherwise arguments are treated as pairs of shortcuts and their desired expansion, creating new or updating already existing ones.</dd> 
<dt><code>shift</code></dt> 
<dd>[Only new quoting rules] Shift the positional parameter stack (starting at <var>1</var>) by the given number (which must be a positive decimal), or 1 if no argument has been given. It is an error if the value exceeds the number of positional parameters. If the given number is 0, no action is performed, successfully. The stack as such can be managed via <code>vpospar</code>. Note this command will fail in <code>account</code> and hook macros unless the positional parameter stack has been explicitly created in the current context via <code>vpospar</code>.</dd> 
<dt><code>show</code></dt> 
<dd>Like <code>type</code>, but performs neither MIME decoding nor decryption, so that the raw message text is shown.</dd> 
<dt><code>size</code></dt> 
<dd>(si) Shows the size in characters of each message of the given message list.</dd> 
<dt><code>sleep</code></dt> 
<dd>[Only new quoting rules] Sleep for the specified number of seconds (and optionally milliseconds), by default interruptible. If a third argument is given the sleep will be uninterruptible, otherwise the error number <var>!</var> will be set to <var>^ERR</var>-INTR if the sleep has been interrupted. The command will fail and the error number will be <var>^ERR</var>-OVERFLOW if the given duration(s) overflow the time datatype, and <var>^ERR</var>-INVAL if the given durations are no valid integers.</dd> 
<dt><code>sort</code>, <code>unsort</code></dt> 
<dd>The latter command disables sorted or threaded mode, returns to normal message order and, if the <var>header</var> variable is set, displays a header summary. The former command shows the current sorting criterion when used without an argument, but creates a sorted representation of the current folder otherwise, and changes the <code>next</code> command and the addressing modes such that they refer to messages in the sorted order. Message numbers are the same as in regular mode. If the <var>header</var> variable is set, a header summary in the new order is also displayed. Automatic folder sorting can be enabled by setting the <var>autosort</var> variable, as in ‘<code>set autosort=thread</code>’. Possible sorting criterions are:  <dl> 
<dt><var>date</var></dt> 
<dd>Sort the messages by their ‘<code>Date:</code>’ field, that is by the time they were sent.</dd> 
<dt><var>from</var></dt> 
<dd>Sort messages by the value of their ‘<code>From:</code>’ field, that is by the address of the sender. If the <var>showname</var> variable is set, the sender's real name (if any) is used.</dd> 
<dt><var>size</var></dt> 
<dd>Sort the messages by their size.</dd> 
<dt>spam</dt> 
<dd>[Option] Sort the message by their spam score, as has been classified by <code>spamrate</code>.</dd> 
<dt><var>status</var></dt> 
<dd>Sort the messages by their message status.</dd> 
<dt><var>subject</var></dt> 
<dd>Sort the messages by their subject.</dd> 
<dt><var>thread</var></dt> 
<dd>Create a threaded display.</dd> 
<dt><var>to</var></dt> 
<dd>Sort messages by the value of their ‘<code>To:</code>’ field, that is by the address of the recipient. If the <var>showname</var> variable is set, the recipient's real name (if any) is used.</dd> </dl> </dd> 
<dt><code>source</code></dt> 
<dd>[Only new quoting rules] (so) The source command reads commands from the given file. Filename transformations will be applied. If the given expanded argument ends with a vertical bar ‘<code>|</code>’ then the argument will instead be interpreted as a shell command and S-nail will read the output generated by it. Dependent on the settings of <var>posix</var> and <var>errexit</var>, and also dependent on whether the command modifier <code>ignerr</code> had been used, encountering errors will stop sourcing of the given input. [v15 behaviour may differ] Note that <code>source</code> cannot be used from within macros that execute as <var>folder-hook</var>s or <code>account</code>s, i.e., it can only be called from macros that were <code>call</code>ed.</dd> 
<dt><code>source_if</code></dt> 
<dd>[Only new quoting rules] The difference to <code>source</code> (beside not supporting pipe syntax aka shell command input) is that this command will not generate an error nor warn if the given file argument cannot be opened successfully.</dd> 
<dt><code>spamclear</code></dt> 
<dd>[Option] Takes a list of messages and clears their ‘<code>is-spam</code>’ flag.</dd> 
<dt><code>spamforget</code></dt> 
<dd>[Option] Takes a list of messages and causes the <var>spam-interface</var> to forget it has ever used them to train its Bayesian filter. Unless otherwise noted the ‘<code>is-spam</code>’ flag of the message is inspected to chose whether a message shall be forgotten to be “ham” or “spam”.</dd> 
<dt><code>spamham</code></dt> 
<dd>[Option] Takes a list of messages and informs the Bayesian filter of the <var>spam-interface</var> that they are “ham”. This also clears the ‘<code>is-spam</code>’ flag of the messages in question.</dd> 
<dt><code>spamrate</code></dt> 
<dd>[Option] Takes a list of messages and rates them using the configured <var>spam-interface</var>, without modifying the messages, but setting their ‘<code>is-spam</code>’ flag as appropriate; because the spam rating headers are lost the rate will be forgotten once the mailbox is left. Refer to the manual section Handling spam for the complete picture of spam handling in S-nail.</dd> 
<dt><code>spamset</code></dt> 
<dd>[Option] Takes a list of messages and sets their ‘<code>is-spam</code>’ flag.</dd> 
<dt><code>spamspam</code></dt> 
<dd>[Option] Takes a list of messages and informs the Bayesian filter of the <var>spam-interface</var> that they are “spam”. This also sets the ‘<code>is-spam</code>’ flag of the messages in question.</dd> 
<dt><code>thread</code></dt> 
<dd>[Obsolete] The same as ‘<code>sort thread</code>’ (consider using a ‘<code>commandalias</code>’ as necessary).</dd> 
<dt><code>tls</code></dt> 
<dd>[Only new quoting rules] TLS information and management command multiplexer to aid in Encrypted network communication, mostly available only if the term ‘<code>,+sockets,</code>’ is included in <var>features</var>. Commands support <code>vput</code> if so documented (see Command modifiers). The result that is shown in case of errors is always the empty string, errors can be identified via the error number <var>!</var>. For example, string length overflows are caught and set <var>!</var> to <var>^ERR</var>-OVERFLOW. The TLS configuration is honoured, especially <var>tls-verify</var>. <pre>? vput tls result fingerprint pop3s://ex.am.ple
? echo $?/$!/$^ERRNAME: $result</pre> <dl> 
<dt><code>certchain</code></dt> 
<dd>Show the complete verified peer certificate chain. Includes informational fields in conjunction with <var>verbose</var>.</dd> 
<dt><code>certificate</code></dt> 
<dd>Show only the peer certificate, without any signers. Includes informational fields in conjunction with <var>verbose</var>.</dd> 
<dt><code>fingerprint</code></dt> 
<dd>Show the <var>tls-fingerprint-digest</var>ed fingerprint of the certificate of the given HOST (‘<code>server:port</code>’, where the port defaults to the HTTPS port, 443). <var>tls-fingerprint</var> is actively ignored for the runtime of this command.</dd> </dl> </dd> 
<dt><code>Top</code></dt> 
<dd>Like <code>top</code> but always uses the <code>headerpick</code> ‘<code>type</code>’ slot for white- and blacklisting header fields.</dd> 
<dt><code>top</code></dt> 
<dd>(to) Takes a message list and types out the first <var>toplines</var> lines of each message on the user's terminal. Unless a special selection has been established for the ‘<code>top</code>’ slot of the <code>headerpick</code> command, the only header fields that are displayed are ‘<code>From:</code>’, ‘<code>To:</code>’, ‘<code>Cc:</code>’, and ‘<code>Subject:</code>’. <code>Top</code> will always use the ‘<code>type</code>’ <code>headerpick</code> selection instead. It is possible to apply compression to what is displayed by setting <var>topsqueeze</var>. Messages are decrypted and converted to the terminal character set if necessary.</dd> 
<dt><code>touch</code></dt> 
<dd>(tou) Takes a message list and marks the messages for saving in the secondary mailbox <code>MBOX</code>. S-nail deviates from the POSIX standard with this command, as a following <code>next</code> command will display the following message instead of the current one.</dd> 
<dt><code>Type</code></dt> 
<dd>(T) Like <code>type</code> but also displays header fields which would not pass the <code>headerpick</code> selection, and all visualizable parts of MIME ‘<code>multipart/alternative</code>’ messages.</dd> 
<dt><code>type</code></dt> 
<dd>(t) Takes a message list and types out each message on the user's terminal. The display of message headers is selectable via <code>headerpick</code>. For MIME multipart messages, all parts with a content type of ‘<code>text</code>’, all parts which have a registered MIME type handler (see HTML mail and MIME attachments) which produces plain text output, and all ‘<code>message</code>’ parts are shown, others are hidden except for their headers. Messages are decrypted and converted to the terminal character set if necessary. The command <code>mimeview</code> can be used to display parts which are not displayable as plain text.</dd> 
<dt><code>unaccount</code></dt> 
<dd>See <code>account</code>.</dd> 
<dt><code>unalias</code></dt> 
<dd>(una) See <code>alias</code>.</dd> 
<dt><code>unanswered</code></dt> 
<dd>See <code>answered</code>.</dd> 
<dt><code>unbind</code></dt> 
<dd>See <code>bind</code>.</dd> 
<dt><code>uncollapse</code></dt> 
<dd>See <code>collapse</code>.</dd> 
<dt><code>uncolour</code></dt> 
<dd>See <code>colour</code>.</dd> 
<dt><code>undefine</code></dt> 
<dd>See <code>define</code>.</dd> 
<dt><code>undelete</code></dt> 
<dd>See <code>delete</code>.</dd> 
<dt><code>undraft</code></dt> 
<dd>See <code>draft</code>.</dd> 
<dt><code>unflag</code></dt> 
<dd>See <code>flag</code>.</dd> 
<dt><code>unfwdignore</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unfwdretain</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unignore</code></dt> 
<dd>Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unmimetype</code></dt> 
<dd>See <code>mimetype</code>.</dd> 
<dt><code>unmlist</code></dt> 
<dd>See <code>mlist</code>.</dd> 
<dt><code>unmlsubscribe</code></dt> 
<dd>See <code>mlsubscribe</code>.</dd> 
<dt><code>Unread</code></dt> 
<dd>Same as <code>unread</code>.</dd> 
<dt><code>unread</code></dt> 
<dd>Takes a message list and marks each message as not having been read.</dd> 
<dt><code>unretain</code></dt> 
<dd>Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unsaveignore</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unsaveretain</code></dt> 
<dd>[Obsolete] Superseded by the multiplexer <code>headerpick</code>.</dd> 
<dt><code>unset</code></dt> 
<dd>[Only new quoting rules] (uns) See <code>set</code>.</dd> 
<dt><code>unshortcut</code></dt> 
<dd>See <code>shortcut</code>.</dd> 
<dt><code>unsort</code></dt> 
<dd>See <code>short</code>.</dd> 
<dt><code>unthread</code></dt> 
<dd>[Obsolete] Same as <code>unsort</code>.</dd> 
<dt><code>urlcodec</code></dt> 
<dd>Perform URL percent codec operations on the raw-data argument, rather according to RFC 3986. The first argument specifies the operation: <var>e[ncode]</var> or <var>d[ecode]</var> perform plain URL percent en- and decoding, respectively. <var>p[ath]enc[ode]</var> and <var>p[ath]dec[ode]</var> perform a slightly modified operation which should be better for pathnames: it does not allow a tilde ‘<code>~</code>’, and will neither accept hyphen-minus ‘<code>-</code>’ nor dot ‘<code></code>’. as an initial character. The remains of the line form the URL data which is to be converted. This is a character set agnostic operation, and it may thus decode bytes which are invalid in the current <var>ttycharset</var>. <p>Supports <code>vput</code> (see Command modifiers), and manages the error number <var>!</var>. If the coding operation fails the error number <var>!</var> is set to <var>^ERR</var>-CANCELED, and the unmodified input is used as the result; the error number may change again due to output or result storage errors. [v15 behaviour may differ] This command does not know about URLs beside what is documented. (<code>vexpr</code> offers a <code>makeprint</code> subcommand, shall the URL be displayed.)</p> </dd> 
<dt><code>varshow</code></dt> 
<dd>[Only new quoting rules] This command produces the same output as the listing mode of <code>set</code>, including <var>verbose</var>ity adjustments, but only for the given variables.</dd> 
<dt><code>verify</code></dt> 
<dd>[Option] Takes a message list and verifies each message. If a message is not a S/MIME signed message, verification will fail for it. The verification process checks if the message was signed using a valid certificate, if the message sender's email address matches one of those contained within the certificate, and if the message content has been altered.</dd> 
<dt><code>version</code></dt> 
<dd>Shows the <var>version</var> and <var>features</var> of S-nail, optionally in a more <var>verbose</var> form which also includes the build and running system environment. This command supports <code>vput</code> (see Command modifiers).</dd> 
<dt><code>vexpr</code></dt> 
<dd>[Only new quoting rules] A multiplexer command which offers signed 64-bit numeric calculations, as well as other, mostly string-based operations. C-style byte string operations are available via <code>csop</code>. The first argument defines the number, type, and meaning of the remaining arguments. An empty number argument is treated as 0. Supports <code>vput</code> (see Command modifiers). The result shown in case of errors is ‘<code>-1</code>’ for usage errors and numeric operations, the empty string otherwise; “soft” errors, like when a search operation failed, will also set the <var>!</var> error number to <var>^ERR</var>-NODATA. Except when otherwise noted numeric arguments are parsed as signed 64-bit numbers, and errors will be reported in the error number <var>!</var> as the numeric error <var>^ERR</var>-RANGE. <p>Numeric operations work on one or two signed 64-bit integers. Numbers prefixed with ‘<code>0x</code>’ or ‘<code>0X</code>’ are interpreted as hexadecimal (base 16) numbers, whereas ‘<code>0</code>’ indicates octal (base 8), and ‘<code>0b</code>’ as well as ‘<code>0B</code>’ denote binary (base 2) numbers. It is possible to use any base in between 2 and 36, inclusive, with the ‘<code>BASE#number</code>’ notation, where the base is given as an unsigned decimal number, so ‘<code>16#AFFE</code>’ is a different way of specifying a hexadecimal number. Unsigned interpretation of a number can be enforced by prefixing an ‘<code>u</code>’ (case-insensitively), as in ‘<code>u-110</code>’; this is not necessary for power-of-two bases (2, 4, 8, 16 and 32), which will be interpreted as unsigned by default, but it still makes a difference regarding overflow detection and overflow constant. It is possible to enforce signed interpretation by (instead) prefixing a ‘<code>s</code>’ (case-insensitively). The number sign notation uses a permissive parse mode and as such supports complicated conditions out of the box:</p> <pre>? wysh set ifs=:;read i;unset ifs;echo $i;vexpr pb 2 10#$i
   -009
&lt;   -009&gt;
0b1001</pre> <p>One integer is expected by assignment (equals sign ‘<code>=</code>’), which does nothing but parsing the argument, thus detecting validity and possible overflow conditions, unary not (tilde ‘<code>~</code>’), which creates the bitwise complement, and unary plus and minus. Two integers are used by addition (plus sign ‘<code>+</code>’), subtraction (hyphen-minus ‘<code>-</code>’), multiplication (asterisk ‘<code>*</code>’), division (solidus ‘<code>/</code>’) and modulo (percent sign ‘<code>%</code>’), as well as for the bitwise operators logical or (vertical bar ‘<code>|</code>’, to be quoted) , bitwise and (ampersand ‘<code>&amp;</code>’, to be quoted) , bitwise xor (circumflex ‘<code>^</code>’), the bitwise signed left- and right shifts (‘<code>&lt;&lt;</code>’, ‘<code>&gt;&gt;</code>’), as well as for the unsigned right shift ‘<code>&gt;&gt;&gt;</code>’.</p> <p>Another numeric operation is <code>pbase</code>, which takes a number base in between 2 and 36, inclusive, and will act on the second number given just the same as what equals sign ‘<code>=</code>’ does, but the number result will be formatted in the base given, as a signed 64-bit number unless unsigned interpretation of the input number had been forced (with an u prefix).</p> <p>Numeric operations support a saturated mode via the question mark ‘<code>?</code>’ modifier suffix; the keyword ‘<code>saturated</code>’ is optional, ‘<code>+?</code>’, ‘<code>+?satu</code>’, and ‘<code>+?saturated</code>’ are therefore identical. In saturated mode overflow errors and division and modulo by zero are no longer reported via the exit status, but the result will linger at the minimum or maximum possible value, instead of overflowing (or trapping). This is true also for the argument parse step. For the bitwise shifts, the saturated maximum is 63. Any caught overflow will be reported via the error number <var>!</var> as <var>^ERR</var>-OVERFLOW.</p> <pre>? vput vexpr res -? +1 -9223372036854775808
? echo $?/$!/$^ERRNAME:$res
0/75/OVERFLOW:-9223372036854775808</pre> <p>Character set agnostic string functions have no notion of locale settings and character sets.</p> <dl> 
<dt><code>date-utc</code></dt> 
<dd>Outputs the current date and time in UTC (Coordinated Universal Time) with values named such that ‘<code>vput vexpr x date-utc; eval wysh set $x</code>’ creates accessible variables.</dd> 
<dt><code>date-stamp-utc</code></dt> 
<dd>Outputs a RFC 3339 internet date/time format of UTC.</dd> 
<dt><code>epoch</code></dt> 
<dd>The seconds and nanoseconds since the Unix epoch (1970-01-01T00:00:00) named ‘<code>epoch_sec</code>’ and ‘<code>epoch_nsec</code>’ such that ‘<code>vput vexpr x epoch; eval wysh set $x</code>’ creates accessible variables.</dd> 
<dt><code>file-expand</code></dt> 
<dd>Performs the usual Filename transformations on its argument.</dd> 
<dt><code>file-stat</code>, <code>file-lstat</code></dt> 
<dd>Perform the usual Filename transformations on the argument, then call <a href="/docs/linux/man/2-stat/">stat</a>(2) and <a href="/docs/linux/man/2-lstat/">lstat</a>(2), respectively, and output values such that ‘<code>vput vexpr x file-stat FILE; eval wysh set $x</code>’ creates accessible variables. The variable ‘<code>st_type</code>’ uses solidus ‘<code>/</code>’ to denote directories, commercial at ‘<code>@</code>’ for links, number sign ‘<code>#</code>’ for block devices, percent sign ‘<code>%</code>’ for for character devices, vertical bar ‘<code>|</code>’ for FIFOs, equal sign ‘<code>=</code>’ for sockets, and the period ‘<code>.</code>’ for the rest.</dd> 
<dt><code>random</code></dt> 
<dd>Generates a random string of the given length, or of <code>PATH_MAX</code> bytes (a constant from /usr/include) if the value 0 is given; the random string will be base64url encoded according to RFC 4648, and thus be usable as a (portable) filename.</dd> </dl> <p>String operations work, sufficient support provided, according to the active user's locale encoding and character set (see Character sets). Where the question mark ‘<code>?</code>’ modifier suffix is supported, a case-insensitive operation mode is available; the keyword ‘<code>case</code>’ is optional, ‘<code>regex?</code>’ and ‘<code>regex?case</code>’ are therefore identical.</p> <dl> 
<dt><code>makeprint</code></dt> 
<dd>(One-way) Converts the argument to something safely printable on the terminal.</dd> 
<dt><code>regex</code></dt> 
<dd>[Option] A string operation that will try to match the first argument with the regular expression given as the second argument. ‘<code>?</code>’ modifier suffix is supported. If the optional third argument has been given then instead of showing the match offset a replacement operation is performed: the third argument is treated as if specified within dollar-single-quote (see Shell-style argument quoting), and any occurrence of a positional parameter, for example <var>0</var>, <var>1</var> etc. is replaced with the according match group of the regular expression: <pre>? vput vexpr res regex bananarama \
    (.*)NanA(.*) '\${1}au\$2'
? echo $?/$!/$^ERRNAME:$res:
1/61/NODATA::
? vput vexpr res regex?case bananarama \
    (.*)NanA(.*) '\${1}uauf\$2'
? echo $?/$!/$^ERRNAME:$res:
0/0/NONE:bauauframa:</pre> </dd> </dl> </dd> 
<dt><code>vpospar</code></dt> 
<dd>[Only new quoting rules] Manage the positional parameter stack (see <var>1</var>, <var>#</var>, <var>*</var>, <var>@</var> as well as <code>shift</code>). If the first argument is ‘<code>clear</code>’, then the positional parameter stack of the current context, or the global one, if there is none, is cleared. If it is ‘<code>set</code>’, then the remaining arguments will be used to (re)create the stack, if the parameter stack size limit is excessed an <var>^ERR</var>-OVERFLOW error will occur. <p>If the first argument is ‘<code>quote</code>’, a round-trip capable representation of the stack contents is created, with each quoted parameter separated from each other with the first character of <var>ifs</var>, and followed by the first character of <var>if-ws</var>, if that is not empty and not identical to the first. If that results in no separation at all a <code>space</code> character is used. This mode supports <code>vput</code> (see Command modifiers). I.e., the subcommands ‘<code>set</code>’ and ‘<code>quote</code>’ can be used (in conjunction with <code>eval</code>) to (re)create an argument stack from and to a single variable losslessly.</p> <pre>? vpospar set hey, &quot;'you    &quot;, world!
? echo $#: &lt;${1}&gt;&lt;${2}&gt;&lt;${3}&gt;
? vput vpospar x quote
? vpospar clear
? echo $#: &lt;${1}&gt;&lt;${2}&gt;&lt;${3}&gt;
? eval vpospar set ${x}
? echo $#: &lt;${1}&gt;&lt;${2}&gt;&lt;${3}&gt;</pre> </dd> 
<dt><code>visual</code></dt> 
<dd>(v) Takes a message list and invokes the <code>VISUAL</code> display editor on each message. Modified contents are discarded unless the <var>writebackedited</var> variable is set, and are not used unless the mailbox can be written to and the editor returns a successful exit status. <code>edit</code> can be used instead for a less display oriented editor.</dd> 
<dt><code>write</code></dt> 
<dd>(w) For conventional messages the body without all headers is written. The original message is never marked for deletion in the originating mail folder. The output is decrypted and converted to its native format as necessary. If the output file exists, the text is appended. If a message is in MIME multipart format its first part is written to the specified file as for conventional messages, handling of the remains depends on the execution mode. No special handling of compressed files is performed. <p>In interactive mode the user is consecutively asked for the filenames of the processed parts. For convenience saving of each part may be skipped by giving an empty value, the same result as writing it to /dev/null. Shell piping the part content by specifying a leading vertical bar ‘<code>|</code>’ character for the filename is supported. Other user input undergoes the usual Filename transformations, including shell pathname wildcard pattern expansions (<a href="/docs/linux/man/7-glob/">glob</a>(7)) and shell variable expansion for the message as such, not the individual parts, and contents of the destination file are overwritten if the file previously existed. Character set conversion to <var>ttycharset</var> is performed when saving text data.</p> <p>[v15 behaviour may differ] In non-interactive mode any part which does not specify a filename is ignored, and suspicious parts of filenames of the remaining parts are URL percent encoded (as via <code>urlcodec</code>) to prevent injection of malicious character sequences, resulting in a filename that will be written into the current directory. Existing files will not be overwritten, instead the part number or a dot are appended after a number sign ‘<code>#</code>’ to the name until file creation succeeds (or fails due to other reasons).</p> </dd> 
<dt><code>xcall</code></dt> 
<dd>[Only new quoting rules] The sole difference to <code>call</code> is that the new macro is executed in place of the current one, which will not regain control: all resources of the current macro will be released first. This implies that any setting covered by <code>localopts</code> will be forgotten and covered variables will become cleaned up. If this command is not used from within a <code>call</code>ed macro it will silently be (a more expensive variant of) <code>call</code>.</dd> 
<dt><code>xit</code></dt> 
<dd>(x) A synonym for <code>exit</code>.</dd> 
<dt><code>z</code></dt> 
<dd>[Only new quoting rules] S-nail presents message headers in <var>screen</var>fuls as described under the <code>headers</code> command. Without arguments this command scrolls to the next window of messages, likewise if the argument is ‘<code>+</code>’. An argument of ‘<code>-</code>’ scrolls to the last, ‘<code>^</code>’ scrolls to the first, and ‘<code>$</code>’ to the last <var>screen</var> of messages. A number argument prefixed by ‘<code>+</code>’ or ‘<code>-</code>’ indicates that the window is calculated in relation to the current position, and a number without a prefix specifies an absolute position.</dd> 
<dt><code>Z</code></dt> 
<dd>[Only new quoting rules] Similar to <code>z</code>, but scrolls to the next or previous window that contains at least one ‘<code>new</code>’ or <code>flag</code>ged message.</dd>
</dl> <h2>COMMAND ESCAPES</h2>
<p>Command escapes are available in Compose mode during interactive usage, when explicitly requested via <code>-~</code>, and in batch mode (<code>-#</code>). They perform special functions, like editing headers of the message being composed, calling normal COMMANDS, yielding a shell, etc. Command escapes are only recognized at the beginning of lines, and consist of an escape followed by a command character. The default <var>escape</var> character is the tilde ‘<code>~</code>’.</p>
<p>Unless otherwise documented command escapes ensure proper updates of the error number <var>!</var> and the exit status <var>?</var>. The variable <var>errexit</var> controls whether a failed operation errors out message compose mode and causes program exit. Escapes may be prefixed by none to multiple single character command modifiers, interspersed whitespace is ignored:</p>
<ul> <li>An effect equivalent to the command modifier <code>ignerr</code> can be achieved with hyphen-minus ‘<code>-</code>’, overriding <var>errexit</var>.</li> <li>The modifier dollar ‘<code>$</code>’ <code>eval</code>uates the remains of the line; also see Shell-style argument quoting. [v15 behaviour may differ] For now the entire input line is evaluated as a whole; to avoid that control operators like semicolon <code>;</code> are interpreted unintentionally, they must be quoted.</li>
</ul>
<p>Addition of the command line to the [Option]al history can be prevented by placing whitespace directly after <var>escape</var>. The [Option]al key <code>bind</code>ings support a compose mode specific context. The following command escapes are supported:</p>
<dl> 
<dt><code>~~</code> <var>string</var></dt> 
<dd>Insert the string of text in the message prefaced by a single ‘<code>~</code>’. (If the escape character has been changed, that character must be doubled instead.)</dd> 
<dt><code>~!</code> <var>command</var></dt> 
<dd>Execute the indicated shell <var>command</var> which follows, replacing unescaped exclamation marks with the previously executed command if the internal variable <var>bang</var> is set, then return to the message.</dd> 
<dt><code>~.</code></dt> 
<dd>End compose mode and send the message. The hooks <var>on-compose-splice-shell</var> and <var>on-compose-splice</var>, in order, will be called when set, after which, in interactive mode <var>askatend</var> (leading to <var>askcc</var>, <var>askbcc</var>) and <var>askattach</var> will be checked as well as <var>asksend</var>, after which a set <var>on-compose-leave</var> hook will be called, <var>autocc</var> and <var>autobcc</var> will be joined in if set, finally a given <var>message-inject-tail</var> will be incorporated, after which the compose mode is left.</dd> 
<dt><code>~:</code> <var>S-nail-command</var> or <code>~_</code> <var>S-nail-command</var></dt> 
<dd>Can be used to execute COMMANDS (which are allowed in compose mode).</dd> 
<dt><code>~&lt;</code> <var>filename</var></dt> 
<dd>Identical to <code>~r</code>.</dd> 
<dt><code>~&lt;!</code> <var>command</var></dt> 
<dd><var>command</var> is executed using the shell. Its standard output is inserted into the message.</dd> 
<dt><code>~?</code></dt> 
<dd>[Option] Write a summary of command escapes.</dd> 
<dt><code>~@</code> [<var>filename...</var>]</dt> 
<dd>Append or edit the list of attachments. Does not manage the error number <var>!</var> and the exit status <var>?</var> (please use <code>~^</code> if error handling is necessary). The append mode expects a list of <var>filename</var> arguments as shell tokens (see Shell-style argument quoting; token-separating commas are ignored, too), to be interpreted as documented for the command line option <code>-a</code>, with the message number exception as below. <p>Without <var>filename</var> arguments the attachment list is edited, entry by entry; if a filename is left empty, that attachment is deleted from the list; once the end of the list is reached either new attachments may be entered or the session can be quit by committing an empty “new” attachment. In non-interactive mode or in batch mode (<code>-#</code>) the list of attachments is effectively not edited but instead recreated; again, an empty input ends list creation.</p> <p>For all modes, if a given filename solely consists of the number sign ‘<code>#</code>’ followed by either a valid message number of the currently active mailbox, or by a period ‘<code>.</code>’, referring to the current message of the active mailbox, the so-called “dot”, then the given message is attached as a ‘<code>message/rfc822</code>’ MIME message part. The number sign must be quoted to avoid misinterpretation as a shell comment character.</p> </dd> 
<dt><code>~|</code> <var>command</var></dt> 
<dd>Pipe the message text through the specified filter command. If the command gives no output or terminates abnormally, retain the original text of the message. The command <a href="/docs/linux/man/1-fmt/">fmt</a>(1) is often used as a rejustifying filter. <p>If the first character of the command is a vertical bar, then the entire message including header fields is subject to the filter command, so ‘<code>~|| echo Fcc: /tmp/test; cat</code>’ will prepend a file-carbon-copy message header. Also see <code>~e</code>, <code>~v</code>.</p> </dd> 
<dt><code>~^</code> <var>cmd</var> [<var>subcmd</var> [<var>arg3</var> [<var>arg4</var>]]]</dt> 
<dd>Inspect and modify the message using the semantics of <code>digmsg</code>, therefore arguments are evaluated according to Shell-style argument quoting. Error number <var>!</var> and exit status <var>?</var> are not managed: errors are handled via the protocol, and hard errors like I/O failures cannot be handled. <p>The protocol consists of command lines followed by (a) response line(s). The first field of the response line represents a status code which specifies whether a command was successful or not, whether result data is to be expected, and if, the format of the result data. Response data will be shell quoted as necessary for consumption by <code>readsh</code>, or <code>eval</code> and <code>vpospar</code>, to name a few. Error status code lines may optionally contain additional context:</p>  <dl> 
<dt>‘<code>210</code>’</dt> 
<dd>Status ok; the remains of the line are the result.</dd> 
<dt>‘<code>211</code>’</dt> 
<dd>Status ok; the rest of the line is optionally used for more status. What follows are lines of result addresses, terminated by an empty line. All the input, including the empty line, must be consumed before further commands can be issued. Address lines consist of two token, first the plain network address, e.g., ‘<code>bob@exam.ple</code>’, followed by the (quoted) full address as known: ‘<code>'(Lovely) Bob &lt;bob@exam.ple&gt;'</code>’. Non-network addresses use the first field to indicate the type (hyphen-minus ‘<code>-</code>’ for files, vertical bar ‘<code>|</code>’ for pipes, and number sign ‘<code>#</code>’ for names which will undergo <code>alias</code> processing) instead, the actual value will be in the second field.</dd> 
<dt>‘<code>212</code>’</dt> 
<dd>Status ok; the rest of the line is optionally used for more status. What follows are lines of furtherly unspecified (quoted) string content, terminated by an empty line. All the input, including the empty line, must be consumed before further commands can be issued.</dd> 
<dt>‘<code>500</code>’</dt> 
<dd>Syntax error; invalid command.</dd> 
<dt>‘<code>501</code>’</dt> 
<dd>Syntax error or otherwise invalid parameters or arguments.</dd> 
<dt>‘<code>505</code>’</dt> 
<dd>Error: an argument fails verification. For example an invalid address has been specified (also see <var>expandaddr</var>), or an attempt was made to modify anything in S-nail's own namespace, or a modifying subcommand has been used on a read-only message.</dd> 
<dt>‘<code>506</code>’</dt> 
<dd>Error: an otherwise valid argument is rendered invalid due to context. For example, a second address is added to a header which may consist of a single address only.</dd> </dl> <p>If a command indicates failure then the message will have remained unmodified. Most commands can fail with ‘<code>500</code>’ if required arguments are missing, or excessive arguments have been given (false command usage). ([v15 behaviour may differ] The latter does not yet occur regularly, because as stated in Shell-style argument quoting our argument parser is not yet smart enough to work on subcommand base; for example one might get excess argument error for a three argument subcommand that receives four arguments, but not for a four argument subcommand which receives six arguments: here excess will be joined.) The following (case-insensitive) commands are supported:</p> <dl> 
<dt><code>attachment</code></dt> 
<dd>This command allows listing, removal and addition of message attachments. The second argument specifies the subcommand to apply, one of: <dl> 
<dt><code>attribute</code></dt> 
<dd>This uses the same search mechanism as described for <code>remove</code> and prints any known attributes of the first found attachment via ‘<code>212</code>’ upon success or ‘<code>501</code>’ if no such attachment can be found. The attributes are written as lines with a keyword and a value token.</dd> 
<dt><code>attribute-at</code></dt> 
<dd>This uses the same search mechanism as described for <code>remove-at</code> and is otherwise identical to <code>attribute</code>.</dd> 
<dt><code>attribute-set</code></dt> 
<dd>This uses the same search mechanism as described for <code>remove</code>, and will set the attribute given as the fourth to the value given as the fifth token argument. If the value is an empty token, then the given attribute is removed, or reset to a default value if existence of the attribute is crucial. <p>It returns via ‘<code>210</code>’ upon success, with the index of the found attachment following, ‘<code>505</code>’ for message attachments or if the given keyword is invalid, and ‘<code>501</code>’ if no such attachment can be found. The following keywords may be used (case-insensitively):</p>  <dl> 
<dt>‘<code>filename</code>’</dt> 
<dd>Sets the filename of the MIME part, i.e., the name that is used for display and when (suggesting a name for) saving (purposes).</dd> 
<dt>‘<code>content-description</code>’</dt> 
<dd>Associate some descriptive information to the attachment's content, used in favour of the plain filename by some MUAs.</dd> 
<dt>‘<code>content-id</code>’</dt> 
<dd>May be used for uniquely identifying MIME entities in several contexts; this expects a special reference address format as defined in RFC 2045 and generates a ‘<code>505</code>’ upon address content verification failure.</dd> 
<dt>‘<code>content-type</code>’</dt> 
<dd>Defines the media type/subtype of the part, which is managed automatically, but can be overwritten.</dd> 
<dt>‘<code>content-disposition</code>’</dt> 
<dd>Automatically set to the string ‘<code>attachment</code>’.</dd> </dl> </dd> 
<dt><code>attribute-set-at</code></dt> 
<dd>This uses the same search mechanism as described for <code>remove-at</code> and is otherwise identical to <code>attribute-set</code>.</dd> 
<dt><code>insert</code></dt> 
<dd>Adds the attachment given as the third argument, specified exactly as documented for the command line option <code>-a</code>, and supporting the message number extension as documented for <code>~@</code>. This reports ‘<code>210</code>’ upon success, with the index of the new attachment following, ‘<code>505</code>’ if the given file cannot be opened, ‘<code>506</code>’ if an on-the-fly performed character set conversion fails, otherwise ‘<code>501</code>’ is reported; this is also reported if character set conversion is requested but not available.</dd> 
<dt><code>list</code></dt> 
<dd>List all attachments via ‘<code>212</code>’, or report ‘<code>501</code>’ if no attachments exist. This command is the default command of <code>attachment</code> if no second argument has been given.</dd> 
<dt><code>remove</code></dt> 
<dd>This will remove the attachment given as the third argument, and report ‘<code>210</code>’ upon success or ‘<code>501</code>’ if no such attachment can be found. If there exists any path component in the given argument, then an exact match of the path which has been used to create the attachment is used directly, but if only the basename of that path matches then all attachments are traversed to find an exact match first, and the removal occurs afterwards; if multiple basenames match, a ‘<code>506</code>’ error occurs. Message attachments are treated as absolute pathnames. <p>If no path component exists in the given argument, then all attachments will be searched for ‘<code>filename=</code>’ parameter matches as well as for matches of the basename of the path which has been used when the attachment has been created; multiple matches result in a ‘<code>506</code>’.</p> </dd> 
<dt><code>remove-at</code></dt> 
<dd>This will interpret the third argument as a number and remove the attachment at that list position (counting from one!), reporting ‘<code>210</code>’ upon success or ‘<code>505</code>’ if the argument is not a number or ‘<code>501</code>’ if no such attachment exists.</dd> </dl> </dd> 
<dt><code>header</code></dt> 
<dd>This command allows listing, inspection, and editing of message headers. Header name case is not normalized, so that case-insensitive comparison should be used when matching names. The second argument specifies the subcommand to apply, one of: <dl> 
<dt><code>insert</code></dt> 
<dd>Create a new or an additional instance of the header given in the third argument, with the header body content as given in the fourth token. It may return ‘<code>501</code>’ if the third argument specifies a free-form header field name that is invalid, or if body content extraction fails to succeed, ‘<code>505</code>’ if any extracted address does not pass syntax and/or security checks or on S-nail namespace violations, and ‘<code>506</code>’ to indicate prevention of excessing a single-instance header — note that ‘<code>Subject:</code>’ can be appended to (a space separator will be added automatically first). ‘<code>To:</code>’, ‘<code>Cc:</code>’ and ‘<code>Bcc:</code>’ support the ‘<code>?single</code>’ modifier to enforce treatment as a single addressee, for example ‘<code>header insert To?single: 'exa, &lt;m@ple&gt;'</code>’; the word ‘<code>single</code>’ is optional. <p>‘<code>210</code>’ is returned upon success, followed by the name of the header and the list position of the newly inserted instance. The list position is always 1 for single-instance header fields. All free-form header fields are managed in a single list; also see <var>customhdr</var>.</p> </dd> 
<dt><code>list</code></dt> 
<dd>Without a third argument a list of all yet existing headers is given via ‘<code>210</code>’; this command is the default command of <code>header</code> if no second argument has been given. A third argument restricts output to the given header only, which may fail with ‘<code>501</code>’ if no such field is defined.</dd> 
<dt><code>remove</code></dt> 
<dd>This will remove all instances of the header given as the third argument, reporting ‘<code>210</code>’ upon success, ‘<code>501</code>’ if no such header can be found, and ‘<code>505</code>’ on S-nail namespace violations.</dd> 
<dt><code>remove-at</code></dt> 
<dd>This will remove from the header given as the third argument the instance at the list position (counting from one!) given with the fourth argument, reporting ‘<code>210</code>’ upon success or ‘<code>505</code>’ if the list position argument is not a number or on S-nail namespace violations, and ‘<code>501</code>’ if no such header instance exists.</dd> 
<dt><code>show</code></dt> 
<dd>Shows the content of the header given as the third argument. Dependent on the header type this may respond with ‘<code>211</code>’ or ‘<code>212</code>’; any failure results in ‘<code>501</code>’.</dd> </dl> <p>In compose-mode read-only access to optional pseudo headers in the S-nail private namespace is available:</p>  <dl> 
<dt>‘<code>Mailx-Command:</code>’</dt> 
<dd>The name of the command that generates the message, one of ‘<code>forward</code>’, ‘<code>Lreply</code>’, ‘<code>mail</code>’, ‘<code>Reply</code>’, ‘<code>reply</code>’, ‘<code>resend</code>’. This pseudo header always exists (in compose-mode).</dd> 
<dt>‘<code>Mailx-Raw-To:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Raw-Cc:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Raw-Bcc:</code>’</dt> 
<dd>Represent the frozen initial state of these headers before any transformation (<code>alias</code>, <code>alternates</code>, <var>recipients-in-cc</var> etc.) took place.</dd> 
<dt>‘<code>Mailx-Orig-Sender:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Orig-From:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Orig-To:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Orig-Cc:</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Mailx-Orig-Bcc:</code>’</dt> 
<dd>The values of said headers of the original message which has been addressed by any of <code>reply</code>, <code>forward</code>, <code>resend</code>. The sender field is special as it is filled in with the sole sender according to RFC 5322 rules, it may thus be equal to the from field.</dd> </dl> </dd> 
<dt><code>help</code>, <code>?</code></dt> 
<dd>Show an abstract of the above commands via ‘<code>211</code>’.</dd> 
<dt><code>version</code></dt> 
<dd>This command will print the protocol version via ‘<code>210</code>’.</dd> </dl> </dd> 
<dt><code>~A</code></dt> 
<dd>The same as ‘<code><code>~i</code> <var>Sign</var></code>’.</dd> 
<dt><code>~a</code></dt> 
<dd>The same as ‘<code><code>~i</code> <var>sign</var></code>’.</dd> 
<dt><code>~b</code> <var>name ...</var></dt> 
<dd>Add the given names to the list of blind carbon copy recipients.</dd> 
<dt><code>~c</code> <var>name ...</var></dt> 
<dd>Add the given names to the list of carbon copy recipients.</dd> 
<dt><code>~d</code></dt> 
<dd>Read the file specified by the <code>DEAD</code> variable into the message.</dd> 
<dt><code>~e</code></dt> 
<dd>Invoke the text <code>EDITOR</code> on the message collected so far, then return to compose mode. <code>~v</code> can be used for a more display oriented editor, and <code>~|</code>| offers a pipe-based editing approach.</dd> 
<dt><code>~F</code> <var>messages</var></dt> 
<dd>Read the named messages into the message being sent, including all message headers and MIME parts, and honouring <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>. If no messages are specified, read in the current message, the “dot”.</dd> 
<dt><code>~f</code> <var>messages</var></dt> 
<dd>Read the named messages into the message being sent. If no messages are specified, read in the current message, the “dot”. Strips down the list of header fields according to the ‘<code>forward</code>’ (with <var>posix</var>: ‘<code>type</code>’) white- and blacklist selection of <code>headerpick</code>, and honours <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>. For MIME multipart messages, only the first displayable part is included.</dd> 
<dt><code>~H</code></dt> 
<dd>In interactive mode, edit the message header fields ‘<code>From:</code>’, ‘<code>Reply-To:</code>’ and ‘<code>Sender:</code>’ by typing each one in turn and allowing the user to edit the field. The default values for these fields originate from the <var>from</var>, <var>reply-to</var> and <var>sender</var> variables. In non-interactive mode this sets <var>^ERR</var>-NOTTY.</dd> 
<dt><code>~h</code></dt> 
<dd>In interactive mode, edit the message header fields ‘<code>To:</code>’, ‘<code>Cc:</code>’, ‘<code>Bcc:</code>’ and ‘<code>Subject:</code>’ by typing each one in turn and allowing the user to edit the field. In non-interactive mode this sets <var>^ERR</var>-NOTTY.</dd> 
<dt><code>~I</code> <var>variable</var></dt> 
<dd>Insert the value of the specified variable into the message. The message remains unaltered if the variable is unset or empty. Any embedded character sequences ‘<code>\t</code>’ horizontal tabulator and ‘<code>\n</code>’ line feed are expanded in <var>posix</var> mode; otherwise the expansion should occur at <code>set</code> time ([v15 behaviour may differ] by using the command modifier <var>wysh</var>).</dd> 
<dt><code>~i</code> <var>variable</var></dt> 
<dd>Like <code>~I</code>, but appends a newline character.</dd> 
<dt><code>~M</code> <var>messages</var></dt> 
<dd>Read the named messages into the message being sent, indented by <var>indentprefix</var>. If no messages are specified, read the current message, the “dot”. Honours <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>.</dd> 
<dt><code>~m</code> <var>messages</var></dt> 
<dd>Read the named messages into the message being sent, indented by <var>indentprefix</var>. If no messages are specified, read the current message, the “dot”. Strips down the list of header fields according to the ‘<code>type</code>’ white- and blacklist selection of <code>headerpick</code>. Honours <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>. For MIME multipart messages, only the first displayable part is included.</dd> 
<dt><code>~p</code></dt> 
<dd>Display the message collected so far, prefaced by the message header fields and followed by the attachment list, if any.</dd> 
<dt><code>~Q</code></dt> 
<dd>Read in the given / current message(s) using the algorithm of <var>quote</var> (except that is implicitly assumed, even if not set), honouring <var>quote-add-cc</var>.</dd> 
<dt><code>~q</code></dt> 
<dd>Abort the message being sent, copying it to the file specified by the <code>DEAD</code> variable if <var>save</var> is set.</dd> 
<dt><code>~R</code> <var>filename</var></dt> 
<dd>Identical to <code>~r</code>, but indent each line that has been read by <var>indentprefix</var>.</dd> 
<dt><code>~r</code> <var>filename</var> [<var>HERE-delimiter</var>]</dt> 
<dd>Read the named file, object to Filename transformations excluding shell globs and variable expansions, into the message; if <var>filename</var> is the hyphen-minus ‘<code>-</code>’ then standard input is used (for pasting, for example). Only in this latter mode <var>HERE-delimiter</var> may be given: if it is data will be read in until the given <var>HERE-delimiter</var> is seen on a line by itself, and encountering EOF is an error; the <var>HERE-delimiter</var> is a required argument in non-interactive mode; if it is single-quote quoted then the pasted content will not be expanded, [v15 behaviour may differ] otherwise a future version of S-nail may perform shell-style expansion on the content.</dd> 
<dt><code>~s</code> <var>string</var></dt> 
<dd>Cause the named string to become the current subject field. Newline (NL) and carriage-return (CR) bytes are invalid and will be normalized to space (SP) characters.</dd> 
<dt><code>~t</code> <var>name ...</var></dt> 
<dd>Add the given name(s) to the direct recipient list.</dd> 
<dt><code>~U</code> <var>messages</var></dt> 
<dd>Read in the given / current message(s) excluding all headers, indented by <var>indentprefix</var>. Honours <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>.</dd> 
<dt><code>~u</code> <var>messages</var></dt> 
<dd>Read in the given / current message(s), excluding all headers. Honours <var>forward-add-cc</var> as well as <var>forward-inject-head</var> and <var>forward-inject-tail</var>.</dd> 
<dt><code>~v</code></dt> 
<dd>Invoke the <code>VISUAL</code> editor on the message collected so far, then return to compose mode. <code>~e</code> can be used for a less display oriented editor, and <code>~|</code>| offers a pipe-based editing approach.</dd> 
<dt><code>~w</code> <var>filename</var></dt> 
<dd>Write the message onto the named file, which is object to the usual Filename transformations. If the file exists, the message is appended to it.</dd> 
<dt><code>~x</code></dt> 
<dd>Same as <code>~q</code>, except that the message is not saved at all.</dd>
</dl> <h2>INTERNAL VARIABLES</h2>
<p>Internal S-nail variables are controlled via the <code>set</code> and <code>unset</code> commands; prefixing a variable name with the string ‘<code>no</code>’ and calling <code>set</code> has the same effect as using <code>unset</code>: ‘<code>unset crt</code>’ and ‘<code>set nocrt</code>’ do the same thing. <code>varshow</code> will give more insight on the given variable(s), and <code>set</code>, when called without arguments, will show a listing of all variables. Both commands support a more <var>verbose</var> listing mode. Some well-known variables will also become inherited from the program ENVIRONMENT implicitly, others can be imported explicitly with the command <code>environ</code> and henceforth share said properties.</p>
<p>Two different kinds of internal variables exist, and both of which can also form chains. There are boolean variables, which can only be in one of the two states “set” and “unset”, and value variables with a(n optional) string value. For the latter proper quoting is necessary upon assignment time, the introduction of the section COMMANDS documents the supported quoting rules.</p> <pre>? wysh set one=val\ 1 two=&quot;val 2&quot; \
    three='val &quot;3&quot;' four=$'val \'4\''; \
    varshow one two three four; \
    unset one two three four</pre> <p>Dependent upon the actual option string values may become interpreted as colour names, command specifications, normal text, etc. They may be treated as numbers, in which case decimal values are expected if so documented, but otherwise any numeric format and base that is valid and understood by the <code>vexpr</code> command may be used, too.</p>
<p>There also exists a special kind of string value, the “boolean string”, which must either be a decimal integer (in which case ‘<code>0</code>’ is false and ‘<code>1</code>’ and any other value is true) or any of the (case-insensitive) strings ‘<code>off</code>’, ‘<code>no</code>’, ‘<code>n</code>’ and ‘<code>false</code>’ for a false boolean and ‘<code>on</code>’, ‘<code>yes</code>’, ‘<code>y</code>’ and ‘<code>true</code>’ for a true boolean; a special kind of boolean string is the “quadoption”: it can optionally be prefixed with the (case-insensitive) term ‘<code>ask-</code>’, as in ‘<code>ask-yes</code>’; in interactive mode the user will be prompted, otherwise the actual boolean is used.</p>
<p>Variable chains extend a plain ‘<code>variable</code>’ with ‘<code>variable-HOST</code>’ and ‘<code>variable-USER@HOST</code>’ variants. Here ‘<code>HOST</code>’ will be converted to all lowercase when looked up (but not when the variable is set or unset!), [Option]ally IDNA converted, and indeed means ‘<code>server:port</code>’ if a ‘<code>port</code>’ had been specified in the contextual Uniform Resource Locator URL, see On URL syntax and credential lookup. Even though this mechanism is based on URLs no URL percent encoding may be applied to neither of ‘<code>USER</code>’ nor ‘<code>HOST</code>’, variable chains need to be specified using raw data; the mentioned section contains examples. Variables which support chains are explicitly documented as such, and S-nail treats the base name of any such variable special, meaning that users should not create custom names like ‘<code>variable-xyz</code>’ in order to avoid false classifications and treatment of such variables.</p> <h3>Initial settings</h3>
<p>The standard POSIX 2008/Cor 2-2016 mandates the following initial variable settings: no<var>allnet</var>, no<var>append</var>, <var>asksub</var>, no<var>askbcc</var>, no<var>autoprint</var>, no<var>bang</var>, no<var>cmd</var>, no<var>crt</var>, no<var>debug</var>, no<var>dot</var>, <var>escape</var> set to ‘<code>~</code>’, no<var>flipr</var>, no<var>folder</var>, <var>header</var>, no<var>hold</var>, no<var>ignore</var>, no<var>ignoreeof</var>, no<var>keep</var>, no<var>keepsave</var>, no<var>metoo</var>, no<var>outfolder</var>, no<var>page</var>, <var>prompt</var> set to ‘<code>? </code>’, no<var>quiet</var>, no<var>record</var>, <var>save</var>, no<var>sendwait</var>, no<var>showto</var>, no<var>Sign</var>, no<var>sign</var>, <var>toplines</var> set to ‘<code>5</code>’.</p>
<p>However, S-nail has built-in some initial (and some default) settings which (may) diverge, others may become adjusted by one of the Resource files. Displaying the former is accomplished via <code>set</code>: ‘<code>$ s-nail -:/ -v -Xset -Xx</code>’. In general this implementation sets (and has extended the meaning of) <var>sendwait</var>, and does not support the no<var>onehop</var> variable – use command line options or <var>mta-arguments</var> to pass options through to a <var>mta</var>. The default global resource file sets, among others, the variables <var>hold</var>, <var>keep</var> and <var>keepsave</var>, establishes a default <code>headerpick</code> selection etc., and should thus be taken into account.</p> <h3>Variables</h3>
<dl> 
<dt><var>?</var></dt> 
<dd>(Read-only) The exit status of the last command, or the <code>return</code> value of the macro <code>call</code>ed last. This status has a meaning in the state machine: in conjunction with <var>errexit</var> any non-0 exit status will cause a program exit, and in <var>posix</var> mode any error while loading (any of the) resource files will have the same effect. <code>ignerr</code>, one of the Command modifiers, can be used to instruct the state machine to ignore errors.</dd> 
<dt><var>!</var></dt> 
<dd>(Read-only) The current error number (<a href="/docs/linux/man/3-errno/">errno</a>(3)), which is set after an error occurred; it is also available via <var>^ERR</var>, and the error name and documentation string can be queried via <var>^ERRNAME</var> and <var>^ERRDOC</var>. [v15 behaviour may differ] This machinery is new and the error number is only really usable if a command explicitly states that it manages the variable <var>!</var>, for others errno will be used in case of errors, or <var>^ERR</var>-INVAL if that is 0: it thus may or may not reflect the real error. The error number may be set with the command <code>return</code>.</dd> 
<dt><var>^</var></dt> 
<dd>(Read-only) This is a multiplexer variable which performs dynamic expansion of the requested state or condition, of which there are: <dl> 
<dt><var>^ERR</var>, <var>^ERRDOC</var>, <var>^ERRNAME</var></dt> 
<dd>The number, documentation, and name of the current <a href="/docs/linux/man/3-errno/">errno</a>(3), respectively, which is usually set after an error occurred. The documentation is an [Option], the name is used if not available. [v15 behaviour may differ] This machinery is new and is usually reliable only if a command explicitly states that it manages the variable <var>!</var>, which is effectively identical to <var>^ERR</var>. Each of those variables can be suffixed with a hyphen minus followed by a name or number, in which case the expansion refers to the given error. Note this is a direct mapping of (a subset of) the system error values: <pre>define work {
  eval echo \$1: \$^ERR-$1:\
    \$^ERRNAME-$1: \$^ERRDOC-$1
  vput vexpr i + &quot;$1&quot; 1
  if [ $i -lt 16 ]
    \xcall work $i
  end
}
call work 0</pre> </dd> 
<dt><var>^ERRQUEUE-COUNT</var>, <var>^ERRQUEUE-EXISTS</var></dt> 
<dd>The number of messages in the [Option]al queue of <code>errors</code>, and a string indicating queue state: empty or (translated) “ERROR”. Always 0 and the empty string, respectively, unless <var>features</var> includes ‘<code>,+errors,</code>’.</dd> </dl> </dd> 
<dt><var>*</var></dt> 
<dd>(Read-only) Expands all positional parameters (see <var>1</var>), separated by the first character of the value of <var>ifs</var>. [v15 behaviour may differ] The special semantics of the equally named special parameter of the <a href="/docs/linux/man/1-sh/">sh</a>(1) are not yet supported.</dd> 
<dt><var>@</var></dt> 
<dd>(Read-only) Expands all positional parameters (see <var>1</var>), separated by a space character. If placed in double quotation marks, each positional parameter is properly quoted to expand to a single parameter again.</dd> 
<dt><var>#</var></dt> 
<dd>(Read-only) Expands to the number of positional parameters, i.e., the size of the positional parameter stack in decimal.</dd> 
<dt><var>0</var></dt> 
<dd>(Read-only) Inside the scope of a <code>define</code>d and <code>call</code>ed macro this expands to the name of the calling macro, or to the empty string if the macro is running from top-level. For the [Option]al regular expression search and replace operator of <code>vexpr</code> this expands to the entire matching expression. It represents the program name in global context.</dd> 
<dt><var>1</var></dt> 
<dd>(Read-only) Access of the positional parameter stack. All further parameters can be accessed with this syntax, too, ‘<code>2</code>’, ‘<code>3</code>’ etc.; positional parameters can be shifted off the stack by calling <code>shift</code>. The parameter stack contains, for example, the arguments of a <code>call</code>ed <code>define</code>d macro, the matching groups of the [Option]al regular expression search and replace expression of <code>vexpr</code>, and can be explicitly created or overwritten with the command <code>vpospar</code>.</dd> 
<dt><var>account</var></dt> 
<dd>(Read-only) Is set to the active <code>account</code>.</dd> 
<dt><var>add-file-recipients</var></dt> 
<dd>(Boolean) When file or pipe recipients have been specified, mention them in the corresponding address fields of the message instead of silently stripping them from their recipient list. By default such addressees are not mentioned.</dd> 
<dt><var>allnet</var></dt> 
<dd>(Boolean) Causes only the local part to be evaluated when comparing addresses.</dd> 
<dt><var>append</var></dt> 
<dd>(Boolean) Causes messages saved in the secondary mailbox <code>MBOX</code> to be appended to the end rather than prepended. This should always be set.</dd> 
<dt><var>askatend</var></dt> 
<dd>(Boolean) Causes the prompts for ‘<code>Cc:</code>’ and ‘<code>Bcc:</code>’ lists to appear after the message has been edited.</dd> 
<dt><var>askattach</var></dt> 
<dd>(Boolean) If set, S-nail asks an interactive user for files to attach at the end of each message; An empty line finalizes the list.</dd> 
<dt><var>askcc</var></dt> 
<dd>(Boolean) Causes the interactive user to be prompted for carbon copy recipients (at the end of each message if <var>askatend</var> or <var>bsdcompat</var> are set).</dd> 
<dt><var>askbcc</var></dt> 
<dd>(Boolean) Causes the interactive user to be prompted for blind carbon copy recipients (at the end of each message if <var>askatend</var> or <var>bsdcompat</var> are set).</dd> 
<dt><var>asksend</var></dt> 
<dd>(Boolean) Causes the interactive user to be prompted for confirmation to send the message or reenter compose mode after having been shown a preliminary envelope summary.</dd> 
<dt><var>asksign</var></dt> 
<dd>(Boolean)[Option] Causes the interactive user to be prompted if the message is to be signed at the end of each message. The <var>smime-sign</var> variable is ignored when this variable is set.</dd> 
<dt><var>asksub</var></dt> 
<dd>(Boolean) Causes S-nail to prompt the interactive user for the subject upon entering compose mode unless a subject already exists.</dd> 
<dt><var>attrlist</var></dt> 
<dd>A sequence of characters to display in the ‘<code>attribute</code>’ column of the <var>headline</var> as shown in the display of <code>headers</code>; each for one type of messages (see Message states), with the default being ‘<code>NUROSPMFAT+-$~</code>’ or ‘<code>NU  *HMFAT+-$~</code>’ if the <var>bsdflags</var> variable is set, in the following order:  <dl> 
<dt>‘<code>N</code>’</dt> 
<dd>new.</dd> 
<dt>‘<code>U</code>’</dt> 
<dd>unread but old.</dd> 
<dt>‘<code>R</code>’</dt> 
<dd>new but read.</dd> 
<dt>‘<code>O</code>’</dt> 
<dd>read and old.</dd> 
<dt>‘<code>S</code>’</dt> 
<dd>saved.</dd> 
<dt>‘<code>P</code>’</dt> 
<dd>preserved.</dd> 
<dt>‘<code>M</code>’</dt> 
<dd>mboxed.</dd> 
<dt>‘<code>F</code>’</dt> 
<dd>flagged.</dd> 
<dt>‘<code>A</code>’</dt> 
<dd>answered.</dd> 
<dt>‘<code>T</code>’</dt> 
<dd>draft.</dd> 
<dt>‘<code>+</code>’</dt> 
<dd>[v15 behaviour may differ] start of a (collapsed) thread in threaded mode (see <var>autosort</var>, <code>thread</code>);</dd> 
<dt>‘<code>-</code>’</dt> 
<dd>[v15 behaviour may differ] an uncollapsed thread in threaded mode; only used in conjunction with <code>-L</code>.</dd> 
<dt>‘<code>$</code>’</dt> 
<dd>classified as spam.</dd> 
<dt>‘<code>~</code>’</dt> 
<dd>classified as possible spam.</dd> </dl> </dd> 
<dt><var>autobcc</var></dt> 
<dd>Specifies a list of recipients to which a blind carbon copy of each outgoing message will be sent automatically.</dd> 
<dt><var>autocc</var></dt> 
<dd>Specifies a list of recipients to which a carbon copy of each outgoing message will be sent automatically.</dd> 
<dt><var>autocollapse</var></dt> 
<dd>(Boolean) Causes threads to be collapsed automatically when .Ql thread Ns ed <code>sort</code> mode is entered (see the <code>collapse</code> command).</dd> 
<dt><var>autoprint</var></dt> 
<dd>(Boolean) Enable automatic <code>type</code>ing of a(n existing) “successive” message after <code>delete</code> and <code>undelete</code> commands: the message that becomes the new “dot” is shown automatically, as via <code>dp</code> or <code>dt</code>.</dd> 
<dt><var>autosort</var></dt> 
<dd>Causes sorted mode (see the <code>sort</code> command) to be entered automatically with the value of this variable as sorting method when a folder is opened, for example ‘<code>set autosort=thread</code>’.</dd> 
<dt><var>bang</var></dt> 
<dd>(Boolean) Enables the substitution of all not (reverse-solidus) escaped exclamation mark ‘<code>!</code>’ characters by the contents of the last executed command for the <code>!</code> shell escape command and <code>~!</code>, one of the compose mode COMMAND ESCAPES. If this variable is not set no reverse solidus stripping is performed.</dd> 
<dt><var>bind-timeout</var></dt> 
<dd>[Obsolete] Predecessor of <var>bind-inter-byte-timeout</var>. [v15 behaviour may differ] Setting this automatically sets the successor.</dd> 
<dt><var>bind-inter-byte-timeout</var></dt> 
<dd>[Option] Terminals may generate multi-byte sequences for special function keys, for example, but these sequences may not become read as a unit. And multi-byte sequences can be defined freely via <code>bind</code>. This variable specifies the timeout in milliseconds that the MLE (see On terminal control and line editor) waits for more bytes to arrive unless it considers a sequence “complete”. The default is 200, the maximum is about 10 seconds. In the following example the comments state which sequences are affected by this timeout: <pre>? bind base abc echo 0 # abc
? bind base ab,c echo 1 # ab
? bind base abc,d echo 2 # abc
? bind base ac,d echo 3 # ac
? bind base a,b,c echo 4
? bind base a,b,c,d echo 5
? bind base a,b,cc,dd echo 6 # cc and dd</pre> </dd> 
<dt><var>bind-inter-key-timeout</var></dt> 
<dd>[Option] Multi-key <code>bind</code> sequences do not time out by default. If this variable is set, then the current key sequence is forcefully terminated once the timeout (in milliseconds) triggers. The value should be (maybe significantly) larger than <var>bind-inter-byte-timeout</var>, but may not excess the maximum, too.</dd> 
<dt><var>bsdcompat</var></dt> 
<dd>(Boolean) Sets some cosmetical features to traditional BSD style; has the same affect as setting <var>askatend</var> and all other variables prefixed with ‘<code>bsd</code>’; it also changes the behaviour of <var>emptystart</var> (which does not exist in BSD).</dd> 
<dt><var>bsdflags</var></dt> 
<dd>(Boolean) Changes the letters shown in the first column of a header summary to traditional BSD style.</dd> 
<dt><var>bsdheadline</var></dt> 
<dd>(Boolean) Changes the display of columns in a header summary to traditional BSD style.</dd> 
<dt><var>bsdmsgs</var></dt> 
<dd>(Boolean) Changes some informational messages to traditional BSD style.</dd> 
<dt><var>bsdorder</var></dt> 
<dd>(Boolean) Causes the ‘<code>Subject:</code>’ field to appear immediately after the ‘<code>To:</code>’ field in message headers and with the <code>~h</code> COMMAND ESCAPES.</dd> 
<dt><var>build-cc</var>, <var>build-ld</var>, <var>build-os</var>, <var>build-rest</var></dt> 
<dd>(Read-only) The build environment, including the compiler, the linker, the operating system S-nail has been build for, usually taken from <a href="/docs/linux/man/1-uname/">uname</a>(1) via ‘<code>uname -s</code>’, and then lowercased, as well as all the possibly interesting rest of the configuration and build environment. This information is also available in the <var>verbose</var> output of the command <code>version</code>.</dd> 
<dt><var>charset-7bit</var></dt> 
<dd>The value that should appear in the ‘<code>charset=</code>’ parameter of ‘<code>Content-Type:</code>’ MIME header fields when no character set conversion of the message data was performed. This defaults to US-ASCII, and the chosen character set should be US-ASCII compatible.</dd> 
<dt><var>charset-8bit</var></dt> 
<dd>[Option] The default 8-bit character set that is used as an implicit last member of the variable <var>sendcharsets</var>. This defaults to UTF-8 if character set conversion capabilities are available, and to ISO-8859-1 otherwise (unless the operating system environment is known to always and exclusively support UTF-8 locales), in which case the only supported character set is <var>ttycharset</var> and this variable is effectively ignored.</dd> 
<dt><var>charset-unknown-8bit</var></dt> 
<dd>[Option] RFC 1428 specifies conditions when internet mail gateways shall “upgrade” the content of a mail message by using a character set with the name ‘<code>unknown-8bit</code>’. Because of the unclassified nature of this character set S-nail will not be capable to convert this character set to any other character set. If this variable is set any message part which uses the character set ‘<code>unknown-8bit</code>’ is assumed to really be in the character set given in the value, otherwise the (final) value of <var>charset-8bit</var> is used for this purpose. <p>This variable will also be taken into account if a MIME type (see The mime.types files) of a MIME message part that uses the ‘<code>binary</code>’ character set is forcefully treated as text.</p> </dd> 
<dt><var>cmd</var></dt> 
<dd>The default value for the <code>pipe</code> command.</dd> 
<dt><var>colour-disable</var></dt> 
<dd>(Boolean)[Option] Forcefully disable usage of colours. Also see the section Coloured display.</dd> 
<dt><var>colour-pager</var></dt> 
<dd>(Boolean)[Option] Whether colour shall be used for output that is paged through <code>PAGER</code>. Note that pagers may need special command line options, for example <a href="/docs/linux/man/1-less/">less</a>(1) requires the option <code>-R</code> and <a href="/docs/linux/man/1-lv/">lv</a>(1) the option <code>-c</code> in order to support colours. Often doing manual adjustments is unnecessary since S-nail may perform adjustments dependent on the value of the environment variable <code>PAGER</code> (see there for more).</dd> 
<dt><var>contact-mail</var>, <var>contact-web</var></dt> 
<dd>(Read-only) Addresses for contact per email and web, respectively, for bug reports, suggestions, or anything else regarding S-nail. The former can be used directly: ‘<code>? <code>eval</code> <code>mail</code> $contact-mail</code>’.</dd> 
<dt><var>content-description-forwarded-message</var>, <var>content-description-quote-attachment</var>, <var>content-description-smime-message</var>, <var>content-description-smime-signature</var></dt> 
<dd>[Option](partially) Strings which will be placed in according ‘<code>Content-Description:</code>’ headers if non-empty. They all have default values, for example ‘<code>Forwarded message</code>’.</dd> 
<dt><var>crt</var></dt> 
<dd>In a(n interactive) terminal session, then if this valued variable is set it will be used as a threshold to determine how many lines the given output has to span before it will be displayed via the configured <code>PAGER</code>; Usage of the <code>PAGER</code> can be forced by setting this to the value ‘<code>0</code>’, setting it without a value will deduce the current height of the terminal screen to compute the threshold (see <code>LINES</code>, <var>screen</var> and <a href="/docs/linux/man/1-stty/">stty</a>(1)). [v15 behaviour may differ] At the moment this uses the count of lines of the message in wire format, which, dependent on the <var>mime-encoding</var> of the message, is unrelated to the number of display lines. (The software is old and historically the relation was a given thing.)</dd> 
<dt><var>customhdr</var></dt> 
<dd>Define a set of custom headers to be injected into newly composed or forwarded messages. A custom header consists of the field name followed by a colon ‘<code>:</code>’ and the field content body. Standard header field names cannot be overwritten by a custom header, with the exception of ‘<code>Comments:</code>’ and ‘<code>Keywords:</code>’. Different to the command line option <code>-C</code> the variable value is interpreted as a comma-separated list of custom headers: to include commas in header bodies they need to become escaped with reverse solidus ‘<code>\</code>’. Headers can be managed more freely in Compose mode via <code>~^</code>.  <p><code>? set customhdr='Hdr1: Body1-1\, Body1-2, Hdr2: Body2'</code></p> </dd> 
<dt><var>datefield</var></dt> 
<dd>Controls the appearance of the ‘<code>%d</code>’ date and time format specification of the <var>headline</var> variable, that is used, for example, when viewing the summary of <code>headers</code>. If unset, then the local receiving date is used and displayed unformatted, otherwise the message sending ‘<code>Date:</code>’. It is possible to assign a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string and control formatting, but embedding newlines via the ‘<code>%n</code>’ format is not supported, and will result in display errors. The default is ‘<code>%Y-%m-%d %H:%M</code>’, and also see <var>datefield-markout-older</var>.</dd> 
<dt><var>datefield-markout-older</var></dt> 
<dd>Only used in conjunction with <var>datefield</var>. Can be used to create a visible distinction of messages dated more than a day in the future, or older than six months, a concept comparable to the <code>-l</code> option of the POSIX utility <a href="/docs/linux/man/1-ls/">ls</a>(1). If set to the empty string, then the plain month, day and year of the ‘<code>Date:</code>’ will be displayed, but a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string to control formatting can be assigned. The default is ‘<code>%Y-%m-%d</code>’.</dd> 
<dt><var>debug</var></dt> 
<dd>(Boolean) (Almost) Enter a debug-only sandbox mode which generates many log messages, disables the actual delivery of messages, and also implies no<var>record</var> as well as no<var>save</var>. Also see <var>verbose</var>.</dd> 
<dt><var>disposition-notification-send</var></dt> 
<dd>(Boolean)[Option] Emit a ‘<code>Disposition-Notification-To:</code>’ header (RFC 3798) with the message. This requires the <var>from</var> variable to be set.</dd> 
<dt><var>dot</var></dt> 
<dd>(Boolean) When dot is set, a period ‘<code>.</code>’ on a line by itself during message input in (interactive or batch <code>-#</code>) Compose mode will be treated as end-of-message (in addition to the normal end-of-file condition). This behaviour is implied in <var>posix</var> mode with a set <var>ignoreeof</var>.</dd> 
<dt><var>dotlock-disable</var></dt> 
<dd>(Boolean)[Option] Disable creation of dotlock files for MBOX databases.</dd> 
<dt><var>dotlock-ignore-error</var></dt> 
<dd>[Obsolete](Boolean)[Option] Ignore failures when creating dotlock files. Please use <var>dotlock-disable</var> instead.</dd> 
<dt><var>editalong</var></dt> 
<dd>If this variable is set then the editor is started automatically when a message is composed in interactive mode. If the value starts with the letter ‘<code>v</code>’ then this acts as if <code>~v</code>, otherwise as if <code>~e</code> (see COMMAND ESCAPES) had been specified. The <var>editheaders</var> variable is implied for this automatically spawned editor session.</dd> 
<dt><var>editheaders</var></dt> 
<dd>(Boolean) When a message is edited while being composed, its header is included in the editable text.</dd> 
<dt><var>emptystart</var></dt> 
<dd>(Boolean) When entering interactive mode S-nail normally writes “No mail for user” and exits immediately if a mailbox is empty or does not exist. If this variable is set S-nail starts even with an empty or non-existent mailbox (the latter behaviour furtherly depends upon <var>bsdcompat</var>, though).</dd> 
<dt><var>errexit</var></dt> 
<dd>(Boolean) Let each command with a non-0 exit status, including every <code>call</code>ed macro which <code>return</code>s a non-0 status, cause a program exit unless prefixed by <code>ignerr</code> (see Command modifiers). This also affects COMMAND ESCAPES, but which use a different modifier for ignoring the error. Please refer to the variable <var>?</var> for more on this topic.</dd> 
<dt><var>errors-limit</var></dt> 
<dd>[Option] Maximum number of entries in the <code>errors</code> queue.</dd> 
<dt><var>escape</var></dt> 
<dd>The first character of this value defines the escape character for COMMAND ESCAPES in Compose mode. The default value is the character tilde ‘<code>~</code>’. If set to the empty string, command escapes are disabled.</dd> 
<dt><var>expandaddr</var></dt> 
<dd>If unset only user name and email address recipients are allowed On sending mail, and non-interactive mode. If set without value all possible recipient types will be accepted. A value is parsed as a comma-separated list of case-insensitive strings, and if that contains ‘<code>restrict</code>’ behaviour equals the former except when in interactive mode or if COMMAND ESCAPES were enabled via <code>-~</code> or <code>-#</code>, in which case it equals the latter, allowing all address types. ‘<code>restrict</code>’ really acts like ‘<code>restrict,-all,+name,+addr</code>’, so care for ordering issues must be taken. <p>Recipient types can be added and removed with a plus sign ‘<code>+</code>’ or hyphen-minus ‘<code>-</code>’ prefix, respectively. By default invalid or disallowed types are filtered out and cause a warning, hard send errors need to be enforced by including ‘<code>fail</code>’. The value ‘<code>all</code>’ covers all types, ‘<code>fcc</code>’ whitelists ‘<code>Fcc:</code>’ header targets regardless of other settings, ‘<code>file</code>’ file targets (it includes ‘<code>fcc</code>’), ‘<code>pipe</code>’ command pipeline targets, ‘<code>name</code>’ user names still unexpanded after <code>alias</code> and <var>mta-aliases</var> processing and thus left for expansion by the <var>mta</var> (invalid for the built-in SMTP one), and ‘<code>addr</code>’ network addresses. Targets are interpreted in the given order, so that ‘<code>restrict,fail,+file,-all,+addr</code>’ will cause hard errors for any non-network address recipient address unless running interactively or having been started with the option <code>-~</code> or <code>-#</code>; in the latter case(s) any type may be used.</p> <p>User name receivers addressing valid local users can be expanded to fully qualified network addresses (also see <var>hostname</var>) by including ‘<code>nametoaddr</code>’ in the list. Historically invalid recipients were stripped off without causing errors, this can be changed by making ‘<code>failinvaddr</code>’ an entry of the list (it really acts like ‘<code>failinvaddr,+addr</code>’). Likewise, ‘<code>domaincheck</code>’ (really ‘<code>domaincheck,+addr</code>’) compares address domain names against a whitelist and strips off (‘<code>fail</code>’ for hard errors) addressees which fail this test; the domain name ‘<code>localhost</code>’ and the non-empty value of <var>hostname</var> (the real hostname otherwise) are always whitelisted, <var>expandaddr-domaincheck</var> can be set to extend this list. Finally some address providers (for example <code>-b</code>, <code>-c</code> and all other command line recipients) will be evaluated as if specified within dollar-single-quotes (see Shell-style argument quoting) if the value list contains the string ‘<code>shquote</code>’.</p> </dd> 
<dt><var>expandaddr-domaincheck</var></dt> 
<dd>Can be set to a comma-separated list of domain names which should be whitelisted for the evaluation of the ‘<code>domaincheck</code>’ mode of <var>expandaddr</var>. IDNA encoding is not automatically performed, <code>addrcodec</code> can be used to prepare the domain (of an address).</dd> 
<dt><var>expandargv</var></dt> 
<dd>Unless this variable is set additional <var>mta</var> (Mail-Transfer-Agent) arguments from the command line, as can be given after a <code>--</code> separator, results in a program termination with failure status. The same can be accomplished by using the special (case-insensitive) value ‘<code>fail</code>’. A lesser strict variant is the otherwise identical ‘<code>restrict</code>’, which does accept such arguments in interactive mode, or if tilde commands were enabled explicitly by using one of the command line options <code>-~</code> or <code>-#</code>. The empty value will allow unconditional usage.</dd> 
<dt><var>features</var></dt> 
<dd>(Read-only) String giving a list of optional features. Features are preceded with a plus sign ‘<code>+</code>’ if they are available, with a hyphen-minus ‘<code>-</code>’ otherwise. To ease substring matching the string starts and ends with a comma. The output of the command <code>version</code> includes this information in a more pleasant output.</dd> 
<dt><var>flipr</var></dt> 
<dd>(Boolean) This setting reverses the meanings of a set of reply commands, turning the lowercase variants, which by default address all recipients included in the header of a message (<code>reply</code>, <code>respond</code>, <code>followup</code>) into the uppercase variants, which by default address the sender only (<code>Reply</code>, <code>Respond</code>, <code>Followup</code>) and vice versa.</dd> 
<dt><var>folder</var></dt> 
<dd>The default path under which mailboxes are to be saved: filenames that begin with the plus sign ‘<code>+</code>’ will have the plus sign replaced with the value of this variable if set, otherwise the plus sign will remain unchanged when doing Filename transformations; also see <code>folder</code> for more on this topic, and know about standard imposed implications of <var>outfolder</var>. The value supports a subset of transformations itself, and if the non-empty value does not start with a solidus ‘<code>/</code>’, then the value of <code>HOME</code> will be prefixed automatically. Once the actual value is evaluated first, the internal variable <var>folder-resolved</var> will be updated for caching purposes.</dd> 
<dt><var>folder-hook-FOLDER</var>, <var>folder-hook</var></dt> 
<dd>Names a <code>define</code>d macro which will be called whenever a <code>folder</code> is opened. The macro will also be invoked when new mail arrives, but message lists for commands executed from the macro only include newly arrived messages then. <code>localopts</code> are activated by default in a folder hook, causing the covered settings to be reverted once the folder is left again. <p>The specialized form will override the generic one if ‘<code>FOLDER</code>’ matches the file that is opened. Unlike other folder specifications, the fully expanded name of a folder, without metacharacters, is used to avoid ambiguities. However, if the mailbox resides under <var>folder</var> then the usual ‘<code>+</code>’ specification is tried in addition, so that if <var>folder</var> is “mail” (and thus relative to the user's home directory) then /home/usr1/mail/sent will be tried as ‘<code>folder-hook-/home/usr1/mail/sent</code>’ first, but then followed by ‘<code>folder-hook-+sent</code>’.</p> </dd> 
<dt><var>folder-resolved</var></dt> 
<dd>(Read-only) Set to the fully resolved path of <var>folder</var> once that evaluation has occurred; rather internal.</dd> 
<dt><var>followup-to</var></dt> 
<dd>(Boolean) Controls whether a ‘<code>Mail-Followup-To:</code>’ header is generated when sending messages to known mailing lists. The user as determined via <var>from</var> (or, if that contains multiple addresses, <var>sender</var>) will be placed in there if any list addressee is not a subscribed list. Also see <var>followup-to-honour</var> and the commands <code>mlist</code>, <code>mlsubscribe</code>, <code>reply</code> and <code>Lreply</code>.</dd> 
<dt><var>followup-to-add-cc</var></dt> 
<dd>(Boolean) Controls whether the user will be added to the messages' ‘<code>Cc:</code>’ list in addition to placing an entry in ‘<code>Mail-Followup-To:</code>’ (see <var>followup-to</var>).</dd> 
<dt><var>followup-to-honour</var></dt> 
<dd>Controls whether a ‘<code>Mail-Followup-To:</code>’ header is honoured when group-replying to a message via <code>reply</code> or <code>Lreply</code>. This is a quadoption; if set without a value it defaults to “yes”, and see <var>followup-to</var>.</dd> 
<dt><var>forward-add-cc</var></dt> 
<dd>(Boolean) Whether senders of messages forwarded via <code>~F</code>, <code>~f</code>, <code>~m</code>, <code>~U</code> or <code>~u</code> shall be made members of the carbon copies ‘<code>Cc:</code>’ list.</dd> 
<dt><var>forward-as-attachment</var></dt> 
<dd>(Boolean) Original messages are normally sent as inline text with the <code>forward</code> command, and only the first part of a multipart message is included. With this setting enabled messages are sent as unmodified MIME ‘<code>message/rfc822</code>’ attachments with all of their parts included.</dd> 
<dt><var>forward-inject-head</var>, <var>forward-inject-tail</var></dt> 
<dd>The strings to put before and after the text of a message with the <code>forward</code> command, respectively. The former defaults to ‘<code>-------- Original Message --------\n</code>’. Special format directives in these strings will be expanded if possible, and if so configured the output will be folded according to <var>quote-fold</var>; for more please refer to <var>quote-inject-head</var>. Injections will not be performed by <code>forward</code> if the variable <var>forward-as-attachment</var> is set — the COMMAND ESCAPES <code>~F</code>, <code>~f</code>, <code>~M</code>, <code>~m</code>, <code>~U</code>, <code>~u</code> always inject.</dd> 
<dt><var>from</var></dt> 
<dd>The address (or a list of addresses) to put into the ‘<code>From:</code>’ field of the message header, quoting RFC 5322: the author(s) of the message, that is, the mailbox(es) of the person(s) or system(s) responsible for the writing of the message. According to that RFC setting the <var>sender</var> variable is required if <var>from</var> contains more than one address. [v15 behaviour may differ] Please expect automatic management of the <var>from</var> and <var>sender</var> relationship. Dependent on the context these addresses are handled as if they were in the list of <code>alternates</code>. <p>If a file-based MTA is used, then <var>from</var> (or, if that contains multiple addresses, <var>sender</var>) can nonetheless be used as the envelope sender address at the MTA protocol level (the RFC 5321 reverse-path), either via the <code>-r</code> command line option (without argument; see there for more), or by setting <var>r-option-implicit</var>.</p> <p>If the machine's hostname is not valid at the Internet (for example at a dialup machine), then either this variable or <var>hostname</var> ([v15-compat] a SMTP-based <var>mta</var> adds even more fine-tuning capabilities with <var>smtp-hostname</var>) have to be set: if so the message and MIME part related unique ID fields ‘<code>Message-ID:</code>’ and ‘<code>Content-ID:</code>’ will be created (except when disallowed by <var>message-id-disable</var> or <var>stealthmua</var>).</p> </dd> 
<dt><var>fullnames</var></dt> 
<dd>(Boolean) Due to historical reasons comments and name parts of email addresses are removed by default when sending mail, replying to or forwarding a message. If this variable is set such stripping is not performed.</dd> 
<dt><var>fwdheading</var></dt> 
<dd>[Obsolete] Predecessor of <var>forward-inject-head</var>.</dd> 
<dt><var>header</var></dt> 
<dd>(Boolean) Causes the header summary to be written at startup and after commands that affect the number of messages or the order of messages in the current <code>folder</code>. Unless in <var>posix</var> mode a header summary will also be displayed on folder changes. The command line option <code>-N</code> can be used to set no<var>header</var>.</dd> 
<dt><var>headline</var></dt> 
<dd>A format string to use for the summary of <code>headers</code>. Format specifiers in the given string start with a percent sign ‘<code>%</code>’ and may be followed by an optional decimal number indicating the field width — if that is negative, the field is to be left-aligned. Names and addresses are subject to modifications according to <var>showname</var> and <var>showto</var>. Valid format specifiers are:  <dl> 
<dt>‘<code>%%</code>’</dt> 
<dd>A plain percent sign.</dd> 
<dt>‘<code>%&gt;</code>’</dt> 
<dd>“Dotmark”: a space character but for the current message (“dot”), for which it expands to ‘<code>&gt;</code>’ (dependent on <var>headline-plain</var>).</dd> 
<dt>‘<code>%&lt;</code>’</dt> 
<dd>“Dotmark”: a space character but for the current message (“dot”), for which it expands to ‘<code>&lt;</code>’ (dependent on <var>headline-plain</var>).</dd> 
<dt>‘<code>%$</code>’</dt> 
<dd>[Option] The spam score of the message, as has been classified via the command <code>spamrate</code>. Shows only a replacement character if there is no spam support.</dd> 
<dt>‘<code>%a</code>’</dt> 
<dd>Message attribute character (status flag); the actual content can be adjusted by setting <var>attrlist</var>.</dd> 
<dt>‘<code>%d</code>’</dt> 
<dd>The date found in the ‘<code>Date:</code>’ header of the message when <var>datefield</var> is set (the default), otherwise the date when the message was received. Formatting can be controlled by assigning a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string to <var>datefield</var> (and <var>datefield-markout-older</var>).</dd> 
<dt>‘<code>%e</code>’</dt> 
<dd>The indenting level in ‘<code>thread</code>’ed <code>sort</code> mode.</dd> 
<dt>‘<code>%f</code>’</dt> 
<dd>The address of the message sender.</dd> 
<dt>‘<code>%i</code>’</dt> 
<dd>The message thread tree structure. (Note that this format does not support a field width, and honours <var>headline-plain</var>.)</dd> 
<dt>‘<code>%L</code>’</dt> 
<dd>Mailing list status: is the addressee of the message a known ‘<code>l</code>’ (<code>mlist</code>) or ‘<code>L</code>’ <code>mlsubscribe</code>d mailing list? The letter ‘<code>P</code>’ announces the presence of a RFC 2369 ‘<code>List-Post:</code>’ header, which makes a message a valuable target of <code>Lreply</code>.</dd> 
<dt>‘<code>%l</code>’</dt> 
<dd>The number of lines of the message, if available.</dd> 
<dt>‘<code>%m</code>’</dt> 
<dd>Message number.</dd> 
<dt>‘<code>%o</code>’</dt> 
<dd>The number of octets (bytes) in the message, if available.</dd> 
<dt>‘<code>%S</code>’</dt> 
<dd>Message subject (if any) in double quotes.</dd> 
<dt>‘<code>%s</code>’</dt> 
<dd>Message subject (if any).</dd> 
<dt>‘<code>%t</code>’</dt> 
<dd>The position in threaded/sorted order.</dd> 
<dt>‘<code>%U</code>’</dt> 
<dd>The value 0 except in an IMAP mailbox, where it expands to the UID of the message.</dd> </dl> <p>The default is ‘<code>%&gt;%a%m %-18f %16d %4l/%-5o %i%-s</code>’, or ‘<code>%&gt;%a%m %20-f  %16d %3l/%-5o %i%-S</code>’ if <var>bsdcompat</var> is set. Also see <var>attrlist</var>, <var>headline-plain</var> and <var>headline-bidi</var>.</p> </dd> 
<dt><var>headline-bidi</var></dt> 
<dd>Bidirectional text requires special treatment when displaying headers, because numbers (in dates or for file sizes etc.) will not affect the current text direction, in effect resulting in ugly line layouts when arabic or other right-to-left text is to be displayed. On the other hand only a minority of terminals is capable to correctly handle direction changes, so that user interaction is necessary for acceptable results. Note that extended host system support is required nonetheless, e.g., detection of the terminal character set is one precondition; and this feature only works in an Unicode (i.e., UTF-8) locale. <p>In general setting this variable will cause S-nail to encapsulate text fields that may occur when displaying <var>headline</var> (and some other fields, like dynamic expansions in <var>prompt</var>) with special Unicode control sequences; it is possible to fine-tune the terminal support level by assigning a value: no value (or any value other than ‘<code>1</code>’, ‘<code>2</code>’ and ‘<code>3</code>’) will make S-nail assume that the terminal is capable to properly deal with Unicode version 6.3, in which case text is embedded in a pair of U+2068 (FIRST STRONG ISOLATE) and U+2069 (POP DIRECTIONAL ISOLATE) characters. In addition no space on the line is reserved for these characters.</p> <p>Weaker support is chosen by using the value ‘<code>1</code>’ (Unicode 6.3, but reserve the room of two spaces for writing the control sequences onto the line). The values ‘<code>2</code>’ and ‘<code>3</code>’ select Unicode 1.1 support (U+200E, LEFT-TO-RIGHT MARK); the latter again reserves room for two spaces in addition.</p> </dd> 
<dt><var>headline-plain</var></dt> 
<dd>(Boolean) On Unicode (UTF-8) aware terminals enhanced graphical symbols are used by default for certain entries of <var>headline</var>. If this variable is set only basic US-ASCII symbols will be used.</dd> 
<dt><var>history-file</var></dt> 
<dd>[Option] The (expandable) location of a permanent <code>history</code> file for the MLE line editor (On terminal control and line editor). Also see <var>history-size</var>.</dd> 
<dt><var>history-gabby</var></dt> 
<dd>[Option] Add more entries to the MLE <code>history</code> as is normally done. A comma-separated list of case-insensitive strings can be used to fine-tune which gabby entries shall be allowed. If it contains ‘<code>errors</code>’, erroneous commands will also be added. ‘<code>all</code>’ adds all optional entries, and is the fallback chattiness identifier of <var>on-history-addition</var>.</dd> 
<dt><var>history-gabby-persist</var></dt> 
<dd>(Boolean)[Option] The <var>history-gabby</var> entries will not be saved in persistent storage unless this variable is set. The knowledge of whether a persistent entry was gabby is not lost. Also see <var>history-file</var>.</dd> 
<dt><var>history-size</var></dt> 
<dd>[Option] Setting this variable imposes a limit on the number of concurrent <code>history</code> entries. If set to the value 0 then no further history entries will be added, and loading and incorporation of the <var>history-file</var> upon program startup can also be suppressed by doing this. Runtime changes will not be reflected before the <code>history</code> is saved or loaded (again).</dd> 
<dt><var>hold</var></dt> 
<dd>(Boolean) This setting controls whether messages are held in the system <var>inbox</var>, and it is set by default.</dd> 
<dt><var>hostname</var></dt> 
<dd>Used instead of the value obtained from <a href="/docs/linux/man/3-uname/">uname</a>(3) and <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) as the hostname when expanding local addresses, for example in ‘<code>From:</code>’ (also see On sending mail, and non-interactive mode, for expansion of addresses that have a valid user-, but no domain name in angle brackets). If either of <var>from</var> or this variable is set the message and MIME part related unique ID fields ‘<code>Message-ID:</code>’ and ‘<code>Content-ID:</code>’ will be created (except when disallowed by <var>message-id-disable</var> or <var>stealthmua</var>). If the [Option]al IDNA support is available (see <var>idna-disable</var>) variable assignment is aborted when a necessary conversion fails. <p>Setting it to the empty string will cause the normal hostname to be used, but nonetheless enables creation of said ID fields. [v15-compat] in conjunction with the built-in SMTP <var>mta</var> <var>smtp-hostname</var> also influences the results: one should produce some test messages with the desired combination of <var>hostname</var>, and/or <var>from</var>, <var>sender</var> etc. first.</p> </dd> 
<dt><var>idna-disable</var></dt> 
<dd>(Boolean)[Option] Can be used to turn off the automatic conversion of domain names according to the rules of IDNA (internationalized domain names for applications). Since the IDNA code assumes that domain names are specified with the <var>ttycharset</var> character set, an UTF-8 locale charset is required to represent all possible international domain names (before conversion, that is).</dd> 
<dt><var>ifs</var></dt> 
<dd>The input field separator that is used ([v15 behaviour may differ] by some functions) to determine where to split input data.  <dl> 
<dt>1.</dt> 
<dd>Unsetting is treated as assigning the default value, ‘<code> \t\n</code>’.</dd> 
<dt>2.</dt> 
<dd>If set to the empty value, no field splitting will be performed.</dd> 
<dt>3.</dt> 
<dd>If set to a non-empty value, all whitespace characters are extracted and assigned to the variable <var>ifs-ws</var>.</dd> </dl>  <dl> 
<dt>a.</dt> 
<dd><var>ifs-ws</var> will be ignored at the beginning and end of input. Diverging from POSIX shells default whitespace is removed in addition, which is owed to the entirely different line content extraction rules.</dd> 
<dt>b.</dt> 
<dd>Each occurrence of a character of <var>ifs</var> will cause field-splitting, any adjacent <var>ifs-ws</var> characters will be skipped.</dd> </dl> </dd> 
<dt><var>ifs-ws</var></dt> 
<dd>(Read-only) Automatically deduced from the whitespace characters in <var>ifs</var>.</dd> 
<dt><var>ignore</var></dt> 
<dd>(Boolean) Ignore interrupt signals from the terminal while entering messages; instead echo them as ‘<code>@</code>’ characters and discard the current line.</dd> 
<dt><var>ignoreeof</var></dt> 
<dd>(Boolean) Ignore end-of-file conditions (‘<code>control-D</code>’) in Compose mode on message input and in interactive command input. If set an interactive command input session can only be left by explicitly using one of the commands <code>exit</code> and <code>quit</code>, and message input in compose mode can only be terminated by entering a period ‘<code>.</code>’ on a line by itself or by using the <code>~.</code> COMMAND ESCAPES; Setting this implies the behaviour that <var>dot</var> describes in <var>posix</var> mode.</dd> 
<dt><var>inbox</var></dt> 
<dd>If this is set to a non-empty string it will specify the user's primary system mailbox, overriding <code>MAIL</code> and the system-dependent default, and (thus) be used to replace ‘<code>%</code>’ when doing Filename transformations; also see <code>folder</code> for more on this topic. The value supports a subset of transformations itself.</dd> 
<dt><var>indentprefix</var></dt> 
<dd>String used by the <code>~m</code>, <code>~M</code> and <code>~R</code> COMMAND ESCAPES and by the <var>quote</var> option for indenting messages, in place of the POSIX mandated default tabulator character ‘<code>\t</code>’. Also see <var>quote-chars</var>.</dd> 
<dt><var>keep</var></dt> 
<dd>(Boolean) If set, an empty primary system mailbox file is not removed. Note that, in conjunction with <var>posix</var> mode any empty file will be removed unless this variable is set. This may improve the interoperability with other mail user agents when using a common folder directory, and prevents malicious users from creating fake mailboxes in a world-writable spool directory. [v15 behaviour may differ] Only local regular (MBOX) files are covered, Maildir and other mailbox types will never be removed, even if empty.</dd> 
<dt><var>keep-content-length</var></dt> 
<dd>(Boolean) When (editing messages and) writing MBOX mailbox files S-nail can be told to keep the ‘<code>Content-Length:</code>’ and ‘<code>Lines:</code>’ header fields that some MUAs generate by setting this variable. Since S-nail does neither use nor update these non-standardized header fields (which in itself shows one of their conceptual problems), stripping them should increase interoperability in between MUAs that work with with same mailbox files. Note that, if this is not set but <var>writebackedited</var>, as below, is, a possibly performed automatic stripping of these header fields already marks the message as being modified. [v15 behaviour may differ] At some future time S-nail will be capable to rewrite and apply an <var>mime-encoding</var> to modified messages, and then those fields will be stripped silently.</dd> 
<dt><var>keepsave</var></dt> 
<dd>(Boolean) When a message is saved it is usually discarded from the originating folder when S-nail is quit. This setting causes all saved message to be retained.</dd> 
<dt><var>line-editor-cpl-word-breaks</var></dt> 
<dd>[Option] List of bytes which are used by the <code>mle-complete</code> tabulator completion to decide where word boundaries exist, by default ‘<code>&quot;'@=;|:</code>’ [v15 behaviour may differ] This mechanism is yet restricted.</dd> 
<dt><var>line-editor-disable</var></dt> 
<dd>(Boolean) Turn off any line editing capabilities (from S-nails POW, see On terminal control and line editor for more).</dd> 
<dt><var>line-editor-no-defaults</var></dt> 
<dd>(Boolean)[Option] Do not establish any default key binding.</dd> 
<dt><var>log-prefix</var></dt> 
<dd>Error log message prefix string (‘<code>s-nail: </code>’).</dd> 
<dt><var>mailbox-display</var></dt> 
<dd>(Read-only) The name of the current mailbox (<code>folder</code>), possibly abbreviated for display purposes.</dd> 
<dt><var>mailbox-resolved</var></dt> 
<dd>(Read-only) The fully resolved path of the current mailbox.</dd> 
<dt><var>mailcap-disable</var></dt> 
<dd>(Boolean)[Option] Turn off consideration of MIME type handlers from, and implicit loading of The Mailcap files.</dd> 
<dt><var>mailx-extra-rc</var></dt> 
<dd>An additional startup file that is loaded as the last of the Resource files. Use this file for commands that are not understood by other POSIX <a href="/docs/linux/man/1-mailx/">mailx</a>(1) implementations, i.e., mostly anything which is not covered by Initial settings.</dd> 
<dt><var>markanswered</var></dt> 
<dd>(Boolean) When a message is replied to and this variable is set, it is marked as having been <code>answered</code>. See the section Message states.</dd> 
<dt><var>mbox-fcc-and-pcc</var></dt> 
<dd>(Boolean) By default all file and pipe message receivers (see <var>expandaddr</var>) will be fed valid MBOX database entry message data (see <code>folder</code>, <var>mbox-rfc4155</var>), and existing file targets will become extended in compliance to RFC 4155. If this variable is unset then a plain standalone RFC 5322 message will be written, and existing file targets will be overwritten.</dd> 
<dt><var>mbox-rfc4155</var></dt> 
<dd>(Boolean) When opening MBOX mailbox databases, and in order to achieve compatibility with old software, the very tolerant POSIX standard rules for detecting message boundaries (so-called ‘<code>From_</code>’ lines) are used instead of the stricter rules from the standard RFC 4155. This behaviour can be switched by setting this variable. <p>This may temporarily be handy when S-nail complains about invalid ‘<code>From_</code>’ lines when opening a MBOX: in this case setting this variable and re-opening the mailbox in question may correct the result. If so, copying the entire mailbox to some other file, as in ‘<code>copy * SOME-FILE</code>’, will perform proper, all-compatible ‘<code>From_</code>’ quoting for all detected messages, resulting in a valid MBOX mailbox. ([v15 behaviour may differ] The better and non-destructive approach is to re-encode invalid messages, as if it would be created anew, instead of mangling the ‘<code>From_</code>’ lines; this requires the structural code changes of the v15 rewrite.) Finally the variable can be unset again:</p> <pre>define mboxfix {
  localopts yes; wysh set mbox-rfc4155;\
    wysh File &quot;${1}&quot;; copy * &quot;${2}&quot;
}
call mboxfix /tmp/bad.mbox /tmp/good.mbox</pre> </dd> 
<dt><var>memdebug</var></dt> 
<dd>(Boolean) Internal development variable. (Keeps memory debug enabled even if <var>debug</var> is not set.)</dd> 
<dt><var>message-id-disable</var></dt> 
<dd>(Boolean) By setting this variable the generation of ‘<code>Message-ID:</code>’ and ‘<code>Content-ID:</code>’ message and MIME part headers can be completely suppressed, effectively leaving this task up to the <var>mta</var> (Mail-Transfer-Agent) or the SMTP server. Note that according to RFC 5321 a SMTP server is not required to add this field by itself, so it should be ensured that it accepts messages without ‘<code>Message-ID</code>’.</dd> 
<dt><var>message-inject-head</var></dt> 
<dd>A string to put at the beginning of each new message, followed by a newline. [Obsolete] The escape sequences tabulator ‘<code>\t</code>’ and newline ‘<code>\n</code>’ are understood (use the <code>wysh</code> prefix when <code>set</code>ting the variable(s) instead).</dd> 
<dt><var>message-inject-tail</var></dt> 
<dd>A string to put at the end of each new message, followed by a newline. [Obsolete] The escape sequences tabulator ‘<code>\t</code>’ and newline ‘<code>\n</code>’ are understood (use the <code>wysh</code> prefix when <code>set</code>ting the variable(s) instead). Also see <var>on-compose-leave</var>.</dd> 
<dt><var>metoo</var></dt> 
<dd>(Boolean) Usually, when an <code>alias</code> expansion contains the sender, the sender is removed from the expansion. Setting this option suppresses these removals. Note that a set <var>metoo</var> also causes a ‘<code>-m</code>’ option to be passed through to the <var>mta</var> (Mail-Transfer-Agent); though most of the modern MTAs no longer document this flag, no MTA is known which does not support it (for historical compatibility).</dd> 
<dt><var>mime-allow-text-controls</var></dt> 
<dd>(Boolean) When sending messages, each part of the message is MIME-inspected in order to classify the ‘<code>Content-Type:</code>’ and ‘<code>Content-Transfer-Encoding:</code>’ (see <var>mime-encoding</var>) that is required to send this part over mail transport, i.e., a computation rather similar to what the <a href="/docs/linux/man/1-file/">file</a>(1) command produces when used with the ‘<code>--mime</code>’ option. <p>This classification however treats text files which are encoded in UTF-16 (seen for HTML files) and similar character sets as binary octet-streams, forcefully changing any ‘<code>text/plain</code>’ or ‘<code>text/html</code>’ specification to ‘<code>application/octet-stream</code>’: If that actually happens a yet unset charset MIME parameter is set to ‘<code>binary</code>’, effectively making it impossible for the receiving MUA to automatically interpret the contents of the part.</p> <p>If this variable is set, and the data was unambiguously identified as text data at first glance (by a ‘<code>.txt</code>’ or ‘<code>.html</code>’ file extension), then the original ‘<code>Content-Type:</code>’ will not be overwritten.</p> </dd> 
<dt><var>mime-alternative-favour-rich</var></dt> 
<dd>(Boolean) If this variable is set then rich MIME alternative parts (e.g., HTML) will be preferred in favour of included plain text versions when displaying messages, provided that a handler exists which produces output that can be (re)integrated into S-nail's normal visual display.</dd> 
<dt><var>mime-counter-evidence</var></dt> 
<dd>Normally the ‘<code>Content-Type:</code>’ field is used to decide how to handle MIME parts. Some MUAs, however, do not use The mime.types files (also see HTML mail and MIME attachments) or a similar mechanism to correctly classify content, but specify an unspecific MIME type (‘<code>application/octet-stream</code>’) even for plain text attachments. If this variable is set then S-nail will try to re-classify such MIME message parts, if possible, for example via a possibly existing attachment filename. A non-empty value may also be given, in which case a number is expected, actually a carrier of bits, best specified as a binary value, like ‘<code>0b1111</code>’.  <ul> <li>If bit two is set (counting from 1, decimal 2) then the detected <code>mimetype</code> will be carried along with the message and be used for deciding which MIME handler is to be used, for example; when displaying such a MIME part the part-info will indicate the overridden content-type by showing a plus sign ‘<code>+</code>’.</li> <li>If bit three is set (decimal 4) then the counter-evidence is always produced and a positive result will be used as the MIME type, even forcefully overriding the parts given MIME type.</li> <li>If bit four is set (decimal 8) as a last resort the actual content of ‘<code>application/octet-stream</code>’ parts will be inspected, so that data which looks like plain text can be treated as such. This mode is even more relaxed when data is to be displayed to the user or used as a message quote (data consumers which mangle data for display purposes, which includes masking of control characters, for example).</li> </ul> </dd> 
<dt><var>mime-encoding</var></dt> 
<dd>The MIME ‘<code>Content-Transfer-Encoding</code>’ to use in outgoing text messages and message parts, where applicable (7-bit clean text messages are without an encoding if possible):  <dl> 
<dt>‘<code>8bit</code>’</dt> 
<dd>(Or ‘<code>8b</code>’.) 8-bit transport effectively causes the raw data be passed through unchanged, but may cause problems when transferring mail messages over channels that are not ESMTP (RFC 1869) compliant. Also, several input data constructs are not allowed by the specifications and may cause a different transfer-encoding to be used. By established rules and popular demand occurrences of ‘<code>^From_</code>’ (see <var>mbox-rfc4155</var>) will be MBOXO quoted (prefixed with greater-than sign ‘<code>&gt;</code>’) instead of causing a non-destructive encoding like ‘<code>quoted-printable</code>’ to be chosen, unless context (like message signing) requires otherwise.</dd> 
<dt>‘<code>quoted-printable</code>’</dt> 
<dd>(Or ‘<code>qp</code>’.) Quoted-printable encoding is 7-bit clean and has the property that ASCII characters are passed through unchanged, so that an english message can be read as-is; it is also acceptable for other single-byte locales that share many characters with ASCII, for example ISO-8859-1. The encoding will cause a large overhead for messages in other character sets: for example it will require up to twelve (12) bytes to encode a single UTF-8 character of four (4) bytes. It is the default encoding.</dd> 
<dt>‘<code>base64</code>’</dt> 
<dd>(Or ‘<code>b64</code>’.) This encoding is 7-bit clean and will always be used for binary data. This encoding has a constant input:output ratio of 3:4, regardless of the character set of the input data it will encode three bytes of input to four bytes of output. This transfer-encoding is not human readable without performing a decoding step.</dd> </dl> </dd> 
<dt><var>mime-force-sendout</var></dt> 
<dd>(Boolean)[Option] Whenever it is not acceptable to fail sending out messages because of non-convertible character content this variable may be set. It will, as a last resort, classify the part content as ‘<code>application/octet-stream</code>’. Please refer to the section Character sets for the complete picture of character set conversion, and HTML mail and MIME attachments for how to internally or externally handle part content.</dd> 
<dt><var>mimetypes-load-control</var></dt> 
<dd>Can be used to control which of The mime.types files are loaded: if the letter ‘<code>u</code>’ is part of the option value, then the user's personal ~/.mime.types file will be loaded (if it exists); likewise the letter ‘<code>s</code>’ controls loading of the system wide /etc/mime.types; directives found in the user file take precedence, letter matching is case-insensitive. If this variable is not set S-nail will try to load both files. Incorporation of the S-nail-built-in MIME types cannot be suppressed, but they will be matched last (the order can be listed via <code>mimetype</code>). <p>More sources can be specified by using a different syntax: if the value string contains an equals sign ‘<code>=</code>’ then it is instead parsed as a comma-separated list of the described letters plus ‘<code>f=FILENAME</code>’ pairs; the given filenames will be expanded and loaded, and their content may use the extended syntax that is described in the section The mime.types files. Directives found in such files always take precedence (are prepended to the MIME type cache).</p> </dd> 
<dt><var>mta</var></dt> 
<dd>Select an alternate Mail-Transfer-Agent by either specifying the full pathname of an executable (a ‘<code>file://</code>’ prefix may be given), or [Option]ally a SMTP aka SUBMISSION protocol URL [v15-compat]:  <p><code>submissions://[user[:password]@]server[:port]</code></p> <p>([no v15-compat]: ‘<code>[smtp://]server[:port]</code>’.) The default has been chosen at compile time. MTA data transfers are always performed in asynchronous child processes, and without supervision unless either the <var>sendwait</var> or the <var>verbose</var> variable is set. Also see <var>mta-bcc-ok</var>. [Option]ally expansion of <a href="/docs/linux/man/5-aliases/">aliases</a>(5) can be performed by setting <var>mta-aliases</var>.</p> <p>For testing purposes there is the ‘<code>test</code>’ pseudo-MTA, which dumps to standard output or optionally to a file, and honours <var>mbox-fcc-and-pcc</var>:</p> <pre>$ echo text | s-nail -:/ -Smta=test -s ubject ex@am.ple
$ &lt;/dev/null s-nail -:/ -Smta=test://./xy ex@am.ple</pre> <p>For a file-based MTA it may be necessary to set <var>mta-argv0</var> in in order to choose the right target of a modern mailwrapper(8) environment. It will be passed command line arguments from several possible sources: from the variable <var>mta-arguments</var> if set, from the command line if given and the variable <var>expandargv</var> allows their use. Argument processing of the MTA will be terminated with a <code>--</code> separator.</p> <p>The otherwise occurring implicit usage of the following MTA command line arguments can be disabled by setting the boolean variable <var>mta-no-default-arguments</var> (which will also disable passing <code>--</code> to the MTA): <code>-i</code> (for not treating a line with only a dot ‘<code>.</code>’ character as the end of input), <code>-m</code> (shall the variable <var>metoo</var> be set) and <code>-v</code> (if the <var>verbose</var> variable is set); in conjunction with the <code>-r</code> command line option or <var>r-option-implicit</var> <code>-f</code> as well as possibly <code>-F</code> will (not) be passed.</p> <p>[Option]ally S-nail can send mail over SMTP aka SUBMISSION network connections to a single defined smart host by setting this variable to a SMTP or SUBMISSION URL (see On URL syntax and credential lookup). An authentication scheme can be specified via the variable chain <var>smtp-auth</var>. Encrypted network connections are [Option]ally available, the section Encrypted network communication should give an overview and provide links to more information on this. Note that with some mail providers it may be necessary to set the <var>smtp-hostname</var> variable in order to use a specific combination of <var>from</var>, <var>hostname</var> and <var>mta</var>. Network communication socket timeouts are configurable via <var>socket-connect-timeout</var>. All generated network traffic may be proxied over a SOCKS <var>socks-proxy</var>, it can be logged by setting <var>verbose</var> twice. The following SMTP variants may be used:</p> <ul> <li>The plain SMTP protocol (RFC 5321) that normally lives on the server port 25 and requires setting the <var>smtp-use-starttls</var> variable to enter a TLS encrypted session state. Assign a value like [v15-compat] ‘<code>smtp://[user[:password]@]server[:port]</code>’ ([no v15-compat] ‘<code>smtp://server[:port]</code>’) to choose this protocol.</li> <li>The so-called SMTPS which is supposed to live on server port 465 and is automatically TLS secured. Unfortunately it never became a standardized protocol and may thus not be supported by your hosts network service database – in fact the port number has already been reassigned to other protocols! <p>SMTPS is nonetheless a commonly offered protocol and thus can be chosen by assigning a value like [v15-compat] ‘<code>smtps://[user[:password]@]server[:port]</code>’ ([no v15-compat] ‘<code>smtps://server[:port]</code>’); due to the mentioned problems it is usually necessary to explicitly specify the port as ‘<code>:465</code>’, however.</p> </li> <li>The SUBMISSION protocol (RFC 6409) lives on server port 587 and is identically to the SMTP protocol from S-nail's point of view; it requires setting <var>smtp-use-starttls</var> to enter a TLS secured session state; e.g., [v15-compat] ‘<code>submission://[user[:password]@]server[:port]</code>’.</li> <li>The SUBMISSIONS protocol (RFC 8314) that lives on server port 465 and is TLS secured by default. It can be chosen by assigning a value like [v15-compat] ‘<code>submissions://[user[:password]@]server[:port]</code>’. Due to the problems mentioned for SMTPS above and the fact that SUBMISSIONS is new and a successor that lives on the same port as the historical engineering mismanagement named SMTPS, it is usually necessary to explicitly specify the port as ‘<code>:465</code>’.</li> </ul> </dd> 
<dt><var>mta-aliases</var></dt> 
<dd>[Option] If set to a path pointing to a text file in valid MTA (Postfix) <a href="/docs/linux/man/5-aliases/">aliases</a>(5) format, the file is loaded and cached (manageable with <code>mtaaliases</code>), and henceforth plain ‘<code>name</code>’ (see <var>expandaddr</var>) message receiver names are recursively expanded as a last expansion step, after the distribution lists which can be created with <code>alias</code>. Constraints on <a href="/docs/linux/man/5-aliases/">aliases</a>(5) content support: only local addresses (names) which are valid usernames (‘<code>[a-z_][a-z0-9_-]*[$]?</code>’) are treated as expandable aliases, and [v15 behaviour may differ] ‘<code>:include:/file/name</code>’ directives are not supported. By including ‘<code>-name</code>’ in <var>expandaddr</var> it can be asserted that only expanded names (mail addresses) are passed through to the MTA.</dd> 
<dt><var>mta-arguments</var></dt> 
<dd>Arguments to pass through to a file-based <var>mta</var> (Mail-Transfer-Agent), parsed according to Shell-style argument quoting into an array of arguments which will be joined onto MTA options from other sources, for example ‘<code>? wysh set mta-arguments='-t -X &quot;/tmp/my log&quot;'</code>’.</dd> 
<dt><var>mta-no-default-arguments</var></dt> 
<dd>(Boolean) Avoids passing standard command line options to a file-based <var>mta</var> (please see there).</dd> 
<dt><var>mta-no-receiver-arguments</var></dt> 
<dd>(Boolean) By default all receiver addresses will be passed as command line options to a file-based <var>mta</var>. Setting this variable disables this behaviour to aid those MTAs which employ special treatment of such arguments. Doing so can make it necessary to pass a <code>-t</code> via <var>mta-arguments</var>, to testify the MTA that it should use the passed message as a template.</dd> 
<dt><var>mta-argv0</var></dt> 
<dd>Many systems use a so-called mailwrapper(8) environment to ensure compatibility with <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1). This works by inspecting the name that was used to invoke the mail delivery system. If this variable is set then the mailwrapper (the program that is actually executed when calling the file-based <var>mta</var>) will treat its contents as that name.</dd> 
<dt><var>mta-bcc-ok</var></dt> 
<dd>(Boolean) In violation of RFC 5322 some MTAs do not remove ‘<code>Bcc:</code>’ header lines from transported messages after having noted the respective receivers for addressing purposes. (The MTAs Exim and Courier for example require the command line option <code>-t</code> to enforce removal.) Unless this is set corresponding receivers are addressed by protocol-specific means or MTA command line options only, the header itself is stripped before being sent over the wire.</dd> 
<dt><var>netrc-lookup-USER@HOST</var>, <var>netrc-lookup-HOST</var>, <var>netrc-lookup</var></dt> 
<dd>(Boolean)[v15-compat][Option] Used to control usage of the user's ~/.netrc file for lookup of account credentials, as documented in the section On URL syntax and credential lookup and for the command <code>netrc</code>; the section The .netrc file documents the file format. Also see <var>netrc-pipe</var>.</dd> 
<dt><var>netrc-pipe</var></dt> 
<dd>[v15-compat][Option] When ~/.netrc is loaded (see <code>netrc</code> and <var>netrc-lookup</var>) then S-nail will read the output of a shell pipe instead of the user's ~/.netrc file if this variable is set (to the desired shell command). This can be used to, for example, store ~/.netrc in encrypted form: ‘<code>? set netrc-pipe='gpg -qd ~/.netrc.pgp'</code>’.</dd> 
<dt><var>newfolders</var></dt> 
<dd>[Option] If this variable has the value ‘<code>maildir</code>’, newly created local folders will be in Maildir instead of MBOX format.</dd> 
<dt><var>newmail</var></dt> 
<dd>Checks for new mail in the current folder each time the prompt is shown. A Maildir folder must be re-scanned to determine if new mail has arrived. If this variable is set to the special value ‘<code>nopoll</code>’ then a Maildir folder will not be rescanned completely, but only timestamp changes are detected. Maildir folders are [Option]al.</dd> 
<dt><var>outfolder</var></dt> 
<dd>(Boolean) Causes a non-absolute filename specified in <var>record</var>, as well as the sender-based filenames of the <code>Copy</code>, <code>Save</code>, <code>Followup</code> and <code>followup</code> commands to be interpreted relative to the <var>folder</var> directory rather than relative to the current directory.</dd> 
<dt><var>on-account-cleanup-ACCOUNT</var>, <var>on-account-cleanup</var></dt> 
<dd>Macro hook which will be called once an <code>account</code> is left, as the very last step before unrolling per-account <code>localopts</code>. This hook is run even in case of fatal errors, including those generated by switching to the account as such, and it is advisable to perform only absolutely necessary actions, like cleaning up <code>alternates</code>, for example. The specialized form is used in favour of the generic one if found.</dd> 
<dt><var>on-compose-cleanup</var></dt> 
<dd>Macro hook which will be called after the message has been sent (or not, in case of failures), as the very last step before unrolling compose mode <code>localopts</code>. This hook is run even in case of fatal errors, and it is advisable to perform only absolutely necessary actions, like cleaning up <code>alternates</code>, for example. <p>For compose mode hooks that may affect the message content please see <var>on-compose-enter</var>, <var>on-compose-leave</var>, <var>on-compose-splice</var>. [v15 behaviour may differ] This hook exists because <code>alias</code>, <code>alternates</code>, <code>commandalias</code>, <code>shortcut</code>, to name a few, are neither covered by <code>localopts</code> nor by <code>local</code>: changes applied in compose mode will continue to be in effect thereafter.</p> </dd> 
<dt><var>on-compose-enter</var>, <var>on-compose-leave</var></dt> 
<dd>Macro hooks which will be called once compose mode is entered, and after composing has been finished, respectively; the exact order of the steps taken is documented for <code>~.</code>, one of the COMMAND ESCAPES. Context about the message being worked on can be queried via <code>digmsg</code>. <code>localopts</code> are enabled for these hooks, and changes on variables will be forgotten after the message has been sent. <var>on-compose-cleanup</var> can be used to perform other necessary cleanup steps. <p>Here is an example that injects a signature via <var>message-inject-tail</var>; instead using <var>on-compose-splice</var> to simply inject the file of desire via <code>~&lt;</code> or <code>~&lt;!</code> may be a better approach.</p> <pre>define t_ocl {
  vput ! i cat ~/.mysig
  if $? -eq 0
     vput csop message-inject-tail trim-end $i
  end

  # Alternatively
  readctl create ~/.mysig
  if $? -eq 0
    readall i
    if $? -eq 0
      vput csop message-inject-tail trim-end $i
    end
    readctl remove ~/.mysig
  end
}
set on-compose-leave=t_ocl</pre> </dd> 
<dt><var>on-compose-splice</var>, <var>on-compose-splice-shell</var></dt> 
<dd>These hooks run once the normal compose mode is finished, but before the <var>on-compose-leave</var> macro hook is called etc. Both hooks will be executed in a subprocess, with their input and output connected to S-nail such that they can act as if they would be an interactive user. The difference in between them is that the latter is a <code>SHELL</code> command, whereas the former is a normal <code>define</code>d macro, but which is restricted to a small set of commands (the <var>verbose</var> output of for example <code>list</code> will indicate said capability). <code>localopts</code> are enabled for these hooks (in the parent process), causing any setting to be forgotten after the message has been sent; <var>on-compose-cleanup</var> can be used to perform other cleanup as necessary. <p>During execution of these hooks S-nail will temporarily forget whether it has been started in interactive mode, (a restricted set of) COMMAND ESCAPES will always be available, and for guaranteed reproducibilities sake <var>escape</var> and <var>ifs</var> will be set to their defaults. The compose mode command <code>~^</code> has been especially designed for scriptability (via these hooks). The first line the hook will read on its standard input is the protocol version of said command escape, currently “0 0 2”: backward incompatible protocol changes have to be expected.</p> <p>Care must be taken to avoid deadlocks and other false control flow: if both involved processes wait for more input to happen at the same time, or one does not expect more input but the other is stuck waiting for consumption of its output, etc. There is no automatic synchronization of the hook: it will not be stopped automatically just because it, e.g., emits ‘<code>~x</code>’. The hooks will however receive a termination signal if the parent enters an error condition. [v15 behaviour may differ] Protection against and interaction with signals is not yet given; it is likely that in the future these scripts will be placed in an isolated session, which is signalled in its entirety as necessary.</p> <pre>define ocs_signature {
  read version
  echo '~&lt; ~/.mysig' # '~&lt;! fortune pathtofortunefile'
}
set on-compose-splice=ocs_signature

wysh set on-compose-splice-shell=$'\
  read version;\
  printf &quot;hello $version!  Headers: &quot;;\
  echo \'~^header list\';\
  read status result;\
  echo &quot;status=$status result=$result&quot;;\
  '

define ocsm {
  read version
  echo Splice protocol version is $version
  echo '~^h l'; read hl; vput csop es subs &quot;${hl}&quot; 0 1
  if &quot;$es&quot; != 2
    echoerr 'Cannot read header list'; echo '~x'; xit
  endif
  if &quot;$hl&quot; !%?case ' cc'
    echo '~^h i cc &quot;Diet is your &lt;mirr.or&gt;&quot;'; read es;\
      vput csop es substring &quot;${es}&quot; 0 1
    if &quot;$es&quot; != 2
      echoerr 'Cannot insert Cc: header'; echo '~x'
      # (no xit, macro finishes anyway)
    endif
  endif
}
set on-compose-splice=ocsm</pre> </dd> 
<dt><var>on-history-addition</var></dt> 
<dd>This hook will be called if an entry is about to be added to the <code>history</code> of the MLE, as documented in On terminal control and line editor. It will be called with three arguments: the first is the name of the input context (see <code>bind</code>), the second is either an empty string or the matching <var>history-gabby</var> type, and the third being the complete command line to be added. The entry will not be added to history if the hook uses a non-0 <code>return</code>. [v15 behaviour may differ] A future version will give the expanded command name as the third argument, followed by the tokenized command line as parsed in the remaining arguments, the first of which is the original unexpanded command name; i.e., one may do ‘<code><code>shift</code> 4</code>’ and will then be able to access the positional parameters as usual via <var>*</var>, <var>#</var>, <var>1</var> etc.</dd> 
<dt><var>on-main-loop-tick</var></dt> 
<dd>This hook will be called whenever the program's main event loop is about to read the next input line. Note variable and other changes it performs are not scoped as via <code>localopts</code>!</dd> 
<dt><var>on-program-exit</var></dt> 
<dd>This hook will be called when the program exits, whether via <code>exit</code> or <code>quit</code>, or because the send mode is done. <b>Note:</b> this runs late and so terminal settings etc. are already teared down.</dd> 
<dt><var>on-resend-cleanup</var></dt> 
<dd>[v15 behaviour may differ] Identical to <var>on-compose-cleanup</var>, but is only triggered by <code>resend</code>.</dd> 
<dt><var>on-resend-enter</var></dt> 
<dd>[v15 behaviour may differ] Identical to <var>on-compose-enter</var>, but is only triggered by <code>resend</code>; currently there is no <code>digmsg</code> support, for example.</dd> 
<dt><var>page</var></dt> 
<dd>(Boolean) If set, each message feed through the command given for <code>pipe</code> is followed by a formfeed character ‘<code>\f</code>’.</dd> 
<dt><var>password-USER@HOST</var>, <var>password-HOST</var>, <var>password</var></dt> 
<dd>[v15-compat] Variable chain that sets a password, which is used in case none has been given in the protocol and account-specific URL; as a last resort S-nail will ask for a password on the user's terminal if the authentication method requires a password. Specifying passwords in a startup file is generally a security risk; the file should be readable by the invoking user only.</dd> 
<dt><var>password-USER@HOST</var></dt> 
<dd>[no v15-compat] (see the chain above for [v15-compat]) Set the password for ‘<code>USER</code>’ when connecting to ‘<code>HOST</code>’. If no such variable is defined for a host, the user will be asked for a password on standard input. Specifying passwords in a startup file is generally a security risk; the file should be readable by the invoking user only.</dd> 
<dt><var>piperaw</var></dt> 
<dd>(Boolean) Send messages to the <code>pipe</code> command without performing MIME and character set conversions.</dd> 
<dt><var>pipe-EXTENSION</var></dt> 
<dd>Identical to <var>pipe-TYPE/SUBTYPE</var> except that ‘<code>EXTENSION</code>’ (normalized to lowercase using character mappings of the ASCII charset) denotes a file extension, for example ‘<code>xhtml</code>’. Handlers registered using this method take precedence.</dd> 
<dt><var>pipe-TYPE/SUBTYPE</var></dt> 
<dd>A MIME message part identified as ‘<code>TYPE/SUBTYPE</code>’ (case-insensitive, normalized to lowercase using character mappings of the ASCII charset) is displayed or quoted, its text is filtered through the value of this variable interpreted as a shell command. Unless noted only parts displayable as inline plain text (see <code>copiousoutput</code>) are covered, other MIME parts will only be considered by and for <code>mimeview</code>. <p>The special value question mark ‘<code>?</code>’ forces interpretation of the message part as plain text, for example ‘<code>set pipe-application/xml=?</code>’. (This can also be achieved by adding a MIME type-marker via <code>mimetype</code>.) [Option]ally MIME type handlers may be defined via The Mailcap files to which should be referred to for documentation of flags like <code>copiousoutput</code>. Question mark is indeed a trigger character to indicate flags that adjust behaviour and usage of the rest of the value, the shell command, for example:</p> <pre>? set pipe-X/Y='?!++=? vim ${MAILX_FILENAME_TEMPORARY}'</pre>  <dl> 
<dt>‘<code>*</code>’</dt> 
<dd>The command output can be reintegrated into this MUA's normal processing: <code>copiousoutput</code>. Implied when using a plain ‘<code></code>’.</dd> 
<dt>‘<code>#</code>’</dt> 
<dd>Only use this handler for display, not for quoting a message: <code>x-mailx-noquote</code>.</dd> 
<dt>‘<code>&amp;</code>’</dt> 
<dd>Run the command asynchronously, do not wait for the handler to exit: <code>x-mailx-async</code>. The standard output of the command will go to /dev/null.</dd> 
<dt>‘<code>!</code>’</dt> 
<dd>The command must be run on an interactive terminal, the terminal will temporarily be released for it to run: <code>needsterminal</code>.</dd> 
<dt>‘<code>+</code>’</dt> 
<dd>Request creation of a zero-sized temporary file, the absolute pathname of which will be made accessible via the environment variable <code>MAILX_FILENAME_TEMPORARY</code>: <code>x-mailx-tmpfile</code>. If given twice then the file will be unlinked automatically by S-nail when the command loop is entered again at latest: <code>x-mailx-tmpfile-unlink</code>; it is an error to use automatic deletion in conjunction with <code>x-mailx-async</code>.</dd> 
<dt>‘<code>=</code>’</dt> 
<dd>Normally the MIME part content is passed to the handler via standard input; with this the data will instead be written into <code>MAILX_FILENAME_TEMPORARY</code> (<code>x-mailx-tmpfile-fill</code>), the creation of which is implied; in order to cause automatic deletion of the temporary file two plus signs ‘<code>++</code>’ still have to be used.</dd> 
<dt>‘<code>t</code>’</dt> 
<dd>Text type-marker: display this as normal plain text (for type-markers: The mime.types files). Identical to only giving plain ‘<code>?</code>’, implies <code>copiousoutput</code>.</dd> 
<dt>‘<code>h</code>’</dt> 
<dd>[Option] HTML type-marker: display via built-in HTML-to-text filter. Implies <code>copiousoutput</code>.</dd> 
<dt>‘<code>?</code>’</dt> 
<dd>To avoid ambiguities with normal shell command content another question mark can be used to forcefully terminate interpretation of remaining characters. (Any character not in this list will have the same effect.)</dd> </dl> <p>Some information about the MIME part to be displayed is embedded into the environment of the shell command:</p>  <dl> 
<dt><code>MAILX_CONTENT</code></dt> 
<dd>The MIME content-type of the part, if known, the empty string otherwise.</dd> 
<dt><code>MAILX_CONTENT_EVIDENCE</code></dt> 
<dd>If <var>mime-counter-evidence</var> includes the carry-around-bit (2), then this will be set to the detected MIME content-type; not only then identical to <code>MAILX_CONTENT</code> otherwise.</dd> 
<dt><code>MAILX_EXTERNAL_BODY_URL</code></dt> 
<dd>MIME parts of type ‘<code>message/external-body access-type=url</code>’ will store the access URL in this variable, it is empty otherwise. URL targets should not be activated automatically, without supervision.</dd> 
<dt><code>MAILX_FILENAME</code></dt> 
<dd>The filename, if any is set, the empty string otherwise.</dd> 
<dt><code>MAILX_FILENAME_GENERATED</code></dt> 
<dd>A random string.</dd> 
<dt><code>MAILX_FILENAME_TEMPORARY</code></dt> 
<dd>If temporary file creation has been requested through the command prefix this variable will be set and contain the absolute pathname of the temporary file.</dd> </dl> </dd> 
<dt><var>pop3-auth-USER@HOST</var>, <var>pop3-auth-HOST</var>, <var>pop3-auth</var></dt> 
<dd>[Option][v15-compat] Variable chain that sets the POP3 authentication method. Supported are the default ‘<code>plain</code>’, [v15-compat] ‘<code>oauthbearer</code>’ (see FAQ entry But, how about XOAUTH2 / OAUTHBEARER?), as well as [v15-compat] ‘<code>external</code>’ and ‘<code>externanon</code>’ for TLS secured connections which pass a client certificate via <var>tls-config-pairs</var>. There may be the [Option]al method [v15-compat] ‘<code>gssapi</code>’. ‘<code>externanon</code>’ does not need any user credentials, ‘<code>external</code>’ and ‘<code>gssapi</code>’ need a <var>user</var>, the remains also require a <var>password</var>. ‘<code>externanon</code>’ solely builds upon the credentials passed via a client certificate, and is usually the way to go since tested servers do not actually follow RFC 4422, and fail if additional credentials are actually passed. Unless <var>pop3-no-apop</var> is set the ‘<code>plain</code>’ method will [Option]ally be replaced with APOP if possible (see there).</dd> 
<dt><var>pop3-bulk-load-USER@HOST</var>, <var>pop3-bulk-load-HOST</var>, <var>pop3-bulk-load</var></dt> 
<dd>(Boolean)[Option] When accessing a POP3 server S-nail loads the headers of the messages, and only requests the message bodies on user request. For the POP3 protocol this means that the message headers will be downloaded twice. If this variable is set then S-nail will download only complete messages from the given POP3 server(s) instead.</dd> 
<dt><var>pop3-keepalive-USER@HOST</var>, <var>pop3-keepalive-HOST</var>, <var>pop3-keepalive</var></dt> 
<dd>[Option] POP3 servers close the connection after a period of inactivity; the standard requires this to be at least 10 minutes, but practical experience may vary. Setting this variable to a numeric value greater than ‘<code>0</code>’ causes a ‘<code>NOOP</code>’ command to be sent each value seconds if no other operation is performed.</dd> 
<dt><var>pop3-no-apop-USER@HOST</var>, <var>pop3-no-apop-HOST</var>, <var>pop3-no-apop</var></dt> 
<dd>(Boolean)[Option] Unless this variable is set the MD5 based ‘<code>APOP</code>’ authentication method will be used instead of a chosen ‘<code>plain</code>’ <var>pop3-auth</var> when connecting to a POP3 server that advertises support. The advantage of ‘<code>APOP</code>’ is that only a single packet is sent for the user/password tuple. (Originally also that the password is not sent in clear text over the wire, but for one MD5 does not any longer offer sufficient security, and then today transport is almost ever TLS secured.) Note that <var>pop3-no-apop-HOST</var> requires [v15-compat].</dd> 
<dt><var>pop3-use-starttls-USER@HOST</var>, <var>pop3-use-starttls-HOST</var>, <var>pop3-use-starttls</var></dt> 
<dd>(Boolean)[Option] Causes S-nail to issue a ‘<code>STLS</code>’ command to make an unencrypted POP3 session TLS encrypted. This functionality is not supported by all servers, and is not used if the session is already encrypted by the POP3S method. Note that <var>pop3-use-starttls-HOST</var> requires [v15-compat].</dd> 
<dt><var>posix</var></dt> 
<dd>(Boolean) This flag enables POSIX mode, which changes behaviour of S-nail where that deviates from standardized behaviour. It is automatically squared with the environment variable <code>POSIXLY_CORRECT</code>, changing the one will adjust the other. The following behaviour is covered and enforced by this mechanism:  <ul> <li>In non-interactive mode, any error encountered while loading resource files during program startup will cause a program exit, whereas in interactive mode such errors will stop loading of the currently loaded (stack of) file(s, i.e., recursively). These exits can be circumvented on a per-command base by using <code>ignerr</code>, one of the Command modifiers, for each command which shall be allowed to fail.</li> <li><code>alternates</code> will replace the list of alternate addresses instead of appending to it. In addition alternates will only be honoured for any sort of message <code>reply</code>, and for aliases.</li> <li>The variable inserting COMMAND ESCAPES <code>~A</code>, <code>~a</code>, <code>~I</code> and <code>~i</code> will expand embedded character sequences ‘<code>\t</code>’ horizontal tabulator and ‘<code>\n</code>’ line feed. [v15 behaviour may differ] For compatibility reasons this step will always be performed.</li> <li>Reading in messages via <code>~f</code> (COMMAND ESCAPES) will use the ‘<code>type</code>’ not the ‘<code>forward</code>’ <code>headerpick</code> selection.</li> <li>Upon changing the active <code>folder</code> no summary of <code>headers</code> will be displayed even if <var>header</var> is set.</li> <li>Setting <var>ignoreeof</var> implies the behaviour described by <var>dot</var>.</li> <li>The variable <var>keep</var> is extended to cover any empty mailbox, not only empty primary system mailboxes: they will be removed when they are left in empty state otherwise.</li> <li>Each command has an exit <var>?</var> and error <var>!</var> status that overwrites that of the last command. In POSIX mode the program exit status will signal failure regardless unless all messages were successfully sent out to the <var>mta</var>; also see <var>sendwait</var>.</li> </ul> </dd> 
<dt><var>print-alternatives</var></dt> 
<dd>(Boolean) When a MIME message part of type ‘<code>multipart/alternative</code>’ is displayed and it contains a subpart of type ‘<code>text/plain</code>’, other parts are normally discarded. Setting this variable causes all subparts to be displayed, just as if the surrounding part was of type ‘<code>multipart/mixed</code>’.</dd> 
<dt><var>prompt</var></dt> 
<dd>The string used as a prompt in interactive mode. Whenever the variable is evaluated the value is treated as if specified within dollar-single-quotes (see Shell-style argument quoting). This (post-assignment, i.e., second) expansion can be used to embed status information, for example <var>?</var>, <var>!</var>, <var>account</var> or <var>mailbox-display</var>. <p>In order to embed characters which should not be counted when calculating the visual width of the resulting string, enclose the characters of interest in a pair of reverse solidus escaped brackets: ‘<code>\[\E[0m\]</code>’; a slot for coloured prompts is also available with the [Option]al command <code>colour</code>. Prompting may be prevented by setting this to the null string (aka ‘<code>set noprompt</code>’).</p> </dd> 
<dt><var>prompt2</var></dt> 
<dd>This string is used for secondary prompts, but is otherwise identical to <var>prompt</var>. The default is ‘<code>.. </code>’.</dd> 
<dt><var>quiet</var></dt> 
<dd>(Boolean) Suppresses the printing of the version when first invoked.</dd> 
<dt><var>quote</var></dt> 
<dd>If set messages processed by variants of <code>followup</code> and <code>reply</code> will start with the original message, lines of which prefixed by <var>indentprefix</var>, taking into account <var>quote-chars</var> and <var>quote-fold</var>. No headers will be quoted when set without value or for ‘<code>noheading</code>’, for ‘<code>headers</code>’ the ‘<code>type</code>’ <code>headerpick</code> selection will be included in the quote, ‘<code>allbodies</code>’ embeds the (body) contents of all MIME parts, and ‘<code>allheaders</code>’ also includes all headers. The quoted message will be enclosed by the expansions of <var>quote-inject-head</var> and <var>quote-inject-tail</var>. Also see <var>quote-add-cc</var>, <var>quote-as-attachment</var> and <code>~Q</code>, one of the COMMAND ESCAPES.</dd> 
<dt><var>quote-add-cc</var></dt> 
<dd>(Boolean) Whether senders of messages quoted via <code>~Q</code> shall be made members of the carbon copies ‘<code>Cc:</code>’ list.</dd> 
<dt><var>quote-as-attachment</var></dt> 
<dd>(Boolean) Add the original message in its entirety as a ‘<code>message/rfc822</code>’ MIME attachment when replying to a message. Note this works regardless of the setting of <var>quote</var>.</dd> 
<dt><var>quote-chars</var></dt> 
<dd>Can be set to a string consisting of non-whitespace ASCII characters which shall be treated as quotation leaders, the default being ‘<code>&gt;|}:</code>’.</dd> 
<dt><var>quote-fold</var></dt> 
<dd>[Option] Can be set in addition to <var>indentprefix</var>, and creates a more fancy quotation in that leading quotation characters (<var>quote-chars</var>) are compressed and overlong lines are folded. <var>quote-fold</var> can be set to either one, two or three (space separated) numeric values, which are interpreted as the maximum (goal) and the minimum line length, respectively, in a spirit rather equal to the <a href="/docs/linux/man/1-fmt/">fmt</a>(1) program, but line- instead of paragraph-based. The third value is used as the maximum line length instead of the first if no better break point can be found; it is ignored unless it is larger than the minimum and smaller than the maximum. If not set explicitly the minimum will reflect the goal algorithmically. The goal cannot be smaller than the length of <var>indentprefix</var> plus some additional pad; necessary adjustments take place silently.</dd> 
<dt><var>quote-inject-head</var>, <var>quote-inject-tail</var></dt> 
<dd>The strings to put before and after the text of a <var>quote</var>d message, if non-empty, and respectively. The former defaults to ‘<code>%f wrote:\n\n</code>’. Special format directives will be expanded if possible, and if so configured the output will be folded according to <var>quote-fold</var>. Format specifiers in the given strings start with a percent sign ‘<code>%</code>’ and expand values of the original message, unless noted otherwise. Note that names and addresses are not subject to the setting of <var>showto</var>. Valid format specifiers are:  <dl> 
<dt>‘<code>%%</code>’</dt> 
<dd>A plain percent sign.</dd> 
<dt>‘<code>%a</code>’</dt> 
<dd>The address(es) of the sender(s).</dd> 
<dt>‘<code>%d</code>’</dt> 
<dd>The date found in the ‘<code>Date:</code>’ header of the message when <var>datefield</var> is set (the default), otherwise the date when the message was received. Formatting can be controlled by assigning a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string to <var>datefield</var> (and <var>datefield-markout-older</var>).</dd> 
<dt>‘<code>%f</code>’</dt> 
<dd>The full name(s) (name and address, as given) of the sender(s).</dd> 
<dt>‘<code>%i</code>’</dt> 
<dd>The ‘<code>Message-ID:</code>’.</dd> 
<dt>‘<code>%n</code>’</dt> 
<dd>The real name(s) of the sender(s) if there is one and <var>showname</var> allows usage, the address(es) otherwise.</dd> 
<dt>‘<code>%r</code>’</dt> 
<dd>The senders real name(s) if there is one, the address(es) otherwise.</dd> </dl> </dd> 
<dt><var>r-option-implicit</var></dt> 
<dd>(Boolean) Setting this option evaluates the contents of <var>from</var> (or, if that contains multiple addresses, <var>sender</var>) and passes the results onto the used (file-based) MTA as described for the <code>-r</code> option (empty argument case).</dd> 
<dt><var>recipients-in-cc</var></dt> 
<dd>(Boolean) When doing a <code>reply</code>, the original ‘<code>From:</code>’ and ‘<code>To:</code>’ as well as addressees which possibly came in via ‘<code>Reply-To:</code>’ and ‘<code>Mail-Followup-To:</code>’ are by default merged into the new ‘<code>To:</code>’. If this variable is set a sensitive algorithm tries to place in ‘<code>To:</code>’ only the sender of the message being replied to, others are placed in ‘<code>Cc:</code>’.</dd> 
<dt><var>record</var></dt> 
<dd>Unless this variable is defined, no copies of outgoing mail will be saved. If defined it gives the pathname, subject to the usual Filename transformations, of a folder where all new, replied-to or forwarded messages are saved: when saving to this folder fails the message is not sent, but instead <var>save</var>d to <code>DEAD</code>. The standard defines that relative (fully expanded) paths are to be interpreted relative to the current directory (<code>cwd</code>), to force interpretation relative to <var>folder</var> <var>outfolder</var> needs to be set in addition.</dd> 
<dt><var>record-files</var></dt> 
<dd>(Boolean) If this variable is set the meaning of <var>record</var> will be extended to cover messages which target only file and pipe recipients (see <var>expandaddr</var>). These address types will not appear in recipient lists unless <var>add-file-recipients</var> is also set.</dd> 
<dt><var>record-resent</var></dt> 
<dd>(Boolean) If this variable is set the meaning of <var>record</var> will be extended to also cover the <code>resend</code> and <code>Resend</code> commands.</dd> 
<dt><var>reply-in-same-charset</var></dt> 
<dd>(Boolean) If this variable is set S-nail first tries to use the same character set of the original message for replies. If this fails, the mechanism described in Character sets is evaluated as usual.</dd> 
<dt><var>reply-strings</var></dt> 
<dd>Can be set to a comma-separated list of (case-insensitive according to ASCII rules) strings which shall be recognized in addition to the built-in strings as ‘<code>Subject:</code>’ reply message indicators – built-in are ‘<code>Re:</code>’, which is mandated by RFC 5322, as well as the german ‘<code>Aw:</code>’, ‘<code>Antw:</code>’, and the ‘<code>Wg:</code>’ which often has been seen in the wild; I.e., the separating colon has to be specified explicitly.</dd> 
<dt><var>reply-to</var></dt> 
<dd>A list of addresses to put into the ‘<code>Reply-To:</code>’ field of the message header. Members of this list are handled as if they were in the <code>alternates</code> list.</dd> 
<dt><var>replyto</var></dt> 
<dd>[Obsolete] Variant of <var>reply-to</var>.</dd> 
<dt><var>reply-to-honour</var></dt> 
<dd>Controls whether a ‘<code>Reply-To:</code>’ header is honoured when replying to a message via <code>reply</code> or <code>Lreply</code>. This is a quadoption; if set without a value it defaults to “yes”.</dd> 
<dt><var>reply-to-swap-in</var></dt> 
<dd>Standards like DKIM and (in conjunction with) DMARC caused many Mailing lists to use sender address rewriting in the style of ‘<code>Name via List &lt;list@address&gt;</code>’, where the original sender address often being placed in ‘<code>Reply-To:</code>’. If this is set and a ‘<code>Reply-To:</code>’ exists, and consists of only one addressee (!), then that is used in place of the pretended sender. This works independently from <var>reply-to-honour</var>. The optional value, a comma-separated list of strings, offers more fine-grained control on when swapping shall be used; for now supported is <var>mlist</var>, here swapping occurs if the sender is a mailing-list as defined by <code>mlist</code>.</dd> 
<dt><var>rfc822-body-from_</var></dt> 
<dd>(Boolean) This variable can be used to force displaying a so-called ‘<code>From_</code>’ line for messages that are embedded into an envelope mail via the ‘<code>message/rfc822</code>’ MIME mechanism, for more visual convenience, also see <var>mbox-rfc4155</var>.</dd> 
<dt><var>save</var></dt> 
<dd>(Boolean) Enable saving of (partial) messages in <code>DEAD</code> upon interrupt or delivery error.</dd> 
<dt><var>screen</var></dt> 
<dd>The number of lines that represents a “screenful” of lines, used in <code>headers</code> summary display, <code>from</code> <code>search</code>ing, message <code>top</code>line display and scrolling via <code>z</code>. If this variable is not set S-nail falls back to a calculation based upon the detected terminal window size and the baud rate: the faster the terminal, the more will be shown. Overall screen dimensions and pager usage is influenced by the environment variables <code>COLUMNS</code> and <code>LINES</code> and the variable <var>crt</var>.</dd> 
<dt><var>searchheaders</var></dt> 
<dd>(Boolean) Expand message list specifiers in the form ‘<code>/x:y</code>’ to all messages containing the substring “y” in the header field ‘<code>x</code>’. The string search is case insensitive.</dd> 
<dt><var>sendcharsets</var></dt> 
<dd>[Option] A comma-separated list of character set names that can be used in outgoing internet mail. The value of the variable <var>charset-8bit</var> is automatically appended to this list of character sets. If no character set conversion capabilities are compiled into S-nail then the only supported charset is <var>ttycharset</var>. Also see <var>sendcharsets-else-ttycharset</var> and refer to the section Character sets for the complete picture of character set conversion in S-nail.</dd> 
<dt><var>sendcharsets-else-ttycharset</var></dt> 
<dd>(Boolean)[Option] If this variable is set, but <var>sendcharsets</var> is not, then S-nail acts as if <var>sendcharsets</var> had been set to the value of the variable <var>ttycharset</var>. In effect this combination passes through the message data in the character set of the current locale encoding: therefore mail message text will be (assumed to be) in ISO-8859-1 encoding when send from within a ISO-8859-1 locale, and in UTF-8 encoding when send from within an UTF-8 locale. <p>The 8-bit fallback <var>charset-8bit</var> never comes into play as <var>ttycharset</var> is implicitly assumed to be 8-bit and capable to represent all files the user may specify (as is the case when no character set conversion support is available in S-nail and the only supported character set is <var>ttycharset</var>, see Character sets). This might be a problem for scripts which use the suggested ‘<code>LC_ALL=C</code>’ setting, since in this case the character set is US-ASCII by definition, so that it is better to also override <var>ttycharset</var>, then; and/or do something like the following in the resource file:</p> <pre># Avoid ASCII &quot;propagates to 8-bit&quot; when scripting
\if ! t &amp;&amp; &quot;$LC_ALL&quot; != C &amp;&amp; &quot;$LC_CTYPE&quot; != C
  \set sendcharsets-else-ttycharset
\end</pre> </dd> 
<dt><var>sender</var></dt> 
<dd>An address that is put into the ‘<code>Sender:</code>’ field of outgoing messages, quoting RFC 5322: the mailbox of the agent responsible for the actual transmission of the message. This field should normally not be used unless the <var>from</var> field contains more than one address, on which case it is required. [v15 behaviour may differ] Please expect automatic management of the <var>from</var> and <var>sender</var> relationship. Dependent on the context this address is handled as if it were in the list of <code>alternates</code>. Also see <code>-r</code>, <var>r-option-implicit</var>.</dd> 
<dt><var>sendmail</var></dt> 
<dd>[Obsolete] Predecessor of <var>mta</var>.</dd> 
<dt><var>sendmail-arguments</var></dt> 
<dd>[Obsolete] Predecessor of <var>mta-arguments</var>.</dd> 
<dt><var>sendmail-no-default-arguments</var></dt> 
<dd>[Obsolete](Boolean) Predecessor of <var>mta-no-default-arguments</var>.</dd> 
<dt><var>sendmail-progname</var></dt> 
<dd>[Obsolete] Predecessor of <var>mta-argv0</var>.</dd> 
<dt><var>sendwait</var></dt> 
<dd>Sending messages to the chosen <var>mta</var> or to command-pipe receivers (see On sending mail, and non-interactive mode) will be performed asynchronously. This means that only startup errors of the respective program will be recognizable, but no delivery errors. Also, no guarantees can be made as to when the respective program will actually run, as well as to when they will have produced output. <p>If this variable is set then child program exit is waited for, and its exit status code is used to decide about success. Remarks: in conflict with the POSIX standard this variable is built-in to be initially set. Another difference is that it can have a value, which is interpreted as a comma-separated list of case-insensitive strings naming specific subsystems for which synchronousness shall be ensured (only). Possible values are ‘<code>mta</code>’ for <var>mta</var> delivery, and ‘<code>pcc</code>’ for command-pipe receivers.</p> </dd> 
<dt><var>showlast</var></dt> 
<dd>(Boolean) This setting causes S-nail to start at the last message instead of the first one when opening a mail folder, as well as with <code>from</code> and <code>headers</code>.</dd> 
<dt><var>showname</var></dt> 
<dd>(Boolean) Causes S-nail to use the sender's real name instead of the plain address in the header field summary and in message specifications.</dd> 
<dt><var>showto</var></dt> 
<dd>(Boolean) Causes the recipient of the message to be shown in the header summary if the message was sent by the user.</dd> 
<dt><var>Sign</var></dt> 
<dd>The value backing <code>~A</code>, one of the COMMAND ESCAPES. Also see <var>message-inject-tail</var>, <var>on-compose-leave</var> and <var>on-compose-splice</var>.</dd> 
<dt><var>sign</var></dt> 
<dd>The value backing <code>~a</code>, one of the COMMAND ESCAPES. Also see <var>message-inject-tail</var>, <var>on-compose-leave</var> and <var>on-compose-splice</var>.</dd> 
<dt><var>signature</var></dt> 
<dd>[Obsolete] Please use <var>on-compose-splice</var> or <var>on-compose-splice-shell</var> or <var>on-compose-leave</var> and (if necessary) <var>message-inject-tail</var> instead!</dd> 
<dt><var>skipemptybody</var></dt> 
<dd>(Boolean) If an outgoing message has an empty first or only message part, do not send, but discard it, successfully (also see the command line option <code>-E</code>).</dd> 
<dt><var>smime-ca-dir</var>, <var>smime-ca-file</var></dt> 
<dd>[Option] Specify the location of trusted CA certificates in PEM (Privacy Enhanced Mail) for the purpose of verification of S/MIME signed messages. <var>tls-ca-dir</var> documents the necessary preparation steps to use the former. The set of CA certificates which are built into the TLS library can be explicitly turned off by setting <var>smime-ca-no-defaults</var>, and further fine-tuning is possible via <var>smime-ca-flags</var>.</dd> 
<dt><var>smime-ca-flags</var></dt> 
<dd>[Option] Can be used to fine-tune behaviour of the X509 CA certificate storage, and the certificate verification that is used. The actual values and their meanings are documented for <var>tls-ca-flags</var>.</dd> 
<dt><var>smime-ca-no-defaults</var></dt> 
<dd>(Boolean)[Option] Do not load the default CA locations that are built into the used to TLS library to verify S/MIME signed messages.</dd> 
<dt><var>smime-cipher-USER@HOST</var>, <var>smime-cipher</var></dt> 
<dd>[Option] Specifies the cipher to use when generating S/MIME encrypted messages (for the specified account). RFC 5751 mandates a default of ‘<code>aes128</code>’ (AES-128 CBC). Possible values are (case-insensitive and) in decreasing cipher strength: ‘<code>aes256</code>’ (AES-256 CBC), ‘<code>aes192</code>’ (AES-192 CBC), ‘<code>aes128</code>’ (AES-128 CBC), ‘<code>des3</code>’ (DES EDE3 CBC, 168 bits; default if ‘<code>aes128</code>’ is not available) and ‘<code>des</code>’ (DES CBC, 56 bits). <p>The actually available cipher algorithms depend on the cryptographic library that S-nail uses. [Option] Support for more cipher algorithms may be available through dynamic loading via <a href="/docs/linux/man/3-evp_get_cipherbyname/">EVP_get_cipherbyname</a>(3) (OpenSSL) if S-nail has been compiled to support this.</p> </dd> 
<dt><var>smime-crl-dir</var></dt> 
<dd>[Option] Specifies a directory that contains files with CRLs in PEM format to use when verifying S/MIME messages.</dd> 
<dt><var>smime-crl-file</var></dt> 
<dd>[Option] Specifies a file that contains a CRL in PEM format to use when verifying S/MIME messages.</dd> 
<dt><var>smime-encrypt-USER@HOST</var></dt> 
<dd>[Option] If this variable is set, messages send to the given receiver are encrypted before sending. The value of the variable must be set to the name of a file that contains a certificate in PEM format. <p>If a message is sent to multiple recipients, each of them for whom a corresponding variable is set will receive an individually encrypted message; other recipients will continue to receive the message in plain text unless the <var>smime-force-encryption</var> variable is set. It is recommended to sign encrypted messages, i.e., to also set the <var>smime-sign</var> variable. <var>content-description-smime-message</var> will be inspected for messages which become encrypted.</p> </dd> 
<dt><var>smime-force-encryption</var></dt> 
<dd>(Boolean)[Option] Causes S-nail to refuse sending unencrypted messages.</dd> 
<dt><var>smime-sign</var></dt> 
<dd>(Boolean)[Option] S/MIME sign outgoing messages with the user's (<var>from</var>) private key and include the users certificate as a MIME attachment. Signing a message enables a recipient to verify that the sender used a valid certificate, that the email addresses in the certificate match those in the message header and that the message content has not been altered. It does not change the message text, and people will be able to read the message as usual. <var>content-description-smime-signature</var> will be inspected. Also see <var>smime-sign-cert</var>, <var>smime-sign-include-certs</var> and <var>smime-sign-digest</var>.</dd> 
<dt><var>smime-sign-cert-USER@HOST</var>, <var>smime-sign-cert</var></dt> 
<dd>[Option] Points to a file in PEM format. For the purpose of signing and decryption this file needs to contain the user's private key, followed by his certificate. <p>For message signing ‘<code>USER@HOST</code>’ is always derived from the value of <var>from</var> (or, if that contains multiple addresses, <var>sender</var>). For the purpose of encryption the recipients public encryption key (certificate) is expected; the command <code>certsave</code> can be used to save certificates of signed messages (the section Signed and encrypted messages with S/MIME gives some details). This mode of operation is usually driven by the specialized form.</p> <p>When decrypting messages the account is derived from the recipient fields (‘<code>To:</code>’ and ‘<code>Cc:</code>’) of the message, which are searched for addresses for which such a variable is set. S-nail always uses the first address that matches, so if the same message is sent to more than one of the user addresses using different encryption keys, decryption might fail.</p> <p>Password-encrypted keys may be used for signing and decryption. Automated password lookup is possible via the “pseudo-hosts” ‘<code>USER@HOST.smime-cert-key</code>’ for the private key, and ‘<code>USER@HOST.smime-cert-cert</code>’ for the certificate stored in the same file. For example, the hypothetical address ‘<code>bob@exam.ple</code>’ could be driven with a private key / certificate pair path defined in <var>smime-sign-cert-bob@exam.ple</var>, and the needed passwords would then be looked up as ‘<code>bob@exam.ple.smime-cert-key</code>’ and ‘<code>bob@exam.ple.smime-cert-cert</code>’. When decrypting the value of <var>from</var> will be tried as a fallback to provide the necessary ‘<code>USER@HOST</code>’. To include intermediate certificates, use <var>smime-sign-include-certs</var>. The possible password sources are documented in On URL syntax and credential lookup.</p> </dd> 
<dt><var>smime-sign-digest-USER@HOST</var>, <var>smime-sign-digest</var></dt> 
<dd>[Option] Specifies the message digest to use when signing S/MIME messages. Please remember that for this use case ‘<code>USER@HOST</code>’ refers to the variable <var>from</var> (or, if that contains multiple addresses, <var>sender</var>). The available algorithms depend on the used cryptographic library, but at least one usable built-in algorithm is ensured as a default. If possible the standard RFC 5751 will be violated by using ‘<code>SHA512</code>’ instead of the mandated ‘<code>SHA1</code>’ due to security concerns. This variable is ignored for very old (released before 2010) cryptographic libraries which do not offer the necessary interface: it will be logged if that happened. <p>S-nail will try to add built-in support for the following message digests, names are case-insensitive: ‘<code>BLAKE2b512</code>’, ‘<code>BLAKE2s256</code>’, ‘<code>SHA3-512</code>’, ‘<code>SHA3-384</code>’, ‘<code>SHA3-256</code>’, ‘<code>SHA3-224</code>’, as well as the widely available ‘<code>SHA512</code>’, ‘<code>SHA384</code>’, ‘<code>SHA256</code>’, ‘<code>SHA224</code>’, and the proposed insecure ‘<code>SHA1</code>’, finally ‘<code>MD5</code>’. More digests may [Option]ally be available through dynamic loading via the OpenSSL function <a href="/docs/linux/man/3-evp_get_digestbyname/">EVP_get_digestbyname</a>(3).</p> </dd> 
<dt><var>smime-sign-include-certs-USER@HOST</var>, <var>smime-sign-include-certs</var></dt> 
<dd>[Option] If used, this is supposed to a consist of a comma-separated list of files, each of which containing a single certificate in PEM format to be included in the S/MIME message in addition to the <var>smime-sign-cert</var> certificate. This can be used to include intermediate certificates of the certificate authority, in order to allow the receiver's S/MIME implementation to perform a verification of the entire certificate chain, starting from a local root certificate, over the intermediate certificates, down to the <var>smime-sign-cert</var>. Even though top level certificates may also be included in the chain, they will not be used for the verification on the receiver's side. <p>For the purpose of the mechanisms involved here, ‘<code>USER@HOST</code>’ refers to the content of the internal variable <var>from</var> (or, if that contains multiple addresses, <var>sender</var>). The pseudo-host ‘<code>USER@HOST.smime-include-certs</code>’ will be used for performing password lookups for these certificates, shall they have been given one, therefore the lookup can be automated via the mechanisms described in On URL syntax and credential lookup.</p> </dd> 
<dt><var>smime-sign-message-digest-USER@HOST</var>, <var>smime-sign-message-digest</var></dt> 
<dd>[Obsolete][Option] Predecessor(s) of <var>smime-sign-digest</var>.</dd> 
<dt><var>smtp</var></dt> 
<dd>[Obsolete][Option] To use the built-in SMTP transport, specify a SMTP URL in <var>mta</var>. [v15 behaviour may differ] For compatibility reasons a set <var>smtp</var> is used in preference of <var>mta</var>.</dd> 
<dt><var>smtp-auth-USER@HOST</var>, <var>smtp-auth-HOST</var>, <var>smtp-auth</var></dt> 
<dd>[Option] Variable chain that controls the SMTP <var>mta</var> authentication method, possible values are ‘<code>none</code>’ ([no v15-compat] default), ‘<code>plain</code>’ ([v15-compat] default), ‘<code>login</code>’, [v15-compat] ‘<code>oauthbearer</code>’ (see FAQ entry But, how about XOAUTH2 / OAUTHBEARER?) as well as [v15-compat] ‘<code>external</code>’ and ‘<code>externanon</code>’ for TLS secured connections which pass a client certificate via <var>tls-config-pairs</var>. There may be the [Option]al methods ‘<code>cram-md5</code>’ and ‘<code>gssapi</code>’. ‘<code>none</code>’ and ‘<code>externanon</code>’ do not need any user credentials, ‘<code>external</code>’ and ‘<code>gssapi</code>’ require a user name, and all other methods require a <var>user</var> name and a <var>password</var>. ‘<code>externanon</code>’ solely builds upon the credentials passed via a client certificate, and is usually the way to go since tested servers do not actually follow RFC 4422 aka RFC 4954, and fail if additional credentials are passed. Also see <var>mta</var>. Note that <var>smtp-auth-HOST</var> is [v15-compat]. ([no v15-compat] Requires <var>smtp-auth-password</var> and <var>smtp-auth-user</var>. Note for <var>smtp-auth-USER@HOST</var>: may override dependent on sender address in the variable <var>from</var>.)</dd> 
<dt><var>smtp-auth-password</var></dt> 
<dd>[Option][no v15-compat] Sets the global fallback password for SMTP authentication. If the authentication method requires a password, but neither <var>smtp-auth-password</var> nor a matching <var>smtp-auth-password-USER@HOST</var> can be found, S-nail will ask for a password on the user's terminal.</dd> 
<dt><var>smtp-auth-password-USER@HOST</var></dt> 
<dd>[no v15-compat] Overrides <var>smtp-auth-password</var> for specific values of sender addresses, dependent upon the variable <var>from</var>.</dd> 
<dt><var>smtp-auth-user</var></dt> 
<dd>[Option][no v15-compat] Sets the global fallback user name for SMTP authentication. If the authentication method requires a user name, but neither <var>smtp-auth-user</var> nor a matching <var>smtp-auth-user-USER@HOST</var> can be found, S-nail will ask for a user name on the user's terminal.</dd> 
<dt><var>smtp-auth-user-USER@HOST</var></dt> 
<dd>[no v15-compat] Overrides <var>smtp-auth-user</var> for specific values of sender addresses, dependent upon the variable <var>from</var>.</dd> 
<dt><var>smtp-hostname</var></dt> 
<dd>[Option][v15-compat] Normally S-nail uses the variable <var>from</var> to derive the necessary ‘<code>USER@HOST</code>’ information in order to issue a ‘<code>MAIL FROM:&lt;&gt;</code>’ SMTP <var>mta</var> command. Setting <var>smtp-hostname</var> can be used to use the ‘<code>USER</code>’ from the SMTP account (<var>mta</var> or the <var>user</var> variable chain) and the given ‘<code>HOST</code>’ (<var>hostname</var> if the empty string is given, or the local hostname as a last resort). This often allows using an address that is itself valid but hosted by a provider other than from which (in <var>from</var>) the message is sent. Setting this variable also influences generated ‘<code>Message-ID:</code>’ and ‘<code>Content-ID:</code>’ header fields. If the [Option]al IDNA support is available (see <var>idna-disable</var>) variable assignment is aborted when a necessary conversion fails.</dd> 
<dt><var>smtp-use-starttls-USER@HOST</var>, <var>smtp-use-starttls-HOST</var>, <var>smtp-use-starttls</var></dt> 
<dd>(Boolean)[Option] Causes S-nail to issue a ‘<code>STARTTLS</code>’ command to make an SMTP <var>mta</var> session TLS encrypted, i.e., to enable transport layer security.</dd> 
<dt><var>socket-connect-timeout</var></dt> 
<dd>[Option] A positive number that defines the timeout to wait for establishing a socket connection before forcing <var>^ERR</var>-TIMEDOUT.</dd> 
<dt><var>socks-proxy-USER@HOST</var>, <var>socks-proxy-HOST</var>, <var>socks-proxy</var></dt> 
<dd>[Option] If set to the URL of a SOCKS5 server then all network activities are proxied through it, except for the single DNS name lookup necessary to resolve the proxy URL (unnecessary when given an already resolved IP address). It is automatically squared with the environment variable <code>SOCKS5_PROXY</code>, changing the one will adjust the other. This example creates a local SOCKS5 proxy on port 10000 that forwards to the machine ‘<code>HOST</code>’ (with identity ‘<code>USER</code>’), and from which actual network traffic happens: <pre>$ ssh -D 10000 USER@HOST
$ s-nail -Ssocks-proxy=[socks5://]localhost:10000
# or =localhost:10000; no local DNS: =127.0.0.1:10000</pre> </dd> 
<dt><var>spam-interface</var></dt> 
<dd>[Option] In order to use any of the spam-related commands (like <code>spamrate</code>) the desired spam interface must be defined by setting this variable. Please refer to the manual section Handling spam for the complete picture of spam handling in S-nail. All or none of the following interfaces may be available: <dl> 
<dt>‘<code>spamc</code>’</dt> 
<dd>Interaction with <a href="/docs/linux/man/1-spamc/">spamc</a>(1) from the <a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1) (<a href="http://spamassassin.apache.org">SpamAssassin</a>) suite. Different to the generic filter interface S-nail will automatically add the correct arguments for a given command and has the necessary knowledge to parse the program's output. A default value for <var>spamc-command</var> will have been compiled into the S-nail binary if <a href="/docs/linux/man/1-spamc/">spamc</a>(1) has been found in <code>PATH</code> during compilation. Shall it be necessary to define a specific connection type (rather than using a configuration file for that), the variable <var>spamc-arguments</var> can be used as in for example ‘<code>-d server.example.com -p 783</code>’. It is also possible to specify a per-user configuration via <var>spamc-user</var>. Note that this interface does not inspect the ‘<code>is-spam</code>’ flag of a message for the command <code>spamforget</code>.</dd> 
<dt>‘<code>filter</code>’</dt> 
<dd>generic spam filter support via freely configurable hooks. This interface is meant for programs like <a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1) and requires according behaviour in respect to the hooks' exit status for at least the command <code>spamrate</code> (‘<code>0</code>’ meaning a message is spam, ‘<code>1</code>’ for non-spam, ‘<code>2</code>’ for unsure and any other return value indicating a hard error); since the hooks can include shell code snippets diverting behaviour can be intercepted as necessary. The hooks are <var>spamfilter-ham</var>, <var>spamfilter-noham</var>, <var>spamfilter-nospam</var>, <var>spamfilter-rate</var> and <var>spamfilter-spam</var>; the manual section Handling spam contains examples for some programs. The process environment of the hooks will have the variable <code>MAILX_FILENAME_GENERATED</code> set. Note that spam score support for <code>spamrate</code> is not supported unless the [Option]tional regular expression support is available and the <var>spamfilter-rate-scanscore</var> variable is set.</dd> </dl> </dd> 
<dt><var>spam-maxsize</var></dt> 
<dd>[Option] Messages that exceed this size will not be passed through to the configured <var>spam-interface</var>. If unset or 0, the default of 420000 bytes is used.</dd> 
<dt><var>spamc-command</var></dt> 
<dd>[Option] The path to the <a href="/docs/linux/man/1-spamc/">spamc</a>(1) program for the ‘<code>spamc</code>’ <var>spam-interface</var>. Note that the path is not expanded, but used “as is”. A fallback path will have been compiled into the S-nail binary if the executable had been found during compilation.</dd> 
<dt><var>spamc-arguments</var></dt> 
<dd>[Option] Even though S-nail deals with most arguments for the ‘<code>spamc</code>’ <var>spam-interface</var> automatically, it may at least sometimes be desirable to specify connection-related ones via this variable, for example ‘<code>-d server.example.com -p 783</code>’.</dd> 
<dt><var>spamc-user</var></dt> 
<dd>[Option] Specify a username for per-user configuration files for the ‘<code>spamc</code>’ <var>spam-interface</var>. If this is set to the empty string then S-nail will use the name of the current <var>user</var>.</dd> 
<dt><var>spamfilter-ham</var>, <var>spamfilter-noham</var>, <var>spamfilter-nospam</var>, <var>spamfilter-rate</var>, <var>spamfilter-spam</var></dt> 
<dd>[Option] Command and argument hooks for the ‘<code>filter</code>’ <var>spam-interface</var>. The manual section Handling spam contains examples for some programs.</dd> 
<dt><var>spamfilter-rate-scanscore</var></dt> 
<dd>[Option] Because of the generic nature of the ‘<code>filter</code>’ <var>spam-interface</var> spam scores are not supported for it by default, but if the [Option]nal regular expression support is available then setting this variable can be used to overcome this restriction. It is interpreted as follows: first a number (digits) is parsed that must be followed by a semicolon ‘<code>;</code>’ and an extended regular expression. Then the latter is used to parse the first output line of the <var>spamfilter-rate</var> hook, and, in case the evaluation is successful, the group that has been specified via the number is interpreted as a floating point scan score.</dd> 
<dt><var>ssl-ca-dir-USER@HOST</var>, <var>ssl-ca-dir-HOST</var>, <var>ssl-ca-dir</var>, <var>ssl-ca-file-USER@HOST</var>, <var>ssl-ca-file-HOST</var>, <var>ssl-ca-file</var></dt> 
<dd>[Obsolete][Option] Predecessors of <var>tls-ca-file</var>, <var>tls-ca-dir</var>.</dd> 
<dt><var>ssl-ca-flags-USER@HOST</var>, <var>ssl-ca-flags-HOST</var>, <var>ssl-ca-flags</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-ca-flags</var>.</dd> 
<dt><var>ssl-ca-no-defaults-USER@HOST</var>, <var>ssl-ca-no-defaults-HOST</var>, <var>ssl-ca-no-defaults</var></dt> 
<dd>[Obsolete](Boolean)[Option] Predecessor of <var>tls-ca-no-defaults</var>.</dd> 
<dt><var>ssl-cert-USER@HOST</var>, <var>ssl-cert-HOST</var>, <var>ssl-cert</var></dt> 
<dd>[Obsolete][Option] Please use the <code>Certificate</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-cipher-list-USER@HOST</var>, <var>ssl-cipher-list-HOST</var>, <var>ssl-cipher-list</var></dt> 
<dd>[Obsolete][Option] Please use the <code>CipherString</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-config-file</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-config-file</var>.</dd> 
<dt><var>ssl-config-module-USER@HOST</var>, <var>ssl-config-module-HOST</var>, <var>ssl-config-module</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-config-module</var>.</dd> 
<dt><var>ssl-config-pairs-USER@HOST</var>, <var>ssl-config-pairs-HOST</var>, <var>ssl-config-pairs</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-crl-dir</var>, <var>ssl-crl-file</var></dt> 
<dd>[Obsolete][Option] Predecessors of <var>tls-crl-dir</var>, <var>tls-crl-file</var>.</dd> 
<dt><var>ssl-curves-USER@HOST</var>, <var>ssl-curves-HOST</var>, <var>ssl-curves</var></dt> 
<dd>[Obsolete][Option] Please use the <code>Curves</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-features</var></dt> 
<dd>[Obsolete][Option](Read-only) Predecessor of <var>tls-features</var>.</dd> 
<dt><var>ssl-key-USER@HOST</var>, <var>ssl-key-HOST</var>, <var>ssl-key</var></dt> 
<dd>[Obsolete][Option] Please use the <code>PrivateKey</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-method-USER@HOST</var>, <var>ssl-method-HOST</var>, <var>ssl-method</var></dt> 
<dd>[Obsolete][Option] Please use the <code>Protocol</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-protocol-USER@HOST</var>, <var>ssl-protocol-HOST</var>, <var>ssl-protocol</var></dt> 
<dd>[Obsolete][Option] Please use the <code>Protocol</code> slot of <var>tls-config-pairs</var>.</dd> 
<dt><var>ssl-rand-file</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-rand-file</var>.</dd> 
<dt><var>ssl-verify-USER@HOST</var>, <var>ssl-verify-HOST</var>, <var>ssl-verify</var></dt> 
<dd>[Obsolete][Option] Predecessor of <var>tls-verify</var>.</dd> 
<dt><var>stealthmua</var></dt> 
<dd>If only set without an assigned value, then this setting inhibits the generation of the ‘<code>Message-ID:</code>’, ‘<code>Content-ID:</code>’ and ‘<code>User-Agent:</code>’ header fields that include obvious references to S-nail. There are two pitfalls associated with this: First, the message id of outgoing messages is not known anymore. Second, an expert may still use the remaining information in the header to track down the originating mail user agent. If set to the value ‘<code>noagent</code>’, then the mentioned ‘<code>Message-ID:</code>’ and ‘<code>Content-ID:</code>’ suppression does not occur.</dd> 
<dt><var>system-mailrc</var></dt> 
<dd>(Read-only) The compiled in path of the system wide initialization file one of the Resource files: s-nail.rc.</dd> 
<dt><var>termcap</var></dt> 
<dd>([Option]) This specifies a comma-separated list of Terminal Information Library (libterminfo, -lterminfo) and/or Termcap Access Library (libtermcap, -ltermcap) capabilities (see On terminal control and line editor, escape commas with reverse solidus ‘<code>\</code>’) to be used to overwrite or define entries. <b>Note</b> this variable will only be queried once at program startup and can thus only be specified in resource files or on the command line. It will always be inspected, regardless of whether <var>features</var> denotes termcap/terminfo library support via ‘<code>,+termcap,</code>’. <p>String capabilities form ‘<code>cap=value</code>’ pairs and are expected unless noted otherwise. Numerics have to be notated as ‘<code>cap#number</code>’ where the number is expected in normal decimal notation. Finally, booleans do not have any value but indicate a true or false state simply by being defined or not; this indeed means that S-nail does not support undefining an existing boolean. String capability values will undergo some expansions before use: for one notations like ‘<code>^LETTER</code>’ stand for ‘<code>control-LETTER</code>’, and for clarification purposes ‘<code>\E</code>’ can be used to specify ‘<code>escape</code>’ (the control notation ‘<code>^[</code>’ could lead to misreadings when a left bracket follows, which it does for the standard CSI sequence); finally three letter octal sequences, as in ‘<code>\061</code>’, are supported. To specify that a terminal supports 256-colours, and to define sequences that home the cursor and produce an audible bell, one might write:</p> <pre>? set termcap='Co#256,home=\E[H,bel=^G'</pre> <p>The following terminal capabilities are or may be meaningful for the operation of the built-in line editor or S-nail in general:</p>  <dl> 
<dt><code>am</code></dt> 
<dd><code>auto_right_margin</code>: boolean which indicates if the right margin needs special treatment; the <code>xenl</code> capability is related, for more see <code>COLUMNS</code>. This capability is only used when backed by library support.</dd> 
<dt><code>clear</code> or <code>cl</code></dt> 
<dd><code>clear_screen</code>: clear the screen and home cursor. (Will be simulated via <code>ho</code> plus <code>cd</code>.)</dd> 
<dt><code>colors</code> or <code>Co</code></dt> 
<dd><code>max_colors</code>: numeric capability specifying the maximum number of colours. Note that S-nail does not actually care about the terminal beside that, but always emits ANSI / ISO 6429 escape sequences; also see <code>colour</code>.</dd> 
<dt><code>cr</code></dt> 
<dd><code>carriage_return</code>: move to the first column in the current row. The default built-in fallback is ‘<code>\r</code>’.</dd> 
<dt><code>cub1</code> or <code>le</code></dt> 
<dd><code>cursor_left</code>: move the cursor left one space (non-destructively). The default built-in fallback is ‘<code>\b</code>’.</dd> 
<dt><code>cuf1</code> or <code>nd</code></dt> 
<dd><code>cursor_right</code>: move the cursor right one space (non-destructively). The default built-in fallback is ‘<code>\E[C</code>’, which is used by most terminals. Less often occur ‘<code>\EC</code>’ and ‘<code>\EOC</code>’.</dd> 
<dt><code>ed</code> or <code>cd</code></dt> 
<dd><code>clr_eos</code>: clear the screen.</dd> 
<dt><code>el</code> or <code>ce</code></dt> 
<dd><code>clr_eol</code>: clear to the end of line. (Will be simulated via <code>ch</code> plus repetitions of space characters.)</dd> 
<dt><code>home</code> or <code>ho</code></dt> 
<dd><code>cursor_home</code>: home cursor.</dd> 
<dt><code>hpa</code> or <code>ch</code></dt> 
<dd><code>column_address</code>: move the cursor (to the given column parameter) in the current row. (Will be simulated via <code>cr</code> plus <code>nd</code>.)</dd> 
<dt><code>rmcup</code> or <code>te</code> / <code>smcup</code> or <code>ti</code></dt> 
<dd><code>exit_ca_mode</code> and <code>enter_ca_mode</code>, respectively: exit and enter the alternative screen ca-mode, effectively turning S-nail into a fullscreen application. This must be enabled explicitly by setting <var>termcap-ca-mode</var>.</dd> 
<dt><code>smkx</code> or <code>ks</code> / <code>rmkx</code> or <code>ke</code></dt> 
<dd><code>keypad_xmit</code> and <code>keypad_local</code>, respectively: enable and disable the keypad. This is always enabled if available, because it seems even keyboards without keypads generate other key codes for, e.g., cursor keys in that case, and only if enabled we see the codes that we are interested in.</dd> 
<dt><code>xenl</code> or <code>xn</code></dt> 
<dd><code>eat_newline_glitch</code>: boolean which indicates whether a newline written in the last column of an <code>auto_right_margin</code> indicating terminal is ignored. With it the full terminal width is available even on autowrap terminals. This will be inspected even without ‘<code>,+termcap,</code>’ <var>features</var>.</dd> </dl> <p>Many more capabilities which describe key-sequences are documented for <code>bind</code>.</p> </dd> 
<dt><var>termcap-ca-mode</var></dt> 
<dd>[Option] Allow usage of the <code>exit_ca_mode</code> and <code>enter_ca_mode</code> <var>termcap</var>abilities in order to enter an alternative exclusive screen, the so-called ca-mode; this usually requires special configuration of the <code>PAGER</code>, also dependent on the value of <var>crt</var>. <b>Note</b> this variable will only be queried once at program startup and can thus only be specified in resource files or on the command line.</dd> 
<dt><var>termcap-disable</var></dt> 
<dd>[Option] Disable any interaction with a terminal control library. If set only some generic fallback built-ins and possibly the content of <var>termcap</var> describe the terminal to S-nail. <b>Note</b> this variable will only be queried once at program startup and can thus only be specified in resource files or on the command line.</dd> 
<dt><var>tls-ca-dir-USER@HOST</var>, <var>tls-ca-dir-HOST</var>, <var>tls-ca-dir</var>, <var>tls-ca-file-USER@HOST</var>, <var>tls-ca-file-HOST</var>, <var>tls-ca-file</var></dt> 
<dd>[Option] Directory and file, respectively, for pools of trusted CA certificates in PEM (Privacy Enhanced Mail) format, for the purpose of verification of TLS server certificates. Concurrent use is possible, the file is loaded once needed first, the directory lookup is performed anew as a last resort whenever necessary. The CA certificate pool built into the TLS library can be disabled via <var>tls-ca-no-defaults</var>, further fine-tuning is possible via <var>tls-ca-flags</var>. The directory search requires special filename conventions, please see <a href="/docs/linux/man/3-ssl_ctx_load_verify_locations/">SSL_CTX_load_verify_locations</a>(3) and verify(1) (or c_rehash(1)).</dd> 
<dt><var>tls-ca-flags-USER@HOST</var>, <var>tls-ca-flags-HOST</var>, <var>tls-ca-flags</var></dt> 
<dd>[Option] Can be used to fine-tune behaviour of the X509 CA certificate storage, and the certificate verification that is used (also see <var>tls-verify</var>). The value is expected to consist of a comma-separated list of configuration directives, with any intervening whitespace being ignored. The directives directly map to flags that can be passed to <a href="/docs/linux/man/3-x509_store_set_flags/">X509_STORE_set_flags</a>(3), which are usually defined in a file openssl/x509_vfy.h, and the availability of which depends on the used TLS library version: a directive without mapping is ignored (error log subject to <var>debug</var>). Directives currently understood (case-insensitively) include:  <dl> 
<dt><code>no-alt-chains</code></dt> 
<dd>If the initial chain is not trusted, do not attempt to build an alternative chain. Setting this flag will make OpenSSL certificate verification match that of older OpenSSL versions, before automatic building and checking of alternative chains has been implemented; also see <code>trusted-first</code>.</dd> 
<dt><code>no-check-time</code></dt> 
<dd>Do not check certificate/CRL validity against current time.</dd> 
<dt><code>partial-chain</code></dt> 
<dd>By default partial, incomplete chains which cannot be verified up to the chain top, a self-signed root certificate, will not verify. With this flag set, a chain succeeds to verify if at least one signing certificate of the chain is in any of the configured trusted stores of CA certificates. The OpenSSL manual page <a href="/docs/linux/man/3-ssl_ctx_load_verify_locations/">SSL_CTX_load_verify_locations</a>(3) gives some advise how to manage your own trusted store of CA certificates.</dd> 
<dt><code>strict</code></dt> 
<dd>Disable workarounds for broken certificates.</dd> 
<dt><code>trusted-first</code></dt> 
<dd>Try building a chain using issuers in the trusted store first to avoid problems with server-sent legacy intermediate certificates. Newer versions of OpenSSL support alternative chain checking and enable it by default, resulting in the same behaviour; also see <code>no-alt-chains</code>.</dd> </dl> </dd> 
<dt><var>tls-ca-no-defaults-USER@HOST</var>, <var>tls-ca-no-defaults-HOST</var>, <var>tls-ca-no-defaults</var></dt> 
<dd>(Boolean)[Option] Do not load the default CA locations that are built into the used to TLS library to verify TLS server certificates.</dd> 
<dt><var>tls-config-file</var></dt> 
<dd>[Option] If this variable is set <a href="/docs/linux/man/3-conf_modules_load_file/">CONF_modules_load_file</a>(3) (if announced via ‘<code>,+modules-load-file,</code>’ in <var>tls-features</var>) is used to allow resource file based configuration of the TLS library. This happens once the library is used first, which may also be early during startup (logged with <var>verbose</var>)! If a non-empty value is given then the given file, after performing Filename transformations, will be used instead of the TLS libraries global default, and it is an error if the file cannot be loaded. The application name will always be passed as ‘<code>s-nail</code>’. Some TLS libraries support application-specific configuration via resource files loaded like this, please see <var>tls-config-module</var>.</dd> 
<dt><var>tls-config-module-USER@HOST</var>, <var>tls-config-module-HOST</var>, <var>tls-config-module</var></dt> 
<dd>[Option] If file based application-specific configuration via <var>tls-config-file</var> is available, announced as ‘<code>,+ctx-config,</code>’ by <var>tls-features</var>, indicating availability of <a href="/docs/linux/man/3-ssl_ctx_config/">SSL_CTX_config</a>(3), then, it becomes possible to use a central TLS configuration file for all programs, including s-nail, for example <pre># Register a configuration section for s-nail
s-nail = mailx_master
# The top configuration section creates a relation
# in between dynamic SSL configuration and an actual
# program specific configuration section
[mailx_master]
ssl_conf = mailx_tls_config
# And that program specific configuration section now
# can map diverse tls-config-module names to sections,
# as in: tls-config-module=account_xy
[mailx_tls_config]
account_xy = mailx_account_xy
account_yz = mailx_account_yz
[mailx_account_xy]
MinProtocol = TLSv1.2
Curves=P-521
[mailx_account_yz]
CipherString = TLSv1.2:!aNULL:!eNULL:
MinProtocol = TLSv1.1
Options = Bugs</pre> </dd> 
<dt><var>tls-config-pairs-USER@HOST</var>, <var>tls-config-pairs-HOST</var>, <var>tls-config-pairs</var></dt> 
<dd>[Option] The value of this variable chain will be interpreted as a comma-separated list of directive/value pairs. Directives and values need to be separated by equals signs ‘<code>=</code>’, any whitespace surrounding pair members is removed. Keys are (usually) case-insensitive. Different to when placing these pairs in a <var>tls-config-module</var> section of a <var>tls-config-file</var>, commas ‘<code>,</code>’ need to be escaped with a reverse solidus ‘<code>\</code>’ when included in pairs; also different: if the equals sign ‘<code>=</code>’ is preceded with an asterisk ‘<code>*</code>’ Filename transformations will be performed on the value; it is an error if these fail. Unless proper support is announced by <var>tls-features</var> (‘<code>,+conf-ctx,</code>’) only the keys below are supported, otherwise the pairs will be used directly as arguments to the function <a href="/docs/linux/man/3-ssl_conf_cmd/">SSL_CONF_cmd</a>(3).  <dl> 
<dt><code>Certificate</code></dt> 
<dd>Filename of a TLS client certificate (chain) required by some servers. Fallback support via <a href="/docs/linux/man/3-ssl_ctx_use_certificate_chain_file/">SSL_CTX_use_certificate_chain_file</a>(3). Filename transformations are performed. <code>PrivateKey</code> will be set to the same value if not initialized explicitly. Some services support so-called ‘<code>external</code>’ authentication if a TLS client certificate was successfully presented during connection establishment (“connecting is authenticating”).</dd> 
<dt><code>CipherString</code></dt> 
<dd>A list of ciphers for TLS connections, see ciphers(1). By default no list of ciphers is set, resulting in a <code>Protocol</code>-specific list of ciphers (the protocol standards define lists of acceptable ciphers; possibly cramped by the used TLS library). Fallback support via <a href="/docs/linux/man/3-ssl_ctx_set_cipher_list/">SSL_CTX_set_cipher_list</a>(3).</dd> 
<dt><code>Ciphersuites</code></dt> 
<dd>A list of ciphers used for TLSv1.3 connections, see ciphers(1). These will be joined onto the list of ciphers from <code>CipherString</code>. Available if <var>tls-features</var> announces ‘<code>,+ctx-set-ciphersuites,</code>’, as necessary via <a href="/docs/linux/man/3-ssl_ctx_set_ciphersuites/">SSL_CTX_set_ciphersuites</a>(3).</dd> 
<dt><code>Curves</code></dt> 
<dd>A list of supported elliptic curves, if applicable. By default no curves are set. Fallback support via <a href="/docs/linux/man/3-ssl_ctx_set1_curves_list/">SSL_CTX_set1_curves_list</a>(3), if available.</dd> 
<dt><code>MaxProtocol</code>, <code>MinProtocol</code></dt> 
<dd>The maximum and minimum supported TLS versions, respectively. Available if <var>tls-features</var> announces ‘<code>,+ctx-set-maxmin-proto,</code>’, as necessary via <a href="/docs/linux/man/3-ssl_ctx_set_max_proto_version/">SSL_CTX_set_max_proto_version</a>(3) and <a href="/docs/linux/man/3-ssl_ctx_set_min_proto_version/">SSL_CTX_set_min_proto_version</a>(3); these fallbacks use an internal parser which understands the strings ‘<code>SSLv3</code>’, ‘<code>TLSv1</code>’, ‘<code>TLSv1.1</code>’, ‘<code>TLSv1.2</code>’, ‘<code>TLSv1.3</code>’, and the special value ‘<code>None</code>’, which disables the given limit.</dd> 
<dt><code>Options</code></dt> 
<dd>Various flags to set. Fallback via <a href="/docs/linux/man/3-ssl_ctx_set_options/">SSL_CTX_set_options</a>(3), in which case any other value but (exactly) ‘<code>Bugs</code>’ results in an error.</dd> 
<dt><code>PrivateKey</code></dt> 
<dd>Filename of the private key in PEM format of a TLS client certificate. If unset, the value of <code>Certificate</code> is used. Filename transformations are performed. Fallback via <a href="/docs/linux/man/3-ssl_ctx_use_privatekey_file/">SSL_CTX_use_PrivateKey_file</a>(3).</dd> 
<dt><code>Protocol</code></dt> 
<dd>The used TLS protocol. If <var>tls-features</var> announces ‘<code>,+conf-ctx,</code>’ or ‘<code>ctx-set-maxmin-proto</code>’ then using <code>MaxProtocol</code> and <code>MinProtocol</code> is preferable. Fallback is <a href="/docs/linux/man/3-ssl_ctx_set_options/">SSL_CTX_set_options</a>(3), driven via an internal parser which understands the strings ‘<code>SSLv3</code>’, ‘<code>TLSv1</code>’, ‘<code>TLSv1.1</code>’, ‘<code>TLSv1.2</code>’, ‘<code>TLSv1.3</code>’, and the special value ‘<code>ALL</code>’. Multiple protocols may be given as a comma-separated list, any whitespace is ignored, an optional plus sign ‘<code>+</code>’ prefix enables, a hyphen-minus ‘<code>-</code>’ prefix disables a protocol, so that ‘<code>-ALL, TLSv1.2</code>’ enables only the TLSv1.2 protocol.</dd> </dl> </dd> 
<dt><var>tls-crl-dir</var>, <var>tls-crl-file</var></dt> 
<dd>[Option] Specify a directory / a file, respectively, that contains a CRL in PEM format to use when verifying TLS server certificates.</dd> 
<dt><var>tls-features</var></dt> 
<dd>[Option](Read-only) This expands to a comma-separated list of the TLS library identity and optional features. To ease substring matching the string starts and ends with a comma. Currently supported identities are ‘<code>libressl</code>’ (LibreSSL) , ‘<code>libssl-0x30000</code>’ (OpenSSL v3.0.0 series), ‘<code>libssl-0x10100</code>’ (OpenSSL v1.1.x series) and ‘<code>libssl-0x10000</code>’ (elder OpenSSL series, other clones). Optional features are preceded with a plus sign ‘<code>+</code>’ when available, and with a hyphen-minus ‘<code>-</code>’ otherwise. <p>Currently known features are ‘<code>conf-ctx</code>’ (<var>tls-config-pairs</var>), ‘<code>ctx-config</code>’ (<var>tls-config-module</var>), ‘<code>ctx-set-ciphersuites</code>’ (<code>Ciphersuites</code> slot of <var>tls-config-pairs</var>), ‘<code>ctx-set-maxmin-proto</code>’ (<var>tls-config-pairs</var>), ‘<code>modules-load-file</code>’ (<var>tls-config-file</var>), and ‘<code>tls-rand-file</code>’ (<var>tls-rand-file</var>).</p> </dd> 
<dt><var>tls-fingerprint-USER@HOST</var>, <var>tls-fingerprint-HOST</var>, <var>tls-fingerprint</var></dt> 
<dd>[Option] It is possible to replace the verification of the connection peer certificate against the entire local pool of CAs (for more see Encrypted network communication) with the comparison against a precalculated certificate message digest, the so-called fingerprint, to be specified as the used <var>tls-fingerprint-digest</var>. This fingerprint can for example be calculated with ‘<code><code>tls</code> fingerprint HOST</code>’.</dd> 
<dt><var>tls-fingerprint-digest-USER@HOST</var>, <var>tls-fingerprint-digest-HOST</var>, <var>tls-fingerprint-digest</var></dt> 
<dd>[Option] The message digest to be used when creating TLS certificate fingerprints, the defaults, if available, in test order, being ‘<code>BLAKE2s256</code>’, ‘<code>SHA256</code>’. For the complete list of digest algorithms refer to <var>smime-sign-digest</var>.</dd> 
<dt><var>tls-rand-file</var></dt> 
<dd>[Option] If <var>tls-features</var> announces ‘<code>,+tls-rand-file,</code>’ then this will be queried to find a file with random entropy data which can be used to seed the P(seudo)R(andom)N(umber)G(enerator), see <a href="/docs/linux/man/3-rand_load_file/">RAND_load_file</a>(3). The default filename (<a href="/docs/linux/man/3-rand_file_name/">RAND_file_name</a>(3), normally ~/.rnd) will be used if this variable is not set or empty, or if the Filename transformations fail. Shall seeding the PRNG have been successful, <a href="/docs/linux/man/3-rand_write_file/">RAND_write_file</a>(3) will be called to update the entropy. Remarks: libraries which do not announce this feature seed the PRNG by other means.</dd> 
<dt><var>tls-verify-USER@HOST</var>, <var>tls-verify-HOST</var>, <var>tls-verify</var></dt> 
<dd>[Option] Variable chain that sets the action to be performed if an error occurs during TLS server certificate validation against the specified or default trust stores <var>tls-ca-dir</var>, <var>tls-ca-file</var>, or the TLS library built-in defaults (unless usage disallowed via <var>tls-ca-no-defaults</var>), and as fine-tuned via <var>tls-ca-flags</var>. Valid (case-insensitive) values are ‘<code>strict</code>’ (fail and close connection immediately), ‘<code>ask</code>’ (ask whether to continue on standard input), ‘<code>warn</code>’ (show a warning and continue), ‘<code>ignore</code>’ (do not perform validation). The default is ‘<code>ask</code>’.</dd> 
<dt><var>toplines</var></dt> 
<dd>If defined, gives the number of lines of a message to be displayed with the command <code>top</code>; if unset, the first five lines are printed, if set to 0 the variable <var>screen</var> is inspected. If the value is negative then its absolute value will be used for unsigned right shifting (see <code>vexpr</code>) the <var>screen</var> height.</dd> 
<dt><var>topsqueeze</var></dt> 
<dd>(Boolean) If set then the <code>top</code> command series will strip adjacent empty lines and quotations.</dd> 
<dt><var>ttycharset</var></dt> 
<dd>The character set of the terminal S-nail operates on, and the one and only supported character set that S-nail can use if no character set conversion capabilities have been compiled into it, in which case it defaults to ISO-8859-1. Otherwise it defaults to UTF-8. Sufficient locale support provided the default will be preferably deduced from the locale environment if that is set (for example <code>LC_CTYPE</code>, see there for more); runtime locale changes will be reflected by <var>ttycharset</var> except during the program startup phase and if <code>-S</code> had been used to freeze the given value. Refer to the section Character sets for the complete picture about character sets.</dd> 
<dt><var>typescript-mode</var></dt> 
<dd>(Boolean) A special multiplex variable that disables all variables and settings which result in behaviour that interferes with running S-nail in <a href="/docs/linux/man/1-script/">script</a>(1); it sets <var>colour-disable</var>, <var>line-editor-disable</var> and (before startup completed only) <var>termcap-disable</var>. Unsetting it does not restore the former state of the covered settings.</dd> 
<dt><var>umask</var></dt> 
<dd>For a safe-by-default policy the process file mode creation mask <a href="/docs/linux/man/2-umask/">umask</a>(2) will be set to ‘<code>0077</code>’ on program startup after the resource files have been loaded, and unless this variable is set. By assigning this an empty value the active setting will not be changed, otherwise the given value will be made the new file mode creation mask. Child processes inherit the file mode creation mask of their parent.</dd> 
<dt><var>user-HOST</var>, <var>user</var></dt> 
<dd>[v15-compat] Variable chain that sets a global fallback user name, used in case none has been given in the protocol and account-specific URL. This variable defaults to the name of the user who runs S-nail.</dd> 
<dt><var>v15-compat</var></dt> 
<dd>Enable upward compatibility with S-nail version 15.0 in respect to which configuration options are available and how they are handled. If set to a non-empty value the command modifier <code>wysh</code> is implied and thus enforces Shell-style argument quoting over Old-style argument quoting for all commands which support both. This manual uses [v15-compat] and [no v15-compat] to refer to the new and the old way of doing things, respectively.</dd> 
<dt><var>verbose</var></dt> 
<dd>Verbose mode enables logging of informational context messages. Historically a (Boolean) variable, this can either be set multiple times (what the command line option <code>-v</code> uses), or be assigned a numeric value in order to increase verbosity. Assigning the value 0 disables verbosity and thus (almost) equals <code>unset</code>. The maximum number is 3. Also see <var>debug</var>.</dd> 
<dt><var>version</var>, <var>version-date</var>, <var>version-hexnum</var>, <var>version-major</var>, <var>version-minor</var>, <var>version-update</var></dt> 
<dd>(Read-only) S-nail version information: the first variable is a string with the complete version identification, the second the release date in ISO 8601 notation without time. The third is a 32-bit hexadecimal number with the upper 8 bits storing the major, followed by the minor and update version numbers which occupy 12 bits each. The latter three variables contain only decimal digits: the major, minor and update version numbers. The output of the command <code>version</code> will include this information.</dd> 
<dt><var>writebackedited</var></dt> 
<dd>If this variable is set messages modified using the <code>edit</code> or <code>visual</code> commands are written back to the current folder when it is quit; it is only honoured for writable folders in MBOX format, though. Note that the editor will be pointed to the raw message content in that case, i.e., neither MIME decoding nor decryption will have been performed, and proper <var>mbox-rfc4155</var> ‘<code>From_</code>’ quoting of newly added or edited content is also left as an exercise to the user.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The term “environment variable” should be considered an indication that these variables are either standardized as vivid parts of process environments, or that they are commonly found in there. The process environment is inherited from the <a href="/docs/linux/man/1-sh/">sh</a>(1) once S-nail is started, and unless otherwise explicitly noted handling of the following variables transparently integrates into that of the INTERNAL VARIABLES from S-nail's point of view. This means they can be managed via <code>set</code> and <code>unset</code>, causing automatic program environment updates (to be inherited by newly created child processes).</p>
<p>In order to integrate other environment variables equally they need to be imported (linked) with the command <code>environ</code>. This command can also be used to set and unset non-integrated environment variables from scratch, sufficient system support provided. The following example, applicable to a POSIX shell, sets the <code>COLUMNS</code> environment variable for S-nail only, and beforehand exports the <code>EDITOR</code> in order to affect any further processing in the running shell:</p> <pre>$ EDITOR=&quot;vim -u ${HOME}/.vimrc&quot;
$ export EDITOR
$ COLUMNS=80 s-nail -R</pre> <dl> 
<dt><code>COLUMNS</code></dt> 
<dd>The user's preferred width in column positions for the terminal screen. Queried and used once on program startup in interactive or batch (<code>-#</code>) mode, actively managed for child processes and the MLE (see On terminal control and line editor) in interactive mode thereafter. Non-interactive mode always uses, and the fallback default is a compile-time constant, by default 80 columns. If in batch mode <code>COLUMNS</code> and <code>LINES</code> are both set but not both are usable (empty, not a number, or 0) at program startup, then the real terminal screen size will be (tried to be) determined once. (Normally the <a href="/docs/linux/man/1-sh/">sh</a>(1) manages these variables, and unsets them for pipe specifications etc.)</dd> 
<dt><code>DEAD</code></dt> 
<dd>The name of the (mailbox) <code>folder</code> to use for saving aborted messages if <var>save</var> is set; this defaults to ~/dead.letter. If the variable <var>debug</var> is set no output will be generated, otherwise the contents of the file will be replaced. Except shell globs Filename transformations (also see <code>folder</code>) will be performed.</dd> 
<dt><code>EDITOR</code></dt> 
<dd>Pathname of the text editor to use for the <code>edit</code> command and <code>~e</code> (see COMMAND ESCAPES); <code>VISUAL</code> is used for a more display oriented editor.</dd> 
<dt><code>HOME</code></dt> 
<dd>The user's home directory. This variable is only used when it resides in the process environment. The calling user's home directory will be used instead if this directory does not exist, is not accessible or cannot be read; it will always be used for the root user. (No test for being writable is performed to allow usage by non-privileged users within read-only jails, but dependent on settings this directory is a default write target for, for example, <code>DEAD</code>, <code>MBOX</code> and more.)</dd> 
<dt><code>LC_ALL</code>, <code>LC_CTYPE</code>, <code>LANG</code></dt> 
<dd>[Option] The (names in lookup order of the) <a href="/docs/linux/man/7-locale/">locale</a>(7) (and / or see <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3)) which indicates the used Character sets. Runtime changes trigger automatic updates of the entire locale system, which includes updating <var>ttycharset</var> (except during startup if the variable has been frozen via <code>-S</code>).</dd> 
<dt><code>LINES</code></dt> 
<dd>The user's preferred number of lines for the terminal screen. The behaviour is as described for <code>COLUMNS</code>, yet the compile-time constant used in non-interactive mode and as a fallback defaults to 24 (lines).</dd> 
<dt><code>LISTER</code></dt> 
<dd>Pathname of the directory lister to use in the <code>folders</code> command when operating on local mailboxes. Default is <a href="/docs/linux/man/1-ls/">ls</a>(1) (path search through <code>SHELL</code>).</dd> 
<dt><code>LOGNAME</code></dt> 
<dd>Upon startup S-nail will actively ensure that this variable refers to the name of the user who runs S-nail, in order to be able to pass a verified name to any newly created child process.</dd> 
<dt><code>MAIL</code></dt> 
<dd>Is used as the user's primary system mailbox unless <var>inbox</var> is set. If the environmental fallback is also not set, a built-in compile-time default is used. This is assumed to be an absolute pathname.</dd> 
<dt><code>MAILCAPS</code></dt> 
<dd>[Option] Override the default path search of The Mailcap files: any existing file therein will be loaded in sequence, appending any content to the list of MIME type handler directives. The RFC 1524 standard imposed default value is assigned otherwise: ‘<code>~/.mailcap:/etc/mailcap:/usr/etc/mailcap:/usr/local/etc/mailcap</code>’. (The default value is a compile-time [Option].)</dd> 
<dt><code>MAILRC</code></dt> 
<dd>Is used as a startup file instead of ~/.mailrc if set. In order to avoid side-effects from configuration files scripts should either set this variable to /dev/null or the <code>-:</code> command line option should be used.</dd> 
<dt><code>MAILX_NO_SYSTEM_RC</code></dt> 
<dd>If this variable is set then reading of s-nail.rc (aka <var>system-mailrc</var>) at startup is inhibited, i.e., the same effect is achieved as if S-nail had been started up with the option <code>-:</code> (and according argument) or <code>-n</code>. This variable is only used when it resides in the process environment.</dd> 
<dt><code>MBOX</code></dt> 
<dd>The name of the user's secondary mailbox file. A logical subset of the special Filename transformations (also see <code>folder</code>) are supported. The default is ~/mbox. Traditionally this MBOX is used as the file to save messages from the primary system mailbox that have been read. Also see Message states.</dd> 
<dt><code>NETRC</code></dt> 
<dd>[v15-compat][Option] This variable overrides the default location of the user's ~/.netrc file.</dd> 
<dt><code>PAGER</code></dt> 
<dd>Pathname of the program to use for backing the command <code>more</code>, and when the <var>crt</var> variable enforces usage of a pager for output. The default paginator is <a href="/docs/linux/man/1-more/">more</a>(1) (path search through <code>SHELL</code>). <p>S-nail inspects the contents of this variable: if its contains the string “less” then a non-existing environment variable <code>LESS</code> will be set to (the portable) ‘<code>RI</code>’, likewise for “lv” <code>LV</code> will optionally be set to ‘<code>-c</code>’. Also see <var>colour-pager</var>.</p> </dd> 
<dt><code>PATH</code></dt> 
<dd>A colon-separated list of directories that is searched by the shell when looking for commands, for example ‘<code>/bin:/usr/bin:/usr/local/bin</code>’.</dd> 
<dt><code>POSIXLY_CORRECT</code></dt> 
<dd>This environment entry is automatically squared with <var>posix</var>.</dd> 
<dt><code>SHELL</code></dt> 
<dd>The shell to use for the commands <code>!</code>, <code>shell</code>, the <code>~!</code> COMMAND ESCAPES and when starting subprocesses. A default shell is used if this environment variable is not defined.</dd> 
<dt><code>SOCKS5_PROXY</code></dt> 
<dd>This environment entry is automatically squared with <var>socks-proxy</var>.</dd> 
<dt><code>SOURCE_DATE_EPOCH</code></dt> 
<dd>Specifies a time in seconds since the Unix epoch (1970-01-01) to be used in place of the current time. This variable is looked up upon program startup, and its existence will switch S-nail to a reproducible mode (<a href="https://reproducible-builds.org">https://reproducible-builds.org</a>) which uses deterministic random numbers, a special fixated pseudo <code>LOGNAME</code> and more. This operation mode is used for development and by software packagers. [v15 behaviour may differ] Currently an invalid setting is only ignored, rather than causing a program abortion.  <p><code>$ SOURCE_DATE_EPOCH=`date +%s` s-nail</code></p> </dd> 
<dt><code>TERM</code></dt> 
<dd>[Option] The terminal type for which output is to be prepared. For extended colour and font control please refer to Coloured display, and for terminal management in general to On terminal control and line editor.</dd> 
<dt><code>TMPDIR</code></dt> 
<dd>Except for the root user this variable defines the directory for temporary files to be used instead of /tmp (or the given compile-time constant) if set, existent, accessible as well as read- and writable. This variable is only used when it resides in the process environment, but S-nail will ensure at startup that this environment variable is updated to contain a usable temporary directory.</dd> 
<dt><code>USER</code></dt> 
<dd>Identical to <code>LOGNAME</code> (see there), but this variable is not standardized, should therefore not be used, and is only corrected if already set.</dd> 
<dt><code>VISUAL</code></dt> 
<dd>Pathname of the text editor to use for the <code>visual</code> command and <code>~v</code> (see COMMAND ESCAPES); <code>EDITOR</code> is used for a less display oriented editor.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.mailcap, /etc/mailcap</dt> 
<dd>[Option] Personal and system-wide MIME type handler definition files, see The Mailcap files. (The shown names are part of the RFC 1524 standard search path <code>MAILCAPS</code>.)</dd> 
<dt>~/.mailrc, s-nail.rc</dt> 
<dd>User-specific and system-wide files giving initial commands, the Resource files. (The used filenames come from <var>MAILRC</var> and <var>system-mailrc</var>, respectively.)</dd> 
<dt>~/mbox</dt> 
<dd>The default value for <code>MBOX</code>.</dd> 
<dt>~/.mime.types, /etc/mime.types</dt> 
<dd>Personal and system-wide MIME types, see The mime.types files.</dd> 
<dt>~/.netrc</dt> 
<dd>[v15-compat][Option] The default location of the user's .netrc file – the section The .netrc file documents the file format. The used path can be set via <code>NETRC</code>.</dd> 
<dt>/dev/null</dt> 
<dd>The data sink <a href="/docs/linux/man/4-null/">null</a>(4).</dd> 
<dt>~/.rnd</dt> 
<dd>[Option] Possible location for persistent random entropy seed storage, see <var>tls-rand-file</var>.</dd>
</dl> <h3>Resource files</h3>
<p>Upon startup S-nail reads in several resource files, in order:</p>
<dl> 
<dt>s-nail.rc</dt> 
<dd>System wide initialization file (<var>system-mailrc</var>). Reading of this file can be suppressed, either by using the <code>-:</code> (and according argument) or <code>-n</code> command line options, or by setting the ENVIRONMENT variable <code>MAILX_NO_SYSTEM_RC</code>.</dd> 
<dt>~/.mailrc</dt> 
<dd>File giving initial commands. A different file can be chosen by setting the ENVIRONMENT variable <code>MAILRC</code>. Reading of this file can be suppressed with the <code>-:</code> command line option.</dd> 
<dt><var>mailx-extra-rc</var></dt> 
<dd>Defines a startup file to be read after all other resource files. It can be used to specify settings that are not understood by other <a href="/docs/linux/man/1-mailx/">mailx</a>(1) implementations, for example.</dd>
</dl>
<p>The content of these files is interpreted as follows:</p>

<ul> <li>The whitespace characters space, tabulator and newline, as well as those defined by the variable <var>ifs</var>, are removed from the beginning and end of input lines.</li> <li>Empty lines are ignored.</li> <li>Any other line is interpreted as a command. It may be spread over multiple input lines if the newline character is “escaped” by placing a reverse solidus character ‘<code>\</code>’ as the last character of the line; whereas any leading whitespace of follow lines is ignored, trailing whitespace before a escaped newline remains in the input.</li> <li>If the line (content) starts with the number sign ‘<code>#</code>’ then it is a comment-command and also ignored. (The comment-command is a real command, which does nothing, and therefore the usual follow lines mechanism applies!)</li>
</ul>
<p>Errors while loading these files are subject to the settings of <var>errexit</var> and <var>posix</var>. More files with syntactically equal content can be <code>source</code>ed. The following, saved in a file, would be an examplary content:</p> <pre> # This line is a comment command.  And y\
    es, it is really continued here.
set debug \
    verbose
    set editheaders</pre> <h3>The mime.types files</h3>
<p>As stated in HTML mail and MIME attachments S-nail needs to learn about MIME (Multipurpose Internet Mail Extensions) media types in order to classify message and attachment content. One source for them are mime.types files, the loading of which can be controlled by setting the variable <var>mimetypes-load-control</var>. Another is the command <code>mimetype</code>, which also offers access to S-nails MIME type cache. mime.types files have the following syntax:</p> <pre>type/subtype extension [extension ...]
# For example text/html html htm</pre> <p>where ‘<code>type/subtype</code>’ define the MIME media type, as standardized in RFC 2046: ‘<code>type</code>’ is used to declare the general type of data, while the ‘<code>subtype</code>’ specifies a specific format for that type of data. One or multiple filename ‘<code>extension</code>’s, separated by whitespace, can be bound to the media type format. Comments may be introduced anywhere on a line with a number sign ‘<code>#</code>’, causing the remaining line to be discarded. S-nail also supports an extended, non-portable syntax in especially crafted files, which can be loaded via the alternative value syntax of <var>mimetypes-load-control</var>, and prepends an optional ‘<code>type-marker</code>’:</p>

<p><code>[type-marker ]type/subtype extension [extension ...]</code></p>
<p>The following type markers are supported:</p>

<dl> 
<dt><var>?</var></dt> 
<dd>Treat message parts with this content as plain text.</dd> 
<dt><var>?t</var></dt> 
<dd>The same as plain <var>?</var>.</dd> 
<dt><var>?h</var></dt> 
<dd>Treat message parts with this content as HTML tagsoup. If the [Option]al HTML-tagsoup-to-text converter is not available treat the content as plain text instead.</dd> 
<dt><var>?H</var></dt> 
<dd>Likewise <var>?h</var>, but instead of falling back to plain text require an explicit content handler to be defined.</dd> 
<dt><var>?q</var></dt> 
<dd>If no handler can be found a text message is displayed which says so. This can be annoying, for example signatures serve a contextual purpose, their content is of no use by itself. This marker will avoid displaying the text message.</dd>
</dl>
<p>Further reading: for sending messages: <code>mimetype</code>, <var>mime-allow-text-controls</var>, <var>mimetypes-load-control</var>. For reading etc. messages: HTML mail and MIME attachments, The Mailcap files, <code>mimetype</code>, <var>mime-counter-evidence</var>, <var>mimetypes-load-control</var>, <var>pipe-TYPE/SUBTYPE</var>, <var>pipe-EXTENSION</var>.</p> <h3>The Mailcap files</h3>
<p>[Option] RFC 1524 defines a “User Agent Configuration Mechanism” to be used to inform mail user agent programs about the locally installed facilities for handling various data formats, i.e., about commands and how they can be used to display, edit et cetera MIME part contents, as well as a default path search that includes multiple possible locations of resource files, and the <code>MAILCAPS</code> environment variable to overwrite that. Handlers found from doing the path search will be cached, the command <code>mailcap</code> operates on that cache, and the variable <var>mailcap-disable</var> will suppress automatic loading, and usage of any mailcap handlers. HTML mail and MIME attachments gives a general overview of how MIME types are handled.</p>
<p>“Mailcap” files consist of a set of newline separated entries. Comment lines start with a number sign ‘<code>#</code>’ (in the first column!) and are ignored. Empty lines are ignored. All other lines are interpreted as mailcap entries. An entry definition may be split over multiple lines by placing the reverse solidus character ‘<code>\</code>’ last in all but the final line. The standard does not specify how leading whitespace of successive lines is to be treated, therefore they are retained.</p>
<p>“Mailcap” entries consist of a number of semicolon ‘<code>;</code>’ separated fields. The first two fields are mandatory and must occur in the specified order, the remaining fields are optional and may appear in any order. Leading and trailing whitespace of field content is ignored (removed). The reverse solidus ‘<code>\</code>’ character can be used to escape any following character including semicolon and itself in the content of the second field, and in value parts of any optional key/value field.</p>
<p>The first field defines the MIME ‘<code>TYPE/SUBTYPE</code>’ the entry is about to handle (case-insensitively). If the subtype is specified as an asterisk ‘<code>*</code>’ the entry is meant to match all subtypes of the named type, e.g., ‘<code>audio/*</code>’ would match any audio type. The second field is the <code>view</code> shell command used to display MIME parts of the given type.</p>
<p>Data consuming shell commands will be fed message (MIME part) data on standard input unless one or more instances of the (unquoted) string ‘<code>%s</code>’ are used: these formats will be replaced with a temporary file(name) that has been prefilled with the parts data. Data producing shell commands are expected to generata data on their standard output unless that format is used. In all cases any given ‘<code>%s</code>’ format is replaced with a properly shell quoted filename. When a command requests a temporary file via ‘<code>%s</code>’ then that will be removed again, as if the <code>x-mailx-tmpfile</code> and <code>x-mailx-tmpfile-fill</code> flags had been set; unless the command requests <code>x-mailx-async</code> the <code>x-mailx-tmpfile-unlink</code> flag is also implied; see below for more.</p>
<p>Optional fields define single-word flags (case-insensitive), or key / value pairs consisting of a case-insensitive keyword, an equals sign ‘<code>=</code>’, and a shell command; whitespace surrounding the equals sign is removed. Optional fields include the following:</p>
<dl> 
<dt><code>compose</code></dt> 
<dd>A program that can be used to compose a new body or body part in the given format. (Currently unused.)</dd> 
<dt><code>composetyped</code></dt> 
<dd>Similar to the <code>compose</code> field, but is to be used when the composing program needs to specify the ‘<code>Content-type:</code>’ header field to be applied to the composed data. (Currently unused.)</dd> 
<dt><code>copiousoutput</code></dt> 
<dd>A flag field which indicates that the output of the <code>view</code> command is integrable into S-nails normal visual display. It is mutually exclusive with <code>needsterminal</code>.</dd> 
<dt><code>description</code></dt> 
<dd>A textual description that describes this type of data. The text may optionally be enclosed within double quotation marks ‘<code>&quot;</code>’.</dd> 
<dt><code>edit</code></dt> 
<dd>A program that can be used to edit a body or body part in the given format. (Currently unused.)</dd> 
<dt><code>nametemplate</code></dt> 
<dd>This field specifies a filename format for the ‘<code>%s</code>’ format used in the shell command fields, in which ‘<code>%s</code>’ will be replaced by a random string. (The filename is also stored in and passed to subprocesses via <code>MAILX_FILENAME_TEMPORARY</code>.) The standard says this is “only expected to be relevant in environments where filename extensions are meaningful”, and so this field is ignored unless the ‘<code>%s</code>’ is a prefix, optionally followed by (ASCII) alphabetic and numeric characters, the underscore and the period. For example, to specify that a JPG file is to be passed to an image viewer with a name ending in ‘<code>.jpg</code>’, ‘<code>nametemplate=%s.jpg</code>’ can be used.</dd> 
<dt><code>needsterminal</code></dt> 
<dd>This flag field indicates that the given shell command must be run on an interactive terminal. S-nail will temporarily release the terminal to the given command in interactive mode, in non-interactive mode this entry will be entirely ignored; this flag implies <code>x-mailx-noquote</code>.</dd> 
<dt><code>print</code></dt> 
<dd>A program that can be used to print a message or body part in the given format. (Currently unused.)</dd> 
<dt><code>test</code></dt> 
<dd>Specifies a program to be run to test some condition, for example, the machine architecture, or the window system in use, to determine whether or not this mailcap entry applies. If the test fails, a subsequent mailcap entry should be sought; also see <code>x-mailx-test-once</code>. Standard I/O of the test program is redirected from and to /dev/null, and the format ‘<code>%s</code>’ is not supported (the data does not yet exist).</dd> 
<dt><code>textualnewlines</code></dt> 
<dd>A flag field which indicates that this type of data is line-oriented and that, if encoded in ‘<code>base64</code>’, all newlines should be converted to canonical form (CRLF) before encoding, and will be in that form after decoding. (Currently unused.)</dd> 
<dt><code>x11-bitmap</code></dt> 
<dd>Names a file, in X11 bitmap (xbm) format, which points to an appropriate icon to be used to visually denote the presence of this kind of data. This field is not used by S-nail.</dd> 
<dt><code>x-mailx-async</code></dt> 
<dd>Extension flag field that denotes that the given <code>view</code> command shall be executed asynchronously, without blocking S-nail. Cannot be used in conjunction with <code>needsterminal</code>; the standard output of the command will go to /dev/null.</dd> 
<dt><code>x-mailx-noquote</code></dt> 
<dd>An extension flag field that indicates that even a <code>copiousoutput</code> <code>view</code> command shall not be used when <var>quote</var>ing messages, as it would by default.</dd> 
<dt><code>x-mailx-test-once</code></dt> 
<dd>Extension flag which denotes whether the given <code>test</code> command shall be evaluated once only with its exit status being cached. This is handy if some global unchanging condition is to be queried, like “running under the X Window System”.</dd> 
<dt><code>x-mailx-tmpfile</code></dt> 
<dd>Extension flag field that requests creation of a zero-sized temporary file, the name of which is to be placed in the environment variable <code>MAILX_FILENAME_TEMPORARY</code>. It is an error to use this flag with commands that include a ‘<code>%s</code>’ format (because that is implemented by means of this temporary file).</dd> 
<dt><code>x-mailx-tmpfile-fill</code></dt> 
<dd>Normally the MIME part content is passed to the handler via standard input; if this flag is set then the data will instead be written into the implied <code>x-mailx-tmpfile</code>. In order to cause deletion of the temporary file you will have to set <code>x-mailx-tmpfile-unlink</code> explicitly! It is an error to use this flag with commands that include a ‘<code>%s</code>’ format.</dd> 
<dt><code>x-mailx-tmpfile-unlink</code></dt> 
<dd>Extension flag field that requests that the temporary file shall be deleted automatically when the command loop is entered again at latest. It is an error to use this flag with commands that include a ‘<code>%s</code>’ format, or in conjunction with <code>x-mailx-async</code>. <code>x-mailx-tmpfile</code> is implied.</dd> 
<dt><code>x-mailx-last-resort</code></dt> 
<dd>An extension flag that indicates that this handler shall only be used as a last resort, when no other source (see HTML mail and MIME attachments) provides a MIME handler.</dd> 
<dt><code>x-mailx-ignore</code></dt> 
<dd>An extension that enforces that this handler is not used at all.</dd>
</dl>
<p>The standard includes the possibility to define any number of additional fields, prefixed by ‘<code>x-</code>’. Flag fields apply to the entire “Mailcap” entry — in some unusual cases, this may not be desirable, but differentiation can be accomplished via separate entries, taking advantage of the fact that subsequent entries are searched if an earlier one does not provide enough information. For example, if a <code>view</code> command needs to specify the <code>needsterminal</code> flag, but the <code>compose</code> command shall not, the following will help out the latter:</p> <pre>application/postscript; ps-to-terminal %s; needsterminal
application/postscript; ps-to-terminal %s; compose=idraw %s</pre> <p>In value parts of command fields any occurrence of the format string ‘<code>%t</code>’ will be replaced by the ‘<code>TYPE/SUBTYPE</code>’ specification. Any named parameter from a messages' ‘<code>Content-type:</code>’ field may be embedded into the command line using the format ‘<code>%{</code>’ followed by the parameter name and a closing brace ‘<code>}</code>’ character. The entire parameter should appear as a single command line argument, regardless of embedded spaces, shell quoting will be performed by the RFC 1524 processor, thus:</p> <pre># Message
Content-type:  multipart/mixed; boundary=42

# Mailcap file
multipart/*; /usr/local/bin/showmulti \
  %t %{boundary}  ;  composetyped  = /usr/local/bin/makemulti

# Executed shell command
/usr/local/bin/showmulti multipart/mixed 42</pre> <p>Note that S-nail does not support handlers for multipart MIME parts as shown in this example (as of today). It does not support the additional formats ‘<code>%n</code>’ and ‘<code>%F</code>’. An example file, also showing how to properly deal with the expansion of ‘<code>%s</code>’, which includes any quotes that are necessary to make it a valid shell argument by itself and thus will cause undesired behaviour when placed in additional user-provided quotes:</p> <pre># Comment line
text/richtext; richtext %s; copiousoutput

text/x-perl; perl -cWT %s; nametemplate = %s.pl

# Exit EX_TEMPFAIL=75 on signal
application/pdf; \
  infile=%s\; \
    trap &quot;rm -f ${infile}&quot; EXIT\; \
    trap &quot;exit 75&quot; INT QUIT TERM\; \
    mupdf &quot;${infile}&quot;; \
  test = [ -n &quot;${DISPLAY}&quot; ]; \
  nametemplate = %s.pdf; x-mailx-async
application/pdf; pdftotext -layout - -; copiousoutput

application/*; echo &quot;This is \\&quot;%t\\&quot; but \
    is 50 \% Greek to me&quot; \; &lt; %s head -c 512 | cat -vet; \
  copiousoutput; x-mailx-noquote; x-mailx-last-resort</pre> <p>Further reading: HTML mail and MIME attachments, The mime.types files, <code>mimetype</code>, <code>MAILCAPS</code>, <var>mime-counter-evidence</var>, <var>pipe-TYPE/SUBTYPE</var>, <var>pipe-EXTENSION</var>.</p> <h3>The .netrc file</h3>
<p>User credentials for machine accounts (see On URL syntax and credential lookup) can be placed in the .netrc file, which will be loaded and cached when requested by <var>netrc-lookup</var>. The default location ~/.netrc may be overridden by the <code>NETRC</code> environment variable. As long as syntax constraints are honoured the file source may be replaced with the output of the shell command set in <var>netrc-pipe</var>, to load an encrypted file, for example. The cache can be managed with the command <code>netrc</code>.</p>
<p>The file consists of space, tabulator or newline separated tokens. This parser implements a superset of the original BSD syntax, but users should nonetheless be aware of portability glitches, shall their .netrc be usable across multiple programs and platforms:</p>

<ul> <li>BSD only supports double quotation marks, for example ‘<code>password &quot;pass with spaces&quot;</code>’.</li> <li>BSD (only?) supports escaping of single characters via a reverse solidus (a space could be escaped via ‘<code>\ </code>’), in- as well as outside of a quoted string. This method is assumed to be present, and will actively be used to quote double quotation marks ‘<code>&quot;</code>’ and reverse solidus ‘<code>\</code>’ characters inside the <code>login</code> and <code>password</code> tokens, for example for display purposes.</li> <li>BSD does not require a final quotation mark of the last user input token.</li> <li>The original BSD (Berknet) parser also supported a format which allowed tokens to be separated with commas – whereas at least Hewlett-Packard still seems to support this syntax, this parser does not!</li> <li>As a non-portable extension some widely-used programs support shell-style comments: if an input line starts, after any amount of whitespace, with a number sign ‘<code>#</code>’, then the rest of the line is ignored.</li> <li>Whereas other programs may require that the .netrc file is accessible by only the user if it contains a <code>password</code> token for any other <code>login</code> than “anonymous”, this parser will always require these strict permissions.</li>
</ul>
<p>Of the following list of supported tokens this parser uses (and caches) <code>machine</code>, <code>login</code> and <code>password</code>. An existing <code>default</code> entry will not be used.</p>
<dl> 
<dt><code>machine</code> <var>name</var></dt> 
<dd>The hostname of the entries' machine, lowercase-normalized before use. Any further file content, until either end-of-file or the occurrence of another <code>machine</code> or a <code>default</code> first-class token is bound (only related) to the machine <var>name</var>. <p>As an extension that should not be the cause of any worries this parser supports a single wildcard prefix for <var>name</var>:</p> <pre>machine *.example.com login USER password PASS
machine pop3.example.com login USER password PASS
machine smtp.example.com login USER password PASS</pre> <p>which would match ‘<code>xy.example.com</code>’ as well as ‘<code>pop3.example.com</code>’, but neither ‘<code>example.com</code>’ nor ‘<code>local.smtp.example.com</code>’. In the example neither ‘<code>pop3.example.com</code>’ nor ‘<code>smtp.example.com</code>’ will be matched by the wildcard, since the exact matches take precedence (it is however faster to specify it the other way around).</p> </dd> 
<dt><code>default</code></dt> 
<dd>This is the same as <code>machine</code> except that it is a fallback entry that is used shall none of the specified machines match; only one default token may be specified, and it must be the last first-class token.</dd> 
<dt><code>login</code> <var>name</var></dt> 
<dd>The user name on the remote machine.</dd> 
<dt><code>password</code> <var>string</var></dt> 
<dd>The user's password on the remote machine.</dd> 
<dt><code>account</code> <var>string</var></dt> 
<dd>Supply an additional account password. This is merely for FTP purposes.</dd> 
<dt><code>macdef</code> <var>name</var></dt> 
<dd>Define a macro. A macro is defined with the specified <var>name</var>; it is formed from all lines beginning with the next line and continuing until a blank line is (consecutive newline characters are) encountered. (Note that <code>macdef</code> entries cannot be utilized by multiple machines, too, but must be defined following the <code>machine</code> they are intended to be used with.) If a macro named <var>init</var> exists, it is automatically run as the last step of the login process. This is merely for FTP purposes.</dd>
</dl> <h2>EXAMPLES</h2> <h3>An example configuration</h3> <pre># This example assumes v15.0 compatibility mode
set v15-compat

# Request strict TLL transport layer security checks
set tls-verify=strict

# Where are the up-to-date TLS certificates?
# (Since we manage up-to-date ones explicitly, do not use any,
# possibly outdated, default certificates shipped with OpenSSL)
#set tls-ca-dir=/etc/ssl/certs
set tls-ca-file=/etc/ssl/certs/ca-certificates.crt
set tls-ca-no-defaults
#set tls-ca-flags=partial-chain
wysh set smime-ca-file=&quot;${tls-ca-file}&quot; \
  smime-ca-no-defaults #smime-ca-flags=&quot;${tls-ca-flags}&quot;

# This could be outsourced to a central configuration file via
# tls-config-file plus tls-config-module if the used library allows.
# CipherString: explicitly define the list of ciphers, which may
#   improve security, especially with protocols older than TLS v1.2.
#   See ciphers(1).  Possibly best to only use tls-config-pairs-HOST
#   (or -USER@HOST), as necessary, again..
#   Note that TLSv1.3 uses Ciphersuites= instead, which will join
#   with CipherString (if protocols older than v1.3 are allowed)
# Curves: especially with TLSv1.3 curves selection may be desired.
# MinProtocol,MaxProtocol: do not use protocols older than TLS v1.2.
#   Change this only when the remote server does not support it:
#   maybe use chain support via tls-config-pairs-HOST / -USER@HOST
#   to define such explicit exceptions, then, e.g.,
#     MinProtocol=TLSv1.1
if &quot;$tls-features&quot; =% ,+ctx-set-maxmin-proto,
  wysh set tls-config-pairs='\
      CipherString=TLSv1.2:!aNULL:!eNULL:@STRENGTH,\
      Curves=P-521:P-384:P-256,\
      MinProtocol=TLSv1.1'
else
  wysh set tls-config-pairs='\
      CipherString=TLSv1.2:!aNULL:!eNULL:@STRENGTH,\
      Curves=P-521:P-384:P-256,\
      Protocol=-ALL\,+TLSv1.1 \, +TLSv1.2\, +TLSv1.3'
endif

# Essential setting: select allowed character sets
set sendcharsets=utf-8,iso-8859-1

# A very kind option: when replying to a message, first try to
# use the same encoding that the original poster used herself!
set reply-in-same-charset

# When replying, do not merge From: and To: of the original message
# into To:.  Instead old From: -&gt; new To:, old To: -&gt; merge Cc:.
set recipients-in-cc

# When sending messages, wait until the Mail-Transfer-Agent finishs.
# Only like this you will be able to see errors reported through the
# exit status of the MTA (including the built-in SMTP one)!
set sendwait

# Only use built-in MIME types, no mime.types(5) files
set mimetypes-load-control

# Default directory where we act in (relative to $HOME)
set folder=mail
# A leading &quot;+&quot; (often) means: under *folder*
# *record* is used to save copies of sent messages
set MBOX=+mbox.mbox DEAD=+dead.txt \
  record=+sent.mbox record-files record-resent

# Make &quot;file mymbox&quot; and &quot;file myrec&quot; go to..
shortcut mymbox %:+mbox.mbox myrec +sent.mbox

# Not really optional, e.g., for S/MIME
set from='Your Name &lt;address@exam.ple&gt;'

# It may be necessary to set hostname and/or smtp-hostname
# if the &quot;SERVER&quot; of mta and &quot;domain&quot; of from do not match.
# The `urlencode' command can be used to encode USER and PASS
set mta=(smtps?|submissions?)://[USER[:PASS]@]SERVER[:PORT] \
  smtp-auth=login/plain... \
  smtp-use-starttls

# Never refuse to start into interactive mode, and more
set emptystart \
  colour-pager crt= \
  followup-to followup-to-honour=ask-yes fullnames \
  history-file=+.s-nailhist history-size=-1 history-gabby \
  mime-counter-evidence=0b1111 \
  prompt='?\$?!\$!/\$^ERRNAME[\$account#\$mailbox-display]? ' \
  reply-to-honour=ask-yes \
  umask=

# Only include the selected header fields when typing messages
headerpick type retain from_ date from to cc subject \
  message-id mail-followup-to reply-to
# ...when forwarding messages
headerpick forward retain subject date from to cc
# ...when saving message, etc.
#headerpick save ignore ^Original-.*$ ^X-.*$

# Some mailing lists
mlist '@xyz-editor\.xyz$' '@xyzf\.xyz$'
mlsubscribe '^xfans@xfans\.xyz$'

# Handle a few file extensions (to store MBOX databases)
filetype bz2 'bzip2 -dc' 'bzip2 -zc' \
  gz 'gzip -dc' 'gzip -c'  xz 'xz -dc' 'xz -zc' \
  zst 'zstd -dc' 'zstd -19 -zc' \
  zst.pgp 'gpg -d | zstd -dc' 'zstd -19 -zc | gpg -e'

# A real life example of a very huge free mail provider
# Instead of directly placing content inside `account',
# we `define' a macro: like that we can switch &quot;accounts&quot;
# from within *on-compose-splice*, for example!
define XooglX {
  set folder=~/spool/XooglX inbox=+syste.mbox sent=+sent
  set from='Your Name &lt;address@examp.ple&gt;'

  set pop3-no-apop-pop.gmXil.com
  shortcut pop %:pop3s://pop.gmXil.com
  shortcut imap %:imaps://imap.gmXil.com
  # Or, entirely IMAP based setup
  #set folder=imaps://imap.gmail.com record=&quot;+[Gmail]/Sent Mail&quot; \
  #   imap-cache=~/spool/cache

  set mta=smtp://USER:PASS@smtp.gmXil.com smtp-use-starttls
  # Alternatively:
  set mta=smtps://USER:PASS@smtp.gmail.com:465
}
account XooglX {
  \call XooglX
}

# Here is a pretty large one which does not allow sending mails
# if there is a domain name mismatch on the SMTP protocol level,
# which would bite us if the value of from does not match, e.g.,
# for people who have a sXXXXeforge project and want to speak
# with the mailing list under their project account (in from),
# still sending the message through their normal mail provider
define XandeX {
  set folder=~/spool/XandeX inbox=+syste.mbox sent=+sent
  set from='Your Name &lt;address@exam.ple&gt;'

  shortcut pop %:pop3s://pop.yaXXex.com
  shortcut imap %:imaps://imap.yaXXex.com

  set mta=smtps://USER:PASS@smtp.yaXXex.com:465 \
    hostname=yaXXex.com smtp-hostname=
}
account XandeX {
  \call Xandex
}

# Create some new commands so that, e.g., `ls /tmp' will..
commandalias lls '!ls ${LS_COLOUR_FLAG} -aFlrS'
commandalias llS '!ls ${LS_COLOUR_FLAG} -aFlS'

set pipe-message/external-body='?* echo $MAILX_EXTERNAL_BODY_URL'

# We do not support gpg(1) directly yet.  But simple --clearsign'd
# message parts can be dealt with as follows:
define V {
  localopts yes
  wysh set pipe-text/plain=$'?*#++=?\
    &lt; &quot;${MAILX_FILENAME_TEMPORARY}&quot; awk \
        -v TMPFILE=&quot;${MAILX_FILENAME_TEMPORARY}&quot; \'\
      BEGIN{done=0}\
      /^-----BEGIN PGP SIGNED MESSAGE-----/,/^$/ {\
        if(done++ != 0)\
          next;\
        print &quot;--- GPG --verify ---&quot;;\
        system(&quot;gpg --verify &quot; TMPFILE &quot; 2&gt;&amp;1&quot;);\
        print &quot;--- GPG --verify ---&quot;;\
        print &quot;&quot;;\
        next;\
      }\
      /^-----BEGIN PGP SIGNATURE-----/,\
          /^-----END PGP SIGNATURE-----/{\
        next;\
      }\
      {print}\
    \''
    print
}
commandalias V '\'call V</pre> <p>When storing passwords in ~/.mailrc appropriate permissions should be set on this file with ‘<code>$ chmod 0600 ~/.mailrc</code>’. If the [Option]al <var>netrc-lookup</var> is available user credentials can be stored in the central ~/.netrc file instead; e.g., here is a different version of the example account that sets up SMTP and POP3:</p> <pre>define XandeX {
  set folder=~/spool/XandeX inbox=+syste.mbox sent=+sent
  set from='Your Name &lt;address@exam.ple&gt;'
  set netrc-lookup
  # Load an encrypted ~/.netrc by uncommenting the next line
  #set netrc-pipe='gpg -qd ~/.netrc.pgp'

  set mta=smtps://smtp.yXXXXx.ru:465 \
      smtp-hostname= hostname=yXXXXx.com
  set pop3-keepalive=240 pop3-no-apop-pop.yXXXXx.ru
  commandalias xp fi pop3s://pop.yXXXXx.ru
}
account XandeX {
  \call XandeX
}</pre> <p>and, in the ~/.netrc file:</p> <pre>machine *.yXXXXx.ru login USER password PASS</pre> <p>This configuration should now work just fine:</p>

<p><code>$ echo text | s-nail -dvv -AXandeX -s Subject user@exam.ple</code></p> <h3>S/MIME step by step</h3>
<p>[Option] The first thing that is needed for Signed and encrypted messages with S/MIME is a personal certificate, and a private key. The certificate contains public information, in particular a name and email address(es), and the public key that can be used by others to encrypt messages for the certificate holder (the owner of the private key), and to <code>verify</code> signed messages generated with that certificate('s private key). Whereas the certificate is included in each signed message, the private key must be kept secret. It is used to decrypt messages that were previously encrypted with the public key, and to sign messages.</p>
<p>For personal use it is recommended to get a S/MIME certificate from one of the major CAs on the Internet. Many CAs offer such certificates for free. Usually offered is a combined certificate and private key in PKCS#12 format which S-nail does not accept directly. To convert it to PEM format, the following shell command can be used; please read on for how to use these PEM files.</p> <pre>$ openssl pkcs12 -in cert.p12 -out certpem.pem -clcerts -nodes
$ # Alternatively
$ openssl pkcs12 -in cert.p12 -out cert.pem -clcerts -nokeys
$ openssl pkcs12 -in cert.p12 -out key.pem -nocerts -nodes</pre> <p>There is also <a href="https://www.CAcert.org">https://www.CAcert.org</a> which issues client and server certificates to members of their community for free; their root certificate (<a href="https://www.cacert.org/certs/root.crt">https://www.cacert.org/certs/root.crt</a>) is often not in the default set of trusted CA root certificates, though, which means their root certificate has to be downloaded separately, and needs to be part of the S/MIME certificate validation chain by including it in <var>smime-ca-dir</var> or as a vivid member of the <var>smime-ca-file</var>. But let us take a step-by-step tour on how to setup S/MIME with a certificate from CAcert.org despite this situation!</p>
<p>First of all you will have to become a member of the CAcert.org community, simply by registrating yourself via the web interface. Once you are, create and verify all email addresses you want to be able to create signed and encrypted messages for/with using the corresponding entries of the web interface. Now ready to create S/MIME certificates, so let us create a new “client certificate”, ensure to include all email addresses that should be covered by the certificate in the following web form, and also to use your name as the “common name”.</p>
<p>Create a private key and a certificate request on your local computer (please see the manual pages of the used commands for more in-depth knowledge on what the used arguments etc. do):</p>

<p><code>$ openssl req -nodes -newkey rsa:4096 -keyout key.pem -out creq.pem</code></p>
<p>Afterwards copy-and-paste the content of “creq.pem” into the certificate-request (CSR) field of the web form on the CAcert.org website (you may need to unfold some “advanced options” to see the corresponding text field). This last step will ensure that your private key (which never left your box) and the certificate belong together (through the public key that will find its way into the certificate via the certificate-request). You are now ready and can create your CAcert certified certificate. Download and store or copy-and-paste it as “pub.crt”.</p>
<p>Yay. In order to use your new S/MIME setup a combined private key/public key (certificate) file has to be created:</p>

<p><code>$ cat key.pem pub.crt &gt; ME@HERE.com.paired</code></p>
<p>This is the file S-nail will work with. If you have created your private key with a passphrase then S-nail will ask you for it whenever a message is signed or decrypted, unless this operation has been automated as described in Signed and encrypted messages with S/MIME. Set the following variables to henceforth use S/MIME (setting <var>smime-ca-file</var> is of interest for verification only):</p> <pre>? set smime-ca-file=ALL-TRUSTED-ROOT-CERTS-HERE \
    smime-sign-cert=ME@HERE.com.paired \
    smime-sign-digest=SHA512 \
    smime-sign from=myname@my.host</pre> <h3>Using CRLs with S/MIME or TLS</h3>
<p>[Option] Certification authorities (CAs) issue certificate revocation lists (CRLs) on a regular basis. These lists contain the serial numbers of certificates that have been declared invalid after they have been issued. Such usually happens because the private key for the certificate has been compromised, because the owner of the certificate has left the organization that is mentioned in the certificate, etc. To seriously use S/MIME or TLS verification, an up-to-date CRL is required for each trusted CA. There is otherwise no method to distinguish between valid and invalidated certificates. S-nail currently offers no mechanism to fetch CRLs, nor to access them on the Internet, so they have to be retrieved by some external mechanism.</p>
<p>S-nail accepts CRLs in PEM format only; CRLs in DER format must be converted, like, e.g.:</p>

<p><code>$ openssl crl -inform DER -in crl.der -out crl.pem</code></p>
<p>To tell S-nail about the CRLs, a directory that contains all CRL files (and no other files) must be created. The <var>smime-crl-dir</var> or <var>tls-crl-dir</var> variables, respectively, must then be set to point to that directory. After that, S-nail requires a CRL to be present for each CA that is used to verify a certificate.</p> <h2>FAQ</h2>
<p>In general it is a good idea to turn on <var>debug</var> (<code>-d</code>) and / or <var>verbose</var> (<code>-v</code>, twice) if something does not work well. Very often a diagnostic message can be produced that leads to the problems' solution.</p> <h3>S-nail shortly hangs on startup</h3>
<p>This can have two reasons, one is the necessity to wait for a file lock and cannot be helped, the other being that S-nail calls the function <a href="/docs/linux/man/2-uname/">uname</a>(2) in order to query the nodename of the box (sometimes the real one is needed instead of the one represented by the internal variable <var>hostname</var>). One may have varying success by ensuring that the real hostname and ‘<code>localhost</code>’ have entries in /etc/hosts, or, more generally, that the name service is properly setup – and does <a href="/docs/linux/man/1-hostname/">hostname</a>(1) return the expected value? Does this local hostname have a domain suffix? RFC 6762 standardized the link-local top-level domain ‘<code>.local</code>’, try again after adding an (additional) entry with this extension.</p> <h3>I cannot login to Google mail (via OAuth)</h3>
<p>Since 2014 some free service providers classify programs as “less secure” unless they use a special authentication method (OAuth 2.0) which was not standardized for non-HTTP protocol authentication token query until August 2015 (RFC 7628).</p>
<p>Different to Kerberos / GSSAPI, which is developed since the mid of the 1980s, where a user can easily create a local authentication ticket for her- and himself with the locally installed <a href="/docs/linux/man/1-kinit/">kinit</a>(1) program, that protocol has no such local part but instead requires a world-wide-web query to create or fetch a token; since there is no local cache this query would have to be performed whenever S-nail is invoked (in interactive sessions situation may differ).</p>
<p>S-nail does not directly support OAuth. It, however, supports XOAUTH2 / OAUTHBEARER, see But, how about XOAUTH2 / OAUTHBEARER? If that is not used it is necessary to declare S-nail a “less secure app” (on the providers account web page) in order to read and send mail. However, it also seems possible to take the following steps instead:</p>

<ol> <li>give the provider the number of a mobile phone,</li> <li>enable “2-Step Verification”,</li> <li>create an application specific password (16 characters), and</li> <li>use that special password instead of the real Google account password in S-nail (for more on that see the section On URL syntax and credential lookup).</li>
</ol> <h3>But, how about XOAUTH2 / OAUTHBEARER?</h3>
<p>Following up I cannot login to Google mail (via OAuth) one OAuth-based authentication method is available: the OAuth 2.0 bearer token usage as standardized in RFC 6750 (according SASL mechanism in RFC 7628), also known as XOAUTH2 and OAUTHBEARER, allows fetching a temporary access token via the web that can locally be used as a <var>password</var>. The protocol is simple and extendable, token updates or even password changes via a simple TLS secured server login would be possible in theory, but today a web browser and an external support tool are prerequisites for using this authentication method. The token times out and must be periodically refreshed via the web.</p>
<p>Some hurdles must be taken before being able to use this method. Using GMail as an example, an application (that is a name) must be registered, for which credentials, a “client ID” and a “client secret”, need to be created and saved locally (in a secure way). These initial configuration steps can be performed at <a href="https://console.developers.google.com/apis/credentials">https://console.developers.google.com/apis/credentials</a>. Thereafter a refresh token can be requested; a python program to do this for GMail accounts is <a href="https://github.com/google/gmail-oauth2-tools/raw/master/python/oauth2.py">https://github.com/google/gmail-oauth2-tools/raw/master/python/oauth2.py</a>:</p> <pre>$ python oauth2.py --user=EMAIL \
  --client-id=THE-ID --client-secret=THE-SECRET \
  --generate_oauth2_token
To authorize token, visit this url and follow the directions:
  https://accounts.google.com/o/oauth2/auth?client_id=...
  Enter verification code: ...
  Refresh Token: ...
  Access Token: ...
  Access Token Expiration Seconds: 3600
$ # Of which the last three are actual token responses.
$ # Thereafter access tokens can regularly be refreshed
$ # via the created refresh token (read on)</pre> <p>The generated refresh token must also be saved locally (securely). The procedure as a whole can be read at <a href="https://github.com/google/gmail-oauth2-tools/wiki/OAuth2DotPyRunThrough">https://github.com/google/gmail-oauth2-tools/wiki/OAuth2DotPyRunThrough</a>. Since periodic timers are not yet supported, keeping an access token up-to-date (from within S-nail) can only be performed via the hook <var>on-main-loop-tick</var>, or (for sending only) <var>on-compose-enter</var> (for more on authentication please see the section On URL syntax and credential lookup):</p> <pre>set on-main-loop-tick=o-m-l-t on-compose-enter=o-c-e
define o-m-l-t {
  xcall update_access_token
}
define o-c-e {
  xcall update_access_token
}

set access_token_=0
define update_access_token {
  local set i epoch_sec epoch_nsec
  vput vexpr i epoch
  eval set $i # set epoch_sec/_nsec of vexpr epoch
  vput vexpr i + $access_token_ 2100
  if $epoch_sec -ge $i
    vput ! password python oauth2.py --user=EMAIL \
        --client-id=THE-ID --client-secret=THE-SECRET \
        --refresh-token=THE-REFRESH-TOKEN |\
      sed '1b PASS;d; :PASS s/^.\{1,\}:\(.\{1,\}\)$/\1/'
    vput csop password trim &quot;$password&quot;
    if -n &quot;$verbose&quot;
      echo password is &lt;$password&gt;
    endif
    set access_token_=$epoch_sec
  endif
}</pre> <h3>Not &quot;defunctional&quot;, but the editor key does not work</h3>
<p>Two thinkable situations: the first is a shadowed sequence; setting <var>debug</var>, or the most possible <var>verbose</var> mode, causes a printout of the <code>bind</code> tree after that is built; being a cache, this happens only upon startup or after modifying bindings.</p>
<p>Or second, terminal libraries (see On terminal control and line editor, <code>bind</code>, <var>termcap</var>) may report different codes than the terminal really sends, rendering bindings dysfunctional because expected and received data do not match; the <var>verbose</var> listing of <code>bind</code>ings will show the byte sequences that are expected. (One common source of problems is that the — possibly even non-existing — keypad is not turned on, and the resulting layout reports the keypad control codes for the normal keyboard keys.)</p>
<p>To overcome the situation use for example the program <a href="/docs/linux/man/1-cat/">cat</a>(1) with its option <code>-v</code>, if available, to see the byte sequences which are actually produced by keypresses, and use the variable <var>termcap</var> to make S-nail aware of them. The terminal this is typed on produces some unexpected sequences, here for an example the shifted home key:</p> <pre>? set verbose
? bind*
# 1B 5B=[ 31=1 3B=; 32=2 48=H
  bind base :kHOM z0
? x
$ cat -v
^[[H
$ s-nail -v -Stermcap='kHOM=\E[H'
? bind*
# 1B 5B=[ 48=H
  bind base :kHOM z0</pre> <h3>Can S-nail git-send-email?</h3>
<p>Yes. Put (at least parts of) the following in your ~/.gitconfig:</p> <pre>[sendemail]
smtpserver = /usr/bin/s-nail
smtpserveroption = -t
#smtpserveroption = -Sexpandaddr
smtpserveroption = -Athe-account-you-need
##
suppresscc = all
suppressfrom = false
assume8bitEncoding = UTF-8
#to = /tmp/OUT
confirm = always
chainreplyto = true
multiedit = false
thread = true
quiet = true
annotate = true</pre> <p>Newer <a href="/docs/linux/man/1-git/">git</a>(1) versions (v2.33.0) added the option <code>sendmailCmd</code>. Patches can also be send directly, for example:</p> <pre>$ git format-patch -M --stdout HEAD^ |
  s-nail -A the-account-you-need -t RECEIVER</pre> <h3>Howto handle stale dotlock files</h3>
<p><code>folder</code> sometimes fails to open MBOX mail databases because creation of dotlock files is impossible due to existing but unowned lock files. S-nail does not offer an option to deal with those files, because it is considered a site policy what counts as unowned, and what not. The site policy is usually defined by administrator(s), and expressed in the configuration of a locally installed MTA (for example Postfix ‘<code>stale_lock_time=500s</code>’). Therefore the suggestion:</p> <pre>$ &lt;/dev/null s-nail -s 'MTA: be no frog, handle lock' $LOGNAME</pre> <p>By sending a mail to yourself the local MTA can use its normal queue mechanism to try the delivery multiple times, finally decide a lock file has become stale, and remove it.</p> <h2>IMAP CLIENT</h2>
<p>[Option]ally there is IMAP client support available. This part of the program is obsolete and will vanish in v15 with the large MIME and I/O layer rewrite, because it uses old-style blocking I/O and makes excessive use of signal based long code jumps. Support can hopefully be readded later based on a new-style I/O, with SysV signal handling. In fact the IMAP support had already been removed from the codebase, but was reinstantiated on user demand: in effect the IMAP code is at the level of S-nail v14.8.16 (with <code>imapcodec</code> being the sole exception), and should be treated with some care.</p>
<p>IMAP uses the ‘<code>imap://</code>’ and ‘<code>imaps://</code>’ protocol prefixes, and an IMAP-based <var>folder</var> may be used. IMAP URLs (paths) undergo inspections and possible transformations before use (and the command <code>imapcodec</code> can be used to manually apply them to any given argument). Hierarchy delimiters are normalized, a step which is configurable via the <var>imap-delim</var> variable chain, but defaults to the first seen delimiter otherwise. S-nail supports internationalised IMAP names, and en- and decodes the names from and to the <var>ttycharset</var> as necessary and possible. If a mailbox name is expanded (see Filename transformations) to an IMAP mailbox, all names that begin with `+' then refer to IMAP mailboxes below the <var>folder</var> target box, while folder names prefixed by `@' refer to folders below the hierarchy base, so the following will list all folders below the current one when in an IMAP mailbox: ‘<code>folders @</code>’.</p>
<p>Note: some IMAP servers do not accept the creation of mailboxes in the hierarchy base, but require that they are created as subfolders of `INBOX' – with such servers a folder name of the form</p>

<p><code>imaps://mylogin@imap.myisp.example/INBOX.</code></p>
<p>should be used (the last character is the server's hierarchy delimiter). The following IMAP-specific commands exist:</p>
<dl> 
<dt><code>cache</code></dt> 
<dd>Only applicable to cached IMAP mailboxes; takes a message list and reads the specified messages into the IMAP cache.</dd> 
<dt><code>connect</code></dt> 
<dd>If operating in disconnected mode on an IMAP mailbox, switch to online mode and connect to the mail server while retaining the mailbox status. See the description of the <var>disconnected</var> variable for more information.</dd> 
<dt><code>disconnect</code></dt> 
<dd>If operating in online mode on an IMAP mailbox, switch to disconnected mode while retaining the mailbox status. See the description of the <var>disconnected</var> variable for more. A list of messages may optionally be given as argument; the respective messages are then read into the cache before the connection is closed, thus ‘<code>disco *</code>’ makes the entire mailbox available for disconnected use.</dd> 
<dt><code>imap</code></dt> 
<dd>Sends command strings directly to the current IMAP server. S-nail operates always in IMAP `selected state' on the current mailbox; commands that change this will produce undesirable results and should be avoided. Useful IMAP commands are: <dl> 
<dt>create</dt> 
<dd>Takes the name of an IMAP mailbox as an argument and creates it.</dd> 
<dt>getquotaroot</dt> 
<dd>(RFC 2087) Takes the name of an IMAP mailbox as an argument and prints the quotas that apply to the mailbox. Not all IMAP servers support this command.</dd> 
<dt>namespace</dt> 
<dd>(RFC 2342) Takes no arguments and prints the Personal Namespaces, the Other User's Namespaces and the Shared Namespaces. Each namespace type is printed in parentheses; if there are multiple namespaces of the same type, inner parentheses separate them. For each namespace a prefix and a hierarchy separator is listed. Not all IMAP servers support this command.</dd> </dl> </dd> 
<dt><code>imapcodec</code></dt> 
<dd>Perform IMAP path transformations. Supports <code>vput</code> (see Command modifiers), and manages the error number <var>!</var>. The first argument specifies the operation: <var>e[ncode]</var> normalizes hierarchy delimiters (see <var>imap-delim</var>) and converts the strings from the locale <var>ttycharset</var> to the internationalized variant used by IMAP, <var>d[ecode]</var> performs the reverse operation. Encoding will honour the (global) value of <var>imap-delim</var>.</dd>
</dl>
<p>The following IMAP-specific internal variables exist:</p>
<dl> 
<dt><var>disconnected</var></dt> 
<dd>(Boolean) When an IMAP mailbox is selected and this variable is set, no connection to the server is initiated. Instead, data is obtained from the local cache (see <var>imap-cache</var>). Mailboxes that are not present in the cache and messages that have not yet entirely been fetched from the server are not available; to fetch all messages in a mailbox at once, the command `<code>copy * /dev/null</code>' can be used while still in connected mode. Changes that are made to IMAP mailboxes in disconnected mode are queued and committed later when a connection to that server is made. This procedure is not completely reliable since it cannot be guaranteed that the IMAP unique identifiers (UIDs) on the server still match the ones in the cache at that time. Data is saved to <code>DEAD</code> when this problem occurs.</dd> 
<dt><var>disconnected-USER@HOST</var></dt> 
<dd>The specified account is handled as described for the <var>disconnected</var> variable above, but other accounts are not affected.</dd> 
<dt><var>imap-auth-USER@HOST</var>, <var>imap-auth</var></dt> 
<dd>Sets the IMAP authentication method. Supported are the default ‘<code>login</code>’ (called ‘<code>plain</code>’ by some servers), [v15-compat] ‘<code>oauthbearer</code>’ (see FAQ entry But, how about XOAUTH2 / OAUTHBEARER?), [v15-compat] ‘<code>external</code>’ and ‘<code>externanon</code>’ (for TLS secured connections which pass a client certificate via <var>tls-config-pairs</var>), as well as the [Option]al ‘<code>cram-md5</code>’ and ‘<code>gssapi</code>’. All methods need a <var>user</var> and a <var>password</var> except ‘<code>gssapi</code>’ and ‘<code>external</code>’, which only need the former. ‘<code>externanon</code>’ solely builds upon the credentials passed via a client certificate, and is usually the way to go since tested servers do not actually follow RFC 4422, and fail if additional credentials are actually passed.</dd> 
<dt><var>imap-cache</var></dt> 
<dd>Enables caching of IMAP mailboxes. The value of this variable must point to a directory that is either existent or can be created by S-nail. All contents of the cache can be deleted by S-nail at any time; it is not safe to make assumptions about them.</dd> 
<dt><var>imap-delim-USER@HOST</var>, <var>imap-delim-HOST</var>, <var>imap-delim</var></dt> 
<dd>The hierarchy separator used by the IMAP server. Whenever an IMAP path is specified it will undergo normalization. One of the normalization steps is the squeezing and adjustment of hierarchy separators. If this variable is set, any occurrence of any character of the given value that exists in the path will be replaced by the first member of the value; an empty value will cause the default to be used, it is ‘<code>/.</code>’. If not set, we will reuse the first hierarchy separator character that is discovered in a user-given mailbox name.</dd> 
<dt><var>imap-keepalive-USER@HOST</var>, <var>imap-keepalive-HOST</var>, <var>imap-keepalive</var></dt> 
<dd>IMAP servers may close the connection after a period of inactivity; the standard requires this to be at least 30 minutes, but practical experience may vary. Setting this variable to a numeric `value' greater than 0 causes a `NOOP' command to be sent each `value' seconds if no other operation is performed.</dd> 
<dt><var>imap-list-depth</var></dt> 
<dd>When retrieving the list of folders on an IMAP server, the <code>folders</code> command stops after it has reached a certain depth to avoid possible infinite loops. The value of this variable sets the maximum depth allowed. The default is 2. If the folder separator on the current IMAP server is a slash `/', this variable has no effect and the <code>folders</code> command does not descend to subfolders.</dd> 
<dt><var>imap-use-starttls-USER@HOST</var>, <var>imap-use-starttls-HOST</var>, <var>imap-use-starttls</var></dt> 
<dd>Causes S-nail to issue a `STARTTLS' command to make an unencrypted IMAP session TLS encrypted. This functionality is not supported by all servers, and is not used if the session is already encrypted by the IMAPS method.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1), <a href="/docs/linux/man/1-gpg/">gpg</a>(1), <a href="/docs/linux/man/1-more/">more</a>(1), <a href="/docs/linux/man/1-newaliases/">newaliases</a>(1), openssl(1), <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1), <a href="/docs/linux/man/3-iconv/">iconv</a>(3), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3), <a href="/docs/linux/man/5-aliases/">aliases</a>(5), <a href="/docs/linux/man/5-termcap/">termcap</a>(5), <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5), <a href="/docs/linux/man/7-locale/">locale</a>(7), <a href="/docs/linux/man/7-mailaddr/">mailaddr</a>(7), <a href="/docs/linux/man/7-re_format/">re_format</a>(7) (or <a href="/docs/linux/man/7-regex/">regex</a>(7)), mailwrapper(8), sendmail(8)</p> <h2>HISTORY</h2>
<p>M. Douglas McIlroy writes in his article “A Research UNIX Reader: Annotated Excerpts from the Programmer's Manual, 1971-1986” that a <a href="/docs/linux/man/1-mail/">mail</a>(1) command already appeared in First Edition UNIX in 1971:</p>
<p>Electronic mail was there from the start. Never satisfied with its exact behavior, everybody touched it at one time or another: to assure the safety of simultaneous access, to improve privacy, to survive crashes, to exploit uucp, to screen out foreign freeloaders, or whatever. Not until v7 did the interface change (Thompson). Later, as mail became global in its reach, Dave Presotto took charge and brought order to communications with a grab-bag of external networks (v8).</p>
<p>BSD Mail, in large parts compatible with UNIX mail, was written in 1978 by Kurt Shoens and developed as part of the BSD UNIX distribution until 1995. This manual page is derived from “The Mail Reference Manual” that Kurt Shoens wrote for Mail 1.3, included in 3BSD in 1980. The common UNIX and BSD denominator became standardized as <a href="/docs/linux/man/1-mailx/">mailx</a>(1) in the X/Open Portability Guide Issue 2 (January 1987). After the rise of Open Source BSD variants Mail saw continuous development in the individual code forks, noticeably by Christos Zoulas in NetBSD. Based upon this Nail, later Heirloom Mailx, was developed by Gunnar Ritter in the years 2000 until 2008. Since 2012 S-nail is maintained by Steffen Nurpmeso.</p>
<p>Electronic mail exchange in general is a concept even older. The earliest well documented electronic mail system was part of the Compatible Time Sharing System (CTSS) at MIT, its MAIL command had been proposed in a staff planning memo at the end of 1964 and was implemented in mid-1965 when Tom Van Vleck and Noel Morris wrote the necessary code. Similar communication programs were built for other timesharing systems. One of the most ambitious and influential was Murray Turoff's EMISARI. Created in 1971 for the United States Office of Emergency Preparedness, EMISARI combined private electronic messages with a chat system, public postings, voting, and a user directory.</p>
<p>During the 1960s it was common to connect a large number of terminals to a single, central computer. Connecting two computers together was relatively unusual. This began to change with the development of the ARPANET, the ancestor of today's Internet. In 1971 Ray Tomlinson adapted the SNDMSG program, originally developed for the University of California at Berkeley timesharing system, to give it the ability to transmit a message across the network into the mailbox of a user on a different computer. For the first time it was necessary to specify the recipient's computer as well as an account name. Tomlinson decided that the underused commercial at ‘<code>@</code>’ would work to separate the two.</p>
<p>Sending a message across the network was originally treated as a special instance of transmitting a file, and so a MAIL command was included in RFC 385 on file transfer in 1972. Because it was not always clear when or where a message had come from, RFC 561 in 1973 aimed to formalize electronic mail headers, including “from”, “date”, and “subject”. In 1975 RFC 680 described fields to help with the transmission of messages to multiple users, including “to”, “cc”, and “bcc”. In 1977 these features and others went from best practices to a binding standard in RFC 733. Queen Elizabeth II of England became the first head of state to send electronic mail on March 26 1976 while ceremonially opening a building in the British Royal Signals and Radar Establishment (RSRE) in Malvern.</p> <h2>AUTHORS</h2>
<p>Kurt Shoens, Edward Wang, Keith Bostic, Christos Zoulas, Gunnar Ritter. S-nail is developed by Steffen Nurpmeso ⟨s-mailx@lists.sdaoden.eu⟩.</p> <h2>CAVEATS</h2>
<p>[v15 behaviour may differ] Interrupting an operation via <code>SIGINT</code> aka ‘<code>control-C</code>’ from anywhere else but a command prompt is very problematic and likely to leave the program in an undefined state: many library functions cannot deal with the <code>siglongjmp</code>(<var>3</var>) that this software (still) performs; even though efforts have been taken to address this, no sooner but in v15 it will have been worked out: interruptions have not been disabled in order to allow forceful breakage of hanging network connections, for example (all this is unrelated to <var>ignore</var>).</p>
<p>The SMTP and POP3 protocol support of S-nail is very basic. Also, if it fails to contact its upstream SMTP server, it will not make further attempts to transfer the message at a later time (setting <var>save</var> and <var>sendwait</var> may be useful). If this is a concern, it might be better to set up a local SMTP server that is capable of message queuing.</p> <h2>BUGS</h2>
<p>When a network-based mailbox is open, directly changing to another network-based mailbox of a different protocol (i.e., from POP3 to IMAP or vice versa) will cause a “deadlock”.</p>
<p>After deleting some message of a POP3 mailbox the header summary falsely claims that there are no messages to display, one needs to perform a scroll or dot movement to restore proper state.</p>
<p>In ‘<code>thread</code>’ed <code>sort</code> mode a power user may encounter crashes very occasionally (this is may and very).</p>
<p>Please report bugs to the <var>contact-mail</var> address, for example from within s-nail: ‘<code>? <code>eval</code> <code>mail</code> $contact-mail</code>’. Including the <var>verbose</var> output of the command <code>version</code> may be helpful:</p> <pre>? wysh set escape=! verbose; vput version xy; unset verbose;\
  eval mail $contact-mail
Bug subject
!I xy
!.</pre> <p>Information on the web at ‘<code>$ s-nail -X 'echo $<var>contact-web</var>; x'</code>’.</p>
