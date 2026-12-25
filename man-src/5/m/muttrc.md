---
title: "muttrc(5)"
name: "muttrc"
section: "5"
letter: "m"
url: "/docs/linux/man/5-muttrc/"
description: "muttrc – Configuration file for the Mutt Mail User Agent"
---

<p>muttrc – Configuration file for the Mutt Mail User Agent</p> <h2>DESCRIPTION</h2>
<p>A mutt configuration file consists of a series of “commands”. Each line of the file may contain one or more commands. When multiple commands are used, they must be separated by a semicolon (“<b>;</b>”).</p>
<p>The hash mark, or pound sign (“<b>#</b>”), is used as a “comment” character. You can use it to annotate your initialization file. All text after the comment character to the end of the line is ignored.</p>
<p>Single quotes (“<b>'</b>”) and double quotes (“<b>&quot;</b>”) can be used to quote strings which contain spaces or other special characters. The difference between the two types of quotes is similar to that of many popular shell programs, namely that a single quote is used to specify a literal string (one that is not interpreted for shell variables or quoting with a backslash [see next paragraph]), while double quotes indicate a string which should be evaluated. For example, backticks are evaluated inside of double quotes, but not single quotes.</p>
<p><b>\</b> quotes the next character, just as in shells such as bash and zsh. For example, if want to put quotes (“<b>&quot;</b>”) inside of a string, you can use “<b>\</b>” to force the next character to be a literal instead of interpreted character.</p>
<p>“<b>\\</b>” means to insert a literal “<b>\</b>” into the line. “<b>\n</b>” and “<b>\r</b>” have their usual C meanings of linefeed and carriage-return, respectively.</p>
<p>A “<b>\</b>” at the end of a line can be used to split commands over multiple lines, provided that the split points don't appear in the middle of command names.</p>
<p>It is also possible to substitute the output of a Unix command in an initialization file. This is accomplished by enclosing the command in backticks (<b>`</b><i>command</i><b>`</b>).</p>
<p>UNIX environment variables can be accessed like the way it is done in shells like sh and bash: Prepend the name of the variable by a dollar (“<b>$</b>”) sign.</p> <h2>COMMANDS</h2>
<pre><b>alias</b> [<b>-group</b> <i>name</i> [...]] <i>key</i> <i>address</i> [<b>,</b> <i>address</i> [ ... ]]
<b>unalias</b> [<b> * </b> | <i>key</i> ]</pre>
<dl> 
 
<dd><b>alias</b> defines an alias <i>key</i> for the given addresses. Each <i>address</i> will be resolved into either an email address (user@example.com) or a named email address (User Name &lt;user@example.com&gt;). The address may be specified in either format, or in the format “user@example.com (User Name)”. <b>unalias</b> removes the alias corresponding to the given <i>key</i> or all aliases when “<b>*</b>” is used as an argument. The optional <b>-group</b> argument to <b>alias</b> causes the aliased address(es) to be added to the named <i>group</i>.</dd>
</dl>

<pre><b>group</b> [<b>-group</b> <i>name</i>] [<b>-rx</b> <i>EXPR</i> [ <i>...</i> ]] [<b>-addr</b> <i>address</i> [ <i>...</i> ]]
<b>ungroup</b> [<b>-group</b> <i>name</i> ] [ <b>*</b> | [[<b>-rx</b> <i>EXPR</i> [ <i>...</i> ]] [<b>-addr</b> <i>address</i> [ <i>...</i> ]]]</pre>
<dl> 
 
<dd><b>group</b> is used to directly add either addresses or regular expressions to the specified group or groups. The different categories of arguments to the <b>group</b> command can be in any order. The flags <i>-rx</i> and <i>-addr</i> specify what the following strings (that cannot begin with a hyphen) should be interpreted as: either a regular expression or an email address, respectively. <b>ungroup</b> is used to remove addresses or regular expressions from the specified group or groups. The syntax is similar to the <b>group</b> command, however the special character <b>*</b> can be used to empty a group of all of its contents.</dd> 
 
<dd>These address groups can also be created implicitly by the <b>alias</b>, <b>lists</b>, <b>subscribe</b> and <b>alternates</b> commands by specifying the optional <i>-group</i> option.</dd> 
 
<dd>Once defined, these address groups can be used in patterns to search for and limit the display to messages matching a group.</dd>
</dl>

<pre><b>alternates</b> [<b>-group</b> <i>name</i>] <i>regexp</i> [ <i>regexp</i> [ ... ]]
<b>unalternates</b> [<b> * </b> | <i>regexp</i> [ <i>regexp</i> [ ... ]] ]</pre>
<dl> 
 
<dd><b>alternates</b> is used to inform mutt about alternate addresses where you receive mail; you can use regular expressions to specify alternate addresses. This affects mutt's idea about messages from you, and messages addressed to you. <b>unalternates</b> removes a regular expression from the list of known alternates. The <b>-group</b> flag causes all of the subsequent regular expressions to be added to the named group.</dd>
</dl>

<pre><b>alternative_order</b> <i>type</i>[<b>/</b><i>subtype</i>] [ ... ]
<b>unalternative_order</b> [<b> * </b> | <i>type</i>/<i>subtype</i>] [...]</pre>
<dl> 
 
<dd><b>alternative_order</b> command permits you to define an order of preference which is used by mutt to determine which part of a <b>multipart/alternative</b> body to display. A subtype of “<b>*</b>” matches any subtype, as does an empty subtype. <b>unalternative_order</b> removes entries from the ordered list or deletes the entire list when “<b>*</b>” is used as an argument.</dd>
</dl>

<pre><b>attachments</b> [ <b>+</b> | <b>-</b> ]<i>disposition</i> <i>mime-type</i>
<b>unattachments</b> [ <b>+</b> | <b>-</b> ]<i>disposition</i><i> </i><i>mime-type</i><i></i>
<i></i><b>attachments</b><i> </i><b>?</b><i></i>
<i></i><b>unattachments</b><i> </i><b>*</b><i></i></pre>
<dl> 
 
<dd><b>attachments</b> specifies what kinds of attachments are used for Mutt's attachment counting and searching support.</dd> 
 
<dd><i>disposition</i> is the attachment's Content-Disposition type - either inline or attachment. You can abbreviate this to I or A.</dd> 
 
<dd>The first part of a message or multipart group, if inline, is counted separately than other inline parts. Specify root or R for disposition to count these as attachments. If this first part is of type multipart/alternative, note that its top-level inline parts are also counted via root disposition (if $count_alternatives is set).</dd> 
 
<dd><i>disposition</i> is prefixed by either a <b>+</b> symbol or a <b>-</b> symbol. If it's a <b>+</b>, you're saying that you want to allow this disposition and MIME type to qualify. If it's a <b>-</b>, you're saying that this disposition and MIME type is an exception to previous <b>+</b> rules.</dd> 
 
<dd><i>mime-type</i> is the MIME type of the attachment you want the command to affect. A MIME type is always of the format major/minor, where major describes the broad category of document you're looking at, and minor describes the specific type within that category. The major part of mime-type must be literal text (or the special token <b>*</b>), but the minor part may be a regular expression. (Therefore, <b>*/.*</b> matches any MIME type.)</dd> 
 
<dd>The MIME types you give to the attachments directive are a kind of pattern. When you use the attachments directive, the patterns you specify are added to a list. When you use unattachments, the pattern is removed from the list. The patterns are not expanded and matched to specific MIME types at this time - they're just text in a list. They're only matched when actually evaluating a message.</dd>
</dl>

<pre><b>auto_view</b> <i>type</i>[<b>/</b><i>subtype</i>] [ ... ]
<b>unauto_view</b> <i>type</i>[<b>/</b><i>subtype</i>] [ ... ]</pre>
<dl> 
 
<dd>These commands permits you to specify that mutt should automatically convert the given MIME types to text/plain when displaying messages. For this to work, there must be a <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) entry for the given MIME type with the <b>copiousoutput</b> flag set. A subtype of “<b>*</b>” matches any subtype, as does an empty subtype.</dd>
</dl>

<pre><b>mime_lookup</b> <i>type</i>[<b>/</b><i>subtype</i>] [ ... ]
<b>unmime_lookup</b> <i>type</i>[<b>/</b><i>subtype</i>] [ ... ]</pre>
<dl> 
 
<dd>This command permits you to define a list of &quot;data&quot; MIME content types for which mutt will try to determine the actual file type from the file name, and not use a <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) entry given for the original MIME type. For instance, you may add the <b>application/octet-stream</b> MIME type to this list.</dd>
</dl>
<dl> 
<dt><b>bind</b> <i>map1,map2,...</i> <i>key</i> <i>function</i></dt> 
<dd>This command binds the given <i>key</i> for the given <i>map</i> or maps to the given <i>function</i>. Multiple maps may be specified by separating them with commas (no whitespace is allowed).</dd>
<dd>Valid maps are: <b>generic</b>, <b>alias</b>, <b>attach</b>, <b>browser</b>, <b>editor</b>, <b>index</b>, <b>compose</b>, <b>pager</b>, <b>pgp</b>, <b>postpone</b>, <b>mix</b>.</dd> 
 
<dd>For more information on keys and functions, please consult the Mutt Manual. Note that the function name is to be specified without angle brackets.</dd></dl>
<dl> 
<dt><b>account-hook</b> [<b>!</b>]<i>regexp</i> <i>command</i></dt> 
<dd>This hook is executed whenever you access a remote mailbox. Useful to adjust configuration settings to different IMAP or POP servers.</dd> 
<dt><b>charset-hook</b> <i>alias</i> <i>charset</i></dt> 
<dd>This command defines an alias for a character set. This is useful to properly display messages which are tagged with a character set name not known to mutt.</dd> 
<dt><b>iconv-hook</b> <i>charset</i> <i>local-charset</i></dt> 
<dd>This command defines a system-specific name for a character set. This is useful when your system's <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) implementation does not understand MIME character set names (such as <b>iso-8859-1</b>), but instead insists on being fed with implementation-specific character set names (such as <b>8859-1</b>). In this specific case, you'd put this into your configuration file:</dd>
<dd><b>iconv-hook iso-8859-1 8859-1</b></dd></dl>
<dl> 
<dt><b>message-hook</b> [<b>!</b>]<i>pattern</i> <i>command</i></dt> 
<dd>Before mutt displays (or formats for replying or forwarding) a message which matches the given <i>pattern</i> (or, when it is preceded by an exclamation mark, does not match the <i>pattern</i>), the given <i>command</i> is executed. When multiple <b>message-hook</b>s match, they are executed in the order in which they occur in the configuration file.</dd> 
<dt><b>folder-hook</b> [<b>!</b>]<i>regexp</i> <i>command</i></dt> 
<dd>When mutt enters a folder which matches <i>regexp</i> (or, when <i>regexp</i> is preceded by an exclamation mark, does not match <i>regexp</i>), the given <i>command</i> is executed.</dd>
<dd>When several <b>folder-hook</b>s match a given mail folder, they are executed in the order given in the configuration file.</dd></dl>
<dl> 
<dt><b>macro</b> <i>map</i> <i>key</i> <i>sequence</i> [ <i>description</i> ]</dt> 
<dd>This command binds the given <i>sequence</i> of keys to the given <i>key</i> in the given <i>map</i> or maps. For valid maps, see <b>bind</b>. To specify multiple maps, put only a comma between the maps.</dd>
</dl>

<pre><b>color</b> <i>object</i> [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i> [ <i>regexp</i> ]
<b>color</b> index [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i> [ <i>pattern</i> ]
<b>color</b> compose <i>composeobject</i> [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i>
<b>uncolor</b> index <i>pattern</i> [ <i>pattern</i> ... ]</pre>
<dl> 
 
<dd>If your terminal supports color, these commands can be used to assign <i>foreground</i>/<i>background</i> combinations to certain objects. Valid objects are: <b>attachment</b>, <b>body</b>, <b>bold</b>, <b>error</b>, <b>header</b>, <b>hdrdefault</b>, <b>index</b>, <b>indicator</b>, <b>markers</b>, <b>message</b>, <b>normal</b>, <b>prompt</b>, <b>quoted</b>, <b>quoted<i>N</i></b>, <b>search</b>, <b>signature</b>, <b>status</b>, <b>tilde</b>, <b>tree</b>, <b>underline</b>. If the sidebar is enabled the following objects are also valid: <b>sidebar_divider</b>, <b>sidebar_flagged</b>, <b>sidebar_highlight</b>, <b>sidebar_indicator</b>, <b>sidebar_new</b>, <b>sidebar_spoolfile</b>. The <b>body</b> and <b>header</b> objects allow you to restrict the colorization to a regular expression. The <b>index</b> object permits you to select colored messages by pattern.</dd> 
 
<dd>Valid composeobjects include <b>header</b>, <b>security_encrypt</b>, <b>security_sign</b>, <b>security_both</b>, <b>security_none</b>.</dd> 
 
<dd>Valid colors include: <b>white</b>, <b>black</b>, <b>green</b>, <b>magenta</b>, <b>blue</b>, <b>cyan</b>, <b>yellow</b>, <b>red</b>, <b>default</b>, <b>color<i>N</i></b>.</dd> 
 
<dd>Valid attributes include: <b>none</b>, <b>bold</b>, <b>underline</b>, <b>reverse</b>, and <b>standout</b>.</dd>
</dl>

<pre><b>mono</b> <i>object</i> <i>attribute</i> [ <i>regexp</i> ]
<b>mono</b> index <i>attribute</i> [ <i>pattern</i> ]</pre>
<dl> 
 
<dd>For terminals which don't support color, you can still assign attributes to objects.</dd>
</dl>
<dl> 
<dt>[<b>un</b>]<b>ignore</b> <i>pattern</i> [ <i>pattern</i> ... ]</dt> 
<dd>The <b>ignore</b> command permits you to specify header fields which you usually don't wish to see. Any header field whose tag <i>begins</i> with an “ignored” pattern will be ignored, when $weed is set.</dd>
<dd>The <b>unignore</b> command permits you to define exceptions from the above mentioned list of ignored headers.</dd></dl>

<pre><b>lists</b> [<b>-group</b> <i>name</i>] <i>regexp</i> [ <i>regexp</i> ... ]
<b>unlists</b> <i>regexp</i> [ <i>regexp</i> ... ]
<b>subscribe</b> [<b>-group</b> <i>name</i>] <i>regexp</i> [ <i>regexp</i> ... ]
<b>unsubscribe</b> <i>regexp</i> [ <i>regexp</i> ... ]</pre>
<dl> 
 
<dd>Mutt maintains two lists of mailing list address patterns, a list of subscribed mailing lists, and a list of known mailing lists. All subscribed mailing lists are known. Patterns use regular expressions.</dd> 
 
<dd>The <b>lists</b> command adds a mailing list address to the list of known mailing lists. The <b>unlists</b> command removes a mailing list from the lists of known and subscribed mailing lists. The <b>subscribe</b> command adds a mailing list to the lists of known and subscribed mailing lists. The <b>unsubscribe</b> command removes it from the list of subscribed mailing lists. The <b>-group</b> flag adds all of the subsequent regular expressions to the named group.</dd>
</dl>
<dl> 
<dt><b>mbox-hook</b> [<b>!</b>]<i>regexp</i> <i>mailbox</i></dt> 
<dd>When mutt changes to a mail folder which matches <i>regexp</i>, <i>mailbox</i> will be used as the “mbox” folder, i.e., read messages will be moved to that folder when the mail folder is left.</dd>
<dd>The first matching <b>mbox-hook</b> applies.</dd></dl>

<pre><b>mailboxes</b> [[<b>-notify</b> | <b>-nonotify</b>]
           [<b>-poll</b> | <b>-nopoll</b>]
           [[<b>-label</b> <i>label</i>] | <b>-nolabel</b>]
           <i>filename</i>] [ ... ]
<b>unmailboxes</b> [ <b>*</b> | <i>filename</i> ... ]</pre>
<dl> 
 
<dd>The <b>mailboxes</b> specifies folders which can receive mail and which will be checked for new messages. When changing folders, pressing space will cycle through folders with new mail. The <b>unmailboxes</b> command is used to remove a file name from the list of folders which can receive mail. If &quot;<b>*</b>&quot; is specified as the file name, the list is emptied.</dd>
</dl>

<pre><b>my_hdr</b> <i>string</i>
<b>unmy_hdr</b> <i>field</i></pre>
<dl> 
 
<dd>Using <b>my_hdr</b>, you can define headers which will be added to the messages you compose. <b>unmy_hdr</b> will remove the given user-defined headers.</dd>
</dl>
<dl> 
<dt><b>hdr_order</b> <i>header1</i> <i>header2</i> [ ... ]</dt> 
<dd>With this command, you can specify an order in which mutt will attempt to present headers to you when viewing messages with $weed set.</dd> 
<dt><b>save-hook</b> [<b>!</b>]<i>pattern</i> <i>filename</i></dt> 
<dd>When a message matches <i>pattern</i>, the default file name when saving it will be the given <i>filename</i>.</dd> 
<dt><b>fcc-hook</b> [<b>!</b>]<i>pattern</i> <i>filename</i></dt> 
<dd>When an outgoing message matches <i>pattern</i>, the default file name for storing a copy (fcc) will be the given <i>filename</i>.</dd> 
<dt><b>fcc-save-hook</b> [<b>!</b>]<i>pattern</i> <i>filename</i></dt> 
<dd>This command is an abbreviation for identical <b>fcc-hook</b> and <b>save-hook</b> commands.</dd> 
<dt><b>send-hook</b> [<b>!</b>]<i>pattern</i> <i>command</i></dt> 
<dd>When composing a message matching <i>pattern</i>, <i>command</i> is executed. When multiple <b>send-hook</b>s match, they are executed in the order in which they occur in the configuration file.</dd> 
<dt><b>send2-hook</b> [<b>!</b>]<i>pattern</i> <i>command</i></dt> 
<dd>Whenever a message matching <i>pattern</i> is changed (either by editing it or by using the compose menu), <i>command</i> is executed. When multiple <b>send2-hook</b>s match, they are executed in the order in which they occur in the configuration file. Possible applications include setting the $sendmail variable when a message's from header is changed.</dd>
<dd><b>send2-hook</b> execution is not triggered by use of <b>enter-command</b> from the compose menu.</dd></dl>
<dl> 
<dt><b>reply-hook</b> [<b>!</b>]<i>pattern</i> <i>command</i></dt> 
<dd>When replying to a message matching <i>pattern</i>, <i>command</i> is executed. When multiple <b>reply-hook</b>s match, they are executed in the order in which they occur in the configuration file, but all <b>reply-hook</b>s are matched and executed before <b>send-hook</b>s, regardless of their order in the configuration file.</dd> 
<dt><b>crypt-hook</b> <i>regexp</i> <i>key-id</i></dt> 
<dd>The crypt-hook command provides a method by which you can specify the ID of the public key to be used when encrypting messages to a certain recipient. The meaning of &quot;key ID&quot; is to be taken broadly: This can be a different e-mail address, a numerical key ID, or even just an arbitrary search string. You may use multiple <b>crypt-hook</b>s with the same <i>regexp</i>; multiple matching <b>crypt-hook</b>s result in the use of multiple <i>key-id</i>s for a recipient.</dd> 
<dt><b>index-format-hook</b> <i>name</i> [<b>!</b>]<i>pattern</i> <i>format-string</i></dt> 
<dd>This command is used to inject format strings dynamically into $index_format based on pattern matching against the current message.</dd>
<dd>The $index_format expando <i>%@name@</i> specifies a placeholder for the injection. Index-format-hooks with the same <i>name</i> are matched using <i>pattern</i> against the current message. Matching is done in the order specified in the .muttrc, with the first match being used. The hook's <i>format-string</i> is then substituted and evaluated.</dd></dl>

<pre><b>open-hook</b> <i>regexp</i> &quot;<i>command</i>&quot;
<b>close-hook</b> <i>regexp</i> &quot;<i>command</i>&quot;
<b>append-hook</b> <i>regexp</i> &quot;<i>command</i>&quot;</pre>
<dl> 
 
<dd>These commands provide a way to handle compressed folders. The given <b>regexp</b> specifies which folders are taken as compressed (e.g. &quot;<i>\\.gz$</i>&quot;). The commands tell Mutt how to uncompress a folder (<b>open-hook</b>), compress a folder (<b>close-hook</b>) or append a compressed mail to a compressed folder (<b>append-hook</b>). The <i>command</i> string is the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) like format string, and it should accept two parameters: <b>%f</b>, which is replaced with the (compressed) folder name, and <b>%t</b> which is replaced with the name of the temporary folder to which to write.</dd>
</dl>

<pre><b>push</b> <i>string</i>
<b>exec</b> <i>function</i> [ ... ]</pre>
<dl> 
 
<dd><b>push</b> adds the named <i>string</i> to the keyboard buffer. “exec function” is equivalent to “push &lt;function&gt;”.</dd>
</dl>
<dl> 
<dt><b>run</b> <i>MuttLisp</i></dt> 

<dd>The <b>run</b> command evaluates the <i>MuttLisp</i> argument. The output of the <i>MuttLisp</i> is then executed as a Mutt command, as if it were typed in the muttrc instead.</dd></dl>

<pre><b>score</b> <i>pattern</i> <i>value</i>
<b>unscore</b> [ <b>*</b> | <i>pattern</i> ... ]</pre>
<dl> 
 
<dd>The <b>score</b> commands adds <i>value</i> to a message's score if <i>pattern</i> matches it. The <b>unscore</b> command removes score entries from the list.</dd>
</dl>

<pre><b>set</b> [<b>no</b>|<b>inv</b>|<b>&amp;</b>|<b>?</b>]<i>variable</i>[=<i>value</i>] [ ... ]
<b>toggle</b> <i>variable</i> [ ... ]
<b>unset</b> <i>variable</i> [ ... ]
<b>reset</b> <i>variable</i> [ ... ]</pre>
<dl> 
 
<dd>These commands are used to set and manipulate configuration variables.</dd> 
 
<dd>Mutt knows four basic types of variables: boolean, number, string and quadoption. Boolean variables can be <b>set</b> (true), <b>unset</b> (false), or <b>toggle</b>d. Number variables can be assigned a positive integer value.</dd> 
 
<dd>String variables consist of any number of printable characters. Strings must be enclosed in quotes if they contain spaces or tabs. You may also use the “C” escape sequences <b>\n</b> and <b>\t</b> for newline and tab, respectively.</dd> 
 
<dd>Quadoption variables are used to control whether or not to be prompted for certain actions, or to specify a default action. A value of <b>yes</b> will cause the action to be carried out automatically as if you had answered yes to the question. Similarly, a value of <b>no</b> will cause the action to be carried out as if you had answered “no.” A value of <b>ask-yes</b> will cause a prompt with a default answer of “yes” and <b>ask-no</b> will provide a default answer of “no.”</dd> 
 
<dd>The <b>reset</b> command resets all given variables to the compile time defaults. If you reset the special variable <b>all</b>, all variables will reset to their compile time defaults.</dd>
</dl>

<pre><b>setenv</b> [<b>?</b>]<i>variable</i> [ <i>value</i> ]
<b>unsetenv</b> <i>variable</i></pre>
<dl> 
 
<dd>These alter the environment that Mutt passes on to its child processes. You can also query current environment values by prefixing a “?” character.</dd>
</dl>

<pre><b>sidebar_whitelist</b> <i>mailbox</i> [ <i>mailbox</i> ...]
<b>unsidebar_whitelist</b> [ <b>*</b> | <i>mailbox</i> ... ]</pre>
<dl> 
 
<dd><b>sidebar_whitelist</b> specifies mailboxes that will always be displayed in the sidebar, even if $sidebar_new_mail_only is set and the mailbox does not contain new mail.</dd> 
 
<dd><b>unsidebar_whitelist</b> is used to remove a mailbox from the list of whitelisted mailboxes. Use <b>unsidebar_whitelist *</b> to remove all mailboxes.</dd>
</dl>
<dl> 
<dt><b>source</b> <i>filename</i></dt> 
<dd>The given file will be evaluated as a configuration file.</dd>
</dl>

<pre><b>spam</b> <i>pattern</i> <i>format</i>
<b>nospam</b> <i>pattern</i></pre>
<dl> 
 
<dd>These commands define spam-detection patterns from external spam filters, so that mutt can sort, limit, and search on ``spam tags'' or ``spam attributes'', or display them in the index. See the Mutt manual for details.</dd>
</dl>

<pre><b>subjectrx</b> <i>pattern</i> <i>replacement</i>
<b>unsubjectrx</b> [ <b>*</b> | <i>pattern</i> ]</pre>
<dl> 
 
<dd><b>subjectrx</b> specifies a regular expression <i>pattern</i> which, if detected in a message subject, causes the subject to be replaced with the <i>replacement</i> value. The <i>replacement</i> is subject to substitutions in the same way as for the <b>spam</b> command: %L for the text to the left of the match, %R for text to the right of the match, and %1 for the first subgroup in the match (etc). If you simply want to erase the match, set it to “%L%R”. Any number of <b>subjectrx</b> commands may coexist.</dd> 
 
<dd>Note this well: the <i>replacement</i> value replaces the entire subject, not just the match!</dd> 
 
<dd><b>unsubjectrx</b> removes a given <b>subjectrx</b> from the substitution list. If <b>*</b> is used as the pattern, all substitutions will be removed.</dd>
</dl>
<dl> 
<dt><b>unhook</b> [<b> * </b> | <i>hook-type</i> ]</dt> 
<dd>This command will remove all hooks of a given type, or all hooks when “<b>*</b>” is used as an argument. <i>hook-type</i> can be any of the <b>-hook</b> commands documented above.</dd>
</dl>

<pre><b>mailto_allow</b> <i>header-field</i> [ ... ]
<b>unmailto_allow</b> [ <b>*</b> | <i>header-field</i> ... ]</pre>
<dl> 
 
<dd>These commands allow the user to modify the list of allowed header fields in a <i>mailto:</i> URL that Mutt will include in the the generated message. By default the list contains only <b>subject</b> and <b>body</b>, as specified by RFC2368.</dd>
</dl>
<dl> 
<dt><b>echo</b> <i>message</i></dt> 
<dd>Prints <i>message</i> to the message window. After printing the message, echo will pause for the number of seconds specified by $sleep_time.</dd> 
<dt><b>cd</b> <i>directory</i></dt> 
<dd>Changes the current working directory.</dd>
</dl> <h2>PATTERNS</h2>
<p>In various places with mutt, including some of the above mentioned <b>hook</b> commands, you can specify patterns to match messages.</p> <h3>Constructing Patterns</h3>
<p>A simple pattern consists of a modifier of the form “<b>~</b><i>character</i>”, possibly followed by a parameter against which mutt is supposed to match the object specified by this modifier. For some <i>character</i>s, the <b>~</b> may be replaced by another character to alter the behavior of the match. These are described in the list of modifiers, below.</p>
<p>With some of these modifiers, the object to be matched consists of several e-mail addresses. In these cases, the object is matched if at least one of these e-mail addresses matches. You can prepend a hat (“<b>^</b>”) character to such a pattern to indicate that <i>all</i> addresses must match in order to match the object.</p>
<p>You can construct complex patterns by combining simple patterns with logical operators. Logical AND is specified by simply concatenating two simple patterns, for instance “~C mutt-dev ~s bug”. Logical OR is specified by inserting a vertical bar (“<b>|</b>”) between two patterns, for instance “~C mutt-dev | ~s bug”. Additionally, you can negate a pattern by prepending a bang (“<b>!</b>”) character. For logical grouping, use braces (“()”). Example: “!(~t mutt|~c mutt) ~f elkins”.</p> <h3>Simple Patterns</h3>
<p>Mutt understands the following simple patterns:</p>

<dl> 
<dt>~A</dt> 
<dd>all messages</dd> 
<dt>~b <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the message body.</dd> 
<dt>=b <i>STRING</i></dt> 
<dd>If IMAP is enabled, like ~b but searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally.</dd> 
<dt>~B <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the whole message.</dd> 
<dt>=B <i>STRING</i></dt> 
<dd>If IMAP is enabled, like ~B but searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally.</dd> 
<dt>~c <i>EXPR</i></dt> 
<dd>messages carbon-copied to <i>EXPR</i></dd> 
<dt>%c <i>GROUP</i></dt> 
<dd>messages carbon-copied to any member of <i>GROUP</i></dd> 
<dt>~C <i>EXPR</i></dt> 
<dd>messages either to:, cc:, or bcc: <i>EXPR</i></dd> 
<dt>%C <i>GROUP</i></dt> 
<dd>messages either to:, cc:, or bcc: to any member of <i>GROUP</i></dd> 
<dt>~d <i>MIN</i>-<i>MAX</i></dt> 
<dd>messages with “date-sent” in a Date range</dd> 
<dt>~D</dt> 
<dd>deleted messages</dd> 
<dt>~e <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the “Sender” field</dd> 
<dt>%e <i>GROUP</i></dt> 
<dd>messages which contain a member of <i>GROUP</i> in the “Sender” field</dd> 
<dt>~E</dt> 
<dd>expired messages</dd> 
<dt>~f <i>EXPR</i></dt> 
<dd>messages originating from <i>EXPR</i></dd> 
<dt>%f <i>GROUP</i></dt> 
<dd>messages originating from any member of <i>GROUP</i></dd> 
<dt>~F</dt> 
<dd>flagged messages</dd> 
<dt>~g</dt> 
<dd>PGP signed messages</dd> 
<dt>~G</dt> 
<dd>PGP encrypted messages</dd> 
<dt>~h <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the message header</dd> 
<dt>=h <i>STRING</i></dt> 
<dd>If IMAP is enabled, like ~h but searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally. <i>STRING</i> must be of the form “header: substring”</dd> 
<dt>~H <i>EXPR</i></dt> 
<dd>messages with spam tags matching <i>EXPR</i></dd> 
<dt>~i <i>EXPR</i></dt> 
<dd>messages which match <i>EXPR</i> in the “Message-ID” field</dd> 
<dt>~k</dt> 
<dd>messages containing PGP key material</dd> 
<dt>~l</dt> 
<dd>messages addressed to a known mailing list (defined by either <b>subscribe</b> or <b>list</b>)</dd> 
<dt>~L <i>EXPR</i></dt> 
<dd>messages either originated or received by <i>EXPR</i></dd> 
<dt>%L <i>GROUP</i></dt> 
<dd>messages either originated or received by any member of <i>GROUP</i></dd> 
<dt>~m <i>MIN</i>-<i>MAX</i></dt> 
<dd>message in the range <i>MIN</i> to <i>MAX</i></dd> 
<dt>~M <i>EXPR</i></dt> 
<dd>messages which contain a mime Content-Type matching <i>EXPR</i></dd> 
<dt>~n <i>MIN</i>-<i>MAX</i></dt> 
<dd>messages with a score in the range <i>MIN</i> to <i>MAX</i></dd> 
<dt>~N</dt> 
<dd>new messages</dd> 
<dt>~O</dt> 
<dd>old messages</dd> 
<dt>~p</dt> 
<dd>messages addressed to you (consults $from, <b>alternates</b>, and local account/hostname information)</dd> 
<dt>~P</dt> 
<dd>messages from you (consults $from, <b>alternates</b>, and local account/hostname information)</dd> 
<dt>~Q</dt> 
<dd>messages which have been replied to</dd> 
<dt>~r <i>MIN</i>-<i>MAX</i></dt> 
<dd>messages with “date-received” in a Date range</dd> 
<dt>~R</dt> 
<dd>read messages</dd> 
<dt>~s <i>EXPR</i></dt> 
<dd>messages having <i>EXPR</i> in the “Subject” field.</dd> 
<dt>~S</dt> 
<dd>superseded messages</dd> 
<dt>~t <i>EXPR</i></dt> 
<dd>messages addressed to <i>EXPR</i></dd> 
<dt>~T</dt> 
<dd>tagged messages</dd> 
<dt>~u</dt> 
<dd>messages addressed to a subscribed mailing list (defined by <b>subscribe</b> commands)</dd> 
<dt>~U</dt> 
<dd>unread messages</dd> 
<dt>~v</dt> 
<dd>message is part of a collapsed thread.</dd> 
<dt>~V</dt> 
<dd>cryptographically verified messages</dd> 
<dt>~x <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the “References” or “In-Reply-To” field</dd> 
<dt>~X <i>MIN</i>-<i>MAX</i></dt> 
<dd>messages with MIN - MAX attachments</dd> 
<dt>~y <i>EXPR</i></dt> 
<dd>messages which contain <i>EXPR</i> in the “X-Label” field</dd> 
<dt>~z <i>MIN</i>-<i>MAX</i></dt> 
<dd>messages with a size in the range <i>MIN</i> to <i>MAX</i></dd> 
<dt>~=</dt> 
<dd>duplicated messages (see $duplicate_threads)</dd> 
<dt>~$</dt> 
<dd>unreferenced message (requires threaded view)</dd> 
<dt>~(PATTERN)</dt> 
<dd>messages in threads containing messages matching a certain pattern, e.g. all threads containing messages from you: ~(~P)</dd> 
<dt>~&lt;(PATTERN)</dt> 
<dd>messages whose immediate parent matches PATTERN, e.g. replies to your messages: ~&lt;(~P)</dd> 
<dt>~&gt;(PATTERN)</dt> 
<dd>messages having an immediate child matching PATTERN, e.g. messages you replied to: ~&gt;(~P)</dd>
</dl>
<p>In the above, <i>EXPR</i> is a regular expression.</p>
<p>With the <b>~d</b>, <b>~m</b>, <b>~n</b>, <b>~r</b>, <b>~X</b>, and <b>~z</b> modifiers, you can also specify ranges in the forms <b>&lt;</b><i>MAX</i>, <b>&gt;</b><i>MIN</i>, <i>MIN</i><b>-</b>, and <b>-</b><i>MAX</i>.</p>
<p>With the <b>~z</b> modifier, the suffixes “K” and “M” are allowed to specify kilobyte and megabyte respectively.</p>
<p>The <b>~b</b>, <b>~B</b>, <b>~h</b>, <b>~M</b>, and <b>~X</b> modifiers require reading each message in, which can be much slower.</p>
<p>You can force Mutt to treat <i>EXPR</i> as a simple string instead of a regular expression by using = instead of ~ in the pattern name.</p> <h3>Matching dates</h3>
<p>The <b>~d</b> and <b>~r</b> modifiers are used to match date ranges, which are interpreted to be given in your local time zone.</p>
<p>A date is of the form <i>DD</i>[<b>/</b><i>MM</i>[<b>/</b>[<i>cc</i>]<i>YY</i>]], that is, a two-digit date, optionally followed by a two-digit month, optionally followed by a year specifications. Omitted fields default to the current month and year.</p>
<p>Mutt understands either two or four digit year specifications. When given a two-digit year, mutt will interpret values less than 70 as lying in the 21st century (i.e., “38” means 2038 and not 1938, and “00” is interpreted as 2000), and values greater than or equal to 70 as lying in the 20th century.</p>
<p>Note that this behavior <i>is</i> Y2K compliant, but that mutt <i>does</i> have a Y2.07K problem.</p>
<p>Alternatively, you may use <i>YYYYMMDD</i> to specify a date.</p>
<p>If a date range consists of a single date, the modifier in question will match that precise date. If the date range consists of a dash (“<b>-</b>”), followed by a date, this range will match any date before and up to the date given. Similarly, a date followed by a dash matches the date given and any later point of time. Two dates, separated by a dash, match any date which lies in the given range of time.</p>
<p>You can also modify any absolute date by giving an error range. An error range consists of one of the characters <b>+</b>, <b>-</b>, <b>*</b>, followed by a positive number, followed by one of the unit characters <b>y</b>, <b>m</b>, <b>w</b>, or <b>d</b>, specifying a unit of years, months, weeks, or days. <b>+</b> increases the maximum date matched by the given interval of time, <b>-</b> decreases the minimum date matched by the given interval of time, and <b>*</b> increases the maximum date and decreases the minimum date matched by the given interval of time. It is possible to give multiple error margins, which cumulate. Example: <b>1/1/2001-1w+2w*3d</b></p>
<p>You can also specify offsets relative to the current date. An offset is specified as one of the characters <b>&lt;</b>, <b>&gt;</b>, <b>=</b>, followed by a positive number, followed by one of the unit characters <b>y</b>, <b>m</b>, <b>w</b>, <b>d</b>, <b>H</b>, <b>M</b>, or <b>S</b>. <b>&gt;</b> matches dates which are older than the specified amount of time, an offset which begins with the character <b>&lt;</b> matches dates which are more recent than the specified amount of time, and an offset which begins with the character <b>=</b> matches points of time which are precisely the given amount of time ago.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>abort_noattach</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>When the body of the message matches $abort_noattach_regexp and there are no attachments, this quadoption controls whether to abort sending the message.   </dd></dl>
<dl> 
<dt><b>abort_noattach_regexp</b></dt> 
<dd> <pre>Type: regular expression
Default: “attach”</pre> </dd>
<dd>Specifies a regular expression to match against the body of the message, to determine if an attachment was mentioned but mistakenly forgotten. If it matches, $abort_noattach will be consulted to determine if message sending will be aborted.</dd> 
 
<dd>Like other regular expressions in Mutt, the search is case sensitive if the pattern contains at least one upper case letter, and case insensitive otherwise.   </dd></dl>
<dl> 
<dt><b>abort_nosubject</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If set to <i>yes</i>, when composing messages and no subject is given at the subject prompt, composition will be aborted. If set to <i>no</i>, composing messages with no subject given at the subject prompt will never be aborted.   </dd></dl>
<dl> 
<dt><b>abort_unmodified</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>If set to <i>yes</i>, composition will automatically abort after editing the message body if no changes are made to the file (this check only happens after the <i>first</i> edit of the file). When set to <i>no</i>, composition will never be aborted.   </dd></dl>
<dl> 
<dt><b>alias_file</b></dt> 
<dd> <pre>Type: path
Default: “~/.muttrc”</pre> </dd>
<dd>The default file in which to save aliases created by the <b>&lt;create-alias&gt;</b> function. Entries added to this file are encoded in the character set specified by $config_charset if it is <i>set</i> or the current character set otherwise.</dd> 
 
<dd><b>Note:</b> Mutt will not automatically source this file; you must explicitly use the “source” command for it to be executed in case this option points to a dedicated alias file.</dd> 
 
<dd>The default for this option is the currently used muttrc file, or “~/.muttrc” if no user muttrc was found.   </dd></dl>
<dl> 
<dt><b>alias_format</b></dt> 
<dd> <pre>Type: string
Default: “%4n %2f %t %-10a   %r”</pre> </dd>
<dd>Specifies the format of the data displayed for the “alias” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are available:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>alias name</dd> 
<dt>%f</dt> 
<dd>flags - currently, a “d” for an alias marked for deletion</dd> 
<dt>%n</dt> 
<dd>index number</dd> 
<dt>%r</dt> 
<dd>address which alias expands to</dd> 
<dt>%t</dt> 
<dd>character which indicates if the alias is tagged for inclusion</dd>
</dl> 
<dl> 
<dt><b>allow_8bit</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether 8-bit data is converted to 7-bit using either Quoted- Printable or Base64 encoding when sending mail.   </dd></dl>
<dl> 
<dt><b>allow_ansi</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether ANSI color codes in messages (and color tags in rich text messages) are to be interpreted. Messages containing these codes are rare, but if this option is <i>set</i>, their text will be colored accordingly. Note that this may override your color choices, and even present a security problem, since a message could include a line like  </dd> 
 
<dd> <pre>[-- PGP output follows ...
    </pre> </dd> 
 
<dd>and give it the same color as your attachment color (see also $crypt_timestamp).   </dd></dl>
<dl> 
<dt><b>arrow_cursor</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, an arrow (“-&gt;”) will be used to indicate the current entry in menus instead of highlighting the whole line. On slow network or modem links this will make response faster because there is less that has to be redrawn on the screen when moving to the next or previous entries in the menu.   </dd></dl>
<dl> 
<dt><b>ascii_chars</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, Mutt will use plain ASCII characters when displaying thread and attachment trees, instead of the default <i>ACS</i> characters.   </dd></dl>
<dl> 
<dt><b>askbcc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, Mutt will prompt you for blind-carbon-copy (Bcc) recipients before editing an outgoing message.   </dd></dl>
<dl> 
<dt><b>askcc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, Mutt will prompt you for carbon-copy (Cc) recipients before editing the body of an outgoing message.   </dd></dl>
<dl> 
<dt><b>assumed_charset</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable is a colon-separated list of character encoding schemes for messages without character encoding indication. Header field values and message body content without character encoding indication would be assumed that they are written in one of this list. By default, all the header fields and message body without any charset indication are assumed to be in “us-ascii”.</dd> 
 
<dd>For example, Japanese users might prefer this:  </dd> 
 
<dd> <pre>set assumed_charset=”iso-2022-jp:euc-jp:shift_jis:utf-8”
    </pre> </dd> 
 
<dd>However, only the first content is valid for the message body.   </dd></dl>
<dl> 
<dt><b>attach_charset</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable is a colon-separated list of character encoding schemes for text file attachments. Mutt uses this setting to guess which encoding files being attached are encoded in to convert them to a proper character set given in $send_charset.</dd> 
 
<dd>If <i>unset</i>, the value of $charset will be used instead. For example, the following configuration would work for Japanese text handling:  </dd> 
 
<dd> <pre>set attach_charset=”iso-2022-jp:euc-jp:shift_jis:utf-8”
    </pre> </dd> 
 
<dd>Note: for Japanese users, “iso-2022-*” must be put at the head of the value as shown above if included.   </dd></dl>
<dl> 
<dt><b>attach_format</b></dt> 
<dd> <pre>Type: string
Default: “%u%D%I %t%4n %T%.40d%&gt; [%.7m/%.10M, %.6e%?C?, %C?, %s] ”</pre> </dd>
<dd>This variable describes the format of the “attachment” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood:</dd></dl> <dl> 
<dt>%C</dt> 
<dd>charset</dd> 
<dt>%c</dt> 
<dd>requires charset conversion (“n” or “c”)</dd> 
<dt>%D</dt> 
<dd>deleted flag</dd> 
<dt>%d</dt> 
<dd>description (if none, falls back to %F)</dd> 
<dt>%e</dt> 
<dd>MIME content-transfer-encoding</dd> 
<dt>%F</dt> 
<dd>filename in content-disposition header (if none, falls back to %f)</dd> 
<dt>%f</dt> 
<dd>filename</dd> 
<dt>%I</dt> 
<dd>disposition (“I” for inline, “A” for attachment)</dd> 
<dt>%m</dt> 
<dd>major MIME type</dd> 
<dt>%M</dt> 
<dd>MIME subtype</dd> 
<dt>%n</dt> 
<dd>attachment number</dd> 
<dt>%Q</dt> 
<dd>“Q”, if MIME part qualifies for attachment counting</dd> 
<dt>%s</dt> 
<dd>size (see formatstrings-size)</dd> 
<dt>%t</dt> 
<dd>tagged flag</dd> 
<dt>%T</dt> 
<dd>graphic tree characters</dd> 
<dt>%u</dt> 
<dd>unlink (=to delete) flag</dd> 
<dt>%X</dt> 
<dd>number of qualifying MIME parts in this part and its children (please see the “attachments” section for possible speed effects)</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>For an explanation of “soft-fill”, see the $index_format documentation.   </dd></dl>
<dl> 
<dt><b>attach_save_charset_convert</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>When saving received text-type attachments, this quadoption prompts to convert the character set if the encoding of the attachment (or $assumed_charset if none is specified) differs from charset.   </dd></dl>
<dl> 
<dt><b>attach_save_dir</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>The default directory to save attachments from the “attachment” menu. If it doesn't exist, Mutt will prompt to create the directory before saving.</dd> 
 
<dd>If the path is invalid (e.g. not a directory, or cannot be chdir'ed to), Mutt will fall back to using the current directory.   </dd></dl>
<dl> 
<dt><b>attach_sep</b></dt> 
<dd> <pre>Type: string
Default: “\n”</pre> </dd>
<dd>The separator to add between attachments when operating (saving, printing, piping, etc) on a list of tagged attachments.   </dd></dl>
<dl> 
<dt><b>attach_split</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this variable is <i>unset</i>, when operating (saving, printing, piping, etc) on a list of tagged attachments, Mutt will concatenate the attachments and will operate on them as a single attachment. The $attach_sep separator is added after each attachment. When <i>set</i>, Mutt will operate on the attachments one by one.   </dd></dl>
<dl> 
<dt><b>attribution</b></dt> 
<dd> <pre>Type: string (localized)
Default: “On %d, %n wrote:”</pre> </dd>
<dd>This is the string that will precede a message which has been included in a reply. For a full listing of defined <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences see the section on $index_format.   </dd></dl>
<dl> 
<dt><b>attribution_locale</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The locale used by <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> to format dates in the attribution string. Legal values are the strings your system accepts for the locale environment variable <b>$LC_TIME</b>.</dd> 
 
<dd>This variable is to allow the attribution date format to be customized by recipient or folder using hooks. By default, Mutt will use your locale environment, so there is no need to set this except to override that default.   </dd></dl>
<dl> 
<dt><b>auto_subscribe</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt assumes the presence of a List-Post header means the recipient is subscribed to the list. Unless the mailing list is in the “unsubscribe” or “unlist” lists, it will be added to the “subscribe” list. Parsing and checking these things slows header reading down, so this option is disabled by default.   </dd></dl>
<dl> 
<dt><b>auto_tag</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, functions in the <i>index</i> menu which affect a message will be applied to all tagged messages (if there are any). When unset, you must first use the <b>&lt;tag-prefix&gt;</b> function (bound to “;” by default) to make the next function apply to all tagged messages.   </dd></dl>
<dl> 
<dt><b>autocrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, enables autocrypt, which provides passive encryption protection with keys exchanged via headers. See “autocryptdoc” for more details. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_acct_format</b></dt> 
<dd> <pre>Type: string
Default: “%4n %-30a %20p %10s”</pre> </dd>
<dd>This variable describes the format of the “autocrypt account” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood</dd></dl> <dl> 
<dt>%a</dt> 
<dd>email address</dd> 
<dt>%k</dt> 
<dd>gpg keyid</dd> 
<dt>%n</dt> 
<dd>current entry number</dd> 
<dt>%p</dt> 
<dd>prefer-encrypt flag</dd> 
<dt>%s</dt> 
<dd>status flag (active/inactive)</dd>
<dd>(Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_dir</b></dt> 
<dd> <pre>Type: path
Default: “~/.mutt/autocrypt”</pre> </dd>
<dd>This variable sets where autocrypt files are stored, including the GPG keyring and sqlite database. See “autocryptdoc” for more details. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_reply</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, replying to an autocrypt email automatically enables autocrypt in the reply. You may want to unset this if you're using the same key for autocrypt as normal web-of-trust, so that autocrypt isn't forced on for all encrypted replies. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autoedit</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i> along with $edit_headers, Mutt will skip the initial send-menu (prompting for subject and recipients) and allow you to immediately begin editing the body of your message. The send-menu may still be accessed once you have finished editing the body of your message.</dd> 
 
<dd><b>Note:</b> when this option is <i>set</i>, you cannot use send-hooks that depend on the recipients when composing a new (non-reply) message, as the initial list of recipients is empty.</dd> 
 
<dd>Also see $fast_reply.   </dd></dl>
<dl> 
<dt><b>background_edit</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt will run $editor in the background during message composition. A landing page will display, waiting for the $editor to exit. The landing page may be exited, allowing perusal of the mailbox, or even for other messages to be composed. Backgrounded sessions may be returned to via the <b>&lt;background-compose-menu&gt;</b> function.</dd> 
 
<dd>For background editing to work properly, $editor must be set to an editor that does not try to use the Mutt terminal: for example a graphical editor, or a script launching (and waiting for) the editor in another Gnu Screen window.</dd> 
 
<dd>For more details, see “bgedit” (”Background Editing” in the manual).   </dd></dl>
<dl> 
<dt><b>background_confirm_quit</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, if there are any background edit sessions, you will be prompted to confirm exiting Mutt, in addition to the $quit prompt.   </dd></dl>
<dl> 
<dt><b>background_format</b></dt> 
<dd> <pre>Type: string
Default: “%10S %7p %s”</pre> </dd>
<dd>This variable describes the format of the “background compose” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood:</dd></dl> <dl> 
<dt>%i</dt> 
<dd>parent message id (for replies and forwarded messages)</dd> 
<dt>%n</dt> 
<dd>the running number on the menu</dd> 
<dt>%p</dt> 
<dd>pid of the $editor process</dd> 
<dt>%r</dt> 
<dd>comma separated list of “To:” recipients</dd> 
<dt>%R</dt> 
<dd>comma separated list of “Cc:” recipients</dd> 
<dt>%s</dt> 
<dd>subject of the message</dd> 
<dt>%S</dt> 
<dd>status of the $editor process: running/finished</dd>
</dl> 
<dl> 
<dt><b>beep</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will beep when an error occurs.   </dd></dl>
<dl> 
<dt><b>beep_new</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will beep whenever it prints a message notifying you of new mail. This is independent of the setting of the $beep variable.   </dd></dl>
<dl> 
<dt><b>bounce</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether you will be asked to confirm bouncing messages. If set to <i>yes</i> you don't get asked if you want to bounce a message. Setting this variable to <i>no</i> is not generally useful, and thus not recommended, because you are unable to bounce messages.   </dd></dl>
<dl> 
<dt><b>bounce_delivered</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will include Delivered-To headers when bouncing messages. Postfix users may wish to <i>unset</i> this variable.   </dd></dl>
<dl> 
<dt><b>braille_friendly</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will place the cursor at the beginning of the current line in menus, even when the $arrow_cursor variable is <i>unset</i>, making it easier for blind persons using Braille displays to follow these menus. The option is <i>unset</i> by default because many visual terminals don't permit making the cursor invisible.   </dd></dl>
<dl> 
<dt><b>browser_abbreviate_mailboxes</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will abbreviate mailbox names in the browser mailbox list, using '~' and '=' shortcuts.</dd> 
 
<dd>The default <b>”alpha”</b> setting of $sort_browser uses locale-based sorting (using <b><a href="/docs/linux/man/3-strcoll/">strcoll</a>(3)</b>), which ignores some punctuation. This can lead to some situations where the order doesn't make intuitive sense. In those cases, it may be desirable to <i>unset</i> this variable.   </dd></dl>
<dl> 
<dt><b>browser_sticky_cursor</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, the browser will attempt to keep the cursor on the same mailbox when performing various functions. These include moving up a directory, toggling between mailboxes and directory listing, creating/renaming a mailbox, toggling subscribed mailboxes, and entering a new mask.   </dd></dl>
<dl> 
<dt><b>certificate_file</b></dt> 
<dd> <pre>Type: path
Default: “~/.mutt_certificates”</pre> </dd>
<dd>This variable specifies the file where the certificates you trust are saved. When an unknown certificate is encountered, you are asked if you accept it or not. If you accept it, the certificate can also be saved in this file and further connections are automatically accepted.</dd> 
 
<dd>You can also manually add CA certificates in this file. Any server certificate that is signed with one of these CA certificates is also automatically accepted.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set certificate_file=~/.mutt/certificates
    </pre> </dd> 
 
<dd>(OpenSSL and GnuTLS only)   </dd></dl>
<dl> 
<dt><b>change_folder_next</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, the <b>&lt;change-folder&gt;</b> function mailbox suggestion will start at the next folder in your “mailboxes” list, instead of starting at the first folder in the list.   </dd></dl>
<dl> 
<dt><b>charset</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Character set your terminal uses to display and enter textual data. It is also the fallback for $send_charset.</dd> 
 
<dd>Upon startup Mutt tries to derive this value from environment variables such as <b>$LC_CTYPE</b> or <b>$LANG</b>.</dd> 
 
<dd><b>Note:</b> It should only be set in case Mutt isn't able to determine the character set used correctly.   </dd></dl>
<dl> 
<dt><b>check_mbox_size</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, mutt will use file size attribute instead of access time when checking for new mail in mbox and mmdf folders.</dd> 
 
<dd>This variable is <i>unset</i> by default and should only be enabled when new mail detection for these folder types is unreliable or doesn't work.</dd> 
 
<dd>Note that enabling this variable should happen before any “mailboxes” directives occur in configuration files regarding mbox or mmdf folders because mutt needs to determine the initial new mail status of such a mailbox by performing a fast mailbox scan when it is defined. Afterwards the new mail status is tracked by file size changes.   </dd></dl>
<dl> 
<dt><b>check_new</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd><b>Note:</b> this option only affects <i>maildir</i> and <i>MH</i> style mailboxes.</dd> 
 
<dd>When <i>set</i>, Mutt will check for new mail delivered while the mailbox is open. Especially with MH mailboxes, this operation can take quite some time since it involves scanning the directory and checking each file to see if it has already been looked at. If this variable is <i>unset</i>, no check for new mail is performed while the mailbox is open.   </dd></dl>
<dl> 
<dt><b>collapse_unread</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, Mutt will not collapse a thread if it contains any unread messages.   </dd></dl>
<dl> 
<dt><b>compose_confirm_detach_first</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will prompt for confirmation when trying to use <b>&lt;detach-file&gt;</b> on the first entry in the compose menu. This is to help prevent irreversible loss of the typed message by accidentally hitting 'D' in the menu.</dd> 
 
<dd>Note: Mutt only prompts for the first entry. It doesn't keep track of which message is the typed message if the entries are reordered, or if the first entry was already deleted.   </dd></dl>
<dl> 
<dt><b>compose_format</b></dt> 
<dd> <pre>Type: string (localized)
Default: “-- Mutt: Compose  [Approx. msg size: %l   Atts: %a]%&gt;-”</pre> </dd>
<dd>Controls the format of the status line displayed in the “compose” menu. This string is similar to $status_format, but has its own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>total number of attachments</dd> 
<dt>%h</dt> 
<dd>local hostname</dd> 
<dt>%l</dt> 
<dd>approximate size (in bytes) of the current message (see formatstrings-size)</dd> 
<dt>%v</dt> 
<dd>Mutt version string</dd>
<dd>See the text describing the $status_format option for more information on how to set $compose_format.   </dd></dl>
<dl> 
<dt><b>config_charset</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>When defined, Mutt will recode commands in rc files from this encoding to the current character set as specified by $charset and aliases written to $alias_file from the current character set.</dd> 
 
<dd>Please note that if setting $charset it must be done before setting $config_charset.</dd> 
 
<dd>Recoding should be avoided as it may render unconvertable characters as question marks which can lead to undesired side effects (for example in regular expressions).   </dd></dl>
<dl> 
<dt><b>confirmappend</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will prompt for confirmation when appending messages to an existing mailbox.   </dd></dl>
<dl> 
<dt><b>confirmcreate</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will prompt for confirmation when saving messages to a mailbox which does not yet exist before creating it.   </dd></dl>
<dl> 
<dt><b>connect_timeout</b></dt> 
<dd> <pre>Type: number
Default: 30</pre> </dd>
<dd>Causes Mutt to timeout a network connection (for IMAP, POP or SMTP) after this many seconds if the connection is not able to be established. A negative value causes Mutt to wait indefinitely for the connection attempt to succeed.   </dd></dl>
<dl> 
<dt><b>content_type</b></dt> 
<dd> <pre>Type: string
Default: “text/plain”</pre> </dd>
<dd>Sets the default Content-Type for the body of newly composed messages.   </dd></dl>
<dl> 
<dt><b>copy</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether or not copies of your outgoing messages will be saved for later references. Also see $record, $save_name, $force_name and “fcc-hook”.   </dd></dl>
<dl> 
<dt><b>copy_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether Mutt will weed headers when invoking the <b>&lt;decode-copy&gt;</b> or <b>&lt;decode-save&gt;</b> functions.   </dd></dl>
<dl> 
<dt><b>count_alternatives</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt will recurse inside multipart/alternatives while performing attachment searching and counting (see attachments).</dd> 
 
<dd>Traditionally, multipart/alternative parts have simply represented different encodings of the main content of the email. Unfortunately, some mail clients have started to place email attachments inside one of alternatives. Setting this will allow Mutt to find and count matching attachments hidden there, and include them in the index via %X or through ~X pattern matching.   </dd></dl>
<dl> 
<dt><b>cursor_overlay</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt will overlay the indicator, tree, sidebar_highlight, and sidebar_indicator colors onto the currently selected line. This will allow <b>default</b> colors in those to be overridden, and for attributes to be merged between the layers.   </dd></dl>
<dl> 
<dt><b>crypt_autoencrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause Mutt to always attempt to PGP encrypt outgoing messages. This is probably only useful in connection to the “send-hook” command. It can be overridden by use of the pgp menu, when encryption is not required or signing is requested as well. If $smime_is_default is <i>set</i>, then OpenSSL is used instead to create S/MIME messages and settings can be overridden by use of the smime menu instead. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_autopgp</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not mutt may automatically enable PGP encryption/signing for messages. See also $crypt_autoencrypt, $crypt_replyencrypt, $crypt_autosign, $crypt_replysign and $smime_is_default.   </dd></dl>
<dl> 
<dt><b>crypt_autosign</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause Mutt to always attempt to cryptographically sign outgoing messages. This can be overridden by use of the pgp menu, when signing is not required or encryption is requested as well. If $smime_is_default is <i>set</i>, then OpenSSL is used instead to create S/MIME messages and settings can be overridden by use of the smime menu instead of the pgp menu. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_autosmime</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not mutt may automatically enable S/MIME encryption/signing for messages. See also $crypt_autoencrypt, $crypt_replyencrypt, $crypt_autosign, $crypt_replysign and $smime_is_default.   </dd></dl>
<dl> 
<dt><b>crypt_confirmhook</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If set, then you will be prompted for confirmation of keys when using the <i>crypt-hook</i> command. If unset, no such confirmation prompt will be presented. This is generally considered unsafe, especially where typos are concerned.   </dd></dl>
<dl> 
<dt><b>crypt_opportunistic_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause Mutt to automatically enable and disable encryption, based on whether all message recipient keys can be located by Mutt.</dd> 
 
<dd>When this option is enabled, Mutt will enable/disable encryption each time the TO, CC, and BCC lists are edited. If $edit_headers is set, Mutt will also do so each time the message is edited.</dd> 
 
<dd>While this is set, encryption can't be manually enabled/disabled. The pgp or smime menus provide a selection to temporarily disable this option for the current message.</dd> 
 
<dd>If $crypt_autoencrypt or $crypt_replyencrypt enable encryption for a message, this option will be disabled for that message. It can be manually re-enabled in the pgp or smime menus. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_opportunistic_encrypt_strong_keys</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, this modifies the behavior of $crypt_opportunistic_encrypt to only search for ”strong keys”, that is, keys with full validity according to the web-of-trust algorithm. A key with marginal or no validity will not enable opportunistic encryption.</dd> 
 
<dd>For S/MIME, the behavior depends on the backend. Classic S/MIME will filter for certificates with the 't' (trusted) flag in the .index file. The GPGME backend will use the same filters as with OpenPGP, and depends on GPGME's logic for assigning the GPGME_VALIDITY_FULL and GPGME_VALIDITY_ULTIMATE validity flag.   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_read</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When set, Mutt will display protected headers in the pager, and will update the index and header cache with revised headers. Protected headers are stored inside the encrypted or signed part of an an email, to prevent disclosure or tampering. For more information see https://github.com/autocrypt/protected-headers. Currently Mutt only supports the Subject header.</dd> 
 
<dd>Encrypted messages using protected headers often substitute the exposed Subject header with a dummy value (see $crypt_protected_headers_subject). Mutt will update its concept of the correct subject <b>after</b> the message is opened, i.e. via the <b>&lt;display-message&gt;</b> function. If you reply to a message before opening it, Mutt will end up using the dummy Subject header, so be sure to open such a message first. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_save</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When $crypt_protected_headers_read is set, and a message with a protected Subject is opened, Mutt will save the updated Subject into the header cache by default. This allows searching/limiting based on the protected Subject header if the mailbox is re-opened, without having to re-open the message each time. However, for mbox/mh mailbox types, or if header caching is not set up, you would need to re-open the message each time the mailbox was reopened before you could see or search/limit on the protected subject again.</dd> 
 
<dd>When this variable is set, Mutt additionally saves the protected Subject back <b>in the clear-text message headers</b>. This provides better usability, but with the tradeoff of reduced security. The protected Subject header, which may have previously been encrypted, is now stored in clear-text in the message headers. Copying the message elsewhere, via Mutt or external tools, could expose this previously encrypted data. Please make sure you understand the consequences of this before you enable this variable. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_subject</b></dt> 
<dd> <pre>Type: string
Default: “...”</pre> </dd>
<dd>When $crypt_protected_headers_write is set, and the message is marked for encryption, this will be substituted into the Subject field in the message headers. To prevent a subject from being substituted, unset this variable, or set it to the empty string. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_write</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, Mutt will generate protected headers for signed and encrypted emails. Protected headers are stored inside the encrypted or signed part of an an email, to prevent disclosure or tampering. For more information see https://github.com/autocrypt/protected-headers. Currently Mutt only supports the Subject header. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_replyencrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL encrypt replies to messages which are encrypted. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_replysign</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL sign replies to messages which are signed.</dd> 
 
<dd><b>Note:</b> this does not work on messages that are encrypted <i>and</i> signed! (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_replysignencrypted</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL sign replies to messages which are encrypted. This makes sense in combination with $crypt_replyencrypt, because it allows you to sign all messages which are automatically encrypted. This works around the problem noted in $crypt_replysign, that mutt is not able to find out whether an encrypted message is also signed. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_timestamp</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt will include a time stamp in the lines surrounding PGP or S/MIME output, so spoofing such lines is more difficult. If you are using colors to mark these lines, and rely on these, you may <i>unset</i> this setting. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_use_gpgme</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable controls the use of the GPGME-enabled crypto backends. If it is <i>set</i> and Mutt was built with gpgme support, the gpgme code for S/MIME and PGP will be used instead of the classic code. Note that you need to set this option in .muttrc; it won't have any effect when used interactively.</dd> 
 
<dd>Note that the GPGME backend does not support creating old-style inline (traditional) PGP encrypted or signed messages (see $pgp_autoinline).   </dd></dl>
<dl> 
<dt><b>crypt_use_pka</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether mutt uses PKA (see http://www.g10code.de/docs/pka-intro.de.pdf) during signature verification (only supported by the GPGME backend).   </dd></dl>
<dl> 
<dt><b>crypt_verify_sig</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>If <i>“yes”</i>, always attempt to verify PGP or S/MIME signatures. If <i>“ask-*”</i>, ask whether or not to verify the signature. If <i>“no”</i>, never attempt to verify cryptographic signatures. (Crypto only)   </dd></dl>
<dl> 
<dt><b>date_format</b></dt> 
<dd> <pre>Type: string
Default: “!%a, %b %d, %Y at %I:%M:%S%p %Z”</pre> </dd>
<dd>This variable controls the format of the date printed by the “%d” sequence in $index_format. This is passed to the <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> function to process the date, see the man page for the proper syntax.</dd> 
 
<dd>Unless the first character in the string is a bang (“!”), the month and week day names are expanded according to the locale. If the first character in the string is a bang, the bang is discarded, and the month and week day names in the rest of the string are expanded in the <i>C</i> locale (that is in US English).   </dd></dl>
<dl> 
<dt><b>default_hook</b></dt> 
<dd> <pre>Type: string
Default: “~f %s !~P | (~P ~C %s)”</pre> </dd>
<dd>This variable controls how “message-hook”, “reply-hook”, “send-hook”, “send2-hook”, “save-hook”, and “fcc-hook” will be interpreted if they are specified with only a simple regexp, instead of a matching pattern. The hooks are expanded when they are declared, so a hook will be interpreted according to the value of this variable at the time the hook is declared.</dd> 
 
<dd>The default value matches if the message is either from a user matching the regular expression given, or if it is from you (if the from address matches “alternates”) and is to or cc'ed to a user matching the given regular expression.   </dd></dl>
<dl> 
<dt><b>delete</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not messages are really deleted when closing or synchronizing a mailbox. If set to <i>yes</i>, messages marked for deleting will automatically be purged without prompting. If set to <i>no</i>, messages marked for deletion will be kept in the mailbox.</dd> 
 
<dd>This option is ignored for maildir-style mailboxes when $maildir_trash is set.   </dd></dl>
<dl> 
<dt><b>delete_untag</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this option is <i>set</i>, mutt will untag messages when marking them for deletion. This applies when you either explicitly delete a message, or when you save it to another folder.   </dd></dl>
<dl> 
<dt><b>digest_collapse</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this option is <i>set</i>, mutt's received-attachments menu will not show the subparts of individual messages in a multipart/digest. To see these subparts, press “v” on that menu.   </dd></dl>
<dl> 
<dt><b>display_filter</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>When set, specifies a command used to filter messages. When a message is viewed it is passed as standard input to $display_filter, and the filtered message is read from the standard output.   </dd></dl>
<dl> 
<dt><b>dotlock_program</b></dt> 
<dd> <pre>Type: path
Default: “/usr/bin/mutt_dotlock”</pre> </dd>
<dd>Contains the path of the <b><a href="/docs/linux/man/1-mutt_dotlock/">mutt_dotlock</a>(1)</b> binary to be used by mutt.   </dd></dl>
<dl> 
<dt><b>dsn_notify</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable sets the request for when notification is returned. The string consists of a comma separated list (no spaces!) of one or more of the following: <i>never</i>, to never request notification, <i>failure</i>, to request notification on transmission failure, <i>delay</i>, to be notified of message delays, <i>success</i>, to be notified of successful transmission.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set dsn_notify=”failure,delay”
    </pre> </dd> 
 
<dd><b>Note:</b> when using $sendmail for delivery, you should not enable this unless you are either using Sendmail 8.8.x or greater or a MTA providing a <b><a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)</b>-compatible interface supporting the <b>-N</b> option for DSN. For SMTP delivery, DSN support is auto-detected so that it depends on the server whether DSN will be used or not.   </dd></dl>
<dl> 
<dt><b>dsn_return</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable controls how much of your message is returned in DSN messages. It may be set to either <i>hdrs</i> to return just the message header, or <i>full</i> to return the full message.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set dsn_return=hdrs
    </pre> </dd> 
 
<dd><b>Note:</b> when using $sendmail for delivery, you should not enable this unless you are either using Sendmail 8.8.x or greater or a MTA providing a <b><a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)</b>-compatible interface supporting the <b>-R</b> option for DSN. For SMTP delivery, DSN support is auto-detected so that it depends on the server whether DSN will be used or not.   </dd></dl>
<dl> 
<dt><b>duplicate_threads</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether mutt, when $sort is set to <i>threads</i>, threads messages with the same Message-Id together. If it is <i>set</i>, it will indicate that it thinks they are duplicates of each other with an equals sign in the thread tree.   </dd></dl>
<dl> 
<dt><b>edit_headers</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option allows you to edit the header of your outgoing messages along with the body of your message.</dd> 
 
<dd>Although the compose menu may have localized header labels, the labels passed to your editor will be standard RFC 2822 headers, (e.g. To:, Cc:, Subject:). Headers added in your editor must also be RFC 2822 headers, or one of the pseudo headers listed in “edit-header”. Mutt will not understand localized header labels, just as it would not when parsing an actual email.</dd> 
 
<dd><b>Note</b> that changes made to the References: and Date: headers are ignored for interoperability reasons.   </dd></dl>
<dl> 
<dt><b>editor</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable specifies which editor is used by mutt. It defaults to the value of the <b>$VISUAL</b>, or <b>$EDITOR</b>, environment variable, or to the string “vi” if neither of those are set.</dd> 
 
<dd>The <b>$editor</b> string may contain a <i>%s</i> escape, which will be replaced by the name of the file to be edited. If the <i>%s</i> escape does not appear in <b>$editor</b>, a space and the name to be edited are appended.</dd> 
 
<dd>The resulting string is then executed by running  </dd> 
 
<dd> <pre>sh -c 'string'
    </pre> </dd> 
 
<dd>where <i>string</i> is the expansion of <b>$editor</b> described above.   </dd></dl>
<dl> 
<dt><b>encode_from</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will quoted-printable encode messages when they contain the string “From ” (note the trailing space) in the beginning of a line. This is useful to avoid the tampering certain mail delivery and transport agents tend to do with messages (in order to prevent tools from misinterpreting the line as a mbox message separator).   </dd></dl>
<dl> 
<dt><b>entropy_file</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>The file which includes random data that is used to initialize SSL library functions. (OpenSSL only)   </dd></dl>
<dl> 
<dt><b>envelope_from_address</b></dt> 
<dd> <pre>Type: e-mail address
Default: “”</pre> </dd>
<dd>Manually sets the <i>envelope</i> sender for outgoing messages. This value is ignored if $use_envelope_from is <i>unset</i>.   </dd></dl>
<dl> 
<dt><b>error_history</b></dt> 
<dd> <pre>Type: number
Default: 30</pre> </dd>
<dd>This variable controls the size (in number of strings remembered) of the error messages displayed by mutt. These can be shown with the <b>&lt;error-history&gt;</b> function. The history is cleared each time this variable is set.   </dd></dl>
<dl> 
<dt><b>escape</b></dt> 
<dd> <pre>Type: string
Default: “~”</pre> </dd>
<dd>Escape character to use for functions in the built-in editor.   </dd></dl>
<dl> 
<dt><b>fast_reply</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the initial prompt for recipients and subject are skipped when replying to messages, and the initial prompt for subject is skipped when forwarding messages.</dd> 
 
<dd><b>Note:</b> this variable has no effect when the $autoedit variable is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>fcc_attach</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether or not attachments on outgoing messages are saved along with the main body of your message.</dd> 
 
<dd>Note: $fcc_before_send forces the default (set) behavior of this option.   </dd></dl>
<dl> 
<dt><b>fcc_before_send</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, FCCs will occur before sending the message. Before sending, the message cannot be manipulated, so it will be stored the exact same as sent: $fcc_attach and $fcc_clear will be ignored (using their default values).</dd> 
 
<dd>When <i>unset</i>, the default, FCCs will occur after sending. Variables $fcc_attach and $fcc_clear will be respected, allowing it to be stored without attachments or encryption/signing if desired.   </dd></dl>
<dl> 
<dt><b>fcc_clear</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, FCCs will be stored unencrypted and unsigned, even when the actual message is encrypted and/or signed.</dd> 
 
<dd>Note: $fcc_before_send forces the default (unset) behavior of this option. (PGP only)</dd> 
 
<dd>See also $pgp_self_encrypt, $smime_self_encrypt.   </dd></dl>
<dl> 
<dt><b>fcc_delimiter</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>When specified, this allows the ability to Fcc to more than one mailbox. The fcc value will be split by this delimiter and Mutt will evaluate each part as a mailbox separately.</dd> 
 
<dd>See $record, “fcc-hook”, and “fcc-save-hook”.   </dd></dl>
<dl> 
<dt><b>flag_safe</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set, flagged messages cannot be deleted.   </dd></dl>
<dl> 
<dt><b>folder</b></dt> 
<dd> <pre>Type: path
Default: “~/Mail”</pre> </dd>
<dd>Specifies the default location of your mailboxes. A “+” or “=” at the beginning of a pathname will be expanded to the value of this variable. Note that if you change this variable (from the default) value you need to make sure that the assignment occurs <i>before</i> you use “+” or “=” for any other variables since expansion takes place when handling the “mailboxes” command.   </dd></dl>
<dl> 
<dt><b>folder_format</b></dt> 
<dd> <pre>Type: string
Default: “%2C %t %N %F %2l %-8.8u %-8.8g %8s %d %f”</pre> </dd>
<dd>This variable allows you to customize the file browser display to your personal taste. This string is similar to $index_format, but has its own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%C</dt> 
<dd>current file number</dd> 
<dt>%d</dt> 
<dd>date/time folder was last modified</dd> 
<dt>%D</dt> 
<dd>date/time folder was last modified using $date_format.</dd> 
<dt>%f</dt> 
<dd>filename (“/” is appended to directory names, “@” to symbolic links and “*” to executable files)</dd> 
<dt>%F</dt> 
<dd>file permissions</dd> 
<dt>%g</dt> 
<dd>group name (or numeric gid, if missing)</dd> 
<dt>%l</dt> 
<dd>number of hard links</dd> 
<dt>%m</dt> 
<dd>number of messages in the mailbox *</dd> 
<dt>%n</dt> 
<dd>number of unread messages in the mailbox *</dd> 
<dt>%N</dt> 
<dd>N if mailbox has new mail, blank otherwise</dd> 
<dt>%s</dt> 
<dd>size in bytes (see formatstrings-size)</dd> 
<dt>%t</dt> 
<dd>“*” if the file is tagged, blank otherwise</dd> 
<dt>%u</dt> 
<dd>owner name (or numeric uid, if missing)</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>For an explanation of “soft-fill”, see the $index_format documentation.</dd> 
 
<dd>* = can be optionally printed if nonzero</dd> 
 
<dd>%m, %n, and %N only work for monitored mailboxes. %m requires $mail_check_stats to be set. %n requires $mail_check_stats to be set (except for IMAP mailboxes).   </dd></dl>
<dl> 
<dt><b>followup_to</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether or not the “Mail-Followup-To:” header field is generated when sending mail. When <i>set</i>, Mutt will generate this field when you are replying to a known mailing list, specified with the “subscribe” or “lists” commands.</dd> 
 
<dd>This field has two purposes. First, preventing you from receiving duplicate copies of replies to messages which you send to mailing lists, and second, ensuring that you do get a reply separately for any messages sent to known lists to which you are not subscribed.</dd> 
 
<dd>The header will contain only the list's address for subscribed lists, and both the list address and your own email address for unsubscribed lists. Without this header, a group reply to your message sent to a subscribed list will be sent to both the list and your address, resulting in two copies of the same email for you.   </dd></dl>
<dl> 
<dt><b>force_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable is similar to $save_name, except that Mutt will store a copy of your outgoing message by the username of the address you are sending to even if that mailbox does not exist.</dd> 
 
<dd>Also see the $record variable.   </dd></dl>
<dl> 
<dt><b>forward_attachments</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>When forwarding inline (i.e. $mime_forward <i>unset</i> or answered with “no” and $forward_decode <i>set</i>), attachments which cannot be decoded in a reasonable manner will be attached to the newly composed message if this quadoption is <i>set</i> or answered with “yes”.   </dd></dl>
<dl> 
<dt><b>forward_attribution_intro</b></dt> 
<dd> <pre>Type: string (localized)
Default: “----- Forwarded message from %f -----”</pre> </dd>
<dd>This is the string that will precede a message which has been forwarded in the main body of a message (when $mime_forward is unset). For a full listing of defined <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>forward_attribution_trailer</b></dt> 
<dd> <pre>Type: string (localized)
Default: “----- End forwarded message -----”</pre> </dd>
<dd>This is the string that will follow a message which has been forwarded in the main body of a message (when $mime_forward is unset). For a full listing of defined <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>forward_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the decoding of complex MIME messages into <b>text/plain</b> when forwarding a message. The message header is also RFC2047 decoded. This variable is only used, if $mime_forward is <i>unset</i>, otherwise $mime_forward_decode is used instead.   </dd></dl>
<dl> 
<dt><b>forward_decrypt</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This quadoption controls the handling of encrypted messages when forwarding or attaching a message. When set to or answered “yes”, the outer layer of encryption is stripped off.</dd> 
 
<dd>This variable is used if $mime_forward is <i>set</i> and $mime_forward_decode is <i>unset</i>. It is also used when attaching a message via <b>&lt;attach-message&gt;</b> in the compose menu. (PGP only)   </dd></dl>
<dl> 
<dt><b>forward_edit</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This quadoption controls whether or not the user is automatically placed in the editor when forwarding messages. For those who always want to forward with no modification, use a setting of “no”.   </dd></dl>
<dl> 
<dt><b>forward_format</b></dt> 
<dd> <pre>Type: string
Default: “[%a: %s]”</pre> </dd>
<dd>This variable controls the default subject when forwarding a message. It uses the same format sequences as the $index_format variable.   </dd></dl>
<dl> 
<dt><b>forward_quote</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, forwarded messages included in the main body of the message (when $mime_forward is <i>unset</i>) will be quoted using $indent_string.   </dd></dl>
<dl> 
<dt><b>from</b></dt> 
<dd> <pre>Type: e-mail address
Default: “”</pre> </dd>
<dd>When <i>set</i>, this variable contains a default from address. It can be overridden using “my_hdr” (including from a “send-hook”) and $reverse_name. This variable is ignored if $use_from is <i>unset</i>.</dd> 
 
<dd>This setting defaults to the contents of the environment variable <b>$EMAIL</b>.   </dd></dl>
<dl> 
<dt><b>gecos_mask</b></dt> 
<dd> <pre>Type: regular expression
Default: “^[^,]*”</pre> </dd>
<dd>A regular expression used by mutt to parse the GECOS field of a password entry when expanding the alias. The default value will return the string up to the first “,” encountered. If the GECOS field contains a string like “lastname, firstname” then you should set it to “<b>.*</b>”.</dd> 
 
<dd>This can be useful if you see the following behavior: you address an e-mail to user ID “stevef” whose full name is “Steve Franklin”. If mutt expands “stevef” to “”Franklin” stevef@foo.bar” then you should set the $gecos_mask to a regular expression that will match the whole name so mutt will expand “Franklin” to “Franklin, Steve”.   </dd></dl>
<dl> 
<dt><b>hdrs</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, the header fields normally added by the “my_hdr” command are not created. This variable <i>must</i> be unset before composing a new message or replying in order to take effect. If <i>set</i>, the user defined header fields are added to every new message.   </dd></dl>
<dl> 
<dt><b>header</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, this variable causes Mutt to include the header of the message you are replying to into the edit buffer. The $weed setting applies.   </dd></dl>
<dl> 
<dt><b>header_cache</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable points to the header cache database. If pointing to a directory Mutt will contain a header cache database file per folder, if pointing to a file that file will be a single global header cache. By default it is <i>unset</i> so no header caching will be used. If pointing to a directory, it must be created in advance.</dd> 
 
<dd>Header caching can greatly improve speed when opening POP, IMAP MH or Maildir folders, see “caching” for details.   </dd></dl>
<dl> 
<dt><b>header_cache_compress</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When mutt is compiled with qdbm, tokyocabinet, or kyotocabinet as header cache backend, this option determines whether the database will be compressed. Compression results in database files roughly being one fifth of the usual diskspace, but the decompression can result in a slower opening of cached folder(s) which in general is still much faster than opening non header cached folders.   </dd></dl>
<dl> 
<dt><b>header_cache_pagesize</b></dt> 
<dd> <pre>Type: number (long)
Default: 16384</pre> </dd>
<dd>When mutt is compiled with either gdbm or bdb4 as the header cache backend, this option changes the database page size. Too large or too small values can waste space, memory, or CPU time. The default should be more or less optimal for most use cases.   </dd></dl>
<dl> 
<dt><b>header_color_partial</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, color header regexps behave like color body regexps: color is applied to the exact text matched by the regexp. When <i>unset</i>, color is applied to the entire header.</dd> 
 
<dd>One use of this option might be to apply color to just the header labels.</dd> 
 
<dd>See “color” for more details.   </dd></dl>
<dl> 
<dt><b>help</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, help lines describing the bindings for the major functions provided by each menu are displayed on the first line of the screen.</dd> 
 
<dd><b>Note:</b> The binding will not be displayed correctly if the function is bound to a sequence rather than a single keystroke. Also, the help line may not be updated if a binding is changed while Mutt is running. Since this variable is primarily aimed at new users, neither of these should present a major problem.   </dd></dl>
<dl> 
<dt><b>hidden_host</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will skip the host name part of $hostname variable when adding the domain part to addresses. This variable does not affect the generation of Message-IDs, and it will not lead to the cut-off of first-level domains.   </dd></dl>
<dl> 
<dt><b>hide_limited</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will not show the presence of messages that are hidden by limiting, in the thread tree.   </dd></dl>
<dl> 
<dt><b>hide_missing</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will not show the presence of missing messages in the thread tree.   </dd></dl>
<dl> 
<dt><b>hide_thread_subject</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will not show the subject of messages in the thread tree that have the same subject as their parent or closest previously displayed sibling.   </dd></dl>
<dl> 
<dt><b>hide_top_limited</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will not show the presence of messages that are hidden by limiting, at the top of threads in the thread tree. Note that when $hide_limited is <i>set</i>, this option will have no effect.   </dd></dl>
<dl> 
<dt><b>hide_top_missing</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will not show the presence of missing messages at the top of threads in the thread tree. Note that when $hide_missing is <i>set</i>, this option will have no effect.   </dd></dl>
<dl> 
<dt><b>history</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>This variable controls the size (in number of strings remembered) of the string history buffer per category. The buffer is cleared each time the variable is set.   </dd></dl>
<dl> 
<dt><b>history_file</b></dt> 
<dd> <pre>Type: path
Default: “~/.mutthistory”</pre> </dd>
<dd>The file in which Mutt will save its history.</dd> 
 
<dd>Also see $save_history.   </dd></dl>
<dl> 
<dt><b>history_remove_dups</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, all of the string history will be scanned for duplicates when a new entry is added. Duplicate entries in the $history_file will also be removed when it is periodically compacted.   </dd></dl>
<dl> 
<dt><b>honor_disposition</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt will not display attachments with a disposition of “attachment” inline even if it could render the part to plain text. These MIME parts can only be viewed from the attachment menu.</dd> 
 
<dd>If <i>unset</i>, Mutt will render all MIME parts it can properly transform to plain text.   </dd></dl>
<dl> 
<dt><b>honor_followup_to</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether or not a Mail-Followup-To header is honored when group-replying to a message.   </dd></dl>
<dl> 
<dt><b>hostname</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Specifies the fully-qualified hostname of the system mutt is running on containing the host's name and the DNS domain it belongs to. It is used as the domain part (after “@”) for local email addresses as well as Message-Id headers.</dd> 
 
<dd>Its value is determined at startup as follows: the node's hostname is first determined by the <b><a href="/docs/linux/man/3-uname/">uname</a>(3)</b> function. The domain is then looked up using the <b><a href="/docs/linux/man/2-gethostname/">gethostname</a>(2)</b> and <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</b> functions. If those calls are unable to determine the domain, the full value returned by uname is used. Optionally, Mutt can be compiled with a fixed domain name in which case a detected one is not used.</dd> 
 
<dd>Starting in Mutt 2.0, the operations described in the previous paragraph are performed after the muttrc is processed, instead of beforehand. This way, if the DNS operations are creating delays at startup, you can avoid those by manually setting the value in your muttrc.</dd> 
 
<dd>Also see $use_domain and $hidden_host.   </dd></dl>
<dl> 
<dt><b>idn_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will show you international domain names decoded. Note: You can use IDNs for addresses even if this is <i>unset</i>. This variable only affects decoding. (IDN only)   </dd></dl>
<dl> 
<dt><b>idn_encode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will encode international domain names using IDN. Unset this if your SMTP server can handle newer (RFC 6531) UTF-8 encoded domains. (IDN only)   </dd></dl>
<dl> 
<dt><b>ignore_linear_white_space</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option replaces linear-white-space between encoded-word and text to a single space to prevent the display of MIME-encoded “Subject:” field from being divided into multiple lines.   </dd></dl>
<dl> 
<dt><b>ignore_list_reply_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Affects the behavior of the <b>&lt;reply&gt;</b> function when replying to messages from mailing lists (as defined by the “subscribe” or “lists” commands). When <i>set</i>, if the “Reply-To:” field is set to the same value as the “To:” field, Mutt assumes that the “Reply-To:” field was set by the mailing list to automate responses to the list, and will ignore this field. To direct a response to the mailing list when this option is <i>set</i>, use the <b>&lt;list-reply&gt;</b> function; <b>&lt;group-reply&gt;</b> will reply to both the sender and the list.   </dd></dl>
<dl> 
<dt><b>imap_authenticators</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is a colon-delimited list of authentication methods mutt may attempt to use to log in to an IMAP server, in the order mutt should try them. Authentication methods are either “login” or the right side of an IMAP “AUTH=xxx” capability string, e.g. “digest-md5”, “gssapi” or “cram-md5”. This option is case-insensitive. If it's <i>unset</i> (the default) mutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set imap_authenticators=”gssapi:cram-md5:login”
    </pre> </dd> 
 
<dd><b>Note:</b> Mutt will only fall back to other authentication methods if the previous methods are unavailable. If a method is available but authentication fails, mutt will not connect to the IMAP server.   </dd></dl>
<dl> 
<dt><b>imap_check_subscribed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will fetch the set of subscribed folders from your server on connection, and add them to the set of mailboxes it polls for new mail just as if you had issued individual “mailboxes” commands.   </dd></dl>
<dl> 
<dt><b>imap_condstore</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will use the CONDSTORE extension (RFC 7162) if advertised by the server. Mutt's current implementation is basic, used only for initial message fetching and flag updates.</dd> 
 
<dd>For some IMAP servers, enabling this will slightly speed up downloading initial messages. Unfortunately, Gmail is not one those, and displays worse performance when enabled. Your mileage may vary.   </dd></dl>
<dl> 
<dt><b>imap_deflate</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will use the COMPRESS=DEFLATE extension (RFC 4978) if advertised by the server.</dd> 
 
<dd>In general a good compression efficiency can be achieved, which speeds up reading large mailboxes also on fairly good connections.   </dd></dl>
<dl> 
<dt><b>imap_delim_chars</b></dt> 
<dd> <pre>Type: string
Default: “/.”</pre> </dd>
<dd>This contains the list of characters which you would like to treat as folder separators for displaying IMAP paths. In particular it helps in using the “=” shortcut for your <i>folder</i> variable.   </dd></dl>
<dl> 
<dt><b>imap_fetch_chunk_size</b></dt> 
<dd> <pre>Type: number (long)
Default: 0</pre> </dd>
<dd>When set to a value greater than 0, new headers will be downloaded in groups of this many headers per request. If you have a very large mailbox, this might prevent a timeout and disconnect when opening the mailbox, by sending a FETCH per set of this many headers, instead of a single FETCH for all new headers.   </dd></dl>
<dl> 
<dt><b>imap_headers</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Mutt requests these header fields in addition to the default headers (“Date:”, “From:”, “Sender:”, “Subject:”, “To:”, “Cc:”, “Message-Id:”, “References:”, “Content-Type:”, “Content-Description:”, “In-Reply-To:”, “Reply-To:”, “Lines:”, “List-Post:”, “X-Label:”) from IMAP servers before displaying the index menu. You may want to add more headers for spam detection.</dd> 
 
<dd><b>Note:</b> This is a space separated list, items should be uppercase and not contain the colon, e.g. “X-BOGOSITY X-SPAM-STATUS” for the “X-Bogosity:” and “X-Spam-Status:” header fields.   </dd></dl>
<dl> 
<dt><b>imap_idle</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will attempt to use the IMAP IDLE extension to check for new mail in the current mailbox. Some servers (dovecot was the inspiration for this option) react badly to mutt's implementation. If your connection seems to freeze up periodically, try unsetting this.   </dd></dl>
<dl> 
<dt><b>imap_keepalive</b></dt> 
<dd> <pre>Type: number
Default: 300</pre> </dd>
<dd>This variable specifies the maximum amount of time in seconds that mutt will wait before polling open IMAP connections, to prevent the server from closing them before mutt has finished with them. The default is well within the RFC-specified minimum amount of time (30 minutes) before a server is allowed to do this, but in practice the RFC does get violated every now and then. Reduce this number if you find yourself getting disconnected from your IMAP server due to inactivity.   </dd></dl>
<dl> 
<dt><b>imap_list_subscribed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable configures whether IMAP folder browsing will look for only subscribed folders or all folders. This can be toggled in the IMAP browser with the <b>&lt;toggle-subscribed&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>imap_login</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Your login name on the IMAP server.</dd> 
 
<dd>This variable defaults to the value of $imap_user.   </dd></dl>
<dl> 
<dt><b>imap_oauth_refresh_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your IMAP server. This command will be run on every connection attempt that uses the OAUTHBEARER authentication mechanism. See “oauth” for details.   </dd></dl>
<dl> 
<dt><b>imap_pass</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Specifies the password for your IMAP account. If <i>unset</i>, Mutt will prompt you for your password when you invoke the <b>&lt;imap-fetch-mail&gt;</b> function or try to open an IMAP folder.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your muttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>imap_passive</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will not open new IMAP connections to check for new mail. Mutt will only check for new mail over existing IMAP connections. This is useful if you don't want to be prompted for user/password pairs on mutt invocation, or if opening the connection is slow.   </dd></dl>
<dl> 
<dt><b>imap_peek</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will avoid implicitly marking your mail as read whenever you fetch a message from the server. This is generally a good thing, but can make closing an IMAP folder somewhat slower. This option exists to appease speed freaks.   </dd></dl>
<dl> 
<dt><b>imap_pipeline_depth</b></dt> 
<dd> <pre>Type: number
Default: 15</pre> </dd>
<dd>Controls the number of IMAP commands that may be queued up before they are sent to the server. A deeper pipeline reduces the amount of time mutt must wait for the server, and can make IMAP servers feel much more responsive. But not all servers correctly handle pipelined commands, so if you have problems you might want to try setting this variable to 0.</dd> 
 
<dd><b>Note:</b> Changes to this variable have no effect on open connections.   </dd></dl>
<dl> 
<dt><b>imap_poll_timeout</b></dt> 
<dd> <pre>Type: number
Default: 15</pre> </dd>
<dd>This variable specifies the maximum amount of time in seconds that mutt will wait for a response when polling IMAP connections for new mail, before timing out and closing the connection. Set to 0 to disable timing out.   </dd></dl>
<dl> 
<dt><b>imap_qresync</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will use the QRESYNC extension (RFC 7162) if advertised by the server. Mutt's current implementation is basic, used only for initial message fetching and flag updates.</dd> 
 
<dd>Note: this feature is currently experimental. If you experience strange behavior, such as duplicate or missing messages please file a bug report to let us know.   </dd></dl>
<dl> 
<dt><b>imap_reconnect_sleep</b></dt> 
<dd> <pre>Type: number
Default: 5</pre> </dd>
<dd>When mutt fails to reconnect to a lost IMAP server connection, it will sleep this many seconds before trying again.   </dd></dl>
<dl> 
<dt><b>imap_reconnect_tries</b></dt> 
<dd> <pre>Type: number
Default: 3</pre> </dd>
<dd>When mutt loses its connection with the IMAP server, it will try to reconnect this many times before giving up and closing the connection.   </dd></dl>
<dl> 
<dt><b>imap_servernoise</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will display warning messages from the IMAP server as error messages. Since these messages are often harmless, or generated due to configuration problems on the server which are out of the users' hands, you may wish to suppress them at some point.   </dd></dl>
<dl> 
<dt><b>imap_user</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The name of the user whose mail you intend to access on the IMAP server.</dd> 
 
<dd>This variable defaults to your user name on the local machine.   </dd></dl>
<dl> 
<dt><b>implicit_autoview</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set to “yes”, mutt will look for a mailcap entry with the “<b>copiousoutput</b>” flag set for <i>every</i> MIME attachment it doesn't have an internal viewer defined for. If such an entry is found, mutt will use the viewer defined in that entry to convert the body part to text form.   </dd></dl>
<dl> 
<dt><b>include</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not a copy of the message(s) you are replying to is included in your reply.   </dd></dl>
<dl> 
<dt><b>include_encrypted</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether or not Mutt includes separately encrypted attachment contents when replying.</dd> 
 
<dd>This variable was added to prevent accidental exposure of encrypted contents when replying to an attacker. If a previously encrypted message were attached by the attacker, they could trick an unwary recipient into decrypting and including the message in their reply.   </dd></dl>
<dl> 
<dt><b>include_onlyfirst</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether or not Mutt includes only the first attachment of the message you are replying.   </dd></dl>
<dl> 
<dt><b>indent_string</b></dt> 
<dd> <pre>Type: string
Default: “&gt; ”</pre> </dd>
<dd>Specifies the string to prepend to each line of text quoted in a message to which you are replying. You are strongly encouraged not to change this value, as it tends to agitate the more fanatical netizens.</dd> 
 
<dd>The value of this option is ignored if $text_flowed is set, because the quoting mechanism is strictly defined for format=flowed.</dd> 
 
<dd>This option is a format string, please see the description of $index_format for supported <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences.   </dd></dl>
<dl> 
<dt><b>index_format</b></dt> 
<dd> <pre>Type: string
Default: “%4C %Z %{%b %d} %-15.15L (%?l?%4l&amp;%4c?) %s”</pre> </dd>
<dd>This variable allows you to customize the message index display to your personal taste.</dd> 
 
<dd>“Format strings” are similar to the strings used in the C function <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b> to format output (see the man page for more details). For an explanation of the %? construct, see the $status_format description. The following sequences are defined in Mutt:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>address of the author</dd> 
<dt>%A</dt> 
<dd>reply-to address (if present; otherwise: address of author)</dd> 
<dt>%b</dt> 
<dd>filename of the original message folder (think mailbox)</dd> 
<dt>%B</dt> 
<dd>the list to which the letter was sent, or else the folder name (%b).</dd> 
<dt>%c</dt> 
<dd>number of characters (bytes) in the message (see formatstrings-size)</dd> 
<dt>%C</dt> 
<dd>current message number</dd> 
<dt>%d</dt> 
<dd>date and time of the message in the format specified by $date_format converted to sender's time zone</dd> 
<dt>%D</dt> 
<dd>date and time of the message in the format specified by $date_format converted to the local time zone</dd> 
<dt>%e</dt> 
<dd>current message number in thread</dd> 
<dt>%E</dt> 
<dd>number of messages in current thread</dd> 
<dt>%f</dt> 
<dd>sender (address + real name), either From: or Return-Path:</dd> 
<dt>%F</dt> 
<dd>author name, or recipient name if the message is from you</dd> 
<dt>%H</dt> 
<dd>spam attribute(s) of this message</dd> 
<dt>%i</dt> 
<dd>message-id of the current message</dd> 
<dt>%l</dt> 
<dd>number of lines in the unprocessed message (may not work with maildir, mh, and IMAP folders)</dd> 
<dt>%L</dt> 
<dd>If an address in the “To:” or “Cc:” header field matches an address defined by the users “subscribe” command, this displays ”To &lt;list-name&gt;”, otherwise the same as %F.</dd> 
<dt>%m</dt> 
<dd>total number of message in the mailbox</dd> 
<dt>%M</dt> 
<dd>number of hidden messages if the thread is collapsed.</dd> 
<dt>%N</dt> 
<dd>message score</dd> 
<dt>%n</dt> 
<dd>author's real name (or address if missing)</dd> 
<dt>%O</dt> 
<dd>original save folder where mutt would formerly have stashed the message: list name or recipient name if not sent to a list</dd> 
<dt>%P</dt> 
<dd>progress indicator for the built-in pager (how much of the file has been displayed)</dd> 
<dt>%r</dt> 
<dd>comma separated list of “To:” recipients</dd> 
<dt>%R</dt> 
<dd>comma separated list of “Cc:” recipients</dd> 
<dt>%s</dt> 
<dd>subject of the message</dd> 
<dt>%S</dt> 
<dd>single character status of the message (“N”/“O”/“D”/“d”/“!”/“r”/“*”)</dd> 
<dt>%t</dt> 
<dd>“To:” field (recipients)</dd> 
<dt>%T</dt> 
<dd>the appropriate character from the $to_chars string</dd> 
<dt>%u</dt> 
<dd>user (login) name of the author</dd> 
<dt>%v</dt> 
<dd>first name of the author, or the recipient if the message is from you</dd> 
<dt>%X</dt> 
<dd>number of attachments (please see the “attachments” section for possible speed effects)</dd> 
<dt>%y</dt> 
<dd>“X-Label:” field, if present</dd> 
<dt>%Y</dt> 
<dd>“X-Label:” field, if present, and <i>(1)</i> not at part of a thread tree, <i>(2)</i> at the top of a thread, or <i>(3)</i> “X-Label:” is different from preceding message's “X-Label:”.</dd> 
<dt>%Z</dt> 
<dd>a three character set of message status flags. the first character is new/read/replied flags (“n”/“o”/“r”/“O”/“N”). the second is deleted or encryption flags (“D”/“d”/“S”/“P”/“s”/“K”). the third is either tagged/flagged (“*”/“!”), or one of the characters listed in $to_chars.</dd> 
<dt>%@name@</dt> 
<dd>insert and evaluate format-string from the matching “index-format-hook” command</dd> 
<dt>%{fmt}</dt> 
<dd>the date and time of the message is converted to sender's time zone, and “fmt” is expanded by the library function <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>; a leading bang disables locales</dd> 
<dt>%[fmt]</dt> 
<dd>the date and time of the message is converted to the local time zone, and “fmt” is expanded by the library function <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>; a leading bang disables locales</dd> 
<dt>%(fmt)</dt> 
<dd>the local date and time when the message was received. “fmt” is expanded by the library function <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>; a leading bang disables locales</dd> 
<dt>%&lt;fmt&gt;</dt> 
<dd>the current local time. “fmt” is expanded by the library function <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>; a leading bang disables locales.</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>Note that for mbox/mmdf, “%l” applies to the unprocessed message, and for maildir/mh, the value comes from the “Lines:” header field when present (the meaning is normally the same). Thus the value depends on the encodings used in the different parts of the message and has little meaning in practice.</dd> 
 
<dd>“Soft-fill” deserves some explanation: Normal right-justification will print everything to the left of the “%&gt;”, displaying padding and whatever lies to the right only if there's room. By contrast, soft-fill gives priority to the right-hand side, guaranteeing space to display it and showing padding only if there's still room. If necessary, soft-fill will eat text leftwards to make room for rightward text.</dd> 
 
<dd>Note that these expandos are supported in “save-hook”, “fcc-hook”, “fcc-save-hook”, and “index-format-hook”.</dd> 
 
<dd>They are also supported in the configuration variables $attribution, $forward_attribution_intro, $forward_attribution_trailer, $forward_format, $indent_string, $message_format, $pager_format, and $post_indent_string.   </dd></dl>
<dl> 
<dt><b>ispell</b></dt> 
<dd> <pre>Type: path
Default: “ispell”</pre> </dd>
<dd>How to invoke ispell (GNU's spell-checking software).   </dd></dl>
<dl> 
<dt><b>keep_flagged</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, read messages marked as flagged will not be moved from your spool mailbox to your $mbox mailbox, or as a result of a “mbox-hook” command.   </dd></dl>
<dl> 
<dt><b>local_date_header</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, the date in the Date header of emails that you send will be in your local timezone. If unset a UTC date will be used instead to avoid leaking information about your current location.   </dd></dl>
<dl> 
<dt><b>mail_check</b></dt> 
<dd> <pre>Type: number
Default: 5</pre> </dd>
<dd>This variable configures how often (in seconds) mutt should look for new mail. Also see the $timeout variable.   </dd></dl>
<dl> 
<dt><b>mail_check_recent</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will only notify you about new mail that has been received since the last time you opened the mailbox. When <i>unset</i>, Mutt will notify you if any new mail exists in the mailbox, regardless of whether you have visited it recently.   </dd></dl>
<dl> 
<dt><b>mail_check_stats</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will periodically calculate message statistics of a mailbox while polling for new mail. It will check for unread, flagged, and total message counts. (Note: IMAP mailboxes only support unread and total counts).</dd> 
 
<dd>Because this operation is more performance intensive, it defaults to <i>unset</i>, and has a separate option, $mail_check_stats_interval, to control how often to update these counts.</dd> 
 
<dd>Message statistics can also be explicitly calculated by invoking the <b>&lt;check-stats&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>mail_check_stats_interval</b></dt> 
<dd> <pre>Type: number
Default: 60</pre> </dd>
<dd>When $mail_check_stats is <i>set</i>, this variable configures how often (in seconds) mutt will update message counts.   </dd></dl>
<dl> 
<dt><b>mailcap_path</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable specifies which files to consult when attempting to display MIME bodies not directly supported by Mutt. The default value is generated during startup: see the “mailcap” section of the manual.   </dd></dl>
<dl> 
<dt><b>mailcap_sanitize</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt will restrict possible characters in mailcap % expandos to a well-defined set of safe characters. This is the safe setting, but we are not sure it doesn't break some more advanced MIME stuff.</dd> 
 
<dd><b>DON'T CHANGE THIS SETTING UNLESS YOU ARE REALLY SURE WHAT YOU ARE</b> <b>DOING!</b>   </dd></dl>
<dl> 
<dt><b>maildir_header_cache_verify</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Check for Maildir unaware programs other than mutt having modified maildir files when the header cache is in use. This incurs one <b><a href="/docs/linux/man/2-stat/">stat</a>(2)</b> per message every time the folder is opened (which can be very slow for NFS folders).   </dd></dl>
<dl> 
<dt><b>maildir_trash</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, messages marked as deleted will be saved with the maildir trashed flag instead of unlinked. <b>Note:</b> this only applies to maildir-style mailboxes. Setting it will have no effect on other mailbox types.   </dd></dl>
<dl> 
<dt><b>maildir_check_cur</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, mutt will poll both the new and cur directories of a maildir folder for new messages. This might be useful if other programs interacting with the folder (e.g. dovecot) are moving new messages to the cur directory. Note that setting this option may slow down polling for new messages in large folders, since mutt has to scan all cur messages.   </dd></dl>
<dl> 
<dt><b>mark_macro_prefix</b></dt> 
<dd> <pre>Type: string
Default: “'”</pre> </dd>
<dd>Prefix for macros created using mark-message. A new macro automatically generated with <i>&lt;mark-message&gt;a</i> will be composed from this prefix and the letter <i>a</i>.   </dd></dl>
<dl> 
<dt><b>mark_old</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether or not mutt marks <i>new</i> <b>unread</b> messages as <i>old</i> if you exit a mailbox without reading them. With this option <i>set</i>, the next time you start mutt, the messages will show up with an “O” next to them in the index menu, indicating that they are old.   </dd></dl>
<dl> 
<dt><b>markers</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the display of wrapped lines in the internal pager. If set, a “+” marker is displayed at the beginning of wrapped lines.</dd> 
 
<dd>Also see the $smart_wrap variable.   </dd></dl>
<dl> 
<dt><b>mask</b></dt> 
<dd> <pre>Type: regular expression
Default: “!^\.[^.]”</pre> </dd>
<dd>A regular expression used in the file browser, optionally preceded by the <i>not</i> operator “!”. Only files whose names match this mask will be shown. The match is always case-sensitive.   </dd></dl>
<dl> 
<dt><b>mbox</b></dt> 
<dd> <pre>Type: path
Default: “~/mbox”</pre> </dd>
<dd>This specifies the folder into which read mail in your $spoolfile folder will be appended.</dd> 
 
<dd>Also see the $move variable.   </dd></dl>
<dl> 
<dt><b>mbox_type</b></dt> 
<dd> <pre>Type: folder magic
Default: mbox</pre> </dd>
<dd>The default mailbox type used when creating new folders. May be any of “mbox”, “MMDF”, “MH” and “Maildir”. This is overridden by the <b>-m</b> command-line option.   </dd></dl>
<dl> 
<dt><b>menu_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable controls the number of lines of context that are given when scrolling through menus. (Similar to $pager_context.)   </dd></dl>
<dl> 
<dt><b>menu_move_off</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, the bottom entry of menus will never scroll up past the bottom of the screen, unless there are less entries than lines. When <i>set</i>, the bottom entry may move off the bottom.   </dd></dl>
<dl> 
<dt><b>menu_scroll</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, menus will be scrolled up or down one line when you attempt to move across a screen boundary. If <i>unset</i>, the screen is cleared and the next or previous page of the menu is displayed (useful for slow links to avoid many redraws).   </dd></dl>
<dl> 
<dt><b>message_cache_clean</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, mutt will clean out obsolete entries from the message cache when the mailbox is synchronized. You probably only want to set it every once in a while, since it can be a little slow (especially for large folders).   </dd></dl>
<dl> 
<dt><b>message_cachedir</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>Set this to a directory and mutt will cache copies of messages from your IMAP and POP servers here. You are free to remove entries at any time.</dd> 
 
<dd>When setting this variable to a directory, mutt needs to fetch every remote message only once and can perform regular expression searches as fast as for local folders.</dd> 
 
<dd>Also see the $message_cache_clean variable.   </dd></dl>
<dl> 
<dt><b>message_format</b></dt> 
<dd> <pre>Type: string
Default: “%s”</pre> </dd>
<dd>This is the string displayed in the “attachment” menu for attachments of type <b>message/rfc822</b>. For a full listing of defined <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences see the section on $index_format.   </dd></dl>
<dl> 
<dt><b>message_id_format</b></dt> 
<dd> <pre>Type: string
Default: “&lt;%z@%f&gt;”</pre> </dd>
<dd>This variable describes the format of the Message-ID generated when sending messages. Mutt 2.0 introduced a more compact format, but this variable allows the ability to choose your own format. The value may end in “|” to invoke an external filter. See formatstrings-filters.</dd> 
 
<dd>Please note that the Message-ID value follows a strict syntax, and you are responsible for ensuring correctness if you change this from the default. In particular, the value must follow the syntax in RFC 5322: “<b>”&lt;” id-left ”@” id-right ”&gt;”</b>”. No spaces are allowed, and <b>id-left</b> should follow the dot-atom-text syntax in the RFC. The <b>id-right</b> should generally be left at %f.</dd> 
 
<dd>The old Message-ID format can be used by setting this to: “<b>&lt;%Y%02m%02d%02H%02M%02S.G%c%p@%f&gt;</b>”</dd> 
 
<dd>The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood:</dd></dl> <dl> 
<dt>%c</dt> 
<dd>step counter looping from “A” to “Z”</dd> 
<dt>%d</dt> 
<dd>current day of the month (GMT)</dd> 
<dt>%f</dt> 
<dd>$hostname</dd> 
<dt>%H</dt> 
<dd>current hour using a 24-hour clock (GMT)</dd> 
<dt>%m</dt> 
<dd>current month number (GMT)</dd> 
<dt>%M</dt> 
<dd>current minute of the hour (GMT)</dd> 
<dt>%p</dt> 
<dd>pid of the running mutt process</dd> 
<dt>%r</dt> 
<dd>3 bytes of pseudorandom data encoded in Base64</dd> 
<dt>%S</dt> 
<dd>current second of the minute (GMT)</dd> 
<dt>%x</dt> 
<dd>1 byte of pseudorandom data hex encoded (example: '1b')</dd> 
<dt>%Y</dt> 
<dd>current year using 4 digits (GMT)</dd> 
<dt>%z</dt> 
<dd>4 byte timestamp + 8 bytes of pseudorandom data encoded in Base64</dd>
</dl> 
<dl> 
<dt><b>meta_key</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, forces Mutt to interpret keystrokes with the high bit (bit 8) set as if the user had pressed the Esc key and whatever key remains after having the high bit removed. For example, if the key pressed has an ASCII value of <b>0xf8</b>, then this is treated as if the user had pressed Esc then “x”. This is because the result of removing the high bit from <b>0xf8</b> is <b>0x78</b>, which is the ASCII character “x”.   </dd></dl>
<dl> 
<dt><b>metoo</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>unset</i>, Mutt will remove your address (see the “alternates” command) from the list of recipients when replying to a message.   </dd></dl>
<dl> 
<dt><b>mh_purge</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>unset</i>, mutt will mimic mh's behavior and rename deleted messages to <i>,&lt;old file name&gt;</i> in mh folders instead of really deleting them. This leaves the message on disk but makes programs reading the folder ignore it. If the variable is <i>set</i>, the message files will simply be deleted.</dd> 
 
<dd>This option is similar to $maildir_trash for Maildir folders.   </dd></dl>
<dl> 
<dt><b>mh_seq_flagged</b></dt> 
<dd> <pre>Type: string
Default: “flagged”</pre> </dd>
<dd>The name of the MH sequence used for flagged messages.   </dd></dl>
<dl> 
<dt><b>mh_seq_replied</b></dt> 
<dd> <pre>Type: string
Default: “replied”</pre> </dd>
<dd>The name of the MH sequence used to tag replied messages.   </dd></dl>
<dl> 
<dt><b>mh_seq_unseen</b></dt> 
<dd> <pre>Type: string
Default: “unseen”</pre> </dd>
<dd>The name of the MH sequence used for unseen messages.   </dd></dl>
<dl> 
<dt><b>mime_forward</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>When <i>set</i>, the message you are forwarding will be attached as a separate <b>message/rfc822</b> MIME part instead of included in the main body of the message. This is useful for forwarding MIME messages so the receiver can properly view the message as it was delivered to you. If you like to switch between MIME and not MIME from mail to mail, set this variable to “ask-no” or “ask-yes”.</dd> 
 
<dd>Also see $forward_decode and $mime_forward_decode.   </dd></dl>
<dl> 
<dt><b>mime_forward_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls the decoding of complex MIME messages into <b>text/plain</b> when forwarding a message while $mime_forward is <i>set</i>. Otherwise $forward_decode is used instead.   </dd></dl>
<dl> 
<dt><b>mime_forward_rest</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>When forwarding multiple attachments of a MIME message from the attachment menu, attachments which cannot be decoded in a reasonable manner will be attached to the newly composed message if this option is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>mime_type_query_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This specifies a command to run, to determine the mime type of a new attachment when composing a message. Unless $mime_type_query_first is set, this will only be run if the attachment's extension is not found in the mime.types file.</dd> 
 
<dd>The string may contain a “%s”, which will be substituted with the attachment filename. Mutt will add quotes around the string substituted for “%s” automatically according to shell quoting rules, so you should avoid adding your own. If no “%s” is found in the string, Mutt will append the attachment filename to the end of the string.</dd> 
 
<dd>The command should output a single line containing the attachment's mime type.</dd> 
 
<dd>Suggested values are “xdg-mime query filetype” or “file -bi”.   </dd></dl>
<dl> 
<dt><b>mime_type_query_first</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the $mime_type_query_command will be run before the mime.types lookup.   </dd></dl>
<dl> 
<dt><b>mix_entry_format</b></dt> 
<dd> <pre>Type: string
Default: “%4n %c %-16s %a”</pre> </dd>
<dd>This variable describes the format of a remailer line on the mixmaster chain selection screen. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences are supported:</dd></dl> <dl> 
<dt>%n</dt> 
<dd>The running number on the menu.</dd> 
<dt>%c</dt> 
<dd>Remailer capabilities.</dd> 
<dt>%s</dt> 
<dd>The remailer's short name.</dd> 
<dt>%a</dt> 
<dd>The remailer's e-mail address.</dd>
<dd>(Mixmaster only)   </dd></dl>
<dl> 
<dt><b>mixmaster</b></dt> 
<dd> <pre>Type: path
Default: “mixmaster”</pre> </dd>
<dd>This variable contains the path to the Mixmaster binary on your system. It is used with various sets of parameters to gather the list of known remailers, and to finally send a message through the mixmaster chain. (Mixmaster only)   </dd></dl>
<dl> 
<dt><b>move</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>Controls whether or not Mutt will move read messages from your spool mailbox to your $mbox mailbox, or as a result of a “mbox-hook” command.   </dd></dl>
<dl> 
<dt><b>muttlisp_inline_eval</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, Mutt will evaluate bare parenthesis arguments to commands as MuttLisp expressions.   </dd></dl>
<dl> 
<dt><b>narrow_tree</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable, when <i>set</i>, makes the thread tree narrower, allowing deeper threads to fit on the screen.   </dd></dl>
<dl> 
<dt><b>net_inc</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>Operations that expect to transfer a large amount of data over the network will update their progress every $net_inc kilobytes. If set to 0, no progress messages will be displayed.</dd> 
 
<dd>See also $read_inc, $write_inc and $net_inc.   </dd></dl>
<dl> 
<dt><b>new_mail_command</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>If <i>set</i>, Mutt will call this command after a new message is received. See the $status_format documentation for the values that can be formatted into this command.   </dd></dl>
<dl> 
<dt><b>pager</b></dt> 
<dd> <pre>Type: path
Default: “builtin”</pre> </dd>
<dd>This variable specifies which pager you would like to use to view messages. The value “builtin” means to use the built-in pager, otherwise this variable should specify the pathname of the external pager you would like to use.</dd> 
 
<dd>The string may contain a “%s”, which will be substituted with the generated message filename. Mutt will add quotes around the string substituted for “%s” automatically according to shell quoting rules, so you should avoid adding your own. If no “%s” is found in the string, Mutt will append the message filename to the end of the string.</dd> 
 
<dd>Using an external pager may have some disadvantages: Additional keystrokes are necessary because you can't call mutt functions directly from the pager, and screen resizes cause lines longer than the screen width to be badly formatted in the help menu.</dd> 
 
<dd>When using an external pager, also see $prompt_after which defaults <i>set</i>.   </dd></dl>
<dl> 
<dt><b>pager_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable controls the number of lines of context that are given when displaying the next or previous page in the internal pager. By default, Mutt will display the line after the last one on the screen at the top of the next page (0 lines of context).</dd> 
 
<dd>This variable also specifies the amount of context given for search results. If positive, this many lines will be given before a match, if 0, the match will be top-aligned.   </dd></dl>
<dl> 
<dt><b>pager_format</b></dt> 
<dd> <pre>Type: string
Default: “-%Z- %C/%m: %-20.20n   %s%*  -- (%P)”</pre> </dd>
<dd>This variable controls the format of the one-line message “status” displayed before each message in either the internal or an external pager. The valid sequences are listed in the $index_format section.   </dd></dl>
<dl> 
<dt><b>pager_index_lines</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Determines the number of lines of a mini-index which is shown when in the pager. The current message, unless near the top or bottom of the folder, will be roughly one third of the way down this mini-index, giving the reader the context of a few messages before and after the message. This is useful, for example, to determine how many messages remain to be read in the current thread. One of the lines is reserved for the status bar from the index, so a setting of 6 will only show 5 lines of the actual index. A value of 0 results in no index being shown. If the number of messages in the current folder is less than $pager_index_lines, then the index will only use as many lines as it needs.   </dd></dl>
<dl> 
<dt><b>pager_skip_quoted_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Determines the number of lines of context to show before the unquoted text when using <b>&lt;skip-quoted&gt;</b>. When set to a positive number at most that many lines of the previous quote are displayed. If the previous quote is shorter the whole quote is displayed.   </dd></dl>
<dl> 
<dt><b>pager_stop</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the internal-pager will <b>not</b> move to the next message when you are at the end of a message and invoke the <b>&lt;next-page&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>pattern_format</b></dt> 
<dd> <pre>Type: string
Default: “%2n %-15e  %d”</pre> </dd>
<dd>This variable describes the format of the “pattern completion” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood:</dd></dl> <dl> 
<dt>%d</dt> 
<dd>pattern description</dd> 
<dt>%e</dt> 
<dd>pattern expression</dd> 
<dt>%n</dt> 
<dd>index number</dd>
</dl>
<dl> 
<dt><b>pgp_auto_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, mutt will automatically attempt to decrypt traditional PGP messages whenever the user performs an operation which ordinarily would result in the contents of the message being operated on. For example, if the user displays a pgp-traditional message which has not been manually checked with the <b>&lt;check-traditional-pgp&gt;</b> function, mutt will automatically check the message for traditional pgp.   </dd></dl>
<dl> 
<dt><b>pgp_autoinline</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option controls whether Mutt generates old-style inline (traditional) PGP encrypted or signed messages under certain circumstances. This can be overridden by use of the pgp menu, when inline is not required. The GPGME backend does not support this option.</dd> 
 
<dd>Note that Mutt might automatically use PGP/MIME for messages which consist of more than a single MIME part. Mutt can be configured to ask before sending PGP/MIME messages when inline (traditional) would not work.</dd> 
 
<dd>Also see the $pgp_mime_auto variable.</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_check_exit</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt will check the exit code of the PGP subprocess when signing or encrypting. A non-zero exit code means that the subprocess failed. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_check_gpg_decrypt_status_fd</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt will check the status file descriptor output of $pgp_decrypt_command and $pgp_decode_command for GnuPG status codes indicating successful decryption. This will check for the presence of DECRYPTION_OKAY, absence of DECRYPTION_FAILED, and that all PLAINTEXT occurs between the BEGIN_DECRYPTION and END_DECRYPTION status codes.</dd> 
 
<dd>If <i>unset</i>, mutt will instead match the status fd output against $pgp_decryption_okay. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_clearsign_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This format is used to create an old-style “clearsigned” PGP message. Note that the use of this format is <b>strongly</b> <b>deprecated</b>.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_decode_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This format strings specifies a command which is used to decode application/pgp attachments.</dd> 
 
<dd>The PGP command formats have their own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%p</dt> 
<dd>Expands to PGPPASSFD=0 when a pass phrase is needed, to an empty string otherwise. Note: This may be used with a %? construct.</dd> 
<dt>%f</dt> 
<dd>Expands to the name of a file containing a message.</dd> 
<dt>%s</dt> 
<dd>Expands to the name of a file containing the signature part <br/> of a <b>multipart/signed</b> attachment when verifying it.</dd> 
<dt>%a</dt> 
<dd>The value of $pgp_sign_as if set, otherwise the value of $pgp_default_key.</dd> 
<dt>%r</dt> 
<dd>One or more key IDs (or fingerprints if available).</dd>
<dd>For examples on how to configure these formats for the various versions of PGP which are floating around, see the pgp and gpg sample configuration files in the <b>samples/</b> subdirectory which has been installed on your system alongside the documentation. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_decrypt_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to decrypt a PGP encrypted message.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_decryption_okay</b></dt> 
<dd> <pre>Type: regular expression
Default: “”</pre> </dd>
<dd>If you assign text to this variable, then an encrypted PGP message is only considered successfully decrypted if the output from $pgp_decrypt_command contains the text. This is used to protect against a spoofed encrypted message, with multipart/encrypted headers but containing a block that is not actually encrypted. (e.g. simply signed and ascii armored text).</dd> 
 
<dd>Note that if $pgp_check_gpg_decrypt_status_fd is set, this variable is ignored. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_default_key</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is the default key-pair to use for PGP operations. It will be used for encryption (see $postpone_encrypt and $pgp_self_encrypt).</dd> 
 
<dd>It will also be used for signing unless $pgp_sign_as is set.</dd> 
 
<dd>The (now deprecated) <i>pgp_self_encrypt_as</i> is an alias for this variable, and should no longer be used. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_encrypt_only_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to encrypt a body part without signing it.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_encrypt_sign_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to both sign and encrypt a body part.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_entry_format</b></dt> 
<dd> <pre>Type: string
Default: “%4n %t%f %4l/0x%k %-4a %2c %u”</pre> </dd>
<dd>This variable allows you to customize the PGP key selection menu to your personal taste. This string is similar to $index_format, but has its own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%n</dt> 
<dd>number</dd> 
<dt>%k</dt> 
<dd>key id</dd> 
<dt>%u</dt> 
<dd>user id</dd> 
<dt>%a</dt> 
<dd>algorithm</dd> 
<dt>%l</dt> 
<dd>key length</dd> 
<dt>%f</dt> 
<dd>flags</dd> 
<dt>%c</dt> 
<dd>capabilities</dd> 
<dt>%t</dt> 
<dd>trust/validity of the key-uid association</dd> 
<dt>%[&lt;s&gt;]</dt> 
<dd>date of the key where &lt;s&gt; is an <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> expression</dd>
<dd>(PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_export_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to export a public key from the user's key ring.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_getkeys_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is invoked whenever Mutt needs to fetch the public key associated with an email address. Of the sequences supported by $pgp_decode_command, %r is the only <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequence used with this format. Note that in this case, %r expands to the email address, not the public key ID (the key ID is unknown, which is why Mutt is invoking this command). (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_good_sign</b></dt> 
<dd> <pre>Type: regular expression
Default: “”</pre> </dd>
<dd>If you assign a text to this variable, then a PGP signature is only considered verified if the output from $pgp_verify_command contains the text. Use this variable if the exit code from the command is 0 even for bad signatures. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_ignore_subkeys</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Setting this variable will cause Mutt to ignore OpenPGP subkeys. Instead, the principal key will inherit the subkeys' capabilities. <i>Unset</i> this if you want to play interesting key selection games. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_import_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to import a key from a message into the user's public key ring.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_list_pubring_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to list the public key ring's contents. The output format must be analogous to the one used by  </dd> 
 
<dd> <pre>gpg --list-keys --with-colons --with-fingerprint
    </pre> </dd> 
 
<dd>This format is also generated by the <b>mutt_pgpring</b> utility which comes with mutt.</dd> 
 
<dd>Note: gpg's <b>fixed-list-mode</b> option should not be used. It produces a different date format which may result in mutt showing incorrect key generation dates.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. Note that in this case, %r expands to the search string, which is a list of one or more quoted values such as email address, name, or keyid. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_list_secring_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to list the secret key ring's contents. The output format must be analogous to the one used by:  </dd> 
 
<dd> <pre>gpg --list-keys --with-colons --with-fingerprint
    </pre> </dd> 
 
<dd>This format is also generated by the <b>mutt_pgpring</b> utility which comes with mutt.</dd> 
 
<dd>Note: gpg's <b>fixed-list-mode</b> option should not be used. It produces a different date format which may result in mutt showing incorrect key generation dates.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. Note that in this case, %r expands to the search string, which is a list of one or more quoted values such as email address, name, or keyid. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_long_ids</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, use 64 bit PGP key IDs, if <i>unset</i> use the normal 32 bit key IDs. NOTE: Internally, Mutt has transitioned to using fingerprints (or long key IDs as a fallback). This option now only controls the display of key IDs in the key selection menu and a few other places. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_mime_auto</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>This option controls whether Mutt will prompt you for automatically sending a (signed/encrypted) message using PGP/MIME when inline (traditional) fails (for any reason).</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_replyinline</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause Mutt to always attempt to create an inline (traditional) message when replying to a message which is PGP encrypted/signed inline. This can be overridden by use of the pgp menu, when inline is not required. This option does not automatically detect if the (replied-to) message is inline; instead it relies on Mutt internals for previously checked/flagged messages.</dd> 
 
<dd>Note that Mutt might automatically use PGP/MIME for messages which consist of more than a single MIME part. Mutt can be configured to ask before sending PGP/MIME messages when inline (traditional) would not work.</dd> 
 
<dd>Also see the $pgp_mime_auto variable.</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_retainable_sigs</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, signed and encrypted messages will consist of nested <b>multipart/signed</b> and <b>multipart/encrypted</b> body parts.</dd> 
 
<dd>This is useful for applications like encrypted and signed mailing lists, where the outer layer (<b>multipart/encrypted</b>) can be easily removed, while the inner <b>multipart/signed</b> part is retained. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_self_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, PGP encrypted messages will also be encrypted using the key in $pgp_default_key. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_show_unusable</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt will display non-usable keys on the PGP key selection menu. This includes keys which have been revoked, have expired, or have been marked as “disabled” by the user. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_sign_as</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>If you have a different key pair to use for signing, you should set this to the signing key. Most people will only need to set $pgp_default_key. It is recommended that you use the keyid form to specify your key (e.g. <b>0x00112233</b>). (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_sign_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to create the detached PGP signature for a <b>multipart/signed</b> PGP/MIME body part.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_sort_keys</b></dt> 
<dd> <pre>Type: sort order
Default: address</pre> </dd>
<dd>Specifies how the entries in the pgp menu are sorted. The following are legal values:</dd></dl> <dl> 
<dt>address</dt> 
<dd>sort alphabetically by user id</dd> 
<dt>keyid</dt> 
<dd>sort alphabetically by key id</dd> 
<dt>date</dt> 
<dd>sort by key creation date</dd> 
<dt>trust</dt> 
<dd>sort by the trust of the key</dd>
<dd>If you prefer reverse order of the above values, prefix it with “reverse-”. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_strict_enc</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, Mutt will automatically encode PGP/MIME signed messages as quoted-printable. Please note that unsetting this variable may lead to problems with non-verifyable PGP signatures, so only change this if you know what you are doing. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_timeout</b></dt> 
<dd> <pre>Type: number (long)
Default: 300</pre> </dd>
<dd>The number of seconds after which a cached passphrase will expire if not used. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_use_gpg_agent</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, mutt expects a <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a>(1)</b> process will handle private key passphrase prompts. If <i>unset</i>, mutt will prompt for the passphrase and pass it via stdin to the pgp command.</dd> 
 
<dd>Note that as of version 2.1, GnuPG automatically spawns an agent and requires the agent be used for passphrase management. Since that version is increasingly prevalent, this variable now defaults <i>set</i>.</dd> 
 
<dd>Mutt works with a GUI or curses pinentry program. A TTY pinentry should not be used.</dd> 
 
<dd>If you are using an older version of GnuPG without an agent running, or another encryption program without an agent, you will need to <i>unset</i> this variable. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_verify_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to verify PGP signatures.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_verify_key_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to verify key information from the key selection menu.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pipe_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the <b>&lt;pipe-message&gt;</b> function. When <i>unset</i>, Mutt will pipe the messages without any preprocessing. When <i>set</i>, Mutt will attempt to decode the messages first.</dd> 
 
<dd>Also see $pipe_decode_weed, which controls whether headers will be weeded when this is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>pipe_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>For <b>&lt;pipe-message&gt;</b>, when $pipe_decode is set, this further controls whether Mutt will weed headers.   </dd></dl>
<dl> 
<dt><b>pipe_sep</b></dt> 
<dd> <pre>Type: string
Default: “\n”</pre> </dd>
<dd>The separator to add between messages when piping a list of tagged messages to an external Unix command.   </dd></dl>
<dl> 
<dt><b>pipe_split</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the <b>&lt;pipe-message&gt;</b> function following <b>&lt;tag-prefix&gt;</b>. If this variable is <i>unset</i>, when piping a list of tagged messages Mutt will concatenate the messages and will pipe them all concatenated. When <i>set</i>, Mutt will pipe the messages one by one. In both cases the messages are piped in the current sorted order, and the $pipe_sep separator is added after each message.   </dd></dl>
<dl> 
<dt><b>pop_auth_try_all</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, Mutt will try all available authentication methods. When <i>unset</i>, Mutt will only fall back to other authentication methods if the previous methods are unavailable. If a method is available but authentication fails, Mutt will not connect to the POP server.   </dd></dl>
<dl> 
<dt><b>pop_authenticators</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is a colon-delimited list of authentication methods mutt may attempt to use to log in to an POP server, in the order mutt should try them. Authentication methods are either “user”, “apop” or any SASL mechanism, e.g. “digest-md5”, “gssapi” or “cram-md5”. This option is case-insensitive. If this option is <i>unset</i> (the default) mutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set pop_authenticators=”digest-md5:apop:user”
    </pre>   </dd></dl>
<dl> 
<dt><b>pop_checkinterval</b></dt> 
<dd> <pre>Type: number
Default: 60</pre> </dd>
<dd>This variable configures how often (in seconds) mutt should look for new mail in the currently selected mailbox if it is a POP mailbox.   </dd></dl>
<dl> 
<dt><b>pop_delete</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-no</pre> </dd>
<dd>If <i>set</i>, Mutt will delete successfully downloaded messages from the POP server when using the <b>&lt;fetch-mail&gt;</b> function. When <i>unset</i>, Mutt will download messages but also leave them on the POP server.   </dd></dl>
<dl> 
<dt><b>pop_host</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The name of your POP server for the <b>&lt;fetch-mail&gt;</b> function. You can also specify an alternative port, username and password, i.e.:  </dd> 
 
<dd> <pre>[pop[s]://][username[:password]@]popserver[:port]
    </pre> </dd> 
 
<dd>where “[...]” denotes an optional part.   </dd></dl>
<dl> 
<dt><b>pop_last</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If this variable is <i>set</i>, mutt will try to use the “<b>LAST</b>” POP command for retrieving only unread messages from the POP server when using the <b>&lt;fetch-mail&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>pop_oauth_refresh_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your POP server. This command will be run on every connection attempt that uses the OAUTHBEARER authentication mechanism. See “oauth” for details.   </dd></dl>
<dl> 
<dt><b>pop_pass</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Specifies the password for your POP account. If <i>unset</i>, Mutt will prompt you for your password when you open a POP mailbox.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your muttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>pop_reconnect</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not Mutt will try to reconnect to the POP server if the connection is lost.   </dd></dl>
<dl> 
<dt><b>pop_user</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Your login name on the POP server.</dd> 
 
<dd>This variable defaults to your user name on the local machine.   </dd></dl>
<dl> 
<dt><b>post_indent_string</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Similar to the $attribution variable, Mutt will append this string after the inclusion of a message which is being replied to. For a full listing of defined <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences see the section on $index_format.   </dd></dl>
<dl> 
<dt><b>postpone</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not messages are saved in the $postponed mailbox when you elect not to send immediately.</dd> 
 
<dd>Also see the $recall variable.   </dd></dl>
<dl> 
<dt><b>postponed</b></dt> 
<dd> <pre>Type: path
Default: “~/postponed”</pre> </dd>
<dd>Mutt allows you to indefinitely “postpone sending a message” which you are editing. When you choose to postpone a message, Mutt saves it in the mailbox specified by this variable.</dd> 
 
<dd>Also see the $postpone variable.   </dd></dl>
<dl> 
<dt><b>postpone_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, postponed messages that are marked for encryption will be self-encrypted. Mutt will first try to encrypt using the value specified in $pgp_default_key or $smime_default_key. If those are not set, it will try the deprecated $postpone_encrypt_as. (Crypto only)   </dd></dl>
<dl> 
<dt><b>postpone_encrypt_as</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is a deprecated fall-back variable for $postpone_encrypt. Please use $pgp_default_key or $smime_default_key. (Crypto only)   </dd></dl>
<dl> 
<dt><b>preconnect</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>If <i>set</i>, a shell command to be executed if mutt fails to establish a connection to the server. This is useful for setting up secure connections, e.g. with <b><a href="/docs/linux/man/1-ssh/">ssh</a>(1)</b>. If the command returns a nonzero status, mutt gives up opening the server. Example:  </dd> 
 
<dd> <pre>set preconnect=”ssh -f -q -L 1234:mailhost.net:143 mailhost.net \
sleep 20 &lt; /dev/null &gt; /dev/null”
    </pre> </dd> 
 
<dd>Mailbox “foo” on “mailhost.net” can now be reached as “{localhost:1234}foo”.</dd> 
 
<dd>Note: For this example to work, you must be able to log in to the remote machine without having to enter a password.   </dd></dl>
<dl> 
<dt><b>print</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-no</pre> </dd>
<dd>Controls whether or not Mutt really prints messages. This is set to “ask-no” by default, because some people accidentally hit “p” often.   </dd></dl>
<dl> 
<dt><b>print_command</b></dt> 
<dd> <pre>Type: path
Default: “lpr”</pre> </dd>
<dd>This specifies the command pipe that should be used to print messages.   </dd></dl>
<dl> 
<dt><b>print_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Used in connection with the <b>&lt;print-message&gt;</b> function. If this option is <i>set</i>, the message is decoded before it is passed to the external command specified by $print_command. If this option is <i>unset</i>, no processing will be applied to the message when printing it. The latter setting may be useful if you are using some advanced printer filter which is able to properly format e-mail messages for printing.</dd> 
 
<dd>Also see $print_decode_weed, which controls whether headers will be weeded when this is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>print_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>For <b>&lt;print-message&gt;</b>, when $print_decode is set, this further controls whether Mutt will weed headers.   </dd></dl>
<dl> 
<dt><b>print_split</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the <b>&lt;print-message&gt;</b> function. If this option is <i>set</i>, the command specified by $print_command is executed once for each message which is to be printed. If this option is <i>unset</i>, the command specified by $print_command is executed only once, and all the messages are concatenated, with a form feed as the message separator.</dd> 
 
<dd>Those who use the <b><a href="/docs/linux/man/1-enscript/">enscript</a></b>(1) program's mail-printing mode will most likely want to <i>set</i> this option.   </dd></dl>
<dl> 
<dt><b>prompt_after</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If you use an <i>external</i> $pager, setting this variable will cause Mutt to prompt you for a command when the pager exits rather than returning to the index menu. If <i>unset</i>, Mutt will return to the index menu when the external pager exits.   </dd></dl>
<dl> 
<dt><b>query_command</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This specifies the command Mutt will use to make external address queries. The string may contain a “%s”, which will be substituted with the query string the user types. Mutt will add quotes around the string substituted for “%s” automatically according to shell quoting rules, so you should avoid adding your own. If no “%s” is found in the string, Mutt will append the user's query to the end of the string. See “query” for more information.   </dd></dl>
<dl> 
<dt><b>query_format</b></dt> 
<dd> <pre>Type: string
Default: “%4c %t %-25.25a %-25.25n %?e?(%e)?”</pre> </dd>
<dd>This variable describes the format of the “query” menu. The following <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style sequences are understood:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>destination address</dd> 
<dt>%c</dt> 
<dd>current entry number</dd> 
<dt>%e</dt> 
<dd>extra information *</dd> 
<dt>%n</dt> 
<dd>destination name</dd> 
<dt>%t</dt> 
<dd>“*” if current entry is tagged, a space otherwise</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>For an explanation of “soft-fill”, see the $index_format documentation.</dd> 
 
<dd>* = can be optionally printed if nonzero, see the $status_format documentation.   </dd></dl>
<dl> 
<dt><b>quit</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether “quit” and “exit” actually quit from mutt. If this option is <i>set</i>, they do quit, if it is <i>unset</i>, they have no effect, and if it is set to <i>ask-yes</i> or <i>ask-no</i>, you are prompted for confirmation when you try to quit.   </dd></dl>
<dl> 
<dt><b>quote_regexp</b></dt> 
<dd> <pre>Type: regular expression
Default: “^([ \t]*[|&gt;:}#])+”</pre> </dd>
<dd>A regular expression used in the internal pager to determine quoted sections of text in the body of a message. Quoted text may be filtered out using the <b>&lt;toggle-quoted&gt;</b> command, or colored according to the “color quoted” family of directives.</dd> 
 
<dd>Higher levels of quoting may be colored differently (“color quoted1”, “color quoted2”, etc.). The quoting level is determined by removing the last character from the matched text and recursively reapplying the regular expression until it fails to produce a match.</dd> 
 
<dd>Match detection may be overridden by the $smileys regular expression.   </dd></dl>
<dl> 
<dt><b>read_inc</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>If set to a value greater than 0, Mutt will display which message it is currently on when reading a mailbox or when performing search actions such as search and limit. The message is printed after this many messages have been read or searched (e.g., if set to 25, Mutt will print a message when it is at message 25, and then again when it gets to message 50). This variable is meant to indicate progress when reading or searching large mailboxes which may take some time. When set to 0, only a single message will appear before the reading the mailbox.</dd> 
 
<dd>Also see the $write_inc, $net_inc and $time_inc variables and the “tuning” section of the manual for performance considerations.   </dd></dl>
<dl> 
<dt><b>read_only</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, all folders are opened in read-only mode.   </dd></dl>
<dl> 
<dt><b>realname</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This variable specifies what “real” or “personal” name should be used when sending messages.</dd> 
 
<dd>By default, this is the GECOS field from <b>/etc/passwd</b>. Note that this variable will <i>not</i> be used when the user has set a real name in the $from variable.   </dd></dl>
<dl> 
<dt><b>recall</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not Mutt recalls postponed messages when composing a new message.</dd> 
 
<dd>Setting this variable to <i>yes</i> is not generally useful, and thus not recommended. Note that the <b>&lt;recall-message&gt;</b> function can be used to manually recall postponed messages.</dd> 
 
<dd>Also see $postponed variable.   </dd></dl>
<dl> 
<dt><b>record</b></dt> 
<dd> <pre>Type: path
Default: “~/sent”</pre> </dd>
<dd>This specifies the file into which your outgoing messages should be appended. (This is meant as the primary method for saving a copy of your messages, but another way to do this is using the “my_hdr” command to create a “Bcc:” field with your email address in it.)</dd> 
 
<dd>The value of <i>$record</i> is overridden by the $force_name and $save_name variables, and the “fcc-hook” command. Also see $copy and $write_bcc.</dd> 
 
<dd>Multiple mailboxes may be specified if $fcc_delimiter is set to a string delimiter.   </dd></dl>
<dl> 
<dt><b>reflow_space_quotes</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This option controls how quotes from format=flowed messages are displayed in the pager and when replying (with $text_flowed <i>unset</i>). When set, this option adds spaces after each level of quote marks, turning ”&gt;&gt;&gt;foo” into ”&gt; &gt; &gt; foo”.</dd> 
 
<dd><b>Note:</b> If $reflow_text is <i>unset</i>, this option has no effect. Also, this option does not affect replies when $text_flowed is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>reflow_text</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will reformat paragraphs in text/plain parts marked format=flowed. If <i>unset</i>, Mutt will display paragraphs unaltered from how they appear in the message body. See RFC3676 for details on the <i>format=flowed</i> format.</dd> 
 
<dd>Also see $reflow_wrap, and $wrap.   </dd></dl>
<dl> 
<dt><b>reflow_wrap</b></dt> 
<dd> <pre>Type: number
Default: 78</pre> </dd>
<dd>This variable controls the maximum paragraph width when reformatting text/plain parts when $reflow_text is <i>set</i>. When the value is 0, paragraphs will be wrapped at the terminal's right margin. A positive value sets the paragraph width relative to the left margin. A negative value set the paragraph width relative to the right margin.</dd> 
 
<dd>Also see $wrap.   </dd></dl>
<dl> 
<dt><b>reply_regexp</b></dt> 
<dd> <pre>Type: regular expression (localized)
Default: “^(re)(\[[0-9]+\])*:[ \t]*”</pre> </dd>
<dd>A regular expression used to recognize reply messages when threading and replying. The default value corresponds to the standard Latin ”Re:” prefix.</dd> 
 
<dd>This value may have been localized by the translator for your locale, adding other prefixes that are common in the locale. You can add your own prefixes by appending inside <b>”^(re)”</b>. For example: <b>”^(re|se)”</b> or <b>”^(re|aw|se)”</b>.</dd> 
 
<dd>The second parenthesized expression matches zero or more bracketed numbers following the prefix, such as <b>”Re[1]: ”</b>. The initial <b>”\\[”</b> means a literal left-bracket character. Note the backslash must be doubled when used inside a double quoted string in the muttrc. <b>”[0-9]+”</b> means one or more numbers. <b>”\\]”</b> means a literal right-bracket. Finally the whole parenthesized expression has a <b>”*”</b> suffix, meaning it can occur zero or more times.</dd> 
 
<dd>The last part matches a colon followed by an optional space or tab. Note <b>”\t”</b> is converted to a literal tab inside a double quoted string. If you use a single quoted string, you would have to type an actual tab character, and would need to convert the double-backslashes to single backslashes.</dd> 
 
<dd>Note: the result of this regexp match against the subject is stored in the header cache. Mutt isn't smart enough to invalidate a header cache entry based on changing $reply_regexp, so if you aren't seeing correct values in the index, try temporarily turning off the header cache. If that fixes the problem, then once the variable is set to your liking, remove your stale header cache files and turn the header cache back on.   </dd></dl>
<dl> 
<dt><b>reply_self</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>unset</i> and you are replying to a message sent by you, Mutt will assume that you want to reply to the recipients of that message rather than to yourself.</dd> 
 
<dd>Also see the “alternates” command.   </dd></dl>
<dl> 
<dt><b>reply_to</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If <i>set</i>, when replying to a message, Mutt will use the address listed in the Reply-to: header as the recipient of the reply. If <i>unset</i>, it will use the address in the From: header field instead. This option is useful for reading a mailing list that sets the Reply-To: header field to the list address and you want to send a private message to the author of a message.   </dd></dl>
<dl> 
<dt><b>resolve</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, the cursor will be automatically advanced to the next (possibly undeleted) message whenever a command that modifies the current message is executed.   </dd></dl>
<dl> 
<dt><b>resume_draft_files</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, draft files (specified by <b>-H</b> on the command line) are processed similarly to when resuming a postponed message. Recipients are not prompted for; send-hooks are not evaluated; no alias expansion takes place; user-defined headers and signatures are not added to the message.   </dd></dl>
<dl> 
<dt><b>resume_edited_draft_files</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, draft files previously edited (via <b>-E -H</b> on the command line) will have $resume_draft_files automatically set when they are used as a draft file again.</dd> 
 
<dd>The first time a draft file is saved, mutt will add a header, X-Mutt-Resume-Draft to the saved file. The next time the draft file is read in, if mutt sees the header, it will set $resume_draft_files.</dd> 
 
<dd>This option is designed to prevent multiple signatures, user-defined headers, and other processing effects from being made multiple times to the draft file.   </dd></dl>
<dl> 
<dt><b>reverse_alias</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable controls whether or not Mutt will display the “personal” name from your aliases in the index menu if it finds an alias that matches the message's sender. For example, if you have the following alias:  </dd> 
 
<dd> <pre>alias juser abd30425@somewhere.net (Joe User)
    </pre> </dd> 
 
<dd>and then you receive mail which contains the following header:  </dd> 
 
<dd> <pre>From: abd30425@somewhere.net
    </pre> </dd> 
 
<dd>It would be displayed in the index menu as “Joe User” instead of “abd30425@somewhere.net.” This is useful when the person's e-mail address is not human friendly.   </dd></dl>
<dl> 
<dt><b>reverse_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>It may sometimes arrive that you receive mail to a certain machine, move the messages to another machine, and reply to some the messages from there. If this variable is <i>set</i>, the default <i>From:</i> line of the reply messages is built using the address where you received the messages you are replying to <b>if</b> that address matches your “alternates”. If the variable is <i>unset</i>, or the address that would be used doesn't match your “alternates”, the <i>From:</i> line will use your address on the current machine.</dd> 
 
<dd>Also see the “alternates” command and $reverse_realname.   </dd></dl>
<dl> 
<dt><b>reverse_realname</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable fine-tunes the behavior of the $reverse_name feature.</dd> 
 
<dd>When it is <i>unset</i>, Mutt will remove the real name part of a matching address. This allows the use of the email address without having to also use what the sender put in the real name field.</dd> 
 
<dd>When it is <i>set</i>, Mutt will use the matching address as-is.</dd> 
 
<dd>In either case, a missing real name will be filled in afterwards using the value of $realname.   </dd></dl>
<dl> 
<dt><b>rfc2047_parameters</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, Mutt will decode RFC2047-encoded MIME parameters. You want to set this variable when mutt suggests you to save attachments to files named like:  </dd> 
 
<dd> <pre>=?iso-8859-1?Q?file=5F=E4=5F991116=2Ezip?=
    </pre> </dd> 
 
<dd>When this variable is <i>set</i> interactively, the change won't be active until you change folders.</dd> 
 
<dd>Note that this use of RFC2047's encoding is explicitly prohibited by the standard, but nevertheless encountered in the wild.</dd> 
 
<dd>Also note that setting this parameter will <i>not</i> have the effect that mutt <i>generates</i> this kind of encoding. Instead, mutt will unconditionally use the encoding specified in RFC2231.   </dd></dl>
<dl> 
<dt><b>save_address</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, mutt will take the sender's full address when choosing a default folder for saving a mail. If $save_name or $force_name is <i>set</i> too, the selection of the Fcc folder will be changed as well.   </dd></dl>
<dl> 
<dt><b>save_empty</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, mailboxes which contain no saved messages will be removed when closed (the exception is $spoolfile which is never removed). If <i>set</i>, mailboxes are never removed.</dd> 
 
<dd><b>Note:</b> This only applies to mbox and MMDF folders, Mutt does not delete MH and Maildir directories.   </dd></dl>
<dl> 
<dt><b>save_history</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable controls the size of the history (per category) saved in the $history_file file.   </dd></dl>
<dl> 
<dt><b>save_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable controls how copies of outgoing messages are saved. When <i>set</i>, a check is made to see if a mailbox specified by the recipient address exists (this is done by searching for a mailbox in the $folder directory with the <i>username</i> part of the recipient address). If the mailbox exists, the outgoing message will be saved to that mailbox, otherwise the message is saved to the $record mailbox.</dd> 
 
<dd>Also see the $force_name variable.   </dd></dl>
<dl> 
<dt><b>score</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>unset</i>, scoring is turned off. This can be useful to selectively disable scoring for certain folders when the $score_threshold_delete variable and related are used.   </dd></dl>
<dl> 
<dt><b>score_threshold_delete</b></dt> 
<dd> <pre>Type: number
Default: -1</pre> </dd>
<dd>Messages which have been assigned a score equal to or lower than the value of this variable are automatically marked for deletion by mutt. Since mutt scores are always greater than or equal to zero, the default setting of this variable will never mark a message for deletion.   </dd></dl>
<dl> 
<dt><b>score_threshold_flag</b></dt> 
<dd> <pre>Type: number
Default: 9999</pre> </dd>
<dd>Messages which have been assigned a score greater than or equal to this variable's value are automatically marked ”flagged”.   </dd></dl>
<dl> 
<dt><b>score_threshold_read</b></dt> 
<dd> <pre>Type: number
Default: -1</pre> </dd>
<dd>Messages which have been assigned a score equal to or lower than the value of this variable are automatically marked as read by mutt. Since mutt scores are always greater than or equal to zero, the default setting of this variable will never mark a message read.   </dd></dl>
<dl> 
<dt><b>search_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>For the pager, this variable specifies the number of lines shown before search results. By default, search results will be top-aligned.   </dd></dl>
<dl> 
<dt><b>send_charset</b></dt> 
<dd> <pre>Type: string
Default: “us-ascii:iso-8859-1:utf-8”</pre> </dd>
<dd>A colon-delimited list of character sets for outgoing messages. Mutt will use the first character set into which the text can be converted exactly. If your $charset is not “iso-8859-1” and recipients may not understand “UTF-8”, it is advisable to include in the list an appropriate widely used standard character set (such as “iso-8859-2”, “koi8-r” or “iso-2022-jp”) either instead of or after “iso-8859-1”.</dd> 
 
<dd>In case the text cannot be converted into one of these exactly, mutt uses $charset as a fallback.   </dd></dl>
<dl> 
<dt><b>send_multipart_alternative</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>If <i>set</i>, Mutt will generate a multipart/alternative container and an alternative part using the filter script specified in $send_multipart_alternative_filter. See the section “MIME Multipart/Alternative” (alternative-order).</dd> 
 
<dd>Note that enabling multipart/alternative is not compatible with inline PGP encryption. Mutt will prompt to use PGP/MIME in that case.   </dd></dl>
<dl> 
<dt><b>send_multipart_alternative_filter</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This specifies a filter script, which will convert the main (composed) message of the email to an alternative format. The message will be piped to the filter's stdin. The expected output of the filter is the generated mime type, e.g. text/html, followed by a blank line, and then the converted content. See the section “MIME Multipart/Alternative” (alternative-order).   </dd></dl>
<dl> 
<dt><b>sendmail</b></dt> 
<dd> <pre>Type: path
Default: “/usr/bin/sendmail -oem -oi”</pre> </dd>
<dd>Specifies the program and arguments used to deliver mail sent by Mutt. Mutt expects that the specified program interprets additional arguments as recipient addresses. Mutt appends all recipients after adding a <b>--</b> delimiter (if not already present). Additional flags, such as for $use_8bitmime, $use_envelope_from, $dsn_notify, or $dsn_return will be added before the delimiter.</dd> 
 
<dd><b>Note:</b> This command is invoked differently from most other commands in Mutt. It is tokenized by space, and invoked directly via <b><a href="/docs/linux/man/3-execvp/">execvp</a>(3)</b> with an array of arguments - so commands or arguments with spaces in them are not supported. The shell is not used to run the command, so shell quoting is also not supported.</dd> 
 
<dd><b>See also:</b> $write_bcc.   </dd></dl>
<dl> 
<dt><b>sendmail_wait</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Specifies the number of seconds to wait for the $sendmail process to finish before giving up and putting delivery in the background.</dd> 
 
<dd>Mutt interprets the value of this variable as follows:</dd></dl> <dl> 
<dt>&gt;0</dt> 
<dd>number of seconds to wait for sendmail to finish before continuing</dd> 
<dt>0</dt> 
<dd>wait forever for sendmail to finish</dd> 
<dt>&lt;0</dt> 
<dd>always put sendmail in the background without waiting</dd>
<dd>Note that if you specify a value other than 0, the output of the child process will be put in a temporary file. If there is some error, you will be informed as to where to find the output.   </dd></dl>
<dl> 
<dt><b>shell</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>Command to use when spawning a subshell. By default, the user's login shell from <b>/etc/passwd</b> is used.   </dd></dl>
<dl> 
<dt><b>sidebar_delim_chars</b></dt> 
<dd> <pre>Type: string
Default: “/.”</pre> </dd>
<dd>This contains the list of characters which you would like to treat as folder separators for displaying paths in the sidebar.</dd> 
 
<dd>Local mail is often arranged in directories: `dir1/dir2/mailbox'.  </dd> 
 
<dd> <pre>set sidebar_delim_chars='/'
    </pre> </dd> 
 
<dd>IMAP mailboxes are often named: `folder1.folder2.mailbox'.  </dd> 
 
<dd> <pre>set sidebar_delim_chars='.'
    </pre> </dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_folder_indent, $sidebar_indent_string.   </dd></dl>
<dl> 
<dt><b>sidebar_divider_char</b></dt> 
<dd> <pre>Type: string
Default: “|”</pre> </dd>
<dd>This specifies the characters to be drawn between the sidebar (when visible) and the other Mutt panels. ASCII and Unicode line-drawing characters are supported.   </dd></dl>
<dl> 
<dt><b>sidebar_folder_indent</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Set this to indent mailboxes in the sidebar.</dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_indent_string, $sidebar_delim_chars.   </dd></dl>
<dl> 
<dt><b>sidebar_format</b></dt> 
<dd> <pre>Type: string
Default: “%B%*  %n”</pre> </dd>
<dd>This variable allows you to customize the sidebar display. This string is similar to $index_format, but has its own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%B</dt> 
<dd>Name of the mailbox</dd> 
<dt>%S</dt> 
<dd>* Size of mailbox (total number of messages)</dd> 
<dt>%N</dt> 
<dd>* Number of unread messages in the mailbox</dd> 
<dt>%n</dt> 
<dd>N if mailbox has new mail, blank otherwise</dd> 
<dt>%F</dt> 
<dd>* Number of Flagged messages in the mailbox</dd> 
<dt>%!</dt> 
<dd>“!” : one flagged message; “!!” : two flagged messages; “n!” : n flagged messages (for n &gt; 2). Otherwise prints nothing.</dd> 
<dt>%d</dt> 
<dd>* @ Number of deleted messages</dd> 
<dt>%L</dt> 
<dd>* @ Number of messages after limiting</dd> 
<dt>%t</dt> 
<dd>* @ Number of tagged messages</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>* = Can be optionally printed if nonzero @ = Only applicable to the current folder</dd> 
 
<dd>In order to use %S, %N, %F, and %!, $mail_check_stats must be <i>set</i>. When thus set, a suggested value for this option is ”%B%?F? [%F]?%* %?N?%N/?%S”.   </dd></dl>
<dl> 
<dt><b>sidebar_indent_string</b></dt> 
<dd> <pre>Type: string
Default: “  ”</pre> </dd>
<dd>This specifies the string that is used to indent mailboxes in the sidebar. It defaults to two spaces.</dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_folder_indent, $sidebar_delim_chars.   </dd></dl>
<dl> 
<dt><b>sidebar_new_mail_only</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the sidebar will only display mailboxes containing new, or flagged, mail.</dd> 
 
<dd><b>See also:</b> sidebar_whitelist.   </dd></dl>
<dl> 
<dt><b>sidebar_next_new_wrap</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the <b>&lt;sidebar-next-new&gt;</b> command will not stop and the end of the list of mailboxes, but wrap around to the beginning. The <b>&lt;sidebar-prev-new&gt;</b> command is similarly affected, wrapping around to the end of the list.   </dd></dl>
<dl> 
<dt><b>sidebar_relative_shortpath_indent</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, this option changes how $sidebar_short_path and $sidebar_folder_indent perform shortening and indentation: both will look at the previous sidebar entries and shorten/indent relative to the most recent parent.</dd> 
 
<dd>An example of this option set/unset for mailboxes listed in this order, with $sidebar_short_path=yes, $sidebar_folder_indent=yes, and $sidebar_indent_string=”→”:</dd></dl> <dl> 
<dt><b>mailbox</b></dt> 
<dd><b>set</b> <b>unset</b></dd> 
<dt><b>=a.b</b></dt> 
<dd><b>=a.b</b> <b>→b</b></dd> 
<dt><b>=a.b.c.d</b></dt> 
<dd><b>→c.d</b> <b>→→→d</b></dd> 
<dt><b>=a.b.e</b></dt> 
<dd><b>→e</b> <b>→→e</b></dd>
<dd>The second line illustrates most clearly. With this option set, <b>=a.b.c.d</b> is shortened relative to <b>=a.b</b>, becoming <b>c.d</b>; it is also indented one place relative to <b>=a.b</b>. With this option unset <b>=a.b.c.d</b> is always shortened to the last part of the mailbox, <b>d</b> and is indented three places, with respect to $folder (represented by '=').</dd> 
 
<dd>When set, the third line will also be indented and shortened relative to the first line.   </dd></dl>
<dl> 
<dt><b>sidebar_short_path</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>By default the sidebar will show the mailbox's path, relative to the $folder variable. Setting <b>sidebar_shortpath=yes</b> will shorten the names relative to the previous name. Here's an example:</dd></dl> <dl> 
<dt><b>shortpath=no</b></dt> 
<dd><b>shortpath=yes</b> <b>shortpath=yes, folderindent=yes, indentstr=”..”</b></dd> 
<dt><b>fruit</b></dt> 
<dd><b>fruit</b> <b>fruit</b></dd> 
<dt><b>fruit.apple</b></dt> 
<dd><b>apple</b> <b>..apple</b></dd> 
<dt><b>fruit.banana</b></dt> 
<dd><b>banana</b> <b>..banana</b></dd> 
<dt><b>fruit.cherry</b></dt> 
<dd><b>cherry</b> <b>..cherry</b></dd>
<dd><b>See also:</b> $sidebar_delim_chars, $sidebar_folder_indent, $sidebar_indent_string.   </dd></dl>
<dl> 
<dt><b>sidebar_sort_method</b></dt> 
<dd> <pre>Type: sort order
Default: unsorted</pre> </dd>
<dd>Specifies how to sort mailbox entries in the sidebar. By default, the entries are sorted alphabetically. Valid values:</dd></dl> <dl> 
<dt>‐ alpha (alphabetically)</dt> 
 
<dt>‐ count (all message count)</dt> 
 
<dt>‐ flagged (flagged message count)</dt> 
 
<dt>‐ name (alphabetically)</dt> 
 
<dt>‐ new (unread message count)</dt> 
 
<dt>‐ path (alphabetically)</dt> 
 
<dt>‐ unread (unread message count)</dt> 
 
<dt>‐ unsorted</dt> 

<dd>You may optionally use the “reverse-” prefix to specify reverse sorting order (example: “<b>set sidebar_sort_method=reverse-alpha</b>”).   </dd></dl>
<dl> 
<dt><b>sidebar_use_mailbox_shortcuts</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, sidebar mailboxes will be displayed with mailbox shortcut prefixes ”=” or ”~”.</dd> 
 
<dd>When unset, the sidebar will trim off a matching $folder prefix but otherwise not use mailbox shortcuts.   </dd></dl>
<dl> 
<dt><b>sidebar_visible</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This specifies whether or not to show sidebar. The sidebar shows a list of all your mailboxes.</dd> 
 
<dd><b>See also:</b> $sidebar_format, $sidebar_width   </dd></dl>
<dl> 
<dt><b>sidebar_width</b></dt> 
<dd> <pre>Type: number
Default: 30</pre> </dd>
<dd>This controls the width of the sidebar. It is measured in screen columns. For example: sidebar_width=20 could display 20 ASCII characters, or 10 Chinese characters.   </dd></dl>
<dl> 
<dt><b>sig_dashes</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, a line containing “-- ” (note the trailing space) will be inserted before your $signature. It is <b>strongly</b> recommended that you not <i>unset</i> this variable unless your signature contains just your name. The reason for this is because many software packages use “-- \n” to detect your signature. For example, Mutt has the ability to highlight the signature in a different color in the built-in pager.   </dd></dl>
<dl> 
<dt><b>sig_on_top</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, the signature will be included before any quoted or forwarded text. It is <b>strongly</b> recommended that you do not set this variable unless you really know what you are doing, and are prepared to take some heat from netiquette guardians.   </dd></dl>
<dl> 
<dt><b>signature</b></dt> 
<dd> <pre>Type: path
Default: “~/.signature”</pre> </dd>
<dd>Specifies the filename of your signature, which is appended to all outgoing messages. If the filename ends with a pipe (“|”), it is assumed that filename is a shell command and input should be read from its standard output.   </dd></dl>
<dl> 
<dt><b>simple_search</b></dt> 
<dd> <pre>Type: string
Default: “~f %s | ~s %s”</pre> </dd>
<dd>Specifies how Mutt should expand a simple search into a real search pattern. A simple search is one that does not contain any of the “~” pattern modifiers. See “patterns” for more information on search patterns.</dd> 
 
<dd>For example, if you simply type “joe” at a search or limit prompt, Mutt will automatically expand it to the value specified by this variable by replacing “%s” with the supplied string. For the default value, “joe” would be expanded to: “~f joe | ~s joe”.   </dd></dl>
<dl> 
<dt><b>size_show_bytes</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, message sizes will display bytes for values less than 1 kilobyte. See formatstrings-size.   </dd></dl>
<dl> 
<dt><b>size_show_fractions</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, message sizes will be displayed with a single decimal value for sizes from 0 to 10 kilobytes and 1 to 10 megabytes. See formatstrings-size.   </dd></dl>
<dl> 
<dt><b>size_show_mb</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, message sizes will display megabytes for values greater than or equal to 1 megabyte. See formatstrings-size.   </dd></dl>
<dl> 
<dt><b>size_units_on_left</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, message sizes units will be displayed to the left of the number. See formatstrings-size.   </dd></dl>
<dl> 
<dt><b>sleep_time</b></dt> 
<dd> <pre>Type: number
Default: 1</pre> </dd>
<dd>Specifies time, in seconds, to pause while displaying certain informational messages, while moving from folder to folder and after expunging messages from the current folder. The default is to pause one second, so a value of zero for this option suppresses the pause.   </dd></dl>
<dl> 
<dt><b>smart_wrap</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the display of lines longer than the screen width in the internal pager. If <i>set</i>, long lines are wrapped at a word boundary. If <i>unset</i>, lines are simply wrapped at the screen edge. Also see the $markers variable.   </dd></dl>
<dl> 
<dt><b>smileys</b></dt> 
<dd> <pre>Type: regular expression
Default: “(&gt;From )|(:[-^]?[][)(&gt;&lt;}{|/DP])”</pre> </dd>
<dd>The <i>pager</i> uses this variable to catch some common false positives of $quote_regexp, most notably smileys and not consider a line quoted text if it also matches $smileys. This mostly happens at the beginning of a line.   </dd></dl>
<dl> 
<dt><b>smime_ask_cert_label</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This flag controls whether you want to be asked to enter a label for a certificate about to be added to the database or not. It is <i>set</i> by default. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_ca_location</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable contains the name of either a directory, or a file which contains trusted certificates for use with OpenSSL. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_certificates</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>Since for S/MIME there is no pubring/secring as with PGP, mutt has to handle storage and retrieval of keys by itself. This is very basic right now, and keys and certificates are stored in two different directories, both named as the hash-value retrieved from OpenSSL. There is an index file which contains mailbox-address keyid pairs, and which can be manually edited. This option points to the location of the certificates. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_decrypt_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This format string specifies a command which is used to decrypt <b>application/pkcs7-mime</b> attachments.</dd> 
 
<dd>The OpenSSL command formats have their own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences similar to PGP's:</dd></dl> <dl> 
<dt>%f</dt> 
<dd>Expands to the name of a file containing a message.</dd> 
<dt>%s</dt> 
<dd>Expands to the name of a file containing the signature part <br/> of a <b>multipart/signed</b> attachment when verifying it.</dd> 
<dt>%k</dt> 
<dd>The key-pair specified with $smime_default_key</dd> 
<dt>%c</dt> 
<dd>One or more certificate IDs.</dd> 
<dt>%a</dt> 
<dd>The algorithm used for encryption.</dd> 
<dt>%d</dt> 
<dd>The message digest algorithm specified with $smime_sign_digest_alg.</dd> 
<dt>%C</dt> 
<dd>CA location: Depending on whether $smime_ca_location <br/> points to a directory or file, this expands to <br/> “-CApath $smime_ca_location” or “-CAfile $smime_ca_location”.</dd>
<dd>For examples on how to configure these formats, see the <b>smime.rc</b> in the <b>samples/</b> subdirectory which has been installed on your system alongside the documentation. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_decrypt_use_default_key</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (default) this tells mutt to use the default key for decryption. Otherwise, if managing multiple certificate-key-pairs, mutt will try to use the mailbox-address to determine the key to use. It will ask you to supply a key, if it can't find one. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_default_key</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is the default key-pair to use for S/MIME operations, and must be set to the keyid (the hash-value that OpenSSL generates) to work properly.</dd> 
 
<dd>It will be used for encryption (see $postpone_encrypt and $smime_self_encrypt). If GPGME is enabled, this is the key id displayed by gpgsm.</dd> 
 
<dd>It will be used for decryption unless $smime_decrypt_use_default_key is <i>unset</i>.</dd> 
 
<dd>It will also be used for signing unless $smime_sign_as is set.</dd> 
 
<dd>The (now deprecated) <i>smime_self_encrypt_as</i> is an alias for this variable, and should no longer be used. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_encrypt_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to create encrypted S/MIME messages.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_encrypt_with</b></dt> 
<dd> <pre>Type: string
Default: “aes256”</pre> </dd>
<dd>This sets the algorithm that should be used for encryption. Valid choices are “aes128”, “aes192”, “aes256”, “des”, “des3”, “rc2-40”, “rc2-64”, “rc2-128”. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_cert_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to extract X509 certificates from a PKCS7 structure.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_cert_email_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to extract the mail address(es) used for storing X509 certificates, and for verification purposes (to check whether the certificate was issued for the sender's mailbox).</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_signer_cert_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to extract only the signers X509 certificate from a S/MIME signature, so that the certificate's owner may get compared to the email's “From:” field.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_import_cert_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to import a certificate via smime_keys.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_is_default</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>The default behavior of mutt is to use PGP on all auto-sign/encryption operations. To override and to use OpenSSL instead this must be <i>set</i>. However, this has no effect while replying, since mutt will automatically select the same application that was used to sign/encrypt the original message. (Note that this variable can be overridden by unsetting $crypt_autosmime.) (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_keys</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>Since for S/MIME there is no pubring/secring as with PGP, mutt has to handle storage and retrieval of keys/certs by itself. This is very basic right now, and stores keys and certificates in two different directories, both named as the hash-value retrieved from OpenSSL. There is an index file which contains mailbox-address keyid pair, and which can be manually edited. This option points to the location of the private keys. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_pkcs7_default_smime_type</b></dt> 
<dd> <pre>Type: string
Default: “signed”</pre> </dd>
<dd>The application/pkcs7-mime “.p7m” type can contain EnvelopedData (encrypted) or SignedData. Senders should add a “smime-type” parameter to the content type, to help receiving MUAs correctly handle the data. Unfortunately, some clients (e.g. Outlook) don't add this parameter.</dd> 
 
<dd>This option is used to determine which type to assume when the “smime-type” parameter is missing for “.p7m” file types.</dd> 
 
<dd>Accepted values are “enveloped” and “signed”.   </dd></dl>
<dl> 
<dt><b>smime_pk7out_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to extract PKCS7 structures of S/MIME signatures, in order to extract the public X509 certificate(s).</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_self_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, S/MIME encrypted messages will also be encrypted using the certificate in $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_as</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>If you have a separate key to use for signing, you should set this to the signing key. Most people will only need to set $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to created S/MIME signatures of type <b>multipart/signed</b>, which can be read by all mail clients.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. NOTE: %c and %k will default to $smime_sign_as if set, otherwise $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_digest_alg</b></dt> 
<dd> <pre>Type: string
Default: “sha256”</pre> </dd>
<dd>This sets the algorithm that should be used for the signature message digest. Valid choices are “md5”, “sha1”, “sha224”, “sha256”, “sha384”, “sha512”. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_opaque_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to created S/MIME signatures of type <b>application/pkcs7-signature</b>, which can only be handled by mail clients supporting the S/MIME extension.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_timeout</b></dt> 
<dd> <pre>Type: number (long)
Default: 300</pre> </dd>
<dd>The number of seconds after which a cached passphrase will expire if not used. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_verify_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to verify S/MIME signatures of type <b>multipart/signed</b>.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_verify_opaque_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This command is used to verify S/MIME signatures of type <b>application/pkcs7-mime</b>.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smtp_authenticators</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>This is a colon-delimited list of authentication methods mutt may attempt to use to log in to an SMTP server, in the order mutt should try them. Authentication methods are any SASL mechanism, e.g. “digest-md5”, “gssapi” or “cram-md5”. This option is case-insensitive. If it is “unset” (the default) mutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set smtp_authenticators=”digest-md5:cram-md5”
    </pre>   </dd></dl>
<dl> 
<dt><b>smtp_oauth_refresh_command</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your SMTP server. This command will be run on every connection attempt that uses the OAUTHBEARER authentication mechanism. See “oauth” for details.   </dd></dl>
<dl> 
<dt><b>smtp_pass</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Specifies the password for your SMTP account. If <i>unset</i>, Mutt will prompt you for your password when you first send mail via SMTP. See $smtp_url to configure mutt to send mail via SMTP.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your muttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>smtp_url</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Defines the SMTP smarthost where sent messages should relayed for delivery. This should take the form of an SMTP URL, e.g.:  </dd> 
 
<dd> <pre>smtp[s]://[user[:pass]@]host[:port]
    </pre> </dd> 
 
<dd>where “[...]” denotes an optional part. Setting this variable overrides the value of the $sendmail variable.</dd> 
 
<dd>Also see $write_bcc.   </dd></dl>
<dl> 
<dt><b>socket_receive_timeout</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Causes Mutt to timeout any socket read operation (e.g. SSL_read) after this many seconds. A zero (default) or negative value causes Mutt to wait indefinitely for the read to complete.   </dd></dl>
<dl> 
<dt><b>socket_send_timeout</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Causes Mutt to timeout any socket write operation (e.g. SSL_write) after this many seconds. A zero (default) or negative value causes Mutt to wait indefinitely for the write to complete.   </dd></dl>
<dl> 
<dt><b>sort</b></dt> 
<dd> <pre>Type: sort order
Default: date</pre> </dd>
<dd>Specifies how to sort messages in the “index” menu. Valid values are:</dd></dl> <dl> 
<dt>‐ date or date-sent</dt> 
 
<dt>‐ date-received</dt> 
 
<dt>‐ from</dt> 
 
<dt>‐ mailbox-order (unsorted)</dt> 
 
<dt>‐ score</dt> 
 
<dt>‐ size</dt> 
 
<dt>‐ spam</dt> 
 
<dt>‐ subject</dt> 
 
<dt>‐ threads</dt> 
 
<dt>‐ to</dt> 

<dd>You may optionally use the “reverse-” prefix to specify reverse sorting order (example: “<b>set sort=reverse-date-sent</b>”).</dd> 
 
<dd>For values except “threads”, this provides the primary sort method. When two message sort values are equal, $sort_aux will be used for a secondary sort.</dd> 
 
<dd>When set to “threads”, Mutt threads messages in the index. It uses the variable $sort_thread_groups to sort between threads (at the top/root level), and $sort_aux to sort sub-threads and children.   </dd></dl>
<dl> 
<dt><b>sort_alias</b></dt> 
<dd> <pre>Type: sort order
Default: alias</pre> </dd>
<dd>Specifies how the entries in the “alias” menu are sorted. The following are legal values:</dd></dl> <dl> 
<dt>‐ address (sort alphabetically by email address)</dt> 
 
<dt>‐ alias (sort alphabetically by alias name)</dt> 
 
<dt>‐ unsorted (leave in order specified in .muttrc)</dt> 

</dl> 
<dl> 
<dt><b>sort_aux</b></dt> 
<dd> <pre>Type: sort order
Default: date</pre> </dd>
<dd>For non-threaded mode, this provides a secondary sort for messages in the “index” menu, used when the $sort value is equal for two messages.</dd> 
 
<dd>When sorting by threads, this variable controls how the branches of the thread trees are sorted. This can be set to any value that $sort can, except “threads” (in that case, mutt will just use “date-sent”). You can also specify the “last-” prefix in addition to the “reverse-” prefix, but “last-” must come after “reverse-”. The “last-” prefix causes messages to be sorted against its siblings by which has the last descendant, using the rest of $sort_aux as an ordering. For instance,  </dd> 
 
<dd> <pre>set sort_aux=last-date-received
    </pre> </dd> 
 
<dd>would mean that if a new message is received in a sub-thread, that sub-thread becomes the last one displayed.</dd> 
 
<dd>Note: For reversed-threads $sort order, $sort_aux is reversed again (which is not the right thing to do, but kept to not break any existing configuration setting).   </dd></dl>
<dl> 
<dt><b>sort_browser</b></dt> 
<dd> <pre>Type: sort order
Default: alpha</pre> </dd>
<dd>Specifies how to sort entries in the file browser. By default, the entries are sorted alphabetically. Valid values:</dd></dl> <dl> 
<dt>‐ alpha (alphabetically)</dt> 
 
<dt>‐ count</dt> 
 
<dt>‐ date</dt> 
 
<dt>‐ size</dt> 
 
<dt>‐ unread</dt> 
 
<dt>‐ unsorted</dt> 

<dd>You may optionally use the “reverse-” prefix to specify reverse sorting order (example: “<b>set sort_browser=reverse-date</b>”).   </dd></dl>
<dl> 
<dt><b>sort_browser_mailboxes</b></dt> 
<dd> <pre>Type: sort order
Default: unsorted</pre> </dd>
<dd>Specifies how to sort entries in the mailbox browser. By default, the entries are unsorted, displayed in the same order as listed in the “mailboxes” command. Valid values:</dd></dl> <dl> 
<dt>‐ alpha (alphabetically)</dt> 
 
<dt>‐ count</dt> 
 
<dt>‐ date</dt> 
 
<dt>‐ size</dt> 
 
<dt>‐ unread</dt> 
 
<dt>‐ unsorted</dt> 

<dd>You may optionally use the “reverse-” prefix to specify reverse sorting order (example: “<b>set sort_browser_mailboxes=reverse-alpha</b>”).   </dd></dl>
<dl> 
<dt><b>sort_re</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable is only useful when sorting by threads with $strict_threads <i>unset</i>. In that case, it changes the heuristic mutt uses to thread messages by subject. With $sort_re <i>set</i>, mutt will only attach a message as the child of another message by subject if the subject of the child message starts with a substring matching the setting of $reply_regexp. With $sort_re <i>unset</i>, mutt will attach the message whether or not this is the case, as long as the non-$reply_regexp parts of both messages are identical.   </dd></dl>
<dl> 
<dt><b>sort_thread_groups</b></dt> 
<dd> <pre>Type: sort order
Default: aux</pre> </dd>
<dd>When sorting by threads, this variable controls how threads are sorted in relation to other threads (at the top/root level). This can be set to any value that $sort can, except “threads”. You can also specify the “last-” prefix in addition to the “reverse-” prefix, but “last-” must come after “reverse-”. The “last-” prefix causes messages to be sorted against its siblings by which has the last descendant, using the rest of $sort_thread_groups as an ordering.</dd> 
 
<dd>For backward compatibility, the default value is “aux”, which means to use $sort_aux for top-level thread sorting too. The value “aux” does not respect “last-” or “reverse-” prefixes, it simply delegates sorting directly to $sort_aux.</dd> 
 
<dd>Note: For reversed-threads $sort order, $sort_thread_groups is reversed again (which is not the right thing to do, but kept to not break any existing configuration setting).   </dd></dl>
<dl> 
<dt><b>spam_separator</b></dt> 
<dd> <pre>Type: string
Default: “,”</pre> </dd>
<dd>This variable controls what happens when multiple spam headers are matched: if <i>unset</i>, each successive header will overwrite any previous matches value for the spam label. If <i>set</i>, each successive match will append to the previous, using this variable's value as a separator.   </dd></dl>
<dl> 
<dt><b>spoolfile</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>If your default mailbox or spool file is in a non-default place where Mutt cannot find it, you can specify its location with this variable. Mutt will initially set this variable to the value of the environment variable <b>$MAIL</b> or <b>$MAILDIR</b> if either is defined.</dd> 
 
<dd>Note: Despite the name, this can refer to a local or remote mailbox, e.g., ”+INBOX”.   </dd></dl>
<dl> 
<dt><b>ssl_ca_certificates_file</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable specifies a file containing trusted CA certificates. Any server certificate that is signed with one of these CA certificates is also automatically accepted. (GnuTLS only)</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set ssl_ca_certificates_file=/etc/ssl/certs/ca-certificates.crt
    </pre>   </dd></dl>
<dl> 
<dt><b>ssl_client_cert</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>The file containing a client certificate and its associated private key.   </dd></dl>
<dl> 
<dt><b>ssl_force_tls</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this variable is <i>set</i>, Mutt will require that all connections to remote servers be encrypted. Furthermore it will attempt to negotiate TLS even if the server does not advertise the capability, since it would otherwise have to abort the connection anyway. This option supersedes $ssl_starttls.   </dd></dl>
<dl> 
<dt><b>ssl_min_dh_prime_bits</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable specifies the minimum acceptable prime size (in bits) for use in any Diffie-Hellman key exchange. A value of 0 will use the default from the GNUTLS library. (GnuTLS only)   </dd></dl>
<dl> 
<dt><b>ssl_starttls</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), mutt will attempt to use <b>STARTTLS</b> on servers advertising the capability. When <i>unset</i>, mutt will not attempt to use <b>STARTTLS</b> regardless of the server's capabilities.</dd> 
 
<dd><b>Note</b> that <b>STARTTLS</b> is subject to many kinds of attacks, including the ability of a machine-in-the-middle to suppress the advertising of support. Setting $ssl_force_tls is recommended if you rely on <b>STARTTLS</b>.   </dd></dl>
<dl> 
<dt><b>ssl_use_sslv2</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i> , Mutt will use SSLv2 when communicating with servers that request it. <b>N.B. As of 2011, SSLv2 is considered insecure, and using</b> <b>is inadvisable. See https://tools.ietf.org/html/rfc6176 .</b> (OpenSSL only)   </dd></dl>
<dl> 
<dt><b>ssl_use_sslv3</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i> , Mutt will use SSLv3 when communicating with servers that request it. <b>N.B. As of 2015, SSLv3 is considered insecure, and using</b> <b>it is inadvisable. See https://tools.ietf.org/html/rfc7525 .</b>   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i> , Mutt will use TLSv1.0 when communicating with servers that request it. <b>N.B. As of 2015, TLSv1.0 is considered insecure, and using</b> <b>it is inadvisable. See https://tools.ietf.org/html/rfc7525 .</b>   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1_1</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i> , Mutt will use TLSv1.1 when communicating with servers that request it. <b>N.B. As of 2015, TLSv1.1 is considered insecure, and using</b> <b>it is inadvisable. See https://tools.ietf.org/html/rfc7525 .</b>   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1_2</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> , Mutt will use TLSv1.2 when communicating with servers that request it.   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1_3</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> , Mutt will use TLSv1.3 when communicating with servers that request it.   </dd></dl>
<dl> 
<dt><b>ssl_usesystemcerts</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If set to <i>yes</i>, mutt will use CA certificates in the system-wide certificate store when checking if a server certificate is signed by a trusted CA. (OpenSSL only)   </dd></dl>
<dl> 
<dt><b>ssl_verify_dates</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), mutt will not automatically accept a server certificate that is either not yet valid or already expired. You should only unset this for particular known hosts, using the <b>&lt;account-hook&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>ssl_verify_host</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), mutt will not automatically accept a server certificate whose host name does not match the host used in your folder URL. You should only unset this for particular known hosts, using the <b>&lt;account-hook&gt;</b> function.   </dd></dl>
<dl> 
<dt><b>ssl_verify_host_override</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Defines an alternate host name to verify the server certificate against. This should not be set unless you are sure what you are doing, but it might be useful for connection to a .onion host without a properly configured host name in the certificate. See $ssl_verify_host.   </dd></dl>
<dl> 
<dt><b>ssl_verify_partial_chains</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option should not be changed from the default unless you understand what you are doing.</dd> 
 
<dd>Setting this variable to <i>yes</i> will permit verifying partial certification chains, i. e. a certificate chain where not the root, but an intermediate certificate CA, or the host certificate, are marked trusted (in $certificate_file), without marking the root signing CA as trusted.</dd> 
 
<dd>(OpenSSL 1.0.2b and newer only).   </dd></dl>
<dl> 
<dt><b>ssl_ciphers</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Contains a colon-separated list of ciphers to use when using SSL. For OpenSSL, see ciphers(1) for the syntax of the string.</dd> 
 
<dd>For GnuTLS, this option will be used in place of ”NORMAL” at the start of the priority string. See <a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a>(3) for the syntax and more details. (Note: GnuTLS version 2.1.7 or higher is required.)   </dd></dl>
<dl> 
<dt><b>status_chars</b></dt> 
<dd> <pre>Type: string
Default: “-*%A”</pre> </dd>
<dd>Controls the characters used by the “%r” indicator in $status_format. The first character is used when the mailbox is unchanged. The second is used when the mailbox has been changed, and it needs to be resynchronized. The third is used if the mailbox is in read-only mode, or if the mailbox will not be written when exiting that mailbox (You can toggle whether to write changes to a mailbox with the <b>&lt;toggle-write&gt;</b> operation, bound by default to “%”). The fourth is used to indicate that the current folder has been opened in attach- message mode (Certain operations like composing a new mail, replying, forwarding, etc. are not permitted in this mode).   </dd></dl>
<dl> 
<dt><b>status_format</b></dt> 
<dd> <pre>Type: string (localized)
Default: “-%r-Mutt: %f [Msgs:%?M?%M/?%m%?n? New:%n?%?o? Old:%o?%?d? Del:%d?%?F? Flag:%F?%?t? Tag:%t?%?p? Post:%p?%?b? Inc:%b?%?B? Back:%B?%?l? %l?]---(%s/%?T?%T/?%S)-%&gt;-(%P)---”</pre> </dd>
<dd>Controls the format of the status line displayed in the “index” menu. This string is similar to $index_format, but has its own set of <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequences:</dd></dl> <dl> 
<dt>%b</dt> 
<dd>number of mailboxes with new mail *</dd> 
<dt>%B</dt> 
<dd>number of backgrounded editing sessions *</dd> 
<dt>%d</dt> 
<dd>number of deleted messages *</dd> 
<dt>%f</dt> 
<dd>the full pathname of the current mailbox</dd> 
<dt>%F</dt> 
<dd>number of flagged messages *</dd> 
<dt>%h</dt> 
<dd>local hostname</dd> 
<dt>%l</dt> 
<dd>size (in bytes) of the current mailbox (see formatstrings-size) *</dd> 
<dt>%L</dt> 
<dd>size (in bytes) of the messages shown (i.e., which match the current limit) (see formatstrings-size) *</dd> 
<dt>%m</dt> 
<dd>the number of messages in the mailbox *</dd> 
<dt>%M</dt> 
<dd>the number of messages shown (i.e., which match the current limit) *</dd> 
<dt>%n</dt> 
<dd>number of new messages in the mailbox *</dd> 
<dt>%o</dt> 
<dd>number of old unread messages *</dd> 
<dt>%p</dt> 
<dd>number of postponed messages *</dd> 
<dt>%P</dt> 
<dd>percentage of the way through the index</dd> 
<dt>%r</dt> 
<dd>modified/read-only/won't-write/attach-message indicator, according to $status_chars</dd> 
<dt>%R</dt> 
<dd>number of read messages *</dd> 
<dt>%s</dt> 
<dd>current sorting mode ($sort)</dd> 
<dt>%S</dt> 
<dd>current aux sorting method ($sort_aux)</dd> 
<dt>%t</dt> 
<dd>number of tagged messages *</dd> 
<dt>%T</dt> 
<dd>current thread group sorting method ($sort_thread_groups) *</dd> 
<dt>%u</dt> 
<dd>number of unread messages *</dd> 
<dt>%v</dt> 
<dd>Mutt version string</dd> 
<dt>%V</dt> 
<dd>currently active limit pattern, if any *</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with “X”</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with “X”</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character “X” as pad</dd>
<dd>For an explanation of “soft-fill”, see the $index_format documentation.</dd> 
 
<dd>* = can be optionally printed if nonzero</dd> 
 
<dd>Some of the above sequences can be used to optionally print a string if their value is nonzero. For example, you may only want to see the number of flagged messages if such messages exist, since zero is not particularly meaningful. To optionally print a string based upon one of the above sequences, the following construct is used:</dd> 
 
<dd><b>%?&lt;sequence_char&gt;?&lt;optional_string&gt;?</b></dd> 
 
<dd>where <i>sequence_char</i> is a character from the table above, and <i>optional_string</i> is the string you would like printed if <i>sequence_char</i> is nonzero. <i>optional_string</i> <b>may</b> contain other sequences as well as normal text, but you may <b>not</b> nest optional strings.</dd> 
 
<dd>Here is an example illustrating how to optionally print the number of new messages in a mailbox:</dd> 
 
<dd><b>%?n?%n new messages.?</b></dd> 
 
<dd>You can also switch between two strings using the following construct:</dd> 
 
<dd><b>%?&lt;sequence_char&gt;?&lt;if_string&gt;&amp;&lt;else_string&gt;?</b></dd> 
 
<dd>If the value of <i>sequence_char</i> is non-zero, <i>if_string</i> will be expanded, otherwise <i>else_string</i> will be expanded.</dd> 
 
<dd>You can force the result of any <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-like sequence to be lowercase by prefixing the sequence character with an underscore (“_”) sign. For example, if you want to display the local hostname in lowercase, you would use: “<b>%_h</b>”.</dd> 
 
<dd>If you prefix the sequence character with a colon (“:”) character, mutt will replace any dots in the expansion by underscores. This might be helpful with IMAP folders that don't like dots in folder names.   </dd></dl>
<dl> 
<dt><b>status_on_top</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable causes the “status bar” to be displayed on the first line of the screen rather than near the bottom. If $help is <i>set</i>, too it'll be placed at the bottom.   </dd></dl>
<dl> 
<dt><b>strict_threads</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, threading will only make use of the “In-Reply-To” and “References:” fields when you $sort by message threads. By default, messages with the same subject are grouped together in “pseudo threads.”. This may not always be desirable, such as in a personal mailbox where you might have several unrelated messages with the subjects like “hi” which will get grouped together. See also $sort_re for a less drastic way of controlling this behavior.   </dd></dl>
<dl> 
<dt><b>suspend</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, mutt won't stop when the user presses the terminal's <i>susp</i> key, usually “^Z”. This is useful if you run mutt inside an xterm using a command like “<b>xterm -e mutt</b>”.   </dd></dl>
<dl> 
<dt><b>text_flowed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will generate “format=flowed” bodies with a content type of “<b>text/plain; format=flowed</b>”. This format is easier to handle for some mailing software, and generally just looks like ordinary text. To actually make use of this format's features, you'll need support in your editor.</dd> 
 
<dd>The option only controls newly composed messages. Postponed messages, resent messages, and draft messages (via -H on the command line) will use the content-type of the source message.</dd> 
 
<dd>Note that $indent_string is ignored when this option is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>thorough_search</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Affects the <b>~b</b>, <b>~B</b>, and <b>~h</b> search operations described in section “patterns”. If <i>set</i>, the headers and body/attachments of messages to be searched are decoded before searching. If <i>unset</i>, messages are searched as they appear in the folder.</dd> 
 
<dd>Users searching attachments or for non-ASCII characters should <i>set</i> this value because decoding also includes MIME parsing/decoding and possible character set conversions. Otherwise mutt will attempt to match against the raw message received (for example quoted-printable encoded or with encoded headers) which may lead to incorrect search results.   </dd></dl>
<dl> 
<dt><b>thread_received</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt uses the date received rather than the date sent to thread messages by subject.   </dd></dl>
<dl> 
<dt><b>tilde</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the internal-pager will pad blank lines to the bottom of the screen with a tilde (“~”).   </dd></dl>
<dl> 
<dt><b>time_inc</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Along with $read_inc, $write_inc, and $net_inc, this variable controls the frequency with which progress updates are displayed. It suppresses updates less than $time_inc milliseconds apart. This can improve throughput on systems with slow terminals, or when running mutt on a remote system.</dd> 
 
<dd>Also see the “tuning” section of the manual for performance considerations.   </dd></dl>
<dl> 
<dt><b>timeout</b></dt> 
<dd> <pre>Type: number
Default: 600</pre> </dd>
<dd>When Mutt is waiting for user input either idling in menus or in an interactive prompt, Mutt would block until input is present. Depending on the context, this would prevent certain operations from working, like checking for new mail or keeping an IMAP connection alive.</dd> 
 
<dd>This variable controls how many seconds Mutt will at most wait until it aborts waiting for input, performs these operations and continues to wait for input.</dd> 
 
<dd>A value of zero or less will cause Mutt to never time out.   </dd></dl>
<dl> 
<dt><b>tmpdir</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable allows you to specify where Mutt will place its temporary files needed for displaying messages. If this variable is not set, the environment variable <b>$TMPDIR</b> is used. If <b>$TMPDIR</b> is not set then “<b>/tmp</b>” is used.   </dd></dl>
<dl> 
<dt><b>tmpdraftdir</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>This variable allows you to specify where Mutt will place its temporary files when composing messages. If this variable is not set, the environment variable <b>$TMPDIR</b> is used. If <b>$TMPDIR</b> is not set then “<b>/var/tmp</b>” is used.</dd> 
 
<dd>It's suggested that this be set to a directory whose contents won't be removed during an unanticipated reboot, so that the files will survive a crash or other unplanned computer shutdown.   </dd></dl>
<dl> 
<dt><b>to_chars</b></dt> 
<dd> <pre>Type: string
Default: “ +TCFL”</pre> </dd>
<dd>Controls the character used to indicate mail addressed to you. The first character is the one used when the mail is <i>not</i> addressed to your address. The second is used when you are the only recipient of the message. The third is when your address appears in the “To:” header field, but you are not the only recipient of the message. The fourth character is used when your address is specified in the “Cc:” header field, but you are not the only recipient. The fifth character is used to indicate mail that was sent by <i>you</i>. The sixth character is used to indicate when a mail was sent to a mailing-list you subscribe to.   </dd></dl>
<dl> 
<dt><b>trash</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>If set, this variable specifies the path of the trash folder where the mails marked for deletion will be moved, instead of being irremediably purged.</dd> 
 
<dd>NOTE: When you delete a message in the trash folder, it is really deleted, so that you have a way to clean the trash.   </dd></dl>
<dl> 
<dt><b>ts_icon_format</b></dt> 
<dd> <pre>Type: string (localized)
Default: “M%?n?AIL&amp;ail?”</pre> </dd>
<dd>Controls the format of the icon title, as long as “$ts_enabled” is set. This string is identical in formatting to the one used by “$status_format”.   </dd></dl>
<dl> 
<dt><b>ts_enabled</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether mutt tries to set the terminal status line and icon name. Most terminal emulators emulate the status line in the window title.   </dd></dl>
<dl> 
<dt><b>ts_status_format</b></dt> 
<dd> <pre>Type: string (localized)
Default: “Mutt with %?m?%m messages&amp;no messages?%?n? [%n NEW]?”</pre> </dd>
<dd>Controls the format of the terminal status line (or window title), provided that “$ts_enabled” has been set. This string is identical in formatting to the one used by “$status_format”.   </dd></dl>
<dl> 
<dt><b>tunnel</b></dt> 
<dd> <pre>Type: string
Default: “”</pre> </dd>
<dd>Setting this variable will cause mutt to open a pipe to a command instead of a raw socket. You may be able to use this to set up preauthenticated connections to your IMAP/POP3/SMTP server. Example:  </dd> 
 
<dd> <pre>set tunnel=”ssh -q mailhost.net /usr/local/libexec/imapd”
    </pre> </dd> 
 
<dd>Note: For this example to work you must be able to log in to the remote machine without having to enter a password.</dd> 
 
<dd>When set, Mutt uses the tunnel for all remote connections. Please see “account-hook” in the manual for how to use different tunnel commands per connection.   </dd></dl>
<dl> 
<dt><b>tunnel_is_secure</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will assume the $tunnel connection does not need STARTTLS to be enabled. It will also allow IMAP PREAUTH server responses inside a tunnel to proceed. This is appropriate if $tunnel uses ssh or directly invokes the server locally.</dd> 
 
<dd>When <i>unset</i>, Mutt will negotiate STARTTLS according to the ssl_starttls and ssl_force_tls variables. If ssl_force_tls is set, Mutt will abort connecting if an IMAP server responds with PREAUTH. This setting is appropriate if $tunnel does not provide security and could be tampered with by attackers.   </dd></dl>
<dl> 
<dt><b>uncollapse_jump</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, Mutt will jump to the next unread message, if any, when the current thread is <i>un</i>collapsed.   </dd></dl>
<dl> 
<dt><b>uncollapse_new</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will automatically uncollapse any collapsed thread that receives a newly delivered message. When <i>unset</i>, collapsed threads will remain collapsed. The presence of the newly delivered message will still affect index sorting, though.   </dd></dl>
<dl> 
<dt><b>use_8bitmime</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd><b>Warning:</b> do not set this variable unless you are using a version of sendmail which supports the <b>-B8BITMIME</b> flag (such as sendmail 8.8.x) or you may not be able to send mail.</dd> 
 
<dd>When <i>set</i>, Mutt will invoke $sendmail with the <b>-B8BITMIME</b> flag when sending 8-bit messages to enable ESMTP negotiation.   </dd></dl>
<dl> 
<dt><b>use_domain</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will qualify all local addresses (ones without the “@host” portion) with the value of $hostname. If <i>unset</i>, no addresses will be qualified.   </dd></dl>
<dl> 
<dt><b>use_envelope_from</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will set the <i>envelope</i> sender of the message. If $envelope_from_address is <i>set</i>, it will be used as the sender address. If <i>unset</i>, mutt will attempt to derive the sender from the “From:” header.</dd> 
 
<dd>Note that this information is passed to sendmail command using the <b>-f</b> command line switch. Therefore setting this option is not useful if the $sendmail variable already contains <b>-f</b> or if the executable pointed to by $sendmail doesn't support the <b>-f</b> switch.   </dd></dl>
<dl> 
<dt><b>use_from</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will generate the “From:” header field when sending messages. If <i>unset</i>, no “From:” header field will be generated unless the user explicitly sets one using the “my_hdr” command.   </dd></dl>
<dl> 
<dt><b>use_ipv6</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, Mutt will look for IPv6 addresses of hosts it tries to contact. If this option is <i>unset</i>, Mutt will restrict itself to IPv4 addresses. Normally, the default should work.   </dd></dl>
<dl> 
<dt><b>user_agent</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, mutt will add a “User-Agent:” header to outgoing messages, indicating which version of mutt was used for composing them.   </dd></dl>
<dl> 
<dt><b>visual</b></dt> 
<dd> <pre>Type: path
Default: “”</pre> </dd>
<dd>Specifies the visual editor to invoke when the “<b>~v</b>” command is given in the built-in editor.   </dd></dl>
<dl> 
<dt><b>wait_key</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether Mutt will ask you to press a key after an external command has been invoked by these functions: <b>&lt;shell-escape&gt;</b>, <b>&lt;pipe-message&gt;</b>, <b>&lt;pipe-entry&gt;</b>, <b>&lt;print-message&gt;</b>, <b>&lt;print-entry&gt;</b>, and <b>&lt;filter-entry&gt;</b> commands.</dd> 
 
<dd>It is also used when viewing attachments with “auto_view”, provided that the corresponding mailcap entry has a <i>needsterminal</i> flag, and the external program is interactive.</dd> 
 
<dd>When <i>set</i>, Mutt will always ask for a key. When <i>unset</i>, Mutt will wait for a key only if the external command returned a non-zero status.   </dd></dl>
<dl> 
<dt><b>weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, mutt will weed headers when displaying, forwarding, or replying to messages.</dd> 
 
<dd>Also see $copy_decode_weed, $pipe_decode_weed, $print_decode_weed.   </dd></dl>
<dl> 
<dt><b>wrap</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>When set to a positive value, mutt will wrap text at $wrap characters. When set to a negative value, mutt will wrap text so that there are $wrap characters of empty space on the right side of the terminal. Setting it to zero makes mutt wrap at the terminal width.</dd> 
 
<dd>Also see $reflow_wrap.   </dd></dl>
<dl> 
<dt><b>wrap_headers</b></dt> 
<dd> <pre>Type: number
Default: 78</pre> </dd>
<dd>This option specifies the number of characters to use for wrapping an outgoing message's headers. Allowed values are between 78 and 998 inclusive.</dd> 
 
<dd><b>Note:</b> This option usually shouldn't be changed. RFC5233 recommends a line length of 78 (the default), so <b>please only change</b> <b>this setting when you know what you're doing</b>.   </dd></dl>
<dl> 
<dt><b>wrap_search</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether searches wrap around the end.</dd> 
 
<dd>When <i>set</i>, searches will wrap around the first (or last) item. When <i>unset</i>, incremental searches will not wrap.   </dd></dl>
<dl> 
<dt><b>wrapmargin</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>(DEPRECATED) Equivalent to setting $wrap with a negative value.   </dd></dl>
<dl> 
<dt><b>write_bcc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether mutt writes out the “Bcc:” header when preparing messages to be sent. Some MTAs, such as Exim and Courier, do not strip the “Bcc:” header; so it is advisable to leave this unset unless you have a particular need for the header to be in the sent message.</dd> 
 
<dd>If mutt is set to deliver directly via SMTP (see $smtp_url), this option does nothing: mutt will never write out the “Bcc:” header in this case.</dd> 
 
<dd>Note this option only affects the sending of messages. Fcc'ed copies of a message will always contain the “Bcc:” header if one exists.   </dd></dl>
<dl> 
<dt><b>write_inc</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>When writing a mailbox, a message will be printed every $write_inc messages to indicate progress. If set to 0, only a single message will be displayed before writing a mailbox.</dd> 
 
<dd>Also see the $read_inc, $net_inc and $time_inc variables and the “tuning” section of the manual for performance considerations.   </dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
<p>The Mutt Manual</p>
<p>The Mutt home page: http://www.mutt.org/</p> <h2>AUTHOR</h2>
<p>Michael Elkins, and others. Use &lt;mutt-dev@mutt.org&gt; to contact the developers.</p>
