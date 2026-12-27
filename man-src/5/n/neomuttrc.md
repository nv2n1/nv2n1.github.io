---
title: "neomuttrc(5)"
name: "neomuttrc"
section: "5"
letter: "n"
url: "/docs/linux/man/5-neomuttrc/"
description: "neomuttrc – Configuration file for the NeoMutt Mail User Agent (MUA)"
---

<p>neomuttrc – Configuration file for the NeoMutt Mail User Agent (MUA)</p> <h2>DESCRIPTION</h2>
<p>A NeoMutt configuration file consists of a series of “commands”. Each line of the file may contain one or more commands. When multiple commands are used, they must be separated by a semicolon (“<b>;</b>”).</p>
<p>The hash mark, or pound sign (“<b>#</b>”), is used as a “comment” character. You can use it to annotate your initialization file. All text after the comment character to the end of the line is ignored.</p>
<p>Single quotes (“<b>'</b>”) and double quotes (“<b>&quot;</b>”) can be used to quote strings which contain spaces or other special characters. The difference between the two types of quotes is similar to that of many popular shell programs, namely that a single quote is used to specify a literal string (one that is not interpreted for shell variables or quoting with a backslash [see next paragraph]), while double quotes indicate a string which should be evaluated. For example, backticks are evaluated inside of double quotes, but not single quotes.</p>
<p>“<b>\</b>” quotes the next character, just as in shells such as Bash and Zsh. For example, if you want to put quotes (“<b>&quot;</b>”) inside of a string, you can use “<b>\</b>” to force the next character to be a literal instead of interpreted character.</p>
<p>“<b>\\</b>” means to insert a literal “<b>\</b>” into the line. “<b>\n</b>” and “<b>\r</b>” have their usual C meanings of line feed (LF) and carriage return (CR), respectively.</p>
<p>A “<b>\</b>” at the end of a line can be used to split commands over multiple lines, provided that the split points don't appear in the middle of command names.</p>
<p>It is also possible to substitute the output of a Unix command in an initialization file. This is accomplished by enclosing the command in backticks (<b>`</b><i>command</i><b>`</b>).</p>
<p>Unix environment variables can be accessed like the way it is done in shells like sh and Bash: Prepend the name of the variable by a dollar (“<b>$</b>”) sign.</p> <h2>COMMANDS</h2> <h3>Configuration Commands</h3>
<p>The following are the commands understood by NeoMutt:</p>

<pre><b>account-hook</b> <i>regex</i> <i>command</i></pre>
<dl> 
 
<dd>This hook is executed whenever you access a remote mailbox. Useful to adjust configuration settings to different IMAP or POP servers.</dd>
</dl>

<pre><b>alias</b> [ <b>-group</b> <i>name</i> ... ] <i>key</i> <i>address</i> [<b>,</b> <i>address</i> ... ]
<b>unalias</b> [ <b>-group</b> <i>name</i> ... ] { <b>*</b> | <i>key</i> ... }</pre>
<dl> 
 
<dd><b>alias</b> defines a surrogate <i>key</i> for the given address(es). Each <i>address</i> will be resolved into either an email address (user@example.com) or a named email address (User Name &lt;user@example.com&gt;). The address may be specified in either format, or in the format “user@example.com (User Name)”.</dd> 
 
<dd><b>Note</b>: If you want to create an alias for more than one address, you <b>must</b> separate the addresses with a comma (“<b>,</b>”).</dd> 
 
<dd><b>unalias</b> removes the alias corresponding to the given <i>key</i> or all aliases when “<b>*</b>” is used as an argument.</dd> 
 
<dd>The optional <b>-group</b> flag causes the address(es) to be added to or removed from the <i>name</i>d group.</dd>
</dl>

<pre><b>alternates</b> [ <b>-group</b> <i>name</i> ... ] <i>regex</i> [ <i>regex</i> ... ]
<b>unalternates</b> [ <b>-group</b> <i>name</i> ... ] { <b>*</b> | <i>regex</i> ... }</pre>
<dl> 
 
<dd><b>alternates</b> is used to inform NeoMutt about alternate addresses where you receive mail; you can use regular expressions (<i>regex</i>) to specify alternate addresses. This affects NeoMutt's idea about messages from you, and messages addressed to you.</dd> 
 
<dd><b>unalternates</b> can be used to write exceptions to alternates regular expression. To remove a regular expression from the alternates list, use the unalternates command with exactly the same <i>regex</i> or use “<b>*</b>” to remove all entries.</dd> 
 
<dd>The optional <b>-group</b> flag causes all of the subsequent regular expressions to be added to or removed from the <i>name</i>d group.</dd>
</dl>

<pre><b>alternative_order</b> <i>mime-type</i>[/<i>mime-subtype</i>] [ <i>mime-type</i>[/<i>mime-subtype</i>] ... ]
<b>unalternative_order</b> { <b>*</b> | <i>mime-type</i>[/<i>mime-subtype</i>] ... }</pre>
<dl> 
 
<dd><b>alternative_order</b> command permits you to define an order of preference that is used by NeoMutt to determine which part of a <b>multipart/alternative</b> body to display. A <i>mime-subtype</i> of “<b>*</b>” matches any <b>multipart/alternative</b> subtype, as does an empty <i>mime-subtype</i>.</dd> 
 
<dd><b>unalternative_order</b> removes entries from the ordered list or deletes the entire list when “<b>*</b>” is used as an argument.</dd>
</dl>

<pre><b>attachments</b> { <b>+</b> | <b>-</b> }<i>disposition</i> <i>mime-type</i> [ <i>mime-type</i> ... ]
<b>unattachments</b> { <b>+</b> | <b>-</b> }<i>disposition</i> <i>mime-type</i> [ <i>mime-type</i> ... ]
<b>attachments</b> <b>?</b>
<b>unattachments</b> <b>*</b></pre>
<dl> 
 
<dd>You can make your message index display the number of qualifying attachments in each message, or search for messages by attachment count. You also can configure what kinds of attachments qualify for this feature with the <b>attachments</b> and <b>unattachments</b> commands.</dd> 
 
<dd><i>disposition</i> is the attachment's Content-Disposition type — either <b>inline</b> or <b>attachment</b>. You can abbreviate this to <b>I</b> or <b>A</b>.</dd> 
 
<dd>Disposition is prefixed by either a <b>+</b> symbol or a <b>-</b> symbol. If it's a <b>+</b>, you're saying that you want to allow this disposition and MIME type to qualify. If it's a <b>-</b>, you're saying that this disposition and MIME type is an exception to previous <b>+</b> rules.</dd> 
 
<dd><i>mime-type</i> is the MIME type of the attachment you want the command to affect. A MIME type is always of the format <b>major/minor</b>. The major part of <i>mime-type</i> must be literal text (or the special token “<b>*</b>”, but the minor part may be a regular expression. Therefore, “<b>*/.*</b>” matches any MIME type.</dd> 
 
<dd>Note that the first MIME part is treated slightly differently: It is almost always the message text. Thus, it is not counted as an attachment if its disposition is <b>inline</b> and it is not a <b>multipart/*</b> or <b>message/*</b> MIME-type.</dd> 
 
<dd>Entering the command “<b>attachments ?</b>” as a command will list your current settings in neomuttrc format, so that it can be pasted elsewhere.</dd> 
 
<dd>Entering the command “<b>unattachments *</b>” as a command will Clear all attachment settings.</dd>
</dl>

<pre><b>auto_view</b> <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] [ <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] ... ]
<b>unauto_view</b> { <b>*</b> | <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] ... }</pre>
<dl> 
 
<dd>This commands permits you to specify that NeoMutt should automatically convert the given <i>mime-type</i>s to text/plain when displaying messages. For this to work, there must be a <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) entry for the given <i>mime-type</i> with the <b>copiousoutput</b> option set. A <i>mime-subtype</i> of “<b>*</b>” matches any <b>multipart/alternative</b> subtype, as does an empty <i>mime-subtype</i>.</dd>
</dl>

<pre><b>bind</b> <i>map</i>[<b>,</b><i>map</i> ... ] <i>key</i> <i>function</i>
<b>unbind</b> { <b>*</b> | <i>map</i> | [<b>,</b><i>map</i>...]} [ <i>key</i> ]</pre>
<dl> 
 
<dd>This command allows you to change the default or define additional key bindings (operation invoked when pressing a key).</dd> 
 
<dd><i>map</i> specifies in which menu the binding belongs. Multiple <i>map</i>s may be specified by separating them with commas (no additional whitespace is allowed). The currently defined <i>map</i>s are: <b>alias</b>, <b>attach</b>, <b>browser</b>, <b>compose</b>, <b>editor</b>, <b>generic</b>, <b>index</b>, <b>mix</b>, <b>pager</b>, <b>pgp</b>, <b>postpone</b>, <b>query</b> and <b>smime</b>.</dd> 
 
<dd><i>key</i> is the key (or key sequence) you wish to bind, e.g. “<b>\Ca</b>” for control-A. In addition, <i>key</i> may be specified as a three digit octal number prefixed with a “<b>\</b>” or as a symbolic name. The <b>&lt;what-key&gt;</b> function can be used to explore keycode and symbolic names for the keys on your keyboard.</dd> 
 
<dd><i>function</i> specifies which action to take when key is pressed. Note that the function name is to be specified without angle brackets.</dd> 
 
<dd>Missing key sequence in <b>unbind</b> command means unbind all bindings in menus given in <i>map</i> .</dd> 
 
<dd>For more information on keys and functions, please consult the NeoMutt manual.</dd>
</dl>

<pre><b>charset-hook</b> <i>alias</i> <i>charset</i>
<b>iconv-hook</b> <i>charset</i> <i>local-charset</i></pre>
<dl> 
 
<dd><b>charset-hook</b> defines an <i>alias</i> for a character set. This is useful to properly display messages which are tagged with a character set name not known to NeoMutt.</dd> 
 
<dd><b>iconv-hook</b> defines a system-specific name for a character set. This is useful when your system's <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) implementation does not understand MIME character set names (such as <b>iso-8859-1</b>), but instead insists on being fed with implementation-specific character set names (such as <b>8859-1</b>). In this specific case, you'd put “<b>iconv-hook</b> iso-8859-1 8859-1” into your configuration file.</dd>
</dl>

<pre><b>color</b> <i>object</i> [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i>
<b>color</b> { header | body } [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i> <i>regex</i>
<b>color</b> status <i>foreground</i> <i>background</i> [<i>regex</i> [ <i>num</i> ]]
<b>color</b> index-object [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i> <i>pattern</i>
<b>color</b> <i>compose-object</i> <i>foreground</i> <i>background</i>
<b>color</b> <i>compose-object</i> [ <i>attribute</i> ... ] <i>foreground</i> <i>background</i>
<b>uncolor</b> { index-object | header | body } { <b>*</b> | <i>pattern</i> ... }</pre>
<dl> 
 
<dd>If your terminal supports color, these commands can be used to assign <i>foreground</i>/<i>background</i> combinations to certain <i>object</i>s. The currently defined <i>object</i>s are: <b>attach_headers</b>, <b>attachment</b>, <b>body</b>, <b>bold</b>, <b>error</b>, <b>hdrdefault</b>, <b>header</b>, <b>index</b>, <b>index_author</b>, <b>index_collapsed</b>, <b>index_date</b>, <b>index_flags</b>, <b>index_label</b>, <b>index_number</b>, <b>index_size</b>, <b>index_subject</b>, <b>index_tag</b>, <b>index_tags</b>, <b>indicator</b>, <b>markers</b>, <b>message</b>, <b>normal</b>, <b>progress</b>, <b>prompt</b>, <b>quoted</b>, <b>quoted<i>N</i></b>, <b>search</b>, <b>signature</b>, <b>status</b>, <b>stripe_even</b>, <b>stripe_odd</b>, <b>tilde</b>, <b>tree</b>, <b>underline</b>.</dd> 
 
<dd>If the sidebar is enabled the following <i>object</i>s are also valid: <b>sidebar_background</b>, <b>sidebar_divider</b>, <b>sidebar_flagged</b>, <b>sidebar_highlight</b>, <b>sidebar_indicator</b>, <b>sidebar_new</b>, <b>sidebar_ordinary</b>, <b>sidebar_spool_file</b>.</dd> 
 
<dd>The <b>body</b> and <b>header</b> objects allow you to restrict the colorization to a regular expression. The <b>index-object</b> permits you to select colored messages by pattern.</dd> 
 
<dd>The <b>header</b> and <b>body</b> match <i>regex</i> in the header/body of a message, <b>index-object</b> can match <i>pattern</i> in the message index. Note that IMAP server-side searches (=b, =B, =h) are not supported for color index patterns.</dd> 
 
<dd>The <b>status</b> object optionally takes an regex and a match number. If the regex is given, only the matching parts are colored. If additionally the match number is given, only that sub-match of the regex is colored.</dd> 
 
<dd>Valid compose-objects include <b>compose_header</b>, <b>compose_security_encrypt</b>, <b>compose_security_sign</b>, <b>compose_security_both</b>, <b>compose_security_none</b>.</dd> 
 
<dd>Valid colors include: <b>default</b>, <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>, <b>#<i>RRGGBB</i></b>, <b>color<i>N</i></b>.</dd> 
 
<dd>Valid attributes include: <b>none</b>, <b>bold</b>, <b>underline</b>, <b>reverse</b>, and <b>standout</b>.</dd> 
 
<dd>The <b>uncolor</b> command can be applied to the index, header and body objects only. It removes entries from the list. You must specify the same <i>pattern</i> specified in the <b>color</b> command for it to be removed. The pattern “<b>*</b>” is a special token which means to clear the color list of all entries.</dd> 
 
<dd>For further information on colorization, please consult the NeoMutt manual.</dd>
</dl>

<pre><b>crypt-hook</b> <i>regex</i> <i>keyid</i></pre>
<dl> 
 
<dd>The crypt-hook command provides a method by which you can specify the ID of the public key to be used when encrypting messages to a certain recipient. The meaning of <i>keyid</i> is to be taken broadly: This can be a different email address, a numerical <i>keyid</i>, or even just an arbitrary search string. You may use multiple <b>crypt-hook</b>s with the same <i>regex</i>; multiple matching <b>crypt-hook</b>s result in the use of multiple <i>keyid</i>s for a recipient.</dd>
</dl>
<dl> 
<dt><b>index-format-hook</b> <i>name</i> [<b>!</b>]<i>pattern</i> <i>format-string</i></dt> 
<dd>This command is used to inject format strings dynamically into $index_format based on pattern matching against the current message.</dd>
<dd>The $index_format expando <i>%@name@</i> specifies a placeholder for the injection. Index-format-hooks with the same <i>name</i> are matched using <i>pattern</i> against the current message. Matching is done in the order specified in the .neomuttrc, with the first match being used. The hook's <i>format-string</i> is then substituted and evaluated.</dd></dl>

<pre><b>exec</b> <i>function</i> [ <i>function</i> ... ]</pre>
<dl> 
 
<dd>This command can be used to execute any <i>function</i>. Functions are listed in the function reference. “<b>exec</b> <i>function</i>” is equivalent to “<b>push</b> &lt;<i>function</i>&gt;”.</dd>
</dl>

<pre><b>fcc-save-hook</b> <i>pattern</i> <i>mailbox</i>
<b>fcc-hook</b> <i>pattern</i> <i>mailbox</i>
<b>save-hook</b> <i>pattern</i> <i>mailbox</i></pre>
<dl> 
 
<dd><b>fcc-save-hook</b> is a shortcut, equivalent to doing both a <b>fcc-hook</b> and a <b>save-hook</b> with its arguments, including %-expansion on <i>mailbox</i> according to $index_format.</dd> 
 
<dd><b>fcc-hook</b> is used to save outgoing mail in a mailbox other than $record. NeoMutt searches the initial list of message recipients for the first matching <i>pattern</i> and uses <i>mailbox</i> as the default “Fcc:” mailbox. If no match is found the message will be saved to $record mailbox.</dd> 
 
<dd><b>save-hook</b> is used to override the default mailbox used when saving messages. <i>mailbox</i> will be used as the default if the message matches <i>pattern</i>.</dd> 
 
<dd>To provide more flexibility and good defaults, NeoMutt applies the expandos of $index_format to <i>mailbox</i> after it was expanded. See <i>PATTERNS</i> section below or consult section “<b>Message Matching in Hooks</b>” in NeoMutt manual for information on the exact format of <i>pattern</i>.</dd>
</dl>

<pre><b>folder-hook</b> [<i>-noregex</i>] <i>regex</i> <i>command</i></pre>
<dl> 
 
<dd>When NeoMutt enters a folder which matches <i>regex</i> (or, when <i>regex</i> is preceded by an exclamation mark, does not match <i>regex</i>), the given <i>command</i> is executed. The <i>-noregex</i> switch controls whether <i>regex</i> is matches as simple string equality or full regex match.</dd> 
 
<dd>When several <b>folder-hook</b>s match a given mail folder, they are executed in the order given in the configuration file.</dd>
</dl>

<pre><b>group</b> [ <b>-group</b> <i>name</i> ... ] { <b>-rx</b> <i>regex</i> ... | <b>-addr</b> <i>address</i> ... }
<b>ungroup</b> [ <b>-group</b> <i>name</i> ... ] { <b>*</b> | <b>-rx</b> <i>regex</i> ... | <b>-addr</b> <i>address</i> ... }</pre>
<dl> 
 
<dd><b>group</b> is used to directly add either addresses or regular expressions to the specified group or groups. The different categories of arguments to the <b>group</b> command can be in any order. The flags <b>-rx</b> and <b>-addr</b> specify what the following strings (that cannot begin with a hyphen) should be interpreted as: either a regular expression or an email address, respectively.</dd> 
 
<dd><b>ungroup</b> is used to remove addresses or regular expressions from the specified group or groups. The syntax is similar to the <b>group</b> command, however the special character “<b>*</b>” can be used to empty a group of all of its contents.</dd> 
 
<dd>These address groups can also be created implicitly by the <b>alias</b>, <b>lists</b>, <b>subscribe</b> and <b>alternates</b> commands by specifying the optional <b>-group</b> option.</dd> 
 
<dd>Once defined, these address groups can be used in patterns to search for and limit the display to messages matching a group.</dd>
</dl>

<pre><b>hdr_order</b> <i>header</i> [ <i>header</i> ... ]
<b>unhdr_order</b> { <b>*</b> | <i>header</i> ... }</pre>
<dl> 
 
<dd>With the <b>hdr_order</b> command you can specify an order in which NeoMutt will attempt to present these headers to you when viewing messages.</dd> 
 
<dd>“<b>unhdr_order *</b>” will clear all previous headers from the order list, thus removing the header order effects set by the system-wide startup file.</dd>
</dl>

<pre><b>ifdef</b> <i>symbol</i> &quot;<i>config-command</i> [ <i>args</i> ... ]&quot;
<b>ifndef</b> <i>symbol</i> &quot;<i>config-command</i> [ <i>args</i> ... ]&quot;
<b>finish</b></pre>
<dl> 
 
<dd>The <b>ifdef</b> feature introduces three new commands to NeoMutt and allow you to share one config file between versions of NeoMutt that may have different features compiled in.</dd> 
 
<dd> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Example Symbol</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">sidebar_format</td> <td>Config variable</td> </tr> <tr> <td style="border-right-style: solid;">status-color, imap</td> <td>Compiled-in feature</td> </tr> <tr> <td style="border-right-style: solid;">pgp-menu, group-related</td> <td>Function</td> </tr> <tr> <td style="border-right-style: solid;">index-format-hook, tag-transforms</td> <td>Command</td> </tr> <tr> <td style="border-right-style: solid;">my_var</td> <td>My variable</td> </tr> <tr> <td style="border-right-style: solid;">lmdb, tokyocabinet</td> <td>Store (database)</td> </tr> <tr> <td style="border-right-style: solid;">HOME, COLUMNS</td> <td>Environment variable</td> </tr> </table> </dd> 
 
<dd>A list of compile-time <i>symbol</i>s can be seen in the output of the command “<b>neomutt -v</b>” (in the “<b>Compile options</b>” section).</dd> 
 
<dd><b>finish</b> is particularly useful when combined with <b>ifndef</b>.</dd>
</dl>

<pre><b>ignore</b> <i>string</i> [ <i>string</i> ... ]
<b>unignore</b> { <b>*</b> | <i>string</i> ... }</pre>
<dl> 
 
<dd>The <b>ignore</b> command allows you to specify header fields which you don't normally want to see in the pager. You do not need to specify the full header field name. For example, “<b>ignore</b> content-” will ignore all header fields that begin with the string “content-”, “<b>ignore</b> *” will ignore all headers.</dd> 
 
<dd>To remove a previously added token from the list, use the <b>unignore</b> command. For example, “<b>unignore</b> *” will remove all tokens from the ignore list.</dd>
</dl>

<pre><b>lists</b> [ <b>-group</b> <i>name</i> ... ] <i>regex</i> [ <i>regex</i> ... ]
<b>unlists</b> [ <b>-group</b> <i>name</i> ... ] { <b>*</b> | <i>regex</i> ... }
<b>subscribe</b> [ <b>-group</b> <i>name</i> ... ] <i>regex</i> [ <i>regex</i> ... ]
<b>unsubscribe</b> [ <b>-group</b> <i>name</i> ... ] { <b>*</b> | <i>regex</i> ... }</pre>
<dl> 
 
<dd>NeoMutt maintains two lists of mailing list address regular expressions, a list of subscribed mailing lists, and a list of known mailing lists. All subscribed mailing lists are known.</dd> 
 
<dd>The <b>lists</b> command adds a mailing list address to the list of known mailing lists. The <b>unlists</b> command removes a mailing list from the lists of known and subscribed mailing lists.</dd> 
 
<dd>The <b>subscribe</b> command adds a mailing list to the lists of known and subscribed mailing lists. The <b>unsubscribe</b> command removes it from the list of subscribed mailing lists.</dd> 
 
<dd>The <b>-group</b> flag adds all of the subsequent regular expressions to the <i>name</i>d group.</dd>
</dl>

<pre><b>macro</b> <i>menu</i>[<b>,</b><i>menu</i> ... ] <i>key</i> <i>sequence</i> [ <i>description</i> ]
<b>unmacro</b> { <b>*</b> | <i>menu</i> | [<b>,</b><i>menu</i>...]} [ <i>key</i> ]</pre>
<dl> 
 
<dd>This command binds the given <i>sequence</i> of keys to the given <i>key</i> in the given <i>menu</i> or menus. For currently defined menus, see <b>bind</b> command above. To specify multiple menus, put only a comma between the menus.</dd> 
 
<dd>Optionally you can specify a descriptive text after <i>sequence</i>, which is shown in the help screens if they contain a <i>description</i>.</dd> 
 
<dd>Missing key sequence in <b>unmacro</b> command means unmacro all macros in menus given in <i>menu</i>.</dd>
</dl>

<pre><b>mailboxes</b> [[<b>-label</b> <i>label</i>] | <b>-nolabel</b>]
           [[<b>-notify</b> | <b>-nonotify</b>]
           [<b>-poll</b> | <b>-nopoll</b>]
           <i>mailbox</i>] [ ... ]
<b>named-mailboxes</b> <i>label</i> <i>mailbox</i> [<i>label</i> <i>mailbox</i> ... ]
<b>unmailboxes</b> { <b>*</b> | <i>mailbox</i> ... }</pre>
<dl> 
 
<dd>The <b>mailboxes</b> specifies folders which can receive mail and which will be checked for new messages. When changing folders, pressing space will cycle through folders with new mail.</dd> 
 
<dd>The <b>named-mailboxes</b> is an alternative to <b>mailboxes</b> <b>-label</b> <i>label</i>. NeoMutt can be configured to display the label instead of the mailbox path.</dd> 
 
<dd>The <b>unmailboxes</b> command is used to remove a file name from the list of folders which can receive mail. If “<b>*</b>” is specified as the file name, the list is emptied.</dd>
</dl>

<pre><b>mailto_allow</b> { <b>*</b> | <i>header-field</i> ... }
<b>unmailto_allow</b> { <b>*</b> | <i>header-field</i> ... }</pre>
<dl> 
 
<dd>As a security measure, NeoMutt will only add user-approved <i>header-field</i>s from a <i>mailto:</i> URL. This is necessary since NeoMutt will handle certain <i>header-field</i>s, such as <b>Attach</b>, in a special way. The <b>mailto_allow</b> and <b>unmailto_allow</b> commands allow the user to modify the list of approved headers.</dd> 
 
<dd>NeoMutt initializes the default list to contain only the <b>Subject</b> and <b>Body</b> <i>header-field</i>s, which are the only requirement specified by the <i>mailto:</i> specification in RFC2368, and the <b>Cc</b>, <b>In-Reply-To</b>, <b>References</b> headers to aid with replies to mailing lists.</dd>
</dl>
<dl> 
<dt><b>echo</b> <i>message</i></dt> 
<dd>Prints <i>message</i> to the message window. After printing the message, echo will pause for the number of seconds specified by $sleep_time.</dd> 
<dt><b>cd</b> <i>directory</i></dt> 
<dd>Changes the current working directory.</dd>
</dl>

<pre><b>mbox-hook</b> [<i>-noregex</i>] <i>regex</i> <i>mailbox</i></pre>
<dl> 
 
<dd>When NeoMutt changes to a mail folder which matches <i>regex</i>, <i>mailbox</i> will be used as the “mbox” folder, i.e. read messages will be moved to that folder when the mail folder is left. The <i>-noregex</i> switch controls whether <i>regex</i> is matches as simple string equality or full regex match.  </dd> 
 
<dd>Note that execution of <b>mbox-hook</b>s is dependent on the $move configuration variable. If set to “no” (the default), <b>mbox-hook</b>s will not be executed.</dd> 
 
<dd>The first matching <b>mbox-hook</b> applies.</dd>
</dl>

<pre><b>message-hook</b> <i>pattern</i> <i>command</i></pre>
<dl> 
 
<dd>Before NeoMutt displays (or formats for replying or forwarding) a message which matches the given <i>pattern</i> (or, when it is preceded by an exclamation mark, does not match the <i>pattern</i>), the given <i>command</i> is executed. When multiple <b>message-hook</b>s match, they are executed in the order in which they occur in the configuration file.</dd>
</dl>

<pre><b>mime_lookup</b> <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] [ <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] ... ]
<b>unmime_lookup</b> { <b>*</b> | <i>mime-type</i>[<b>/</b><i>mime-subtype</i>] ... }</pre>
<dl> 
 
<dd>This command permits you to define a list of “data” MIME content types for which NeoMutt will try to determine the actual file type from the file name, and not use a <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) entry given for the original MIME type. For instance, you may add the <b>application/octet-stream</b> MIME type to this list.</dd> 
 
<dd>In addition, the <b>unmime_lookup</b> command may be used to disable this feature for any particular MIME type if it had been set, for example in a global <i>neomuttrc</i>.</dd>
</dl>

<pre><b>mono</b> <i>object</i> <i>attribute</i>
<b>mono</b> { header | body } <i>attribute</i> <i>regex</i>
<b>mono</b> index-object <i>attribute</i> <i>pattern</i>
<b>unmono</b> { index-object | header | body } { <b>*</b> | <i>pattern</i> ... }</pre>
<dl> 
 
<dd>For terminals which don't support color, you can still assign attributes to objects.</dd>
</dl>

<pre><b>my_hdr</b> <i>string</i>
<b>unmy_hdr</b> { <b>*</b> | <i>field</i> ... }</pre>
<dl> 
 
<dd>Using <b>my_hdr</b>, you can define headers which will be added to the messages you compose. <b>unmy_hdr</b> will remove the given user-defined headers.</dd>
</dl>

<pre><b>open-hook</b> <i>regex</i> &quot;<i>shell-command</i>&quot;
<b>close-hook</b> <i>regex</i> &quot;<i>shell-command</i>&quot;
<b>append-hook</b> <i>regex</i> &quot;<i>shell-command</i>&quot;</pre>
<dl> 
 
<dd>These commands provide a way to handle compressed folders. The given <i>regex</i> specifies which folders are taken as compressed (e.g. &quot;<b>\.gz$</b>&quot;). The commands tell NeoMutt how to uncompress a folder (<b>open-hook</b>), compress a folder (<b>close-hook</b>) or append a compressed mail to a compressed folder (<b>append-hook</b>). The <i>shell-command</i> is a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) like format string and must contain two placeholders for from (<b>%f</b>) and to (<b>%t</b>) filenames which should be placed inside single-quotes to prevent unintended shell expansions. Examples:</dd>
<dd> <pre><b>append-hook</b> '<b>\.gz$</b>' &quot;gzip --stdout '<b>%t</b>' &gt;&gt; '<b>%f</b>'&quot;
<b>close-hook</b> '<b>\.gz$</b>' &quot;gzip --stdout '<b>%t</b>' &gt; '<b>%f</b>'&quot;
<b>open-hook</b> '<b>\.gz$</b>' &quot;gzip --stdout --decompress '<b>%f</b>' &gt; '<b>%t</b>'&quot;
    </pre> </dd></dl> 
<pre><b>push</b> <i>string</i></pre>
<dl> 
 
<dd>This command adds the named <i>string</i> to the beginning of the keyboard buffer. The string may contain control characters, key names and function names like the sequence string in the <b>macro</b> command. You may use it to automatically run a sequence of commands at startup, or when entering certain folders.</dd> 
 
<dd>For using functions, it's important to use angle brackets (“&lt;” and “&gt;”) to make NeoMutt recognize the input as a function name. Otherwise it will simulate individual just keystrokes.</dd>
</dl>

<pre><b>reply-hook</b> <i>pattern</i> <i>command</i>
<b>send-hook</b> <i>pattern</i> <i>command</i>
<b>send2-hook</b> <i>pattern</i> <i>command</i></pre>
<dl> 
 
<dd>These commands can be used to execute arbitrary configuration commands based upon recipients of the message. <i>pattern</i> is used to match the message, see section “<b>Message Matching in Hooks</b>” in manual for details. <i>command</i> is executed when <i>pattern</i> matches.</dd> 
 
<dd><b>reply-hook</b> is matched against the message you are replying to, instead of the message you are sending. <b>send-hook</b> is matched against all messages, both new and replies. <b>Note</b>, <b>reply-hook</b>s are matched before the <b>send-hook</b>, regardless of the order specified in the user's configuration file.</dd> 
 
<dd><b>send2-hook</b> is matched every time a message is changed, either by editing it, or by using the compose menu to change its recipients or subject. <b>send2-hook</b> is executed after <b>send-hook</b>, and can, e.g., be used to set parameters such as the $sendmail variable depending on the message's sender address. <b>Note</b>, <b>send-hook</b>s are only executed once after getting the initial list of recipients.</dd>
</dl>

<pre><b>score</b> <i>pattern</i> <i>value</i>
<b>unscore</b> { <b>*</b> | <i>pattern</i> ... }</pre>
<dl> 
 
<dd>The <b>score</b> command adds <i>value</i> to a message's score if <i>pattern</i> matches it. <i>pattern</i> is a string in the format described in the <i>PATTERNS</i> section below. <i>value</i> is a positive or negative integer. A message's final score is the sum total of all matching score entries.</dd> 
 
<dd>The <b>unscore</b> command removes score entries from the list. You must specify the same <i>pattern</i> specified in the <b>score</b> command for it to be removed. The pattern “<b>*</b>” is a special token which means to clear the list of all score entries.</dd>
</dl>

<pre><b>set</b> { [ <b>no</b> | <b>inv</b> | <b>&amp;</b> | <b>?</b> ]<i>variable</i> } [ ... ]
<b>set</b> { <i>variable</i>=<i>value</i> | <i>variable+=increment</i> | <i>variable-=decrement</i> } [ ... ]
<b>unset</b> <i>variable</i>  [ <i>variable</i> ... ]
<b>reset</b> <i>variable</i>  [ <i>variable</i> ... ]
<b>toggle</b> <i>variable</i> [ <i>variable</i> ... ]
<b>set</b> <i>variable</i> <b>?</b></pre>
<dl> 
 
<dd>These commands are used to set and manipulate configuration <i>variable</i>s.</dd> 
 
<dd>NeoMutt knows four basic types of <i>variable</i>s: boolean, number, string, string list and quadoption. Boolean <i>variable</i>s can be <b>set</b> (true), <b>unset</b> (false), or <b>toggle</b>d. Number <i>variable</i>s can be assigned a positive integer <i>value</i>. Value of number <i>variable</i>s can be incremented &quot;<b>+=</b>&quot; and decremented &quot;<b>-=</b>&quot;. String list <i>variable</i>s use &quot;<b>+=</b>&quot; for appending increment to the string list and &quot;<b>-=</b>&quot; for removal decrement from the string list.</dd> 
 
<dd>String <i>variable</i>s consist of any number of printable characters and must be enclosed in quotes if they contain spaces or tabs. You may also use the escape sequences “<b>\n</b>” and “<b>\t</b>” for newline and tab, respectively. Content of a string <i>variable</i>s can be extended using &quot;<b>+=</b>&quot;</dd> 
 
<dd>Quadoption <i>variable</i>s are used to control whether or not to be prompted for certain actions, or to specify a default action. A <i>value</i> of <b>yes</b> will cause the action to be carried out automatically as if you had answered “yes” to the question. Similarly, a <i>value</i> of <b>no</b> will cause the action to be carried out as if you had answered “no”. A <i>value</i> of <b>ask-yes</b> will cause a prompt with a default answer of “yes” and <b>ask-no</b> will provide a default answer of “no”.</dd> 
 
<dd>The <b>toggle</b> command automatically prepends the “<b>inv</b>” prefix to all specified <i>variable</i>s. The <b>unset</b> command automatically prepends the “<b>no</b>” prefix to all specified <i>variable</i>s. If you use the command <b>set</b> and prefix the <i>variable</i> with “<b>&amp;</b>” this has the same behavior as the <b>reset</b> command.</dd> 
 
<dd>The <b>reset</b> command resets all given <i>variable</i>s to the compile time defaults. With the <b>reset</b> command there exists the special <i>variable</i> <b>all</b>, which allows you to reset all <i>variable</i>s to their system defaults.</dd> 
 
<dd>Using the &lt;<b>enter-command</b>&gt; function, you can query the <i>value</i> of a <i>variable</i> by suffixing the name of the <i>variable</i> with a question mark: &quot;:<b>set</b> allow_8bit<b>?</b>&quot;. The old prefix query syntax (&quot;:<b>set</b> <b>?</b>allow_8bit&quot;) is also still supported.</dd>
</dl>

<pre><b>setenv</b> { <b>?</b><i>variable</i> | <i>variable</i> <i>value</i> }
<b>unsetenv</b> <i>variable</i></pre>
<dl> 
 
<dd>You can alter the environment that NeoMutt passes on to its child processes using the <b>setenv</b> and <b>unsetenv</b> operators.</dd> 
 
<dd>You can also query current environment <i>value</i>s by prefixing a “<b>?</b>” character.</dd>
</dl>

<pre><b>sidebar_pin</b> <i>mailbox</i> [ <i>mailbox</i> ...]
<b>sidebar_unpin</b> { <b>*</b> | <i>mailbox</i> ... }</pre>
<dl> 
 
<dd>The <b>sidebar_pin</b> command specifies <i>mailbox</i>es that will always be displayed in the sidebar, even if $sidebar_new_mail_only is set and the <i>mailbox</i> does not contain new mail.</dd> 
 
<dd>The <b>sidebar_unpin</b> command is used to remove a <i>mailbox</i> from the list of always displayed <i>mailbox</i>es. Use “<b>sidebar_unpin *</b>” to remove all <i>mailbox</i>es.</dd>
</dl>

<pre><b>source</b> <i>filename</i></pre>
<dl> 
 
<dd>This command allows the inclusion of initialization commands from other files. If the <i>filename</i> begins with a tilde (“~”), it will be expanded to the path of your home directory.</dd> 
 
<dd>If the <i>filename</i> ends with a vertical bar (“|”), then <i>filename</i> is considered to be an executable program from which to read input, (e.g. “<b>source</b> <i>~/bin/myscript</i>|”).</dd> 
 
<dd>If the filename is relative and the command <b>source</b> is executed from the context of a configuration file, then the filename is interpreted relative to the directory of that configuration file. If the command is executed outside of a configuration file, e.g. from the prompt, then the filename is interpreted relative to the current working directory (see <b>cd</b> on how to change the current working directory at runtime).</dd> 
 
<dd>Note: A hook remembers the configuration file it was defined in and sets the context to that file when executing its commands. As a result a <b>source</b> command inside a hook is executed in the context of the configuration file the hook was defined in. Thus relative filenames are interpreted relative to the configuration file the hook is defined in.</dd>
</dl>

<pre><b>spam</b> <i>regex</i> <i>format</i>
<b>nospam</b> { <b>*</b> | <i>regex</i> }</pre>
<dl> 
 
<dd>NeoMutt has generalized support for external spam-scoring filters. By defining your spam <i>regex</i>s with the <b>spam</b> and <b>nospam</b> commands, you can limit, search, and sort your mail based on its spam attributes, as determined by the external filter. You also can display the spam attributes in your index display using the %H selector in the $index_format variable. (Tip: try &quot;%&lt;H?[%H] &gt;&quot; to display spam tags only when they are defined for a given message).</dd> 
 
<dd>For further information on spam-scoring filters, please consult the section “<b>Spam Detection</b>” in the NeoMutt manual.</dd>
</dl>

<pre><b>subjectrx</b> <i>regex</i> <i>replacement</i>
<b>unsubjectrx</b> { <b>*</b> | <i>regex</i> }</pre>
<dl> 
 
<dd>The <b>subjectrx</b> command specifies a regular expression which, if detected in a message subject, causes the subject to be replaced with the <i>replacement</i> value. The <i>replacement</i> is subject to substitutions in the same way as for the <b>spam</b> command: %L for the text to the left of the match, %R for text to the right of the match, and %1 for the first subgroup in the match (etc). If you simply want to erase the match, set it to “%L%R”. Any number of <b>subjectrx</b> commands may coexist.</dd> 
 
<dd>Note this well: the <i>replacement</i> value replaces the entire subject, not just the match!</dd> 
 
<dd><b>unsubjectrx</b> removes a given <b>subjectrx</b> from the substitution list. If “<b>*</b>” is used as the argument, all substitutions will be removed.</dd>
</dl>

<pre><b>subscribe-to</b> <i>imap-folder-uri</i>
<b>unsubscribe-from</b> <i>imap-folder-uri</i></pre>
<dl> 
 
<dd>Tell the IMAP server to subscribe to or unsubscribe from the folder <i>imap-folder-uri</i>. The argument must be an IMAP URI, e.g. “<b>subscribe-to</b> imaps://mail.example.org/inbox”.</dd> 
 
<dd>Subscription is an IMAP protocol feature where the server manages a list of subscribed folders. This list can be queried by clients like NeoMutt.</dd> 
 
<dd>NeoMutt uses that list in various situations, see $imap_list_subscribed and $imap_check_subscribed.</dd>
</dl>

<pre><b>timeout-hook</b> <i>command</i>
<b>startup-hook</b> <i>command</i>
<b>shutdown-hook</b> <i>command</i></pre>
<dl> 
 
<dd>The <b>Global Hooks</b> feature introduces these hooks to NeoMutt. They are called when global events take place in NeoMutt. <b>startup-hook</b> and <b>shutdown-hook</b> are most likely to be useful to users of <b>notmuch</b>(1).</dd> 
 
<dd><b>timeout-hook</b> runs a <i>command</i> periodically when NeoMutt checks for new mail. This hook is called every $timeout seconds.</dd> 
 
<dd>Before NeoMutt opens the first mailbox when first starting, NeoMutt will run the <b>startup-hook</b> for the given <i>command</i>.</dd> 
 
<dd>Before NeoMutt is about to exit, and before the mailbox is closed, NeoMutt will run the <b>shutdown-hook</b> for the given <i>command</i>.</dd>
</dl>

<pre><b>unhook</b> { <b>*</b> | <i>hook-type</i> }</pre>
<dl> 
 
<dd>This command permits you to flush hooks you have previously defined. You can either remove all hooks by giving the “<b>*</b>” character as an argument, or you can remove all hooks of a specific <i>hook-type</i> by saying something like “<b>unhook</b> <i>send-hook</i>”.</dd>
</dl> <h2>PATTERNS</h2> <h3>Pattern Modifier</h3>
<p>Many of NeoMutt's commands allow you to specify a pattern to match messages (<b>limit</b>, <b>tag-pattern</b>, <b>delete-pattern</b>, the above mentioned <b>hook</b> commands etc.). The table “<b>Pattern modifiers</b>” shows several ways to select messages.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"><b> Pattern</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~A</td> <td>all messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> =B <i>STRING</i></td> <td>messages which contain <i>STRING</i> in the whole message. If IMAP is enabled, searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally.</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> =b <i>STRING</i></td> <td>messages which contain <i>STRING</i> in the message body. If IMAP is enabled, searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally.</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~B <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in the whole message</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~b <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in the message body</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> %C <i>GROUP</i></td> <td>messages either “To:”, “Cc:” or “Bcc:” to any member of <i>GROUP</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> %c <i>GROUP</i></td> <td>messages carbon-copied to any member of <i>GROUP</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~C <i>EXPR</i></td> <td>messages either “To:”, “Cc:” or “Bcc:” <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~c <i>EXPR</i></td> <td>messages carbon-copied to <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~D</td> <td>deleted messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~d <i>MIN</i>–<i>MAX</i></td> <td>messages with “date-sent” in a date range</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> %e <i>GROUP</i></td> <td>messages which contain a member of <i>GROUP</i> in the “Sender:” field</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~E</td> <td>expired messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~e <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in the “Sender:” field</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> %f <i>GROUP</i></td> <td>messages originating from any member of <i>GROUP</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~F</td> <td>flagged messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~f <i>EXPR</i></td> <td>messages originating from <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~G</td> <td>cryptographically encrypted messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~g</td> <td>cryptographically signed messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> =h <i>STRING</i></td> <td>messages which contain <i>STRING</i> in the message header. If IMAP is enabled, searches for <i>STRING</i> on the server, rather than downloading each message and searching it locally; <i>STRING</i> must be of the form “Header: substring” (see below).</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~H <i>EXPR</i></td> <td>messages with spam attribute matching <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~h <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in the message header</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~i <i>EXPR</i></td> <td>messages which match <i>EXPR</i> in the “Message-ID:” field</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~I <i>QUERY</i></td> <td>messages whose <i>Message-ID</i> field is included in the results returned from an external search program, when the program is run with <i>QUERY</i> as its argument. See $external_search_command</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~k</td> <td>messages containing PGP key material</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~K <i>EXPR</i></td> <td>messages blind carbon-copied to <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> %L <i>GROUP</i></td> <td>messages either originated or received by any member of <i>GROUP</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~L <i>EXPR</i></td> <td>messages either originated or received by <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~l</td> <td>messages addressed to a known mailing list</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~M <i>EXPR</i></td> <td>messages which contain a mime Content-Type matching <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~m &lt;<i>MAX</i></td> <td>messages with numbers less than <i>MAX</i> <b>*</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~m &gt;<i>MIN</i></td> <td>messages with numbers greater than <i>MIN</i> <b>*</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~m <i>MIN</i>,<i>MAX</i></td> <td>messages with offsets (from selected message) in the range <i>MIN</i> to <i>MAX</i> <b>*</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~m <i>MIN</i>–<i>MAX</i></td> <td>message in the range <i>MIN</i> to <i>MAX</i> <b>*</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~m <i>N</i></td> <td>just message number <i>N</i> <b>*</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~N</td> <td>new messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~n <i>MIN</i>–<i>MAX</i></td> <td>messages with a score in the range <i>MIN</i> to <i>MAX</i> <b>**</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~O</td> <td>old messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~P</td> <td>messages from you (consults $from, <b>alternates</b>, and local account/hostname information)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~p</td> <td>messages addressed to you (consults $from, <b>alternates</b>, and local account/hostname information)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~Q</td> <td>messages which have been replied to</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~R</td> <td>read messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~r <i>MIN</i>–<i>MAX</i></td> <td>messages with “date-received” in a date range</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~S</td> <td>superseded messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~s <i>EXPR</i></td> <td>messages having <i>EXPR</i> in the “Subject:” field</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~T</td> <td>tagged messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~t <i>EXPR</i></td> <td>messages addressed to <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~U</td> <td>unread messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~u</td> <td>messages addressed to a subscribed mailing list</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~V</td> <td>cryptographically verified messages</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~v</td> <td>message is part of a collapsed thread.</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~w <i>EXPR</i></td> <td>newsgroups matching <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~X <i>MIN</i>–<i>MAX</i></td> <td>messages with <i>MIN</i> to <i>MAX</i> attachments <b>**</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~x <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in the “References:” or “In-Reply-To:” field</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~y <i>EXPR</i></td> <td>messages which contain <i>EXPR</i> in their keywords</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~Y <i>EXPR</i></td> <td>messages whose tags match <i>EXPR</i></td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~z <i>MIN</i>–<i>MAX</i></td> <td>messages with a size in the range <i>MIN</i> to <i>MAX</i> <b>**</b>) <b>***</b>)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> =/ <i>STRING</i></td> <td>IMAP custom server-side search for <i>STRING</i>. Currently only defined for Gmail. See section “<b>Gmail Patterns</b>” in NeoMutt manual.</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~=</td> <td>duplicated messages (see $duplicate_threads)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~#</td> <td>broken threads (see $strict_threads)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~$</td> <td>unreferenced message (requires threaded view)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~(<i>PATTERN</i>)</td> <td>messages in threads containing messages matching <i>PATTERN</i>, e.g. all threads containing messages from you: ~(~P)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~&lt;(<i>PATTERN</i>)</td> <td>messages whose immediate parent matches <i>PATTERN</i>, e.g. replies to your messages: ~&lt;(~P)</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="border-right-style: solid;"> ~&gt;(<i>PATTERN</i>)</td> <td>messages having an immediate child matching <i>PATTERN</i>, e.g. messages you replied to: ~&gt;(~P)</td> </tr> <tr> <td colspan="3"> Where <i>EXPR</i> is a regular expression, and <i>GROUP</i> is an address group.</td> </tr> <tr> </tr> <tr> <td> <b>*</b>)</td> <td colspan="2">The message number ranges (introduced by “<b>~m</b>”) are even more general and powerful than the other types of ranges. Read on and see section “<b>Message Ranges</b>” in manual.</td> </tr> <tr> <td> <b>**</b>)</td> <td colspan="2">The forms “&lt;<i>MAX</i>”, “&gt;<i>MIN</i>”, “<i>MIN</i>–” and “–<i>MAX</i>” are allowed, too.</td> </tr> <tr> <td> <b>***</b>)</td> <td colspan="2">The suffixes “K” and “M” are allowed to specify kilobyte and megabyte respectively.</td> </tr>
</table>
<p>Special attention has to be paid when using regular expressions inside of patterns. Specifically, NeoMutt's parser for these patterns will strip one level of backslash (“<b>\</b>”), which is normally used for quoting. If it is your intention to use a backslash in the regular expression, you will need to use two backslashes (“<b>\\</b>”) instead.</p>
<p>You can force NeoMutt to treat <i>EXPR</i> as a simple <i>STRING</i> instead of a regular expression by using “<b>=</b>” instead of “<b>~</b>” in the pattern name. For example, “<b>=b *.*</b>” will find all messages that contain the literal <i>STRING</i> “<b>*.*</b>”. Simple substring matches are less powerful than regular expressions but can be considerably faster. This is especially true for IMAP folders, because substring matches can be performed on the server instead of by fetching every message. IMAP treats “<b>=h</b>” specially: it must be of the form “Header: <i>substring</i>” and will <b>not</b> partially match header names. The <i>substring</i> part may be omitted if you simply wish to find messages containing a particular header without regard to its value.</p>
<p>Patterns matching lists of addresses (notably <b>c</b>, <b>C</b>, <b>p</b>, <b>P</b> and <b>t</b>) match if there is at least one match in the whole list. If you want to make sure that all elements of that list match, you need to prefix your pattern with “<b>^</b>”.</p>
<p>This example matches all mails which only has recipients from Germany.</p>
<dl> 
 
<dd>Matching all addresses in address lists: <b>^~C </b><i>\.de$</i></dd>
</dl>
<p>You can restrict address pattern matching to aliases that you have defined with the “<b>@</b>” modifier. This example matches messages whose recipients are all from Germany <b>and</b> who are known to your alias list.</p>
<dl> 
 
<dd>Matching restricted to aliases: <b>^@~C </b><i>\.de$</i></dd>
</dl>
<p>To match any defined alias, use a regular expression that matches <b>any</b> string. This example matches messages whose senders are known aliases.</p>
<dl> 
 
<dd>Matching any defined alias: <b>@~f </b><i>.</i></dd>
</dl> <h3>Nesting and Boolean Operators</h3>
<p>Logical AND is performed by specifying more than one criterion.</p>
<dl> 
 
<dd>For example: <b>~t </b><i>work</i><b> ~f </b><i>smith</i></dd>
</dl>
<p>would select messages which contain the word “work” in the list of recipients <b>and</b> that have the word “smith” in the “From:” header field.</p>
<p>NeoMutt also recognizes the following operators to create more complex search patterns:</p> <dl> 
<dt>• “<b>!</b>” — logical NOT operator</dt> 
 
<dt>• “<b>|</b>” — logical OR operator</dt> 
 
<dt>• “<b>()</b>” — logical grouping operator</dt> 

</dl> <p>Here is an example illustrating a complex search pattern. This pattern will select all messages which do <b>not</b> contain “work” in the “To:” <b>or</b> “Cc:” field <b>and</b> which are from “smith”.</p>
<dl> 
 
<dd>Using boolean operators in patterns: <b>!(~t </b><i>work</i><b>|~c </b><i>work</i><b>) ~f </b><i>smith</i></dd>
</dl>
<p>Here is an example using white space in the regular expression (note the “<b>'</b>” and “<b>&quot;</b>” delimiters). For this to match, the mail's subject must match the “^Junk +From +Me$” <b>and</b> it must be from either “Jim +Somebody” <b>or</b> “Ed +SomeoneElse”:</p>
<dl> 
 
<dd>Quoting regex: <i>'</i><b>~s </b><i>&quot;^Junk +From +Me$&quot;</i> <b>~f (</b><i>&quot;Jim +Somebody&quot;</i><b>|</b><i>&quot;Ed +SomeoneElse&quot;</i><b>)</b><i>'</i></dd>
</dl>
<p><b>Note</b>: If a regular expression contains parenthesis, or a vertical bar (“<b>|</b>”), you must enclose the expression in double or single quotes since those characters are also used to separate different parts of NeoMutt's pattern language.</p>
<dl> 
 
<dd>For example: <b>~f</b><i> &quot;user@</i><b>(</b><i>home\.org</i><b>|</b><i>work\.com</i><b>)</b><i>&quot;</i></dd>
</dl>
<p>Without the quotes, the parenthesis wouldn't end. This would be separated to two OR'd patterns: <b>~f</b><i> user@(home\.org</i> and <i>work\.com)</i>. They are never what you want.</p> <h3>Searching by Date</h3>
<p>NeoMutt supports two types of dates, <b>absolute</b> and <b>relative</b> for the “<b>~d</b>” and “<b>~r</b>” pattern.</p>

<pre><b>Absolute Dates</b></pre><p>Dates must be in <i>dd</i>[/<i>mm</i>[/[<i>CC</i>]<i>YY</i>]] format (day, month, century and year — all parts, with the exception of day, are optional, defaulting to the current month and year). An example of a valid range of dates is:</p><dl> 
 
<dd>Limit to messages matching: <i><b>~d</b> 20</i>/<i>1</i>/<i>95</i>-<i>31</i>/<i>10</i></dd>
</dl>
<p>Alternatively, you may use <i>YYYYMMDD</i> to specify a date.</p>
<p>When given a two-digit year, NeoMutt will interpret values less than “70” as lying in the 21st century (i.e., “38” means 2038 and not 1938, and “00” is interpreted as 2000), and values greater than or equal to “70” as lying in the 20th century.</p>
<p>If you omit the <i>MIN</i>imum (first) date, and just specify -<i>dd</i>/<i>mm</i>/<i>YY</i>, all messages before the given date will be selected. If you omit the <i>MAX</i>imum (second) date, and specify <i>dd</i>/<i>mm</i>/<i>YY</i>-, all messages after the given date will be selected. If you specify a single date with no dash (“<b>–</b>”), only messages sent/received on the given date will be selected.</p>
<p>You can add error margins to absolute dates. An error margin is a sign (“<b>+</b>” or “<b>-</b>”), followed by a digit, followed by one of the units in table “<b>Date units</b>” below. As a special case, you can replace the sign by a “<b>*</b>” character, which is equivalent to giving identical plus and minus error margins.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b> Date Unit</b></td> <td style="text-align: center;">d</td> <td style="text-align: center;">w</td> <td style="text-align: center;">m</td> <td style="text-align: center;">y</td> </tr> <tr> <td><b> Description</b></td> <td>Days</td> <td>Weeks</td> <td>Months</td> <td>Years</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td><b> Date Unit</b></td> <td style="text-align: center;">S</td> <td style="text-align: center;">M</td> <td style="text-align: center;">H</td> </tr> <tr> <td><b> Description</b></td> <td>Seconds</td> <td>Minutes</td> <td>Hours</td> </tr>
</table>
<p><b>Example</b>: To select any messages two weeks around January 15, 2001, you'd use the following pattern:</p>
<dl> 
 
<dd>Limit to messages matching: <i><b>~d</b> 15</i>/<i>1</i>/<i>2001</i><b>*</b><i>2</i><b>w</b></dd>
</dl>
<p>It is possible to give multiple error margins:</p>
<dl> 
 
<dd>which cumulate: <i><b>~d</b> 1</i>/<i>1</i>/<i>2001</i><b>-</b><i>1</i><b>w+</b><i>2</i><b>w*</b><i>3</i><b>d</b></dd>
</dl>

<pre><b>Relative Dates</b></pre><p>This type of date is relative to the current date, and may be specified as:</p><dl> 
<dt>• “<b>&lt;</b><i>offset</i>” for messages newer than <i>offset</i> units</dt> 
 
<dt>• “<b>=</b><i>offset</i>” for messages exactly <i>offset</i> units old</dt> 
 
<dt>• “<b>&gt;</b><i>offset</i>” for messages older than <i>offset</i> units</dt> 

</dl> <p><i>offset</i> is specified as a positive number with one of the units from table “<b>Date units</b>”.</p>
<p><b>Example</b>: To select messages less than 1 month old, you would use:</p>
<dl> 
 
<dd>Limit to messages matching: <b>~d &lt;</b><i>1</i><b>m</b></dd>
</dl>
<p><b>Note</b>: All dates used when searching are relative to the <b>local</b> time zone, so unless you change the setting of your $index_format to include a “<b>%[...]</b>” format, these are <b>not</b> the dates shown in the main index.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>abort_backspace</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, hitting backspace against an empty prompt aborts the prompt.   </dd></dl>
<dl> 
<dt><b>abort_key</b></dt> 
<dd> <pre>Type: string
Default: &quot;007&quot;</pre> </dd>
<dd>Specifies the key that can be used to abort prompts. The format is the same as used in &quot;bind&quot; commands. The default is equivalent to &quot;Ctrl-G&quot;. Note that the specified key should not be used in other bindings, as the abort operation has higher precedence and the binding will not have the desired effect.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set abort_key = &quot;&lt;Esc&gt;&quot;
    </pre> </dd> 
 
<dd>Please note that when using &lt;Esc&gt; as the abort key, you may also want to set the environment variable ESCDELAY to a low value or even 0 which will reduce the time that ncurses waits to distinguish singular &lt;Esc&gt; key presses from the start of a terminal escape sequence. The default time is 1000 milliseconds and thus quite noticeable.   </dd></dl>
<dl> 
<dt><b>abort_noattach</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>If set to <i>yes</i>, when composing messages containing the regular expression specified by $abort_noattach_regex and no attachments are given, composition will be aborted. If set to <i>no</i>, composing messages as such will never be aborted.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set abort_noattach_regex = &quot;\\&lt;attach(|ed|ments?)\\&gt;&quot;
    </pre>   </dd></dl>
<dl> 
<dt><b>abort_noattach_regex</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;\&lt;(attach|attached|attachments?)\&gt;&quot;</pre> </dd>
<dd>Specifies a regular expression to match against the body of the message, to determine if an attachment was mentioned but mistakenly forgotten. If it matches, $abort_noattach will be consulted to determine if message sending will be aborted.</dd> 
 
<dd>Like other regular expressions in NeoMutt, the search is case sensitive if the pattern contains at least one upper case letter, and case insensitive otherwise.   </dd></dl>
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
<dt><b>account_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>If set, this command is used to retrieve account credentials. The command is invoked passing a number of <i>--key value</i> arguments with the specifics of the account to lookup. The command writes to standard output a number of <i>key: value</i> lines. Currently supported arguments are <i>--hostname</i>, <i>--username</i>, and <i>--type</i>, where type can be any of <i>imap</i>, <i>imaps</i>, <i>pop</i>, <i>pops</i>, <i>smtp</i>, <i>smtps</i>, <i>nntp</i>, and <i>nntps</i>. Currently supported output lines are <i>login</i>, <i>username</i>, and <i>password</i>.   </dd></dl>
<dl> 
<dt><b>alias_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.neomuttrc&quot;</pre> </dd>
<dd>The default file in which to save aliases created by the &lt;create-alias&gt; function. Entries added to this file are encoded in the character set specified by $config_charset if it is <i>set</i> or the current character set otherwise.</dd> 
 
<dd><b>Note:</b> NeoMutt will not automatically source this file; you must explicitly use the &quot;source&quot; command for it to be executed in case this option points to a dedicated alias file.</dd> 
 
<dd>The default for this option is the currently used neomuttrc file, or &quot;~/.neomuttrc&quot; if no user neomuttrc was found.   </dd></dl>
<dl> 
<dt><b>alias_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%3i %f%t %-15a %-56A | %C%&gt; %Y&quot;</pre> </dd>
<dd>Specifies the format of the data displayed for the &quot;alias&quot; menu. The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are available:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Alias name</dd> 
<dt>%A</dt> 
<dd>Full Address (Name and Email)</dd> 
<dt>%C</dt> 
<dd>Comment</dd> 
<dt>%E</dt> 
<dd>Email Address</dd> 
<dt>%f</dt> 
<dd>Flags - currently, a &quot;d&quot; for an alias marked for deletion</dd> 
<dt>%i</dt> 
<dd>Index number</dd> 
<dt>%N</dt> 
<dd>Real name</dd> 
<dt>%t</dt> 
<dd>Alias is tagged (selected)</dd> 
<dt>%Y</dt> 
<dd>User-defined tags (labels)</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
<dd>For an explanation of &quot;soft-fill&quot;, see the $index_format documentation.</dd> 
 
<dd>The following sequences are deprecated; they will be removed in the future.</dd></dl> <dl> 
<dt>%c</dt> 
<dd>Use %C instead</dd> 
<dt>%n</dt> 
<dd>Use %i instead</dd> 
<dt>%r</dt> 
<dd>Use %A instead</dd>
</dl> 
<dl> 
<dt><b>alias_sort</b></dt> 
<dd> <pre>Type: sort order
Default: alias</pre> </dd>
<dd>Specifies how the entries in the &quot;alias&quot; and &quot;query&quot; menus are sorted.</dd></dl> <dl> 
<dt><b>Value</b></dt> 
<dd><b>Sort by</b></dd> 
<dt>alias</dt> 
<dd>Alias short name</dd> 
<dt>email</dt> 
<dd>Email Address</dd> 
<dt>name</dt> 
<dd>Real Name</dd> 
<dt>unsorted</dt> 
<dd>The order the Aliases were configured</dd>
</dl> <dl> 
<dt><b>Deprecated Value</b></dt> 
<dd><b>Use this instead</b></dd> 
<dt>address</dt> 
<dd>email</dd>
<dd>Prefixing the value with reverse- sorts the entries in reverse order, e.g. set alias_sort = &quot;reverse-alias&quot;</dd> 
 
<dd>Note: This also affects the entries of the address query menu, thus potentially overruling the order of entries as generated by $query_command.   </dd></dl>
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
<dd>When <i>set</i>, an arrow (&quot;-&gt;&quot;) will be used to indicate the current entry in menus instead of highlighting the whole line. On slow network or modem links this will make response faster because there is less that has to be redrawn on the screen when moving to the next or previous entries in the menu.   </dd></dl>
<dl> 
<dt><b>arrow_string</b></dt> 
<dd> <pre>Type: string
Default: &quot;-&gt;&quot;</pre> </dd>
<dd>Specifies the string of arrow_cursor when arrow_cursor enabled.   </dd></dl>
<dl> 
<dt><b>ascii_chars</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will use plain ASCII characters when displaying thread and attachment trees, instead of the default <i>ACS</i> characters.   </dd></dl>
<dl> 
<dt><b>ask_bcc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will prompt you for blind-carbon-copy (Bcc) recipients before editing an outgoing message.   </dd></dl>
<dl> 
<dt><b>ask_cc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will prompt you for carbon-copy (Cc) recipients before editing the body of an outgoing message.   </dd></dl>
<dl> 
<dt><b>ask_followup_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set, NeoMutt will prompt you for follow-up groups before editing the body of an outgoing message.   </dd></dl>
<dl> 
<dt><b>ask_x_comment_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set, NeoMutt will prompt you for x-comment-to field before editing the body of an outgoing message.   </dd></dl>
<dl> 
<dt><b>assumed_charset</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This variable is a colon-separated list of character encoding schemes for messages without character encoding indication. Header field values and message body content without character encoding indication would be assumed that they are written in one of this list. By default, all the header fields and message body without any charset indication are assumed to be in &quot;us-ascii&quot;.</dd> 
 
<dd>For example, Japanese users might prefer this:  </dd> 
 
<dd> <pre>set assumed_charset=&quot;iso-2022-jp:euc-jp:shift_jis:utf-8&quot;
    </pre> </dd> 
 
<dd>However, only the first content is valid for the message body.   </dd></dl>
<dl> 
<dt><b>attach_charset</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This variable is a colon-separated list of character encoding schemes for text file attachments. NeoMutt uses this setting to guess which encoding files being attached are encoded in to convert them to a proper character set given in $send_charset.</dd> 
 
<dd>If <i>unset</i>, the value of $charset will be used instead. For example, the following configuration would work for Japanese text handling:  </dd> 
 
<dd> <pre>set attach_charset=&quot;iso-2022-jp:euc-jp:shift_jis:utf-8&quot;
    </pre> </dd> 
 
<dd>Note: for Japanese users, &quot;iso-2022-*&quot; must be put at the head of the value as shown above if included.   </dd></dl>
<dl> 
<dt><b>attach_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%u%D%I %t%4n %T%d %&gt; [%.7m/%.10M, %.6e%&lt;C?, %C&gt;, %s] &quot;</pre> </dd>
<dd>This variable describes the format of the &quot;attachment&quot; menu. The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are understood:</dd></dl> <dl> 
<dt>%C</dt> 
<dd>Charset</dd> 
<dt>%c</dt> 
<dd>Requires charset conversion (&quot;n&quot; or &quot;c&quot;)</dd> 
<dt>%D</dt> 
<dd>Deleted flag</dd> 
<dt>%d</dt> 
<dd>Description (if none, falls back to %F)</dd> 
<dt>%e</dt> 
<dd>MIME content-transfer-encoding</dd> 
<dt>%f</dt> 
<dd>Filename</dd> 
<dt>%F</dt> 
<dd>Filename in content-disposition header (if none, falls back to %f)</dd> 
<dt>%I</dt> 
<dd>Disposition (&quot;I&quot; for inline, &quot;A&quot; for attachment)</dd> 
<dt>%m</dt> 
<dd>Major MIME type</dd> 
<dt>%M</dt> 
<dd>MIME subtype</dd> 
<dt>%n</dt> 
<dd>Attachment number</dd> 
<dt>%Q</dt> 
<dd>&quot;Q&quot;, if MIME part qualifies for attachment counting</dd> 
<dt>%s</dt> 
<dd>Size (see formatstrings-size)</dd> 
<dt>%T</dt> 
<dd>Graphic tree characters</dd> 
<dt>%t</dt> 
<dd>Tagged flag</dd> 
<dt>%u</dt> 
<dd>Unlink (=to delete) flag</dd> 
<dt>%X</dt> 
<dd>Number of qualifying MIME parts in this part and its children (please see the &quot;attachments&quot; section for possible speed effects)</dd> 
<dt>%&gt;X</dt> 
<dd>Right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>Pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>Soft-fill with character &quot;X&quot; as pad</dd>
<dd>For an explanation of &quot;soft-fill&quot;, see the $index_format documentation.   </dd></dl>
<dl> 
<dt><b>attach_save_dir</b></dt> 
<dd> <pre>Type: path
Default: &quot;./&quot;</pre> </dd>
<dd>The directory where attachments are saved.   </dd></dl>
<dl> 
<dt><b>attach_save_without_prompting</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable, when set to true, will cause attachments to be saved to the 'attach_save_dir' location without prompting the user for the filename.</dd></dl>
<dl> 
<dt><b>attach_sep</b></dt> 
<dd> <pre>Type: string
Default: &quot;\n&quot;</pre> </dd>
<dd>The separator to add between attachments when operating (saving, printing, piping, etc) on a list of tagged attachments.   </dd></dl>
<dl> 
<dt><b>attach_split</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this variable is <i>unset</i>, when operating (saving, printing, piping, etc) on a list of tagged attachments, NeoMutt will concatenate the attachments and will operate on them as a single attachment. The $attach_sep separator is added after each attachment. When <i>set</i>, NeoMutt will operate on the attachments one by one.   </dd></dl>
<dl> 
<dt><b>attribution_intro</b></dt> 
<dd> <pre>Type: string
Default: &quot;On %d, %n wrote:&quot;</pre> </dd>
<dd>This is the string that will precede a replied-to message which is quoted in the main body of the reply (this is the case when $include is set).</dd> 
 
<dd>For a full listing of defined <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>attribution_locale</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>The locale used by <a href="/docs/linux/man/3-strftime/">strftime</a>(3) to format dates in the attribution strings. Valid values are the strings your system accepts for the locale environment variable $LC_TIME.</dd> 
 
<dd>This variable is to allow the attribution date format to be customized by recipient or folder using hooks. By default, NeoMutt will use your locale environment, so there is no need to set this except to override that default.</dd> 
 
<dd>Affected variables are: $attribution_intro, $attribution_trailer, $forward_attribution_intro, $forward_attribution_trailer, $indent_string.   </dd></dl>
<dl> 
<dt><b>attribution_trailer</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Similar to the $attribution_intro variable, this is the string that will come after a replied-to message which is quoted in the main body of the reply (this is the case when $include is set).</dd> 
 
<dd>For a full listing of defined <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>auto_edit</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i> along with $edit_headers, NeoMutt will skip the initial send-menu (prompting for subject and recipients) and allow you to immediately begin editing the body of your message. The send-menu may still be accessed once you have finished editing the body of your message.</dd> 
 
<dd><b>Note:</b> when this option is <i>set</i>, you can't use send-hooks that depend on the recipients when composing a new (non-reply) message, as the initial list of recipients is empty.</dd> 
 
<dd>Also see $fast_reply.   </dd></dl>
<dl> 
<dt><b>auto_subscribe</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt assumes the presence of a List-Post header means the recipient is subscribed to the list. Unless the mailing list is in the &quot;unsubscribe&quot; or &quot;unlist&quot; lists, it will be added to the &quot;subscribe&quot; list. Parsing and checking these things slows header reading down, so this option is disabled by default.   </dd></dl>
<dl> 
<dt><b>auto_tag</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, functions in the <i>index</i> menu which affect a message will be applied to all tagged messages (if there are any). When unset, you must first use the &lt;tag-prefix&gt; function (bound to &quot;;&quot; by default) to make the next function apply to all tagged messages.   </dd></dl>
<dl> 
<dt><b>autocrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, enables autocrypt, which provides passive encryption protection with keys exchanged via headers. See &quot;autocryptdoc&quot; for more details. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_acct_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%4n %-30a %20p %10s&quot;</pre> </dd>
<dd>This variable describes the format of the &quot;autocrypt account&quot; menu. The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are understood</dd></dl> <dl> 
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
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
<dd>(Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_dir</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.mutt/autocrypt&quot;</pre> </dd>
<dd>This variable sets where autocrypt files are stored, including the GPG keyring and SQLite database. See &quot;autocryptdoc&quot; for more details. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>autocrypt_reply</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, replying to an autocrypt email automatically enables autocrypt in the reply. You may want to unset this if you're using the same key for autocrypt as normal web-of-trust, so that autocrypt isn't forced on for all encrypted replies. (Autocrypt only)   </dd></dl>
<dl> 
<dt><b>beep</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will beep when an error occurs.   </dd></dl>
<dl> 
<dt><b>beep_new</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will beep whenever it prints a message notifying you of new mail. This is independent of the setting of the $beep variable.   </dd></dl>
<dl> 
<dt><b>bounce</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether you will be asked to confirm bouncing messages. If set to <i>yes</i> you don't get asked if you want to bounce a message. Setting this variable to <i>no</i> is not generally useful, and thus not recommended, because you are unable to bounce messages.   </dd></dl>
<dl> 
<dt><b>bounce_delivered</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will include Delivered-To headers when bouncing messages. Postfix users may wish to <i>unset</i> this variable.</dd> 
 
<dd><b>Note:</b> On Debian systems, this option is unset by default in /etc/neomuttrc.   </dd></dl>
<dl> 
<dt><b>braille_friendly</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will place the cursor at the beginning of the current line in menus, even when the $arrow_cursor variable is <i>unset</i>, making it easier for blind persons using Braille displays to follow these menus. The option is <i>unset</i> by default because many visual terminals don't permit making the cursor invisible.   </dd></dl>
<dl> 
<dt><b>browser_abbreviate_mailboxes</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will abbreviate mailbox names in the browser mailbox list, using '~' and '=' shortcuts.</dd> 
 
<dd>The default &quot;alpha&quot; setting of $browser_sort uses locale-based sorting (using <a href="/docs/linux/man/3-strcoll/">strcoll</a>(3)), which ignores some punctuation. This can lead to some situations where the order doesn't make intuitive sense. In those cases, it may be desirable to <i>unset</i> this variable.   </dd></dl>
<dl> 
<dt><b>browser_sort</b></dt> 
<dd> <pre>Type: sort order
Default: alpha</pre> </dd>
<dd>Specifies how to sort entries in the file browser.</dd></dl> <dl> 
<dt><b>Value</b></dt> 
<dd><b>Sort by</b></dd> 
<dt>alpha</dt> 
<dd>Name</dd> 
<dt>count</dt> 
<dd>Total message count</dd> 
<dt>date</dt> 
<dd>Date</dd> 
<dt>desc</dt> 
<dd>Description</dd> 
<dt>size</dt> 
<dd>Count of new messages</dd> 
<dt>new</dt> 
<dd>Size</dd> 
<dt>unsorted</dt> 
<dd>Unsorted</dd>
</dl> <dl> 
<dt><b>Deprecated Value</b></dt> 
<dd><b>Use this instead</b></dd> 
<dt>unread</dt> 
<dd>new</dd>
<dd>Prefixing the value with reverse- sorts the entries in reverse order, e.g. set browser_sort = &quot;reverse-date&quot;   </dd></dl>
<dl> 
<dt><b>browser_sort_dirs_first</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If this variable is <i>set</i>, the browser will group directories before files.   </dd></dl>
<dl> 
<dt><b>catchup_newsgroup</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If this variable is <i>set</i>, NeoMutt will mark all articles in newsgroup as read when you quit the newsgroup (catchup newsgroup).   </dd></dl>
<dl> 
<dt><b>certificate_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.mutt_certificates&quot;</pre> </dd>
<dd>This variable specifies the file where the certificates you trust are saved. When an unknown certificate is encountered, you are asked if you accept it or not. If you accept it, the certificate can also be saved in this file and further connections are automatically accepted.</dd> 
 
<dd>You can also manually add CA certificates in this file. Any server certificate that is signed with one of these CA certificates is also automatically accepted.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set certificate_file=~/.neomutt/certificates
    </pre> </dd> 
 
<dd>(OpenSSL and GnuTLS only)   </dd></dl>
<dl> 
<dt><b>change_folder_next</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, the &lt;change-folder&gt; function mailbox suggestion will start at the next folder in your &quot;mailboxes&quot; list, instead of starting at the first folder in the list.   </dd></dl>
<dl> 
<dt><b>charset</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Character set your terminal uses to display and enter textual data. It is also the fallback for $send_charset.</dd> 
 
<dd>Upon startup NeoMutt tries to derive this value from environment variables such as $LC_CTYPE or $LANG.</dd> 
 
<dd><b>Note:</b> It should only be set in case NeoMutt isn't able to determine the character set used correctly.   </dd></dl>
<dl> 
<dt><b>check_mbox_size</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will use file size attribute instead of access time when checking for new mail in mbox and mmdf folders.</dd> 
 
<dd>This variable is <i>unset</i> by default and should only be enabled when new mail detection for these folder types is unreliable or doesn't work.</dd> 
 
<dd>Note that enabling this variable should happen before any &quot;mailboxes&quot; directives occur in configuration files regarding mbox or mmdf folders because NeoMutt needs to determine the initial new mail status of such a mailbox by performing a fast mailbox scan when it is defined. Afterwards the new mail status is tracked by file size changes.   </dd></dl>
<dl> 
<dt><b>check_new</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd><b>Note:</b> this option only affects <i>maildir</i> and <i>MH</i> style mailboxes.</dd> 
 
<dd>When <i>set</i>, NeoMutt will check for new mail delivered while the mailbox is open. Especially with MH mailboxes, this operation can take quite some time since it involves scanning the directory and checking each file to see if it has already been looked at. If this variable is <i>unset</i>, no check for new mail is performed while the mailbox is open.   </dd></dl>
<dl> 
<dt><b>collapse_all</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will collapse all threads when entering a folder.   </dd></dl>
<dl> 
<dt><b>collapse_flagged</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, NeoMutt will not collapse a thread if it contains any flagged messages.   </dd></dl>
<dl> 
<dt><b>collapse_unread</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, NeoMutt will not collapse a thread if it contains any unread messages.   </dd></dl>
<dl> 
<dt><b>color_directcolor</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will use and allow 24-bit colours (aka truecolor aka directcolor). For colours to work properly support from the terminal is required as well as a properly set TERM environment variable advertising the terminals directcolor capability, e.g. &quot;TERM=xterm-direct&quot;.</dd> 
 
<dd>NeoMutt tries to detect whether the terminal supports 24-bit colours and enables this variable if it does. If this fails for some reason, you can force 24-bit colours by setting this variable manually. You may also try to force a certain TERM environment variable by starting NeoMutt from a terminal as follows (this results in wrong colours if the terminal does not implement directcolors):  </dd> 
 
<dd> <pre>TERM=xterm-direct neomutt
    </pre> </dd> 
 
<dd>Note: This variable must be set before using any `color` commands.</dd></dl>
<dl> 
<dt><b>compose_confirm_detach_first</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will prompt for confirmation when trying to use &lt;detach-file&gt; on the first entry in the compose menu. This is to help prevent irreversible loss of the typed message by accidentally hitting 'D' in the menu.</dd> 
 
<dd>Note: NeoMutt only prompts for the first entry. It doesn't keep track of which message is the typed message if the entries are reordered, or if the first entry was already deleted.   </dd></dl>
<dl> 
<dt><b>compose_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;-- NeoMutt: Compose  [Approx. msg size: %l   Atts: %a]%&gt;-&quot;</pre> </dd>
<dd>Controls the format of the status line displayed in the &quot;compose&quot; menu. This string is similar to $status_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Total number of attachments</dd> 
<dt>%h</dt> 
<dd>Local hostname</dd> 
<dt>%l</dt> 
<dd>Approximate size (in bytes) of the current message (see formatstrings-size)</dd> 
<dt>%v</dt> 
<dd>NeoMutt version string</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
<dd>See the text describing the $status_format option for more information on how to set $compose_format.   </dd></dl>
<dl> 
<dt><b>compose_preview_min_rows</b></dt> 
<dd> <pre>Type: number
Default: 5</pre> </dd>
<dd>This variable specifies the minimum number of rows that have to be available for the message preview window to shown.   </dd></dl>
<dl> 
<dt><b>compose_preview_above_attachments</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Show the message preview above the attachments list. By default it is shown below it.   </dd></dl>
<dl> 
<dt><b>compose_show_preview</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will display a preview of message in the compose view.   </dd></dl>
<dl> 
<dt><b>compose_show_user_headers</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will display user-defined headers (set via my_hdr or from editing with edit-headers).   </dd></dl>
<dl> 
<dt><b>config_charset</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>When defined, NeoMutt will recode commands in rc files from this encoding to the current character set as specified by $charset and aliases written to $alias_file from the current character set.</dd> 
 
<dd>Please note that if setting $charset it must be done before setting $config_charset.</dd> 
 
<dd>Recoding should be avoided as it may render unconvertible characters as question marks which can lead to undesired side effects (for example in regular expressions).   </dd></dl>
<dl> 
<dt><b>confirm_append</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will prompt for confirmation when appending messages to an existing mailbox.   </dd></dl>
<dl> 
<dt><b>confirm_create</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will prompt for confirmation when saving messages to a mailbox which does not yet exist before creating it.   </dd></dl>
<dl> 
<dt><b>confirm_empty_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will prompt for confirmation when sending an e-mail with an empty To recipients list.   </dd></dl>
<dl> 
<dt><b>content_type</b></dt> 
<dd> <pre>Type: string
Default: &quot;text/plain&quot;</pre> </dd>
<dd>Sets the default Content-Type for the body of newly composed messages.   </dd></dl>
<dl> 
<dt><b>copy</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether or not copies of your outgoing messages will be saved for later references. Also see $record, $save_name, $force_name and &quot;fcc-hook&quot;.   </dd></dl>
<dl> 
<dt><b>copy_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether NeoMutt will weed headers when invoking the &lt;decode-copy&gt; or &lt;decode-save&gt; functions.   </dd></dl>
<dl> 
<dt><b>count_alternatives</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will recurse inside multipart/alternatives while performing attachment searching and counting(see attachments).</dd> 
 
<dd>Traditionally, multipart/alternative parts have simply represented different encodings of the main content of the email. Unfortunately, some mail clients have started to place email attachments inside one of alternatives. Setting this will allow NeoMutt to find and count matching attachments hidden there, and include them in the index via %X or through ~X pattern matching.   </dd></dl>
<dl> 
<dt><b>crypt_auto_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause NeoMutt to always attempt to PGP encrypt outgoing messages. This is probably only useful in connection to the &quot;send-hook&quot; command. It can be overridden by use of the pgp menu, when encryption is not required or signing is requested as well. If $smime_is_default is <i>set</i>, then OpenSSL is used instead to create S/MIME messages and settings can be overridden by use of the smime menu instead. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_auto_pgp</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not NeoMutt may automatically enable PGP encryption/signing for messages. See also $crypt_auto_encrypt, $crypt_reply_encrypt, $crypt_auto_sign, $crypt_reply_sign and $smime_is_default.   </dd></dl>
<dl> 
<dt><b>crypt_auto_sign</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause NeoMutt to always attempt to cryptographically sign outgoing messages. This can be overridden by use of the pgp menu, when signing is not required or encryption is requested as well. If $smime_is_default is <i>set</i>, then OpenSSL is used instead to create S/MIME messages and settings can be overridden by use of the smime menu instead of the pgp menu. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_auto_smime</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not NeoMutt may automatically enable S/MIME encryption/signing for messages. See also $crypt_auto_encrypt, $crypt_reply_encrypt, $crypt_auto_sign, $crypt_reply_sign and $smime_is_default.   </dd></dl>
<dl> 
<dt><b>crypt_chars</b></dt> 
<dd> <pre>Type: character string
Default: &quot;SPsK &quot;</pre> </dd>
<dd>Controls the characters used in cryptography flags.</dd></dl> <dl> 
<dt><b>Character</b></dt> 
<dd><b>Default</b> <b>Description</b></dd> 
<dt>1</dt> 
<dd>S The mail is signed, and the signature is successfully verified.</dd> 
<dt>2</dt> 
<dd>P The mail is PGP encrypted.</dd> 
<dt>3</dt> 
<dd>s The mail is signed.</dd> 
<dt>4</dt> 
<dd>K The mail contains a PGP public key.</dd> 
<dt>5</dt> 
<dd>&lt;space&gt; The mail has no crypto info.</dd>
</dl> 
<dl> 
<dt><b>crypt_confirm_hook</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If set, then you will be prompted for confirmation of keys when using the <i>crypt-hook</i> command. If unset, no such confirmation prompt will be presented. This is generally considered unsafe, especially where typos are concerned.   </dd></dl>
<dl> 
<dt><b>crypt_opportunistic_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause NeoMutt to automatically enable and disable encryption, based on whether all message recipient keys can be located by NeoMutt.</dd> 
 
<dd>When this option is enabled, NeoMutt will enable/disable encryption each time the TO, CC, and BCC lists are edited. If $edit_headers is set, NeoMutt will also do so each time the message is edited.</dd> 
 
<dd>While this is set, encryption can't be manually enabled/disabled. The pgp or smime menus provide a selection to temporarily disable this option for the current message.</dd> 
 
<dd>If $crypt_auto_encrypt or $crypt_reply_encrypt enable encryption for a message, this option will be disabled for that message. It can be manually re-enabled in the pgp or smime menus. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_opportunistic_encrypt_strong_keys</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, this modifies the behavior of $crypt_opportunistic_encrypt to only search for &quot;strong keys&quot;, that is, keys with full validity according to the web-of-trust algorithm. A key with marginal or no validity will not enable opportunistic encryption.</dd> 
 
<dd>For S/MIME, the behavior depends on the backend. Classic S/MIME will filter for certificates with the 't'(trusted) flag in the .index file. The GPGME backend will use the same filters as with OpenPGP, and depends on GPGME's logic for assigning the GPGME_VALIDITY_FULL and GPGME_VALIDITY_ULTIMATE validity flag.   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_read</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When set, NeoMutt will display protected headers (&quot;Memory Hole&quot;) in the pager, When set, NeoMutt will display protected headers in the pager, and will update the index and header cache with revised headers.</dd> 
 
<dd>Protected headers are stored inside the encrypted or signed part of an email, to prevent disclosure or tampering. For more information see https://github.com/autocrypt/protected-headers Currently NeoMutt only supports the Subject header.</dd> 
 
<dd>Encrypted messages using protected headers often substitute the exposed Subject header with a dummy value (see $crypt_protected_headers_subject). NeoMutt will update its concept of the correct subject <b>after</b> the message is opened, i.e. via the &lt;display-message&gt; function. If you reply to a message before opening it, NeoMutt will end up using the dummy Subject header, so be sure to open such a message first. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_save</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When $crypt_protected_headers_read is set, and a message with a protected Subject is opened, NeoMutt will save the updated Subject into the header cache by default. This allows searching/limiting based on the protected Subject header if the mailbox is re-opened, without having to re-open the message each time. However, for mbox/mh mailbox types, or if header caching is not set up, you would need to re-open the message each time the mailbox was reopened before you could see or search/limit on the protected subject again.</dd> 
 
<dd>When this variable is set, NeoMutt additionally saves the protected Subject back <b>in the clear-text message headers</b>. This provides better usability, but with the tradeoff of reduced security. The protected Subject header, which may have previously been encrypted, is now stored in clear-text in the message headers. Copying the message elsewhere, via NeoMutt or external tools, could expose this previously encrypted data. Please make sure you understand the consequences of this before you enable this variable. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_subject</b></dt> 
<dd> <pre>Type: string
Default: &quot;...&quot;</pre> </dd>
<dd>When $crypt_protected_headers_write is set, and the message is marked for encryption, this will be substituted into the Subject field in the message headers.</dd> 
 
<dd>To prevent a subject from being substituted, unset this variable, or set it to the empty string. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_weed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether NeoMutt will weed protected header fields. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_protected_headers_write</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When set, NeoMutt will generate protected headers for signed and encrypted emails.</dd> 
 
<dd>Protected headers are stored inside the encrypted or signed part of an email, to prevent disclosure or tampering. For more information see https://github.com/autocrypt/protected-headers</dd> 
 
<dd>Currently NeoMutt only supports the Subject header. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_reply_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL encrypt replies to messages which are encrypted. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_reply_sign</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL sign replies to messages which are signed.</dd> 
 
<dd><b>Note:</b> this does not work on messages that are encrypted <i>and</i> signed! (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_reply_sign_encrypted</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, automatically PGP or OpenSSL sign replies to messages which are encrypted. This makes sense in combination with $crypt_reply_encrypt, because it allows you to sign all messages which are automatically encrypted. This works around the problem noted in $crypt_reply_sign, that NeoMutt is not able to find out whether an encrypted message is also signed. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_encryption_info</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will include an informative block before an encrypted part, with details about the encryption. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_timestamp</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will include a time stamp in the lines surrounding PGP or S/MIME output, so spoofing such lines is more difficult. If you are using colors to mark these lines, and rely on these, you may <i>unset</i> this setting. (Crypto only)   </dd></dl>
<dl> 
<dt><b>crypt_use_gpgme</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls the use of the GPGME-enabled crypto backends. If it is <i>set</i> and NeoMutt was built with GPGME support, the gpgme code for S/MIME and PGP will be used instead of the classic code. Note that you need to set this option in .neomuttrc; it won't have any effect when used interactively.</dd> 
 
<dd>Note that the GPGME backend does not support creating old-style inline (traditional) PGP encrypted or signed messages (see $pgp_auto_inline).   </dd></dl>
<dl> 
<dt><b>crypt_use_pka</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether NeoMutt uses PKA (see http://www.g10code.de/docs/pka-intro.de.pdf) during signature verification (only supported by the GPGME backend).   </dd></dl>
<dl> 
<dt><b>crypt_verify_sig</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>If <i>&quot;yes&quot;</i>, always attempt to verify PGP or S/MIME signatures. If <i>&quot;ask-*&quot;</i>, ask whether or not to verify the signature. If <i>&quot;no&quot;</i>, never attempt to verify cryptographic signatures. (Crypto only)   </dd></dl>
<dl> 
<dt><b>date_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;!%a, %b %d, %Y at %I:%M:%S%p %Z&quot;</pre> </dd>
<dd>Instead of using $date_format it is encouraged to use &quot;%[fmt]&quot; directly in the corresponding format strings, where &quot;fmt&quot; is the value of $date_format. This allows for a more fine grained control of the different menu needs.</dd> 
 
<dd>This variable controls the format of the date printed by the &quot;%d&quot; sequence in $index_format. This is passed to the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function to process the date, see the man page for the proper syntax.</dd> 
 
<dd>Unless the first character in the string is a bang (&quot;!&quot;), the month and week day names are expanded according to the locale. If the first character in the string is a bang, the bang is discarded, and the month and week day names in the rest of the string are expanded in the <i>C</i> locale (that is in US English).</dd> 
 
<dd>Format strings using this variable are:</dd> 
 
<dd>UI: $folder_format, $index_format, $mailbox_folder_format, $message_format.IP Composing: $attribution_intro, $forward_attribution_intro, $forward_attribution_trailer, $forward_format, $indent_string.</dd></dl>
<dl> 
<dt><b>debug_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.neomuttdebug&quot;</pre> </dd>
<dd>Debug logging is controlled by the variables $debug_file and $debug_level. $debug_file specifies the root of the filename. NeoMutt will add &quot;0&quot; to the end. Each time NeoMutt is run with logging enabled, the log files are rotated. A maximum of five log files are kept, numbered 0 (most recent) to 4 (oldest).</dd> 
 
<dd>This option can be enabled on the command line, &quot;neomutt -l mylog&quot;</dd> 
 
<dd>See also: $debug_level   </dd></dl>
<dl> 
<dt><b>debug_level</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Debug logging is controlled by the variables $debug_file and $debug_level.</dd> 
 
<dd>The debug level controls how much information is saved to the log file. If you have a problem with NeoMutt, then enabling logging may help find the cause. Levels 1-3 will usually provide enough information for writing a bug report. Levels 4,5 will be extremely verbose.</dd> 
 
<dd>Warning: Logging at high levels may save private information to the file.</dd> 
 
<dd>This option can be enabled on the command line, &quot;neomutt -d 2&quot;</dd> 
 
<dd>See also: $debug_file   </dd></dl>
<dl> 
<dt><b>default_hook</b></dt> 
<dd> <pre>Type: string
Default: &quot;~f %s !~P | (~P ~C %s)&quot;</pre> </dd>
<dd>This variable controls how some hooks are interpreted if their pattern is a plain string or a regex. i.e. they don't contain a pattern, like ~f</dd> 
 
<dd>The hooks are: fcc-hook, fcc-save-hook, index-format-hook, message-hook, reply-hook, save-hook, send-hook and send2-hook.</dd> 
 
<dd>The hooks are expanded when they are declared, so a hook will be interpreted according to the value of this variable at the time the hook is declared.</dd> 
 
<dd>The default value matches if the message is either from a user matching the regular expression given, or if it is from you (if the from address matches &quot;alternates&quot;) and is to or cc'ed to a user matching the given regular expression.   </dd></dl>
<dl> 
<dt><b>delete</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not messages are really deleted when closing or synchronizing a mailbox. If set to <i>yes</i>, messages marked for deleting will automatically be purged without prompting. If set to <i>no</i>, messages marked for deletion will be kept in the mailbox.   </dd></dl>
<dl> 
<dt><b>delete_untag</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this option is <i>set</i>, NeoMutt will untag messages when marking them for deletion. This applies when you either explicitly delete a message, or when you save it to another folder.   </dd></dl>
<dl> 
<dt><b>devel_security</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If this option is <i>set</i>, NeoMutt will enable the <b>Security</b> development features. See: https://github.com/neomutt/neomutt/discussions/4251   </dd></dl>
<dl> 
<dt><b>digest_collapse</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this option is <i>set</i>, NeoMutt's received-attachments menu will not show the subparts of individual messages in a multipart/digest. To see these subparts, press &quot;v&quot; on that menu.   </dd></dl>
<dl> 
<dt><b>display_filter</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>When set, specifies a command used to filter messages. When a message is viewed it is passed as standard input to $display_filter, and the filtered message is read from the standard output.</dd> 
 
<dd>When preparing the message, NeoMutt inserts some escape sequences into the text. They are of the form: &lt;esc&gt;]9;XXX&lt;bel&gt; where &quot;XXX&quot; is a random 64-bit number.</dd> 
 
<dd>If these escape sequences interfere with your filter, they can be removed using a tool like ansifilter or sed 's/^\x1b]9;[0-9]\+\x7//'</dd> 
 
<dd>If they are removed, then PGP and MIME headers will no longer be coloured. This can be fixed by adding this to your config: color body magenta default '^\[-- .* --\]$'.   </dd></dl>
<dl> 
<dt><b>dsn_notify</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable sets the request for when notification is returned. The string consists of a comma separated list (no spaces!) of one or more of the following: <i>never</i>, to never request notification, <i>failure</i>, to request notification on transmission failure, <i>delay</i>, to be notified of message delays, <i>success</i>, to be notified of successful transmission.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set dsn_notify=&quot;failure,delay&quot;
    </pre> </dd> 
 
<dd><b>Note:</b> when using $sendmail for delivery, you should not enable this unless you are either using Sendmail 8.8.x or greater or a MTA providing a <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)-compatible interface supporting the -N option for DSN. For SMTP delivery, DSN support is auto-detected so that it depends on the server whether DSN will be used or not.   </dd></dl>
<dl> 
<dt><b>dsn_return</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable controls how much of your message is returned in DSN messages. It may be set to either <i>hdrs</i> to return just the message header, or <i>full</i> to return the full message.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set dsn_return=hdrs
    </pre> </dd> 
 
<dd><b>Note:</b> when using $sendmail for delivery, you should not enable this unless you are either using Sendmail 8.8.x or greater or a MTA providing a <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)-compatible interface supporting the -R option for DSN. For SMTP delivery, DSN support is auto-detected so that it depends on the server whether DSN will be used or not.   </dd></dl>
<dl> 
<dt><b>duplicate_threads</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether NeoMutt, when $sort is set to <i>threads</i>, threads messages with the same Message-Id together. If it is <i>set</i>, it will indicate that it thinks they are duplicates of each other with an equals sign in the thread tree.   </dd></dl>
<dl> 
<dt><b>edit_headers</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option allows you to edit the header of your outgoing messages along with the body of your message.</dd> 
 
<dd>Although the compose menu may have localized header labels, the labels passed to your editor will be standard RFC2822 headers, (e.g. To:, Cc:, Subject:). Headers added in your editor must also be RFC2822 headers, or one of the pseudo headers listed in &quot;edit-header&quot;. NeoMutt will not understand localized header labels, just as it would not when parsing an actual email.</dd> 
 
<dd><b>Note</b> that changes made to the References: and Date: headers are ignored for interoperability reasons.   </dd></dl>
<dl> 
<dt><b>editor</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies which editor is used by NeoMutt. It defaults to the value of the $VISUAL, or $EDITOR, environment variable, or to the string &quot;/usr/bin/editor&quot; if neither of those are set.</dd> 
 
<dd>The $editor string may contain a <i>%s</i> escape, which will be replaced by the name of the file to be edited. If the <i>%s</i> escape does not appear in $editor, a space and the name to be edited are appended.</dd> 
 
<dd>The resulting string is then executed by running  </dd> 
 
<dd> <pre>sh -c 'string'
    </pre> </dd> 
 
<dd>where <i>string</i> is the expansion of $editor described above.   </dd></dl>
<dl> 
<dt><b>empty_subject</b></dt> 
<dd> <pre>Type: string
Default: &quot;Re: your mail&quot;</pre> </dd>
<dd>This variable specifies the subject to be used when replying to an email with an empty subject. It defaults to &quot;Re: your mail&quot;.   </dd></dl>
<dl> 
<dt><b>encode_from</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will quoted-printable encode messages when they contain the string &quot;From &quot; (note the trailing space) in the beginning of a line. This is useful to avoid the tampering certain mail delivery and transport agents tend to do with messages (in order to prevent tools from misinterpreting the line as a mbox message separator).   </dd></dl>
<dl> 
<dt><b>entropy_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>The file which includes random data that is used to initialize SSL library functions. (OpenSSL only)   </dd></dl>
<dl> 
<dt><b>envelope_from_address</b></dt> 
<dd> <pre>Type: e-mail address
Default: &quot;&quot;</pre> </dd>
<dd>Manually sets the <i>envelope</i> sender for outgoing messages. This value is ignored if $use_envelope_from is <i>unset</i>.   </dd></dl>
<dl> 
<dt><b>external_search_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>If set, contains the name of the external program used by &quot;~I&quot; patterns. This will usually be a wrapper script around mairix, mu, or similar indexers other than notmuch (for which there is optional special support).</dd> 
 
<dd>Here is an example how it works. Let's assume $external_search_command is set to &quot;mairix_filter&quot;, and mairix_filter is a script which runs the old but well loved mairix indexer with the arguments given to mairix_filter, in the &quot;raw&quot; mode of mairix, producing on the standard output a list of Message-IDs, one per line.</dd> 
 
<dd>If possible, it also filters down the results coming from mairix such that only messages in the current folder remain. It can do this because it gets a hidden first argument which is the path to the folder. (This can be the type of clean and simple script called a <i>one-liner</i>.)</dd> 
 
<dd>Now if NeoMutt gets a limit or tag command followed by the pattern &quot;~I '-t s:bleeping='&quot;, mairix_filter runs mairix with the arguments from inside the quotes (the quotes are needed because of the space after &quot;-t&quot;), mairix finds all messages with &quot;bleeping&quot; in the Subject plus all messages sharing threads with these and outputs their file names, and mairix_filter translates the file names into Message-IDs. Finally, NeoMutt reads the Message-IDs and targets the matching messages with the command given to it.</dd> 
 
<dd>You, the user, still have to rewrite the mairix_filter script to match the behavior of your indexer, but this should help users of indexers other than notmuch to integrate them cleanly with NeoMutt.   </dd></dl>
<dl> 
<dt><b>fast_reply</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the initial prompt for recipients (to, cc, bcc) and subject are skipped when the relevant information is already provided. These cases include replying to messages and passing the relevant command line arguments. The initial prompt for recipients is also skipped when composing a new message to the current message sender, while the initial prompt for subject is also skipped when forwarding messages.</dd> 
 
<dd><b>Note:</b> this variable has no effect when the $auto_edit variable is <i>set</i>.</dd> 
 
<dd>See also: $auto_edit, $edit_headers, $ask_cc, $ask_bcc   </dd></dl>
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
 
<dd>See also $pgp_self_encrypt, $smime_self_encrypt   </dd></dl>
<dl> 
<dt><b>flag_chars</b></dt> 
<dd> <pre>Type: character string
Default: &quot;*!DdrONon- &quot;</pre> </dd>
<dd>Controls the characters used in several flags.</dd></dl> <dl> 
<dt><b>Character</b></dt> 
<dd><b>Default</b> <b>Description</b></dd> 
<dt>1</dt> 
<dd>* The mail is tagged.</dd> 
<dt>2</dt> 
<dd>! The mail is flagged as important.</dd> 
<dt>3</dt> 
<dd>D The mail is marked for deletion.</dd> 
<dt>4</dt> 
<dd>d The mail has attachments marked for deletion.</dd> 
<dt>5</dt> 
<dd>r The mail has been replied to.</dd> 
<dt>6</dt> 
<dd>O The mail is Old (Unread but seen).</dd> 
<dt>7</dt> 
<dd>N The mail is New (Unread but not seen).</dd> 
<dt>8</dt> 
<dd>o The mail thread is Old (Unread but seen).</dd> 
<dt>9</dt> 
<dd>n The mail thread is New (Unread but not seen).</dd> 
<dt>10</dt> 
<dd>- The mail is read - %S expando.</dd> 
<dt>11</dt> 
<dd>&lt;space&gt; The mail is read - %Z expando.</dd>
</dl> 
<dl> 
<dt><b>flag_safe</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set, flagged messages can't be deleted.   </dd></dl>
<dl> 
<dt><b>folder</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;~/Mail&quot;</pre> </dd>
<dd>Specifies the default location of your mailboxes. A &quot;+&quot; or &quot;=&quot; at the beginning of a pathname will be expanded to the value of this variable. Note that if you change this variable (from the default) value you need to make sure that the assignment occurs <i>before</i> you use &quot;+&quot; or &quot;=&quot; for any other variables since expansion takes place when handling the &quot;mailboxes&quot; command.   </dd></dl>
<dl> 
<dt><b>folder_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%2C %t %N %F %2l %-8.8u %-8.8g %8s %d %i&quot;</pre> </dd>
<dd>This variable allows you to customize the file browser display to your personal taste. This string is similar to $index_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd> <p>Alert: 1 if user is notified of new mail</p> </dd> 
<dt>%C</dt> 
<dd> <p>Current file number</p> </dd> 
<dt>%d</dt> 
<dd> <p>Date/time folder was last modified</p> </dd> 
<dt>%D</dt> 
<dd> <p>Date/time folder was last modified using $date_format. It is encouraged to use &quot;%[fmt]&quot; instead, where &quot;fmt&quot; is the value of $date_format.</p> </dd> 
<dt>%f</dt> 
<dd> <p>Filename (&quot;/&quot; is appended to directory names, &quot;@&quot; to symbolic links and &quot;*&quot; to executable files)</p> </dd> 
<dt>%F</dt> 
<dd> <p>File permissions</p> </dd> 
<dt>%g</dt> 
<dd> <p>Group name (or numeric gid, if missing)</p> </dd> 
<dt>%i</dt> 
<dd> <p>Description of the folder</p> </dd> 
<dt>%l</dt> 
<dd> <p>Number of hard links</p> </dd> 
<dt>%m</dt> 
<dd>* Number of messages in the mailbox</dd> 
<dt>%n</dt> 
<dd>* Number of unread messages in the mailbox</dd> 
<dt>%N</dt> 
<dd> <p>&quot;N&quot; if mailbox has new mail, &quot; &quot; (space) otherwise</p> </dd> 
<dt>%p</dt> 
<dd> <p>Poll: 1 if Mailbox is checked for new mail</p> </dd> 
<dt>%s</dt> 
<dd> <p>Size in bytes (see formatstrings-size)</p> </dd> 
<dt>%t</dt> 
<dd> <p>&quot;*&quot; if the file is tagged, blank otherwise</p> </dd> 
<dt>%u</dt> 
<dd> <p>Owner name (or numeric uid, if missing)</p> </dd> 
<dt>%[fmt]</dt> 
<dd> <p>Date/time folder was last modified using an <a href="/docs/linux/man/3-strftime/">strftime</a>(3) expression</p> </dd> 
<dt>%&gt;X</dt> 
<dd> <p>Right justify the rest of the string and pad with character &quot;X&quot;</p> </dd> 
<dt>%|X</dt> 
<dd> <p>Pad to the end of the line with character &quot;X&quot;</p> </dd> 
<dt>%*X</dt> 
<dd> <p>Soft-fill with character &quot;X&quot; as pad</p> </dd>
<dd>For an explanation of &quot;soft-fill&quot;, see the $index_format documentation.</dd> 
 
<dd>* = can be optionally printed if nonzero</dd> 
 
<dd>%m, %n, and %N only work for monitored mailboxes. %m requires $mail_check_stats to be set. %n requires $mail_check_stats to be set (except for IMAP mailboxes).   </dd></dl>
<dl> 
<dt><b>followup_to</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether or not the &quot;Mail-Followup-To:&quot; header field is generated when sending mail. When <i>set</i>, NeoMutt will generate this field when you are replying to a known mailing list, specified with the &quot;subscribe&quot; or &quot;lists&quot; commands.</dd> 
 
<dd>This field has two purposes. First, preventing you from receiving duplicate copies of replies to messages which you send to mailing lists, and second, ensuring that you do get a reply separately for any messages sent to known lists to which you are not subscribed.</dd> 
 
<dd>The header will contain only the list's address for subscribed lists, and both the list address and your own email address for unsubscribed lists. Without this header, a group reply to your message sent to a subscribed list will be sent to both the list and your address, resulting in two copies of the same email for you.   </dd></dl>
<dl> 
<dt><b>followup_to_poster</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If this variable is <i>set</i> and the keyword &quot;poster&quot; is present in <i>Followup-To</i> header, follow-up to newsgroup function is not permitted. The message will be mailed to the submitter of the message via mail.   </dd></dl>
<dl> 
<dt><b>force_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable is similar to $save_name, except that NeoMutt will store a copy of your outgoing message by the username of the address you are sending to even if that mailbox does not exist.</dd> 
 
<dd>Also see the $record variable.   </dd></dl>
<dl> 
<dt><b>forward_attachments</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>When forwarding inline (i.e. $mime_forward <i>unset</i> or answered with &quot;no&quot; and $forward_decode <i>set</i>), attachments which cannot be decoded in a reasonable manner will be attached to the newly composed message if this quadoption is <i>set</i> or answered with &quot;yes&quot;.   </dd></dl>
<dl> 
<dt><b>forward_attribution_intro</b></dt> 
<dd> <pre>Type: string
Default: &quot;----- Forwarded message from %f -----&quot;</pre> </dd>
<dd>This is the string that will precede a message which has been forwarded in the main body of a message (when $mime_forward is unset). For a full listing of defined <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>forward_attribution_trailer</b></dt> 
<dd> <pre>Type: string
Default: &quot;----- End forwarded message -----&quot;</pre> </dd>
<dd>This is the string that will follow a message which has been forwarded in the main body of a message (when $mime_forward is unset). For a full listing of defined <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences see the section on $index_format. See also $attribution_locale.   </dd></dl>
<dl> 
<dt><b>forward_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the decoding of complex MIME messages into text/plain when forwarding a message. The message header is also RFC2047 decoded. This variable is only used, if $mime_forward is <i>unset</i>, otherwise $mime_forward_decode is used instead.   </dd></dl>
<dl> 
<dt><b>forward_decrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the handling of encrypted messages when forwarding a message. When <i>set</i>, the outer layer of encryption is stripped off. This variable is only used if $mime_forward is <i>set</i> and $mime_forward_decode is <i>unset</i>.   </dd></dl>
<dl> 
<dt><b>forward_edit</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This quadoption controls whether or not the user is automatically placed in the editor when forwarding messages. For those who always want to forward with no modification, use a setting of &quot;no&quot;.   </dd></dl>
<dl> 
<dt><b>forward_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;[%a: %s]&quot;</pre> </dd>
<dd>This variable controls the default subject when forwarding a message. It uses the same format sequences as the $index_format variable.   </dd></dl>
<dl> 
<dt><b>forward_quote</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, forwarded messages included in the main body of the message (when $mime_forward is <i>unset</i>) will be quoted using $indent_string.   </dd></dl>
<dl> 
<dt><b>forward_references</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, forwarded messages set the &quot;In-Reply-To:&quot; and &quot;References:&quot; headers in the same way as normal replies would. Hence the forwarded message becomes part of the original thread instead of starting a new one.   </dd></dl>
<dl> 
<dt><b>from</b></dt> 
<dd> <pre>Type: e-mail address
Default: &quot;&quot;</pre> </dd>
<dd>When <i>set</i>, this variable contains a default &quot;from&quot; address. It can be overridden using &quot;my_hdr&quot; (including from a &quot;send-hook&quot;) and $reverse_name. This variable is ignored if $use_from is <i>unset</i>.</dd> 
 
<dd>If not specified, then it may be read from the environment variable $EMAIL.   </dd></dl>
<dl> 
<dt><b>from_chars</b></dt> 
<dd> <pre>Type: character string
Default: &quot;&quot;</pre> </dd>
<dd>Controls the character used to prefix the %F and %L fields in the index.</dd></dl> <dl> 
<dt><b>Character</b></dt> 
<dd><b>Description</b></dd> 
<dt>1</dt> 
<dd>Mail is written by you and has a To address, or has a known mailing list in the To address.</dd> 
<dt>2</dt> 
<dd>Mail is written by you and has a Cc address, or has a known mailing list in the Cc address.</dd> 
<dt>3</dt> 
<dd>Mail is written by you and has a Bcc address.</dd> 
<dt>4</dt> 
<dd>All remaining cases.</dd>
<dd>If this is empty or unset (default), the traditional long &quot;To &quot;, &quot;Cc &quot; and &quot;Bcc &quot; prefixes are used. If set but too short to include a character for a particular case, a single space will be prepended to the field. To prevent any prefix at all from being added in a particular case, use the special value CR (aka ^M) for the corresponding character.</dd> 
 
<dd>This slightly odd interface is necessitated by NeoMutt's handling of string variables; one can't tell a variable that is unset from one that is set to the empty string.   </dd></dl>
<dl> 
<dt><b>gecos_mask</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;^[^,]*&quot;</pre> </dd>
<dd>A regular expression used by NeoMutt to parse the GECOS field of a password entry when expanding the alias. The default value will return the string up to the first &quot;,&quot; encountered. If the GECOS field contains a string like &quot;lastname, firstname&quot; then you should set it to &quot;.*&quot;.</dd> 
 
<dd>This can be useful if you see the following behavior: you address an e-mail to user ID &quot;stevef&quot; whose full name is &quot;Steve Franklin&quot;. If NeoMutt expands &quot;stevef&quot; to '&quot;Franklin&quot; stevef@foo.bar' then you should set the $gecos_mask to a regular expression that will match the whole name so NeoMutt will expand &quot;Franklin&quot; to &quot;Franklin, Steve&quot;.   </dd></dl>
<dl> 
<dt><b>greeting</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>When set, this is the string that will precede every message as a greeting phrase to the recipients.</dd> 
 
<dd>&quot;Format strings&quot; are similar to the strings used in the &quot;C&quot; function printf to format output (see the man page for more detail). The following sequences are defined in NeoMutt:</dd></dl> <dl> 
<dt>%n</dt> 
<dd>Recipient's real name</dd> 
<dt>%u</dt> 
<dd>User (login) name of recipient</dd> 
<dt>%v</dt> 
<dd>First name of recipient</dd>
</dl> 
<dl> 
<dt><b>group_index_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%4C %M%N %5s  %-45.45f %d&quot;</pre> </dd>
<dd>This variable allows you to customize the newsgroup browser display to your personal taste. This string is similar to &quot;index_format&quot;, but has its own set of printf()-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Alert: 1 if user is notified of new mail</dd> 
<dt>%C</dt> 
<dd>Current newsgroup number</dd> 
<dt>%d</dt> 
<dd>Description of newsgroup (becomes from server)</dd> 
<dt>%f</dt> 
<dd>Newsgroup name</dd> 
<dt>%M</dt> 
<dd>- if newsgroup not allowed for direct post (moderated for example)</dd> 
<dt>%N</dt> 
<dd>N if newsgroup is new, u if unsubscribed, blank otherwise</dd> 
<dt>%n</dt> 
<dd>Number of new articles in newsgroup</dd> 
<dt>%p</dt> 
<dd>Poll: 1 if Mailbox is checked for new mail</dd> 
<dt>%s</dt> 
<dd>Number of unread articles in newsgroup</dd> 
<dt>%&gt;X</dt> 
<dd>Right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>Pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>Soft-fill with character &quot;X&quot; as pad</dd>
</dl> 
<dl> 
<dt><b>hdrs</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, the header fields normally added by the &quot;my_hdr&quot; command are not created. This variable <i>must</i> be unset before composing a new message or replying in order to take effect. If <i>set</i>, the user defined header fields are added to every new message.   </dd></dl>
<dl> 
<dt><b>header</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, this variable causes NeoMutt to include the header of the message you are replying to into the edit buffer. The $weed setting applies.   </dd></dl>
<dl> 
<dt><b>header_cache</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>This variable points to the header cache database. If the path points to an existing directory, NeoMutt will create a dedicated header cache database per folder. Otherwise, the path points to a regular file, which will be created as needed and used as a shared global header cache for all folders. By default it is <i>unset</i> so no header caching will be used.</dd> 
 
<dd>Header caching can greatly improve speed when opening POP, IMAP MH or Maildir folders, see &quot;caching&quot; in the NeoMutt Guide for details.   </dd></dl>
<dl> 
<dt><b>header_cache_backend</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies the header cache backend. If no backend is specified, the first available backend will be used in the following order: tokyocabinet, kyotocabinet, qdbm, rocksdb, gdbm, bdb, tdb, lmdb.   </dd></dl>
<dl> 
<dt><b>header_cache_compress_level</b></dt> 
<dd> <pre>Type: number
Default: 1</pre> </dd>
<dd>When NeoMutt is compiled with lz4, zstd or zlib, this option can be used to setup the compression level.   </dd></dl>
<dl> 
<dt><b>header_cache_compress_method</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>When NeoMutt is compiled with lz4, zstd or zlib, the header cache backend can use these compression methods for compressing the cache files. This results in much smaller cache file sizes and may even improve speed.   </dd></dl>
<dl> 
<dt><b>header_color_partial</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, color header regexes behave like color body regexes: color is applied to the exact text matched by the regex. When <i>unset</i>, color is applied to the entire header.</dd> 
 
<dd>One use of this option might be to apply color to just the header labels.</dd> 
 
<dd>See &quot;color&quot; for more details.   </dd></dl>
<dl> 
<dt><b>help</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, help lines describing the bindings for the major functions provided by each menu are displayed on the first line of the screen.</dd> 
 
<dd><b>Note:</b> The binding will not be displayed correctly if the function is bound to a sequence rather than a single keystroke. Also, the help line may not be updated if a binding is changed while NeoMutt is running. Since this variable is primarily aimed at new users, neither of these should present a major problem.   </dd></dl>
<dl> 
<dt><b>hidden_host</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will skip the host name part of $hostname variable when adding the domain part to addresses.   </dd></dl>
<dl> 
<dt><b>hidden_tags</b></dt> 
<dd> <pre>Type: string list
Default: &quot;unread,draft,flagged,passed,replied,attachment,signed,encrypted&quot;</pre> </dd>
<dd>This variable specifies a list of comma-separated private notmuch/imap tags which should not be printed on screen.   </dd></dl>
<dl> 
<dt><b>hide_limited</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not show the presence of messages that are hidden by limiting, in the thread tree.   </dd></dl>
<dl> 
<dt><b>hide_missing</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not show the presence of missing messages in the thread tree.   </dd></dl>
<dl> 
<dt><b>hide_thread_subject</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not show the subject of messages in the thread tree that have the same subject as their parent or closest previously displayed sibling.   </dd></dl>
<dl> 
<dt><b>hide_top_limited</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not show the presence of messages that are hidden by limiting, at the top of threads in the thread tree. Note that when $hide_limited is <i>set</i>, this option will have no effect.   </dd></dl>
<dl> 
<dt><b>hide_top_missing</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not show the presence of missing messages at the top of threads in the thread tree. Note that when $hide_missing is <i>set</i>, this option will have no effect.   </dd></dl>
<dl> 
<dt><b>history</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>This variable controls the size (in number of strings remembered) of the string history buffer per category. The buffer is cleared each time the variable is set.</dd> 
 
<dd>Note that strings (e.g. commands) starting with a space are never recorded in the history. This is for example useful to prevent leaking sensitive information into the history file or for one off tests.</dd> 
 
<dd>Also note that a string is not added to the history if it exactly matches its immediate predecessor, e.g. executing the same command twice in a row results in only one copy being added to the history. To prevent duplicates over all entries use $history_remove_dups.   </dd></dl>
<dl> 
<dt><b>history_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.mutthistory&quot;</pre> </dd>
<dd>The file in which NeoMutt will save its history.</dd> 
 
<dd>Also see $save_history.   </dd></dl>
<dl> 
<dt><b>history_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%s&quot;</pre> </dd>
<dd>Controls the format of the entries of the history list. This string is similar to $index_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%C</dt> 
<dd>Line number</dd> 
<dt>%s</dt> 
<dd>History match</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
</dl> 
<dl> 
<dt><b>history_remove_dups</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, all of the string history will be scanned for duplicates when a new entry is added. Duplicate entries in the $history_file will also be removed when it is periodically compacted.   </dd></dl>
<dl> 
<dt><b>honor_disposition</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not display attachments with a disposition of &quot;attachment&quot; inline even if it could render the part to plain text. These MIME parts can only be viewed from the attachment menu.</dd> 
 
<dd>If <i>unset</i>, NeoMutt will render all MIME parts it can properly transform to plain text.   </dd></dl>
<dl> 
<dt><b>honor_followup_to</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether or not a Mail-Followup-To header is honored when group-replying to a message.   </dd></dl>
<dl> 
<dt><b>hostname</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Specifies the fully-qualified hostname of the system NeoMutt is running on containing the host's name and the DNS domain it belongs to. It is used as the domain part (after &quot;@&quot;) for local email addresses.</dd> 
 
<dd>If not specified in a config file, then NeoMutt will try to determine the hostname itself.</dd> 
 
<dd>Optionally, NeoMutt can be compiled with a fixed domain name.</dd> 
 
<dd>Also see $use_domain and $hidden_host.</dd> 
 
<dd><b>Note:</b> On Debian systems, the default for this variable is obtained from /etc/mailname when NeoMutt starts.   </dd></dl>
<dl> 
<dt><b>idn_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will show you international domain names decoded. Note: You can use IDNs for addresses even if this is <i>unset</i>. This variable only affects decoding. (IDN only)   </dd></dl>
<dl> 
<dt><b>idn_encode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will encode international domain names using IDN. Unset this if your SMTP server can handle newer (RFC6531) UTF-8 encoded domains. (IDN only)   </dd></dl>
<dl> 
<dt><b>ignore_list_reply_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Affects the behavior of the &lt;reply&gt; function when replying to messages from mailing lists (as defined by the &quot;subscribe&quot; or &quot;lists&quot; commands). When <i>set</i>, if the &quot;Reply-To:&quot; field is set to the same value as the &quot;To:&quot; field, NeoMutt assumes that the &quot;Reply-To:&quot; field was set by the mailing list to automate responses to the list, and will ignore this field. To direct a response to the mailing list when this option is <i>set</i>, use the &lt;list-reply&gt; function; &lt;group-reply&gt; will reply to both the sender and the list.   </dd></dl>
<dl> 
<dt><b>imap_authenticators</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This is a colon-separated list of authentication methods NeoMutt may attempt to use to log in to an IMAP server, in the order NeoMutt should try them. Authentication methods are either &quot;login&quot; or the right side of an IMAP &quot;AUTH=xxx&quot; capability string, e.g. &quot;digest-md5&quot;, &quot;gssapi&quot; or &quot;cram-md5&quot;. This option is case-insensitive. If it's <i>unset</i> (the default) NeoMutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set imap_authenticators=&quot;gssapi:cram-md5:login&quot;
    </pre> </dd> 
 
<dd><b>Note:</b> NeoMutt will only fall back to other authentication methods if the previous methods are unavailable. If a method is available but authentication fails, NeoMutt will not connect to the IMAP server.   </dd></dl>
<dl> 
<dt><b>imap_check_subscribed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will fetch the set of subscribed folders from your server whenever a mailbox is <b>selected</b>, and add them to the set of mailboxes it polls for new mail just as if you had issued individual &quot;mailboxes&quot; commands.   </dd></dl>
<dl> 
<dt><b>imap_condstore</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will use the CONDSTORE extension (RFC7162) if advertised by the server. NeoMutt's current implementation is basic, used only for initial message fetching and flag updates.</dd> 
 
<dd>For some IMAP servers, enabling this will slightly speed up downloading initial messages. Unfortunately, Gmail is not one those, and displays worse performance when enabled. Your mileage may vary.   </dd></dl>
<dl> 
<dt><b>imap_deflate</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will use the COMPRESS=DEFLATE extension (RFC4978) if advertised by the server.</dd> 
 
<dd>In general a good compression efficiency can be achieved, which speeds up reading large mailboxes also on fairly good connections.   </dd></dl>
<dl> 
<dt><b>imap_delim_chars</b></dt> 
<dd> <pre>Type: string
Default: &quot;/.&quot;</pre> </dd>
<dd>This contains the list of characters that NeoMutt will use as folder separators for IMAP paths, when no separator is provided on the IMAP connection.   </dd></dl>
<dl> 
<dt><b>imap_fetch_chunk_size</b></dt> 
<dd> <pre>Type: number (long)
Default: 0</pre> </dd>
<dd>When set to a value greater than 0, new headers will be downloaded in groups of this many headers per request. If you have a very large mailbox, this might prevent a timeout and disconnect when opening the mailbox, by sending a FETCH per set of this many headers, instead of a single FETCH for all new headers.   </dd></dl>
<dl> 
<dt><b>imap_headers</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>NeoMutt requests these header fields in addition to the default headers (&quot;Date:&quot;, &quot;From:&quot;, &quot;Sender:&quot;, &quot;Subject:&quot;, &quot;To:&quot;, &quot;Cc:&quot;, &quot;Message-Id:&quot;, &quot;References:&quot;, &quot;Content-Type:&quot;, &quot;Content-Description:&quot;, &quot;In-Reply-To:&quot;, &quot;Reply-To:&quot;, &quot;Lines:&quot;, &quot;List-Post:&quot;, &quot;X-Label:&quot;) from IMAP servers before displaying the index menu. You may want to add more headers for spam detection.</dd> 
 
<dd><b>Note:</b> This is a space separated list, items should be uppercase and not contain the colon, e.g. &quot;X-BOGOSITY X-SPAM-STATUS&quot; for the &quot;X-Bogosity:&quot; and &quot;X-Spam-Status:&quot; header fields.   </dd></dl>
<dl> 
<dt><b>imap_idle</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will attempt to use the IMAP IDLE extension to check for new mail in the current mailbox. Some servers (dovecot was the inspiration for this option) react badly to NeoMutt's implementation. If your connection seems to freeze up periodically, try unsetting this.   </dd></dl>
<dl> 
<dt><b>imap_keep_alive</b></dt> 
<dd> <pre>Type: number
Default: 300</pre> </dd>
<dd>This variable specifies the maximum amount of time in seconds that NeoMutt will wait before polling open IMAP connections, to prevent the server from closing them before NeoMutt has finished with them. The default is well within the RFC-specified minimum amount of time (30 minutes) before a server is allowed to do this, but in practice the RFC does get violated every now and then. Reduce this number if you find yourself getting disconnected from your IMAP server due to inactivity.   </dd></dl>
<dl> 
<dt><b>imap_list_subscribed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable configures whether IMAP folder browsing will look for only subscribed folders or all folders. This can be toggled in the IMAP browser with the &lt;toggle-subscribed&gt; function.   </dd></dl>
<dl> 
<dt><b>imap_login</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Your login name on the IMAP server.</dd> 
 
<dd>This variable defaults to the value of $imap_user.   </dd></dl>
<dl> 
<dt><b>imap_oauth_refresh_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your IMAP server. This command will be run on every connection attempt that uses the OAUTHBEARER or XOAUTH2 authentication mechanisms. See &quot;oauth&quot; for details.   </dd></dl>
<dl> 
<dt><b>imap_pass</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Specifies the password for your IMAP account. If <i>unset</i>, NeoMutt will prompt you for your password when you invoke the &lt;imap-fetch-mail&gt; function or try to open an IMAP folder.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your neomuttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>imap_passive</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will not open new IMAP connections to check for new mail. NeoMutt will only check for new mail over existing IMAP connections. This is useful if you don't want to be prompted for user/password pairs on NeoMutt invocation, or if opening the connection is slow.   </dd></dl>
<dl> 
<dt><b>imap_peek</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will avoid implicitly marking your mail as read whenever you fetch a message from the server. This is generally a good thing, but can make closing an IMAP folder somewhat slower. This option exists to appease speed freaks.   </dd></dl>
<dl> 
<dt><b>imap_pipeline_depth</b></dt> 
<dd> <pre>Type: number
Default: 15</pre> </dd>
<dd>Controls the number of IMAP commands that may be queued up before they are sent to the server. A deeper pipeline reduces the amount of time NeoMutt must wait for the server, and can make IMAP servers feel much more responsive. But not all servers correctly handle pipelined commands, so if you have problems you might want to try setting this variable to 0.</dd> 
 
<dd><b>Note:</b> Changes to this variable have no effect on open connections.   </dd></dl>
<dl> 
<dt><b>imap_poll_timeout</b></dt> 
<dd> <pre>Type: number
Default: 15</pre> </dd>
<dd>This variable specifies the maximum amount of time in seconds that NeoMutt will wait for a response when polling IMAP connections for new mail, before timing out and closing the connection. Set to 0 to disable timing out.   </dd></dl>
<dl> 
<dt><b>imap_qresync</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will use the QRESYNC extension (RFC7162) if advertised by the server. NeoMutt's current implementation is basic, used only for initial message fetching and flag updates.</dd> 
 
<dd>Note: this feature is currently experimental. If you experience strange behavior, such as duplicate or missing messages please file a bug report to let us know.   </dd></dl>
<dl> 
<dt><b>imap_rfc5161</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will use the IMAP ENABLE extension (RFC5161) to select CAPABILITIES. Some servers (notably Coremail System IMap Server) do not properly respond to ENABLE commands, which might cause NeoMutt to hang. If your connection seems to freeze at login, try unsetting this. See also https://github.com/neomutt/neomutt/issues/1689   </dd></dl>
<dl> 
<dt><b>imap_send_id</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will send an IMAP ID command (RFC2971) to the server when logging in if advertised by the server. This command provides information about the IMAP client, such as &quot;NeoMutt&quot; and the current version.   </dd></dl>
<dl> 
<dt><b>imap_server_noise</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will display warning messages from the IMAP server as error messages. Since these messages are often harmless, or generated due to configuration problems on the server which are out of the users' hands, you may wish to suppress them at some point.   </dd></dl>
<dl> 
<dt><b>imap_user</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>The name of the user whose mail you intend to access on the IMAP server.</dd> 
 
<dd>This variable defaults to your user name on the local machine.   </dd></dl>
<dl> 
<dt><b>implicit_auto_view</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If set to &quot;yes&quot;, NeoMutt will look for a mailcap entry with the &quot;copiousoutput&quot; flag set for <i>every</i> MIME attachment it doesn't have an internal viewer defined for. If such an entry is found, NeoMutt will use the viewer defined in that entry to convert the body part to text form.   </dd></dl>
<dl> 
<dt><b>include</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not a copy of the message(s) you are replying to is included in your reply.   </dd></dl>
<dl> 
<dt><b>include_encrypted</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether or not NeoMutt includes separately encrypted attachment contents when replying.</dd> 
 
<dd>This variable was added to prevent accidental exposure of encrypted contents when replying to an attacker. If a previously encrypted message were attached by the attacker, they could trick an unwary recipient into decrypting and including the message in their reply.   </dd></dl>
<dl> 
<dt><b>include_only_first</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether or not NeoMutt includes only the first attachment of the message you are replying.   </dd></dl>
<dl> 
<dt><b>indent_string</b></dt> 
<dd> <pre>Type: string
Default: &quot;&gt; &quot;</pre> </dd>
<dd>Specifies the string to prepend to each line of text quoted in a message to which you are replying. You are strongly encouraged not to change this value, as it tends to agitate the more fanatical netizens.</dd> 
 
<dd>The value of this option is ignored if $text_flowed is set, because the quoting mechanism is strictly defined for format=flowed.</dd> 
 
<dd>This option is a format string, please see the description of $index_format for supported <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences.   </dd></dl>
<dl> 
<dt><b>index_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%4C %Z %{%b %d} %-15.15L (%&lt;l?%4l&amp;%4c&gt;) %s&quot;</pre> </dd>
<dd>This variable allows you to customize the message index display to your personal taste.</dd> 
 
<dd>&quot;Format strings&quot; are similar to the strings used in the C function <a href="/docs/linux/man/3-printf/">printf</a>(3) to format output (see the man page for more details). For an explanation of the %&lt;...&gt; construct, see the status_format description. The following sequences are defined in NeoMutt:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Address of the author</dd> 
<dt>%A</dt> 
<dd>Reply-to address (if present; otherwise: address of author)</dd> 
<dt>%b</dt> 
<dd>Filename of the original message folder (think mailbox)</dd> 
<dt>%B</dt> 
<dd>Same as %K</dd> 
<dt>%c</dt> 
<dd>Number of characters (bytes) in the body of the message (see formatstrings-size)</dd> 
<dt>%C</dt> 
<dd>Current message number</dd> 
<dt>%cr</dt> 
<dd>Number of characters (bytes) in the raw message, including the header (see formatstrings-size)</dd> 
<dt>%d</dt> 
<dd>Date and time of message using date_format and sender's timezone It is encouraged to use &quot;%{fmt}&quot; instead, where &quot;fmt&quot; is the value of $date_format.</dd> 
<dt>%D</dt> 
<dd>Date and time of message using date_format and local timezone It is encouraged to use &quot;%[fmt]&quot; instead, where &quot;fmt&quot; is the value of $date_format.</dd> 
<dt>%e</dt> 
<dd>Current message number in thread</dd> 
<dt>%E</dt> 
<dd>Number of messages in current thread</dd> 
<dt>%f</dt> 
<dd>Sender (address + real name), either From: or Return-Path:</dd> 
<dt>%F</dt> 
<dd>Author name, or recipient name if the message is from you</dd> 
<dt>%Fp</dt> 
<dd>Like %F, but plain. No contextual formatting is applied to recipient name</dd> 
<dt>%g</dt> 
<dd>Message tags (e.g. notmuch tags/imap flags)</dd> 
<dt>%Gx</dt> 
<dd>Individual message tag (e.g. notmuch tags/imap flags)</dd> 
<dt>%H</dt> 
<dd>Spam attribute(s) of this message</dd> 
<dt>%i</dt> 
<dd>Message-id of the current message</dd> 
<dt>%I</dt> 
<dd>Initials of author</dd> 
<dt>%J</dt> 
<dd>Message tags (if present, tree unfolded, and != parent's tags)</dd> 
<dt>%K</dt> 
<dd>The list to which the letter was sent (if any; otherwise: empty)</dd> 
<dt>%l</dt> 
<dd>number of lines in the unprocessed message (may not work with maildir, mh, and IMAP folders)</dd> 
<dt>%L</dt> 
<dd>If an address in the &quot;To:&quot; or &quot;Cc:&quot; header field matches an address Defined by the user's &quot;subscribe&quot; command, this displays &quot;To &lt;list-name&gt;&quot;, otherwise the same as %F</dd> 
<dt>%m</dt> 
<dd>Total number of message in the mailbox</dd> 
<dt>%M</dt> 
<dd>Number of hidden messages if the thread is collapsed</dd> 
<dt>%n</dt> 
<dd>Author's real name (or address if missing)</dd> 
<dt>%N</dt> 
<dd>Message score</dd> 
<dt>%O</dt> 
<dd>Original save folder where NeoMutt would formerly have Stashed the message: list name or recipient name If not sent to a list</dd> 
<dt>%P</dt> 
<dd>Progress indicator for the built-in pager (how much of the file has been displayed)</dd> 
<dt>%q</dt> 
<dd>Newsgroup name (if compiled with NNTP support)</dd> 
<dt>%r</dt> 
<dd>Comma separated list of &quot;To:&quot; recipients</dd> 
<dt>%R</dt> 
<dd>Comma separated list of &quot;Cc:&quot; recipients</dd> 
<dt>%s</dt> 
<dd>Subject of the message</dd> 
<dt>%S</dt> 
<dd>Single character status of the message (&quot;N&quot;/&quot;O&quot;/&quot;D&quot;/&quot;d&quot;/&quot;!&quot;/&quot;r&quot;/&quot;*&quot;)</dd> 
<dt>%t</dt> 
<dd>&quot;To:&quot; field (recipients)</dd> 
<dt>%T</dt> 
<dd>The appropriate character from the $to_chars string</dd> 
<dt>%u</dt> 
<dd>User (login) name of the author</dd> 
<dt>%v</dt> 
<dd>First name of the author, or the recipient if the message is from you</dd> 
<dt>%W</dt> 
<dd>Name of organization of author (&quot;Organization:&quot; field)</dd> 
<dt>%x</dt> 
<dd>&quot;X-Comment-To:&quot; field (if present and compiled with NNTP support)</dd> 
<dt>%X</dt> 
<dd>Number of MIME attachments (please see the &quot;attachments&quot; section for possible speed effects)</dd> 
<dt>%y</dt> 
<dd>&quot;X-Label:&quot; field, if present</dd> 
<dt>%Y</dt> 
<dd>&quot;X-Label:&quot; field, if present, and <i>(1)</i> not at part of a thread tree, <i>(2)</i> at the top of a thread, or <i>(3)</i> &quot;X-Label:&quot; is different from Preceding message's &quot;X-Label:&quot;</dd> 
<dt>%Z</dt> 
<dd>A three character set of message status flags. The first character is new/read/replied flags (&quot;n&quot;/&quot;o&quot;/&quot;r&quot;/&quot;O&quot;/&quot;N&quot;). The second is deleted or encryption flags (&quot;D&quot;/&quot;d&quot;/&quot;S&quot;/&quot;P&quot;/&quot;s&quot;/&quot;K&quot;). The third is either tagged/flagged (&quot;*&quot;/&quot;!&quot;), or one of the characters Listed in $to_chars.</dd> 
<dt>%zc</dt> 
<dd>Message crypto flags</dd> 
<dt>%zs</dt> 
<dd>Message status flags</dd> 
<dt>%zt</dt> 
<dd>Message tag flags</dd> 
<dt>%@name@</dt> 
<dd>insert and evaluate format-string from the matching &quot;index-format-hook&quot; command</dd> 
<dt>%{fmt}</dt> 
<dd>the date and time of the message is converted to sender's time zone, and &quot;fmt&quot; is expanded by the library function <a href="/docs/linux/man/3-strftime/">strftime</a>(3); if the first character inside the braces is a bang (&quot;!&quot;), the date is formatted ignoring any locale settings. Note that the sender's time zone might only be available as a numerical offset, so &quot;%Z&quot; behaves like &quot;%z&quot;. %{fmt} behaves like %[fmt] on systems where struct tm doesn't have a tm_gmtoff member.</dd> 
<dt>%[fmt]</dt> 
<dd>the date and time of the message is converted to the local time zone, and &quot;fmt&quot; is expanded by the library function <a href="/docs/linux/man/3-strftime/">strftime</a>(3); if the first character inside the brackets is a bang (&quot;!&quot;), the date is formatted ignoring any locale settings.</dd> 
<dt>%(fmt)</dt> 
<dd>the local date and time when the message was received, and &quot;fmt&quot; is expanded by the library function <a href="/docs/linux/man/3-strftime/">strftime</a>(3); if the first character inside the parentheses is a bang (&quot;!&quot;), the date is formatted ignoring any locale settings.</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
<dd>Date format expressions can be constructed based on relative dates. Using the date formatting operators along with nested conditionals, the date format can be modified based on how old a message is. See the section on &quot;Conditional Dates&quot; for an explanation and examples</dd> 
 
<dd>Note that for mbox/mmdf, &quot;%l&quot; applies to the unprocessed message, and for maildir/mh, the value comes from the &quot;Lines:&quot; header field when present (the meaning is normally the same). Thus the value depends on the encodings used in the different parts of the message and has little meaning in practice.</dd> 
 
<dd>&quot;Soft-fill&quot; deserves some explanation: Normal right-justification will print everything to the left of the &quot;%&gt;&quot;, displaying padding and whatever lies to the right only if there's room. By contrast, soft-fill gives priority to the right-hand side, guaranteeing space to display it and showing padding only if there's still room. If necessary, soft-fill will eat text leftwards to make room for rightward text.</dd> 
 
<dd>Note that these expandos are supported in &quot;save-hook&quot;, &quot;fcc-hook&quot; and &quot;fcc-save-hook&quot;, too.   </dd></dl>
<dl> 
<dt><b>inews</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>If set, specifies the program and arguments used to deliver news posted by NeoMutt. Otherwise, NeoMutt posts article using current connection to news server. The following printf-style sequence is understood:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>account url</dd> 
<dt>%p</dt> 
<dd>port</dd> 
<dt>%P</dt> 
<dd>port if specified</dd> 
<dt>%s</dt> 
<dd>news server name</dd> 
<dt>%S</dt> 
<dd>url schema</dd> 
<dt>%u</dt> 
<dd>username</dd>
<dd>Example:  </dd> 
 
<dd> <pre>set inews=&quot;/usr/local/bin/inews -hS&quot;
    </pre>   </dd></dl>
<dl> 
<dt><b>ispell</b></dt> 
<dd> <pre>Type: command
Default: &quot;ispell&quot;</pre> </dd>
<dd>How to invoke ispell (GNU's spell-checking software).   </dd></dl>
<dl> 
<dt><b>keep_flagged</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, read messages marked as flagged will not be moved from your spool mailbox to your $mbox mailbox or to the &quot;mbox&quot; specified by a mbox-hook command.</dd> 
 
<dd>Note that $keep_flagged only has an effect if $move is set.   </dd></dl>
<dl> 
<dt><b>local_date_header</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, the date in the Date header of emails that you send will be in your local timezone. If unset a UTC date will be used instead to avoid leaking information about your current location.   </dd></dl>
<dl> 
<dt><b>mail_check</b></dt> 
<dd> <pre>Type: number
Default: 5</pre> </dd>
<dd>This variable configures how often (in seconds) NeoMutt should look for new mail. Also see the $timeout variable.   </dd></dl>
<dl> 
<dt><b>mail_check_recent</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will only notify you about new mail that has been received since the last time you opened the mailbox. When <i>unset</i>, NeoMutt will notify you if any new mail exists in the mailbox, regardless of whether you have visited it recently.   </dd></dl>
<dl> 
<dt><b>mail_check_stats</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will periodically calculate message statistics of a mailbox while polling for new mail. It will check for unread, flagged, and total message counts. (Note: IMAP mailboxes only support unread and total counts).</dd> 
 
<dd>Because this operation is more performance intensive, it defaults to <i>unset</i>, and has a separate option, $mail_check_stats_interval, to control how often to update these counts.</dd> 
 
<dd>Message statistics can also be explicitly calculated by invoking the &lt;check-stats&gt; function.   </dd></dl>
<dl> 
<dt><b>mail_check_stats_interval</b></dt> 
<dd> <pre>Type: number
Default: 60</pre> </dd>
<dd>When $mail_check_stats is <i>set</i>, this variable configures how often (in seconds) NeoMutt will update message counts.   </dd></dl>
<dl> 
<dt><b>mailbox_folder_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%2C %&lt;n?%6n&amp;      &gt; %6m %i&quot;</pre> </dd>
<dd>This variable allows you to customize the file browser display to your personal taste. It's only used to customize network mailboxes (e.g. imap). This string is identical in formatting to the one used by &quot;$folder_format&quot;.   </dd></dl>
<dl> 
<dt><b>mailcap_path</b></dt> 
<dd> <pre>Type: string list
Default: &quot;~/.mailcap:/usr/share/neomutt/mailcap:/etc/mailcap:/etc/mailcap:/usr/etc/mailcap:/usr/local/etc/mailcap&quot;</pre> </dd>
<dd>This variable specifies a list of colon-separated files to consult when attempting to display MIME bodies not directly supported by NeoMutt. The default value is generated during startup: see the &quot;mailcap&quot; section of the manual.</dd> 
 
<dd>$mailcap_path is overridden by the environment variable $MAILCAPS.</dd> 
 
<dd>The default search path is from RFC1524.   </dd></dl>
<dl> 
<dt><b>mailcap_sanitize</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will restrict possible characters in mailcap % expandos to a well-defined set of safe characters. This is the safe setting, but we are not sure it doesn't break some more advanced MIME stuff.</dd> 
 
<dd><b>DON'T CHANGE THIS SETTING UNLESS YOU ARE REALLY SURE WHAT YOU ARE</b> <b>DOING!</b>   </dd></dl>
<dl> 
<dt><b>maildir_check_cur</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will poll both the new and cur directories of a maildir folder for new messages. This might be useful if other programs interacting with the folder (e.g. dovecot) are moving new messages to the cur directory. Note that setting this option may slow down polling for new messages in large folders, since NeoMutt has to scan all cur messages.   </dd></dl>
<dl> 
<dt><b>maildir_field_delimiter</b></dt> 
<dd> <pre>Type: string
Default: &quot;:&quot;</pre> </dd>
<dd>Use the value as maildir field delimiter. This is a single-character used to accommodate maildir mailboxes on platforms where `:` is not allowed in a filename. The recommended alternative on such platforms is `;`. NeoMutt supports all non-alphanumeric values except for `-`, `.`, `\`, `/`. <b>Note:</b> this only applies to maildir-style mailboxes. Setting it will have no effect on other mailbox types.   </dd></dl>
<dl> 
<dt><b>maildir_header_cache_verify</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Check for Maildir unaware programs other than NeoMutt having modified maildir files when the header cache is in use. This incurs one <a href="/docs/linux/man/2-stat/">stat</a>(2) per message every time the folder is opened (which can be very slow for NFS folders).   </dd></dl>
<dl> 
<dt><b>maildir_trash</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, messages marked as deleted will be saved with the maildir trashed flag instead of unlinked. <b>Note:</b> this only applies to maildir-style mailboxes. Setting it will have no effect on other mailbox types.   </dd></dl>
<dl> 
<dt><b>mark_macro_prefix</b></dt> 
<dd> <pre>Type: string
Default: &quot;'&quot;</pre> </dd>
<dd>Prefix for macros created using mark-message. A new macro automatically generated with <i>&lt;mark-message&gt;a</i> will be composed from this prefix and the letter <i>a</i>.   </dd></dl>
<dl> 
<dt><b>mark_old</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether or not NeoMutt marks <i>new</i> <b>unread</b> messages as <i>old</i> if you exit a mailbox without reading them. With this option <i>set</i>, the next time you start NeoMutt, the messages will show up with an &quot;O&quot; next to them in the index menu, indicating that they are old.   </dd></dl>
<dl> 
<dt><b>markers</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls the display of wrapped lines in the internal pager. If set, a &quot;+&quot; marker is displayed at the beginning of wrapped lines.</dd> 
 
<dd>Also see the $smart_wrap variable.   </dd></dl>
<dl> 
<dt><b>mask</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;!^\.[^.]&quot;</pre> </dd>
<dd>A regular expression used in the file browser, optionally preceded by the <i>not</i> operator &quot;!&quot;. Only files whose names match this mask will be shown. The match is always case-sensitive.   </dd></dl>
<dl> 
<dt><b>mbox</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;~/mbox&quot;</pre> </dd>
<dd>This specifies the folder into which read mail in your $spool_file folder will be appended.</dd> 
 
<dd>Also see the $move variable.   </dd></dl>
<dl> 
<dt><b>mbox_type</b></dt> 
<dd> <pre>Type: enumeration
Default: mbox</pre> </dd>
<dd>The default mailbox type used when creating new folders. May be any of &quot;mbox&quot;, &quot;MMDF&quot;, &quot;MH&quot; or &quot;Maildir&quot;.</dd> 
 
<dd>This can also be set using the -m command-line option.   </dd></dl>
<dl> 
<dt><b>me_too</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>unset</i>, NeoMutt will remove your address (see the &quot;alternates&quot; command) from the list of recipients when replying to a message.   </dd></dl>
<dl> 
<dt><b>message_id_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;&lt;%z@%f&gt;&quot;</pre> </dd>
<dd>This variable allows you to choose a custom format for the Message-Id when sending messages. The value may end in “|” to invoke an external filter. See formatstrings-filters.</dd> 
 
<dd>Please note that the Message-ID value follows a strict syntax, and you are responsible for ensuring correctness if you change this from the default. In particular, the value must follow the syntax in RFC 5322: “&quot;&lt;&quot; id-left &quot;@&quot; id-right &quot;&gt;&quot;”. No spaces are allowed, and id-left should follow the dot-atom-text syntax in the RFC. The id-right should generally be left as “%f”.</dd> 
 
<dd>If unset, NeoMutt will use a long random format.</dd> 
 
<dd>If the format doesn't begin/end with “&lt;”, “&gt;” they will be added.</dd> 
 
<dd>The old Message-ID format can be used by setting this to: “&lt;%Y%02m%02d%02H%02M%02S.G%c%p@%f&gt;”</dd> 
 
<dd>The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are understood:</dd></dl> <dl> 
<dt>%c</dt> 
<dd>Step counter looping from “A” to “Z”</dd> 
<dt>%d</dt> 
<dd>Current day of the month (GMT)</dd> 
<dt>%f</dt> 
<dd>$hostname</dd> 
<dt>%H</dt> 
<dd>Current hour using a 24-hour clock (GMT)</dd> 
<dt>%m</dt> 
<dd>Current month number (GMT)</dd> 
<dt>%M</dt> 
<dd>Current minute of the hour (GMT)</dd> 
<dt>%p</dt> 
<dd>Pid of the running mutt process</dd> 
<dt>%r</dt> 
<dd>3 bytes of pseudo-random data encoded in Base64Url</dd> 
<dt>%S</dt> 
<dd>Current second of the minute (GMT)</dd> 
<dt>%x</dt> 
<dd>1 byte of pseudo-random data hex encoded (example: '1b')</dd> 
<dt>%Y</dt> 
<dd>Current year using 4 digits (GMT)</dd> 
<dt>%z</dt> 
<dd>4 byte timestamp + 8 bytes of pseudo-random data encoded in Base64Url</dd>
<dd>See also: Base64Url: https://datatracker.ietf.org/doc/html/rfc4648#section-5</dd></dl> 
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
<dd>If <i>set</i>, NeoMutt will clean out obsolete entries from the message cache when the mailbox is synchronized. You probably only want to set it every once in a while, since it can be a little slow (especially for large folders).   </dd></dl>
<dl> 
<dt><b>message_cache_dir</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>Set this to a directory and NeoMutt will cache copies of messages from your IMAP and POP servers here. You are free to remove entries at any time.</dd> 
 
<dd>When setting this variable to a directory, NeoMutt needs to fetch every remote message only once and can perform regular expression searches as fast as for local folders.</dd> 
 
<dd>Also see the $message_cache_clean variable.   </dd></dl>
<dl> 
<dt><b>message_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%s&quot;</pre> </dd>
<dd>This is the string displayed in the &quot;attachment&quot; menu for attachments of type message/rfc822. For a full listing of defined <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences see the section on $index_format.   </dd></dl>
<dl> 
<dt><b>meta_key</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, forces NeoMutt to interpret keystrokes with the high bit (bit 8) set as if the user had pressed the Esc key and whatever key remains after having the high bit removed. For example, if the key pressed has an ASCII value of 0xf8, then this is treated as if the user had pressed Esc then &quot;x&quot;. This is because the result of removing the high bit from 0xf8 is 0x78, which is the ASCII character &quot;x&quot;.   </dd></dl>
<dl> 
<dt><b>mh_purge</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>unset</i>, NeoMutt will mimic mh's behavior and rename deleted messages to <i>,&lt;old file name&gt;</i> in mh folders instead of really deleting them. This leaves the message on disk but makes programs reading the folder ignore it. If the variable is <i>set</i>, the message files will simply be deleted.</dd> 
 
<dd>This option is similar to $maildir_trash for Maildir folders.   </dd></dl>
<dl> 
<dt><b>mh_seq_flagged</b></dt> 
<dd> <pre>Type: string
Default: &quot;flagged&quot;</pre> </dd>
<dd>The name of the MH sequence used for flagged messages.   </dd></dl>
<dl> 
<dt><b>mh_seq_replied</b></dt> 
<dd> <pre>Type: string
Default: &quot;replied&quot;</pre> </dd>
<dd>The name of the MH sequence used to tag replied messages.   </dd></dl>
<dl> 
<dt><b>mh_seq_unseen</b></dt> 
<dd> <pre>Type: string
Default: &quot;unseen&quot;</pre> </dd>
<dd>The name of the MH sequence used for unseen messages.   </dd></dl>
<dl> 
<dt><b>mime_forward</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>When <i>set</i>, the message you are forwarding will be attached as a separate message/rfc822 MIME part instead of included in the main body of the message. This is useful for forwarding MIME messages so the receiver can properly view the message as it was delivered to you. If you like to switch between MIME and not MIME from mail to mail, set this variable to &quot;ask-no&quot; or &quot;ask-yes&quot;.</dd> 
 
<dd>Also see $forward_decode and $mime_forward_decode.   </dd></dl>
<dl> 
<dt><b>mime_forward_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls the decoding of complex MIME messages into text/plain when forwarding a message while $mime_forward is <i>set</i>. Otherwise $forward_decode is used instead.   </dd></dl>
<dl> 
<dt><b>mime_forward_rest</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>When forwarding multiple attachments of a MIME message from the attachment menu, attachments which can't be decoded in a reasonable manner will be attached to the newly composed message if this option is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>mime_type_query_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This specifies a command to run, to determine the mime type of a new attachment when composing a message. Unless $mime_type_query_first is set, this will only be run if the attachment's extension is not found in the mime.types file.</dd> 
 
<dd>The string may contain a &quot;%s&quot;, which will be substituted with the attachment filename. NeoMutt will add quotes around the string substituted for &quot;%s&quot; automatically according to shell quoting rules, so you should avoid adding your own. If no &quot;%s&quot; is found in the string, NeoMutt will append the attachment filename to the end of the string.</dd> 
 
<dd>The command should output a single line containing the attachment's mime type.</dd> 
 
<dd>Suggested values are &quot;xdg-mime query filetype&quot; or &quot;file -bi&quot;.   </dd></dl>
<dl> 
<dt><b>mime_type_query_first</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the $mime_type_query_command will be run before the mime.types lookup.   </dd></dl>
<dl> 
<dt><b>move</b></dt> 
<dd> <pre>Type: quadoption
Default: no</pre> </dd>
<dd>If this variable is <i>set</i>, then NeoMutt will move read messages from your spool mailbox to your $mbox mailbox or to the &quot;mbox&quot; specified by a mbox-hook command.</dd> 
 
<dd>See also $keep_flagged.   </dd></dl>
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
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>If <i>set</i>, NeoMutt will call this command after a new message is received. See the $status_format documentation for the values that can be formatted into this command.   </dd></dl>
<dl> 
<dt><b>news_cache_dir</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.neomutt&quot;</pre> </dd>
<dd>This variable pointing to directory where NeoMutt will save cached news articles and headers in. If <i>unset</i>, articles and headers will not be saved at all and will be reloaded from the server each time.   </dd></dl>
<dl> 
<dt><b>news_server</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies domain name or address of NNTP server.</dd> 
 
<dd>You can also specify username and an alternative port for each news server, e.g. [[s]news://][username[:password]@]server[:port]</dd> 
 
<dd>This option can also be set using the command line option &quot;-g&quot;, the environment variable $NNTPSERVER, or putting the server name in the file &quot;/etc/nntpserver&quot;.   </dd></dl>
<dl> 
<dt><b>newsgroups_charset</b></dt> 
<dd> <pre>Type: string
Default: &quot;utf-8&quot;</pre> </dd>
<dd>Character set of newsgroups descriptions.   </dd></dl>
<dl> 
<dt><b>newsrc</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.newsrc&quot;</pre> </dd>
<dd>The file, containing info about subscribed newsgroups - names and indexes of read articles. The following printf-style sequence is understood:</dd></dl> <dl> 
<dt><b>Expando</b></dt> 
<dd><b>Description</b> <b>Example</b></dd> 
<dt>%a</dt> 
<dd>Account url news:news.gmane.org</dd> 
<dt>%p</dt> 
<dd>Port 119</dd> 
<dt>%P</dt> 
<dd>Port if specified 10119</dd> 
<dt>%s</dt> 
<dd>News server name news.gmane.org</dd> 
<dt>%S</dt> 
<dd>Url schema news</dd> 
<dt>%u</dt> 
<dd>Username username</dd>
</dl> 
<dl> 
<dt><b>nm_config_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;auto&quot;</pre> </dd>
<dd>Configuration file for notmuch. Use 'auto' to detect configuration.   </dd></dl>
<dl> 
<dt><b>nm_config_profile</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Configuration profile for notmuch.   </dd></dl>
<dl> 
<dt><b>nm_db_limit</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable specifies the default limit used in notmuch queries.   </dd></dl>
<dl> 
<dt><b>nm_default_url</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies the default Notmuch database in format notmuch://&lt;absolute path&gt;.   </dd></dl>
<dl> 
<dt><b>nm_exclude_tags</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>The messages tagged with these tags are excluded and not loaded from notmuch DB to NeoMutt unless specified explicitly.   </dd></dl>
<dl> 
<dt><b>nm_flagged_tag</b></dt> 
<dd> <pre>Type: string
Default: &quot;flagged&quot;</pre> </dd>
<dd>This variable specifies notmuch tag which is used for flagged messages. The variable is used to count flagged messages in DB and set the flagged flag when modifying tags. All other NeoMutt commands use standard (e.g. maildir) flags.   </dd></dl>
<dl> 
<dt><b>nm_open_timeout</b></dt> 
<dd> <pre>Type: number
Default: 5</pre> </dd>
<dd>This variable specifies the timeout for database open in seconds.   </dd></dl>
<dl> 
<dt><b>nm_query_type</b></dt> 
<dd> <pre>Type: string
Default: &quot;messages&quot;</pre> </dd>
<dd>This variable specifies the default query type (threads or messages) used in notmuch queries.   </dd></dl>
<dl> 
<dt><b>nm_query_window_current_position</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable contains the position of the current search for window based vfolder.   </dd></dl>
<dl> 
<dt><b>nm_query_window_current_search</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable contains the currently setup notmuch search for window based vfolder.   </dd></dl>
<dl> 
<dt><b>nm_query_window_duration</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable sets the time duration of a windowed notmuch query. Accepted values all non negative integers. A value of 0 disables the feature.   </dd></dl>
<dl> 
<dt><b>nm_query_window_enable</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable enables windowed notmuch queries even if window duration is 0.   </dd></dl>
<dl> 
<dt><b>nm_query_window_or_terms</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable contains additional notmuch search terms for messages to be shown regardless of date.</dd> 
 
<dd>Example:</dd> 
 
<dd>Using &quot;notmuch://?query=tag:inbox&quot; as the mailbox and &quot;tag:flagged and tag:unread&quot; as the or terms, NeoMutt will produce a query window such as:</dd> 
 
<dd>notmuch://?query=tag:inbox and (date:... or (tag:flagged and tag:unread))   </dd></dl>
<dl> 
<dt><b>nm_query_window_timebase</b></dt> 
<dd> <pre>Type: string
Default: &quot;week&quot;</pre> </dd>
<dd>This variable sets the time base of a windowed notmuch query. Accepted values are 'minute', 'hour', 'day', 'week', 'month', 'year'   </dd></dl>
<dl> 
<dt><b>nm_record</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable specifies whether, when writing a just-sent message to the $record, the message should also be added to the notmuch DB. Replies inherit the notmuch tags from the original message. See $nm_record_tags for how to modify the set of notmuch tags assigned to sent messages written to the record.   </dd></dl>
<dl> 
<dt><b>nm_record_tags</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies the notmuch tag modifications (addition, removal, toggling) applied to messages added to the NeoMutt record when $nm_record is true. See the description of the &lt;modify-labels&gt; function for the syntax.   </dd></dl>
<dl> 
<dt><b>nm_replied_tag</b></dt> 
<dd> <pre>Type: string
Default: &quot;replied&quot;</pre> </dd>
<dd>This variable specifies notmuch tag which is used for replied messages. The variable is used to set the replied flag when modifying tags. All other NeoMutt commands use standard (e.g. maildir) flags.   </dd></dl>
<dl> 
<dt><b>nm_unread_tag</b></dt> 
<dd> <pre>Type: string
Default: &quot;unread&quot;</pre> </dd>
<dd>This variable specifies notmuch tag which is used for unread messages. The variable is used to count unread messages in DB and set the unread flag when modifying tags. All other NeoMutt commands use standard (e.g. maildir) flags.   </dd></dl>
<dl> 
<dt><b>nntp_authenticators</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This is a colon-delimited list of authentication methods NeoMutt may attempt to use to log in to a news server, in the order NeoMutt should try them. Authentication methods are either &quot;user&quot; or any SASL mechanism, e.g. &quot;digest-md5&quot;, &quot;gssapi&quot; or &quot;cram-md5&quot;. This option is case-insensitive. If it's <i>unset</i> (the default) NeoMutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set nntp_authenticators=&quot;digest-md5:user&quot;
    </pre> </dd> 
 
<dd><b>Note:</b> NeoMutt will only fall back to other authentication methods if the previous methods are unavailable. If a method is available but authentication fails, NeoMutt will not connect to the IMAP server.   </dd></dl>
<dl> 
<dt><b>nntp_context</b></dt> 
<dd> <pre>Type: number (long)
Default: 1000</pre> </dd>
<dd>This variable defines number of articles which will be in index when newsgroup entered. If active newsgroup have more articles than this number, oldest articles will be ignored. Also controls how many articles headers will be saved in cache when you quit newsgroup.   </dd></dl>
<dl> 
<dt><b>nntp_listgroup</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not existence of each article is checked when newsgroup is entered.   </dd></dl>
<dl> 
<dt><b>nntp_load_description</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable controls whether or not descriptions for each newsgroup must be loaded when newsgroup is added to list (first time list loading or new newsgroup adding).   </dd></dl>
<dl> 
<dt><b>nntp_pass</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Your password for NNTP account.   </dd></dl>
<dl> 
<dt><b>nntp_poll</b></dt> 
<dd> <pre>Type: number
Default: 60</pre> </dd>
<dd>The time in seconds until any operations on newsgroup except post new article will cause recheck for new news. If set to 0, NeoMutt will recheck newsgroup on each operation in index (stepping, read article, etc.).   </dd></dl>
<dl> 
<dt><b>nntp_user</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Your login name on the NNTP server. If <i>unset</i> and NNTP server requires authentication, NeoMutt will prompt you for your account name when you connect to news server.   </dd></dl>
<dl> 
<dt><b>pager</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies which pager you would like to use to view messages. When empty, NeoMutt will use the built-in pager, otherwise this variable should specify the pathname of the external pager you would like to use.</dd> 
 
<dd>Using an external pager may have some disadvantages: Additional keystrokes are necessary because you can't call NeoMutt functions directly from the pager, and screen resizes cause lines longer than the screen width to be badly formatted in the help menu.   </dd></dl>
<dl> 
<dt><b>pager_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable controls the number of lines of context that are given when displaying the next or previous page in the internal pager. By default, NeoMutt will display the line after the last one on the screen at the top of the next page (0 lines of context).</dd> 
 
<dd>This variable also specifies the amount of context given for search results. If positive, this many lines will be given before a match, if 0, the match will be top-aligned.   </dd></dl>
<dl> 
<dt><b>pager_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;-%Z- %C/%m: %-20.20n   %s%*  -- (%P)&quot;</pre> </dd>
<dd>This variable controls the format of the one-line message &quot;status&quot; displayed before each message in either the internal or an external pager. The valid sequences are listed in the $index_format section.   </dd></dl>
<dl> 
<dt><b>pager_index_lines</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Determines the number of lines of a mini-index which is shown when in the pager. The current message, unless near the top or bottom of the folder, will be roughly one third of the way down this mini-index, giving the reader the context of a few messages before and after the message. This is useful, for example, to determine how many messages remain to be read in the current thread. A value of 0 results in no index being shown.   </dd></dl>
<dl> 
<dt><b>pager_read_delay</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Determines the number of seconds that must elapse after first opening a new message in the pager before that message will be marked as read. A value of 0 results in the message being marked read unconditionally; for other values, navigating to another message or exiting the pager before the timeout will leave the message marked unread. This setting is ignored if $pager is set.   </dd></dl>
<dl> 
<dt><b>pager_skip_quoted_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Determines the number of lines of context to show before the unquoted text when using the &lt;skip-quoted&gt; function. When set to a positive number at most that many lines of the previous quote are displayed. If the previous quote is shorter the whole quote is displayed.   </dd></dl>
<dl> 
<dt><b>pager_stop</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the internal-pager will <b>not</b> move to the next message when you are at the end of a message and invoke the &lt;next-page&gt; function.   </dd></dl>
<dl> 
<dt><b>pattern_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%2n %-15e  %d&quot;</pre> </dd>
<dd>This variable describes the format of the &quot;pattern completion&quot; menu. The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are understood:</dd></dl> <dl> 
<dt>%d</dt> 
<dd>pattern description</dd> 
<dt>%e</dt> 
<dd>pattern expression</dd> 
<dt>%n</dt> 
<dd>index number</dd> 
<dt>%&gt;X</dt> 
<dd>right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>soft-fill with character &quot;X&quot; as pad</dd>
</dl>
<dl> 
<dt><b>pgp_auto_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will automatically attempt to decrypt traditional PGP messages whenever the user performs an operation which ordinarily would result in the contents of the message being operated on. For example, if the user displays a pgp-traditional message which has not been manually checked with the &lt;check-traditional-pgp&gt; function, NeoMutt will automatically check the message for traditional pgp.   </dd></dl>
<dl> 
<dt><b>pgp_auto_inline</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option controls whether NeoMutt generates old-style inline (traditional) PGP encrypted or signed messages under certain circumstances. This can be overridden by use of the pgp menu, when inline is not required. The GPGME backend does not support this option.</dd> 
 
<dd>Note that NeoMutt might automatically use PGP/MIME for messages which consist of more than a single MIME part. NeoMutt can be configured to ask before sending PGP/MIME messages when inline (traditional) would not work.</dd> 
 
<dd>Also see the $pgp_mime_auto variable.</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_check_exit</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will check the exit code of the PGP subprocess when signing or encrypting. A non-zero exit code means that the subprocess failed. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_check_gpg_decrypt_status_fd</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will check the status file descriptor output of $pgp_decrypt_command and $pgp_decode_command for GnuPG status codes indicating successful decryption. This will check for the presence of DECRYPTION_OKAY, absence of DECRYPTION_FAILED, and that all PLAINTEXT occurs between the BEGIN_DECRYPTION and END_DECRYPTION status codes.</dd> 
 
<dd>If <i>unset</i>, NeoMutt will instead match the status fd output against $pgp_decryption_okay. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_clear_sign_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This format is used to create an old-style &quot;clearsigned&quot; PGP message. Note that the use of this format is <b>strongly</b> <b>deprecated</b>.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. Note that in this case, %r expands to the search string, which is a list of one or more quoted values such as email address, name, or keyid. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_decode_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This format strings specifies a command which is used to decode application/pgp attachments.</dd> 
 
<dd>The PGP command formats have their own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>The value of $pgp_sign_as if set, otherwise the value of $pgp_default_key.</dd> 
<dt>%f</dt> 
<dd>Expands to the name of a file containing a message.</dd> 
<dt>%p</dt> 
<dd>Expands to PGPPASSFD=0 when a pass phrase is needed, to an empty string otherwise. Note: This may be used with a %&lt;...&gt; construct.</dd> 
<dt>%r</dt> 
<dd>One or more key IDs (or fingerprints if available).</dd> 
<dt>%s</dt> 
<dd>Expands to the name of a file containing the signature part of a multipart/signed attachment when verifying it.</dd>
<dd>(PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_decrypt_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to decrypt a PGP encrypted message.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)</dd> 
 
<dd>Note: When decrypting messages using gpg, a pinentry program needs to be invoked unless the password is cached within gpg-agent. Currently, the pinentry-tty program (usually distributed with gpg) isn't suitable for being invoked by NeoMutt. You are encouraged to use a different pinentry-program when running NeoMutt in order to avoid problems.</dd> 
 
<dd>See also: https://github.com/neomutt/neomutt/issues/1014   </dd></dl>
<dl> 
<dt><b>pgp_decryption_okay</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;&quot;</pre> </dd>
<dd>If you assign text to this variable, then an encrypted PGP message is only considered successfully decrypted if the output from $pgp_decrypt_command contains the text. This is used to protect against a spoofed encrypted message, with multipart/encrypted headers but containing a block that is not actually encrypted. (e.g. simply signed and ascii armored text).</dd> 
 
<dd>Note that if $pgp_check_gpg_decrypt_status_fd is set, this variable is ignored. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_default_key</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This is the default key-pair to use for PGP operations. It will be used for encryption (see $postpone_encrypt and $pgp_self_encrypt).</dd> 
 
<dd>It will also be used for signing unless $pgp_sign_as is set.</dd> 
 
<dd>(PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_encrypt_only_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to encrypt a body part without signing it.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. Note that in this case, %r expands to the search string, which is a list of one or more quoted values such as email address, name, or keyid. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_encrypt_sign_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to both sign and encrypt a body part.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_entry_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%4n %t%f %4l/0x%k %-4a %2c %u&quot;</pre> </dd>
<dd>This variable allows you to customize the PGP key selection menu to your personal taste. If $crypt_use_gpgme is <i>set</i>, then it applies to S/MIME key selection menu also. This string is similar to $index_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Algorithm</dd> 
<dt>%c</dt> 
<dd>Capabilities</dd> 
<dt>%f</dt> 
<dd>Flags</dd> 
<dt>%i</dt> 
<dd>Key fingerprint (or long key id if non-existent)</dd> 
<dt>%k</dt> 
<dd>Key id</dd> 
<dt>%l</dt> 
<dd>Key length</dd> 
<dt>%n</dt> 
<dd>Number</dd> 
<dt>%p</dt> 
<dd>Protocol</dd> 
<dt>%t</dt> 
<dd>Trust/validity of the key-uid association</dd> 
<dt>%u</dt> 
<dd>User id</dd> 
<dt>%[&lt;s&gt;]</dt> 
<dd>Date of the key where &lt;s&gt; is an <a href="/docs/linux/man/3-strftime/">strftime</a>(3) expression</dd> 
<dt>%&gt;X</dt> 
<dd>Right justify the rest of the string and pad with character &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>Pad to the end of the line with character &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>Soft-fill with character &quot;X&quot; as pad</dd>
<dd>See the section &quot;Sending Cryptographically Signed/Encrypted Messages&quot; of the user manual for the meaning of the letters some of these sequences expand to.</dd> 
 
<dd>(Crypto only) or (PGP only when GPGME disabled)   </dd></dl>
<dl> 
<dt><b>pgp_export_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to export a public key from the user's key ring.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_get_keys_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is invoked whenever NeoMutt needs to fetch the public key associated with an email address. Of the sequences supported by $pgp_decode_command, %r is the only <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequence used with this format. Note that in this case, %r expands to the email address, not the public key ID (the key ID is unknown, which is why NeoMutt is invoking this command). (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_good_sign</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;&quot;</pre> </dd>
<dd>If you assign a text to this variable, then a PGP signature is only considered verified if the output from $pgp_verify_command contains the text. Use this variable if the exit code from the command is 0 even for bad signatures. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_ignore_subkeys</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Setting this variable will cause NeoMutt to ignore OpenPGP subkeys. Instead, the principal key will inherit the subkeys' capabilities. <i>Unset</i> this if you want to play interesting key selection games. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_import_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to import a key from a message into the user's public key ring.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_list_pubring_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to list the public key ring's contents. The output format must be analogous to the one used by  </dd> 
 
<dd> <pre>gpg --list-keys --with-colons --with-fingerprint
    </pre> </dd> 
 
<dd>Note: gpg's fixed-list-mode option should not be used. It produces a different date format which may result in NeoMutt showing incorrect key generation dates.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_list_secring_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to list the secret key ring's contents. The output format must be analogous to the one used by:  </dd> 
 
<dd> <pre>gpg --list-keys --with-colons --with-fingerprint
    </pre> </dd> 
 
<dd>Note: gpg's fixed-list-mode option should not be used. It produces a different date format which may result in NeoMutt showing incorrect key generation dates.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_key_sort</b></dt> 
<dd> <pre>Type: sort order
Default: address</pre> </dd>
<dd>Specifies how the entries in the pgp menu are sorted.</dd></dl> <dl> 
<dt><b>Value</b></dt> 
<dd><b>Sort by</b></dd> 
<dt>address</dt> 
<dd>Address</dd> 
<dt>date</dt> 
<dd>Date</dd> 
<dt>keyid</dt> 
<dd>Key id</dd> 
<dt>trust</dt> 
<dd>Trust level</dd>
<dd>Prefixing the value with reverse- sorts the entries in reverse order, e.g. set pgp_key_sort = &quot;reverse-date&quot;</dd> 
 
<dd>(PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_long_ids</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, use 64-bit PGP key IDs, if <i>unset</i> use the normal 32-bit key IDs. NOTE: Internally, NeoMutt has transitioned to using fingerprints (or long key IDs as a fallback). This option now only controls the display of key IDs in the key selection menu and a few other places. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_mime_auto</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>This option controls whether NeoMutt will prompt you for automatically sending a (signed/encrypted) message using PGP/MIME when inline (traditional) fails (for any reason).</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_reply_inline</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable will cause NeoMutt to always attempt to create an inline (traditional) message when replying to a message which is PGP encrypted/signed inline. This can be overridden by use of the pgp menu, when inline is not required. This option does not automatically detect if the (replied-to) message is inline; instead it relies on NeoMutt internals for previously checked/flagged messages.</dd> 
 
<dd>Note that NeoMutt might automatically use PGP/MIME for messages which consist of more than a single MIME part. NeoMutt can be configured to ask before sending PGP/MIME messages when inline (traditional) would not work.</dd> 
 
<dd>Also see the $pgp_mime_auto variable.</dd> 
 
<dd>Also note that using the old-style PGP message format is <b>strongly</b> <b>deprecated</b>. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_retainable_sigs</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, signed and encrypted messages will consist of nested multipart/signed and multipart/encrypted body parts.</dd> 
 
<dd>This is useful for applications like encrypted and signed mailing lists, where the outer layer (multipart/encrypted) can be easily removed, while the inner multipart/signed part is retained. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_self_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, PGP encrypted messages will also be encrypted using the key in $pgp_default_key. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_show_unusable</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will display non-usable keys on the PGP key selection menu. This includes keys which have been revoked, have expired, or have been marked as &quot;disabled&quot; by the user. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_sign_as</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>If you have a different key pair to use for signing, you should set this to the signing key. Most people will only need to set $pgp_default_key. It is recommended that you use the keyid form to specify your key (e.g. 0x00112233). (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_sign_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to create the detached PGP signature for a multipart/signed PGP/MIME body part.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_strict_enc</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will automatically encode PGP/MIME signed messages as quoted-printable. Please note that unsetting this variable may lead to problems with non-verifyable PGP signatures, so only change this if you know what you are doing. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_timeout</b></dt> 
<dd> <pre>Type: number (long)
Default: 300</pre> </dd>
<dd>The number of seconds after which a cached passphrase will expire if not used. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_use_gpg_agent</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt expects a <a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a>(1) process will handle private key passphrase prompts. If <i>unset</i>, NeoMutt will prompt for the passphrase and pass it via stdin to the pgp command.</dd> 
 
<dd>Note that as of version 2.1, GnuPG automatically spawns an agent and requires the agent be used for passphrase management. Since that version is increasingly prevalent, this variable now defaults <i>set</i>.</dd> 
 
<dd>NeoMutt works with a GUI or curses pinentry program. A TTY pinentry should not be used.</dd> 
 
<dd>If you are using an older version of GnuPG without an agent running, or another encryption program without an agent, you will need to <i>unset</i> this variable. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_verify_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to verify PGP signatures.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pgp_verify_key_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to verify key information from the key selection menu.</dd> 
 
<dd>This is a format string, see the $pgp_decode_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (PGP only)   </dd></dl>
<dl> 
<dt><b>pipe_decode</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the &lt;pipe-message&gt; function. When <i>unset</i>, NeoMutt will pipe the messages without any preprocessing. When <i>set</i>, NeoMutt will attempt to decode the messages first.</dd> 
 
<dd>Also see $pipe_decode_weed, which controls whether headers will be weeded when this is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>pipe_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>For &lt;pipe-message&gt;, when $pipe_decode is set, this further controls whether NeoMutt will weed headers.   </dd></dl>
<dl> 
<dt><b>pipe_sep</b></dt> 
<dd> <pre>Type: string
Default: &quot;\n&quot;</pre> </dd>
<dd>The separator to add between messages when piping a list of tagged messages to an external Unix command.   </dd></dl>
<dl> 
<dt><b>pipe_split</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the &lt;pipe-message&gt; function following &lt;tag-prefix&gt;. If this variable is <i>unset</i>, when piping a list of tagged messages NeoMutt will concatenate the messages and will pipe them all concatenated. When <i>set</i>, NeoMutt will pipe the messages one by one. In both cases the messages are piped in the current sorted order, and the $pipe_sep separator is added after each message.   </dd></dl>
<dl> 
<dt><b>pop_auth_try_all</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, NeoMutt will try all available authentication methods. When <i>unset</i>, NeoMutt will only fall back to other authentication methods if the previous methods are unavailable. If a method is available but authentication fails, NeoMutt will not connect to the POP server.   </dd></dl>
<dl> 
<dt><b>pop_authenticators</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This is a colon-separated list of authentication methods NeoMutt may attempt to use to log in to an POP server, in the order NeoMutt should try them. Authentication methods are either &quot;user&quot;, &quot;apop&quot; or any SASL mechanism, e.g. &quot;digest-md5&quot;, &quot;gssapi&quot; or &quot;cram-md5&quot;. This option is case-insensitive. If this option is <i>unset</i> (the default) NeoMutt will try all available methods, in order from most-secure to least-secure.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set pop_authenticators=&quot;digest-md5:apop:user&quot;
    </pre>   </dd></dl>
<dl> 
<dt><b>pop_check_interval</b></dt> 
<dd> <pre>Type: number
Default: 60</pre> </dd>
<dd>This variable configures how often (in seconds) NeoMutt should look for new mail in the currently selected mailbox if it is a POP mailbox.   </dd></dl>
<dl> 
<dt><b>pop_delete</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will delete successfully downloaded messages from the POP server when using the &lt;fetch-mail&gt; function. When <i>unset</i>, NeoMutt will download messages but also leave them on the POP server.   </dd></dl>
<dl> 
<dt><b>pop_host</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>The name of your POP server for the &lt;fetch-mail&gt; function. You can also specify an alternative port, username and password, i.e.:  </dd> 
 
<dd> <pre>[pop[s]://][username[:password]@]popserver[:port]
    </pre> </dd> 
 
<dd>where &quot;[...]&quot; denotes an optional part.   </dd></dl>
<dl> 
<dt><b>pop_last</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If this variable is <i>set</i>, NeoMutt will try to use the &quot;LAST&quot; POP command for retrieving only unread messages from the POP server when using the &lt;fetch-mail&gt; function.   </dd></dl>
<dl> 
<dt><b>pop_oauth_refresh_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your POP server. This command will be run on every connection attempt that uses the OAUTHBEARER authentication mechanism. See &quot;oauth&quot; for details.   </dd></dl>
<dl> 
<dt><b>pop_pass</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Specifies the password for your POP account. If <i>unset</i>, NeoMutt will prompt you for your password when you open a POP mailbox.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your neomuttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>pop_reconnect</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not NeoMutt will try to reconnect to the POP server if the connection is lost.   </dd></dl>
<dl> 
<dt><b>pop_user</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Your login name on the POP server.</dd> 
 
<dd>This variable defaults to your user name on the local machine.   </dd></dl>
<dl> 
<dt><b>post_moderated</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If set to <i>yes</i>, NeoMutt will post article to newsgroup that have not permissions to posting (e.g. moderated). <b>Note:</b> if news server does not support posting to that newsgroup or totally read-only, that posting will not have an effect.   </dd></dl>
<dl> 
<dt><b>postpone</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not messages are saved in the $postponed mailbox when you elect not to send immediately. If set to <i>ask-yes</i> or <i>ask-no</i>, you will be prompted with &quot;Save (postpone) draft message?&quot; when quitting from the &quot;compose&quot; screen.</dd> 
 
<dd>Also see the $recall variable.   </dd></dl>
<dl> 
<dt><b>postpone_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, postponed messages that are marked for encryption will be self-encrypted. NeoMutt will first try to encrypt using the value specified in $pgp_default_key or $smime_default_key. (Crypto only)   </dd></dl>
<dl> 
<dt><b>postponed</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;~/postponed&quot;</pre> </dd>
<dd>NeoMutt allows you to indefinitely &quot;postpone sending a message&quot; which you are editing. When you choose to postpone a message, NeoMutt saves it in the mailbox specified by this variable.</dd> 
 
<dd>Also see the $postpone variable.   </dd></dl>
<dl> 
<dt><b>preconnect</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>If <i>set</i>, a shell command to be executed if NeoMutt fails to establish a connection to the server. This is useful for setting up secure connections, e.g. with <a href="/docs/linux/man/1-ssh/">ssh</a>(1). If the command returns a nonzero status, NeoMutt gives up opening the server. Example:  </dd> 
 
<dd> <pre>set preconnect=&quot;ssh -f -q -L 1234:mailhost.net:143 mailhost.net \
sleep 20 &lt; /dev/null &gt; /dev/null&quot;
    </pre> </dd> 
 
<dd>Mailbox &quot;foo&quot; on &quot;mailhost.net&quot; can now be reached as &quot;{localhost:1234}foo&quot;.</dd> 
 
<dd>Note: For this example to work, you must be able to log in to the remote machine without having to enter a password.   </dd></dl>
<dl> 
<dt><b>preferred_languages</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies a list of comma-separated languages. RFC8255 : user preferred languages to be searched in parts and display. Example:  </dd> 
 
<dd> <pre>set preferred_languages=&quot;en,fr,de&quot;
    </pre>   </dd></dl>
<dl> 
<dt><b>print</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-no</pre> </dd>
<dd>Controls whether or not NeoMutt really prints messages. This is set to &quot;ask-no&quot; by default, because some people accidentally hit &quot;p&quot; often.   </dd></dl>
<dl> 
<dt><b>print_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;lpr&quot;</pre> </dd>
<dd>This specifies the command pipe that should be used to print messages.   </dd></dl>
<dl> 
<dt><b>print_decode</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Used in connection with the &lt;print-message&gt; function. If this option is <i>set</i>, the message is decoded before it is passed to the external command specified by $print_command. If this option is <i>unset</i>, no processing will be applied to the message when printing it. The latter setting may be useful if you are using some advanced printer filter which is able to properly format e-mail messages for printing.</dd> 
 
<dd>Also see $print_decode_weed, which controls whether headers will be weeded when this is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>print_decode_weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>For &lt;print-message&gt;, when $print_decode is set, this further controls whether NeoMutt will weed headers.   </dd></dl>
<dl> 
<dt><b>print_split</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Used in connection with the &lt;print-message&gt; function. If this option is <i>set</i>, the command specified by $print_command is executed once for each message which is to be printed. If this option is <i>unset</i>, the command specified by $print_command is executed only once, and all the messages are concatenated, with a form feed as the message separator.</dd> 
 
<dd>Those who use the <a href="/docs/linux/man/1-enscript/">enscript</a>(1) program's mail-printing mode will most likely want to <i>set</i> this option.   </dd></dl>
<dl> 
<dt><b>prompt_after</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If you use an <i>external</i> $pager, setting this variable will cause NeoMutt to prompt you for a command when the pager exits rather than returning to the index menu. If <i>unset</i>, NeoMutt will return to the index menu when the external pager exits.   </dd></dl>
<dl> 
<dt><b>query_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This specifies the command NeoMutt will use to make external address queries. The string may contain a &quot;%s&quot;, which will be substituted with the query string the user types. NeoMutt will add quotes around the string substituted for &quot;%s&quot; automatically according to shell quoting rules, so you should avoid adding your own. If no &quot;%s&quot; is found in the string, NeoMutt will append the user's query to the end of the string. See &quot;query&quot; (https://neomutt.org/guide/advancedusage.html#query) for more information.   </dd></dl>
<dl> 
<dt><b>query_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%3i %t %-25N %-25E | %C%&gt; %Y&quot;</pre> </dd>
<dd>This variable describes the format of the &quot;query&quot; menu. The following <a href="/docs/linux/man/3-printf/">printf</a>(3)-style sequences are understood:</dd></dl> <dl> 
<dt>%A</dt> 
<dd>Full Address (Name and Email)</dd> 
<dt>%C</dt> 
<dd>Comment</dd> 
<dt>%E</dt> 
<dd>Email Address</dd> 
<dt>%i</dt> 
<dd>Index number</dd> 
<dt>%N</dt> 
<dd>Real name</dd> 
<dt>%t</dt> 
<dd>Alias is tagged (selected)</dd> 
<dt>%Y</dt> 
<dd>User-defined tags (labels)</dd> 
<dt>%&gt;X</dt> 
<dd>Right justify the rest of the string and pad with &quot;X&quot;</dd> 
<dt>%|X</dt> 
<dd>Pad to the end of the line with &quot;X&quot;</dd> 
<dt>%*X</dt> 
<dd>Soft-fill with character &quot;X&quot; as pad</dd>
<dd>For an explanation of &quot;soft-fill&quot;, see the $index_format documentation.</dd> 
 
<dd>The following sequences are deprecated; they will be removed in the future.</dd></dl> <dl> 
<dt>%a</dt> 
<dd>Use %E instead</dd> 
<dt>%c</dt> 
<dd>Use %i instead</dd> 
<dt>%e</dt> 
<dd>Use %C instead</dd> 
<dt>%n</dt> 
<dd>Use %N instead</dd>
</dl> 
<dl> 
<dt><b>quit</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>This variable controls whether &quot;quit&quot; and &quot;exit&quot; actually quit from NeoMutt. If this option is <i>set</i>, they do quit, if it is <i>unset</i>, they have no effect, and if it is set to <i>ask-yes</i> or <i>ask-no</i>, you are prompted for confirmation when you try to quit.</dd> 
 
<dd>In order to quit from NeoMutt if this variable is <i>unset</i>, you must send the signal SIGINT to NeoMutt. This can usually be achieved by pressing CTRL-C in the terminal.   </dd></dl>
<dl> 
<dt><b>quote_regex</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;^([ \t]*[|&gt;:}#])+&quot;</pre> </dd>
<dd>A regular expression used in the internal pager to determine quoted sections of text in the body of a message. Quoted text may be filtered out using the &lt;toggle-quoted&gt; command, or colored according to the &quot;color quoted&quot; family of directives.</dd> 
 
<dd>Higher levels of quoting may be colored differently (&quot;color quoted1&quot;, &quot;color quoted2&quot;, etc.). The quoting level is determined by removing the last character from the matched text and recursively reapplying the regular expression until it fails to produce a match.</dd> 
 
<dd>Match detection may be overridden by the $smileys regular expression.   </dd></dl>
<dl> 
<dt><b>read_inc</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>If set to a value greater than 0, NeoMutt will display which message it is currently on when reading a mailbox or when performing search actions such as search and limit. The message is printed after this many messages have been read or searched (e.g., if set to 25, NeoMutt will print a message when it is at message 25, and then again when it gets to message 50). This variable is meant to indicate progress when reading or searching large mailboxes which may take some time. When set to 0, only a single message will appear before the reading the mailbox.</dd> 
 
<dd>Also see the $write_inc, $net_inc and $time_inc variables and the &quot;tuning&quot; section of the manual for performance considerations.   </dd></dl>
<dl> 
<dt><b>read_only</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, all folders are opened in read-only mode.   </dd></dl>
<dl> 
<dt><b>real_name</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies what &quot;real&quot; or &quot;personal&quot; name should be used when sending messages.</dd> 
 
<dd>If not specified, then the user's &quot;real name&quot; will be read from /etc/passwd. This option will not be used, if &quot;$from&quot; is set.   </dd></dl>
<dl> 
<dt><b>recall</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>Controls whether or not NeoMutt recalls postponed messages when composing a new message.</dd> 
 
<dd>Setting this variable to <i>yes</i> is not generally useful, and thus not recommended. Note that the &lt;recall-message&gt; function can be used to manually recall postponed messages.</dd> 
 
<dd>Also see $postponed variable.   </dd></dl>
<dl> 
<dt><b>record</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;~/sent&quot;</pre> </dd>
<dd>This specifies the file into which your outgoing messages should be appended. (This is meant as the primary method for saving a copy of your messages, but another way to do this is using the &quot;my_hdr&quot; command to create a &quot;Bcc:&quot; field with your email address in it.)</dd> 
 
<dd>The value of <i>$record</i> is overridden by the $force_name and $save_name variables, and the &quot;fcc-hook&quot; command. Also see $copy and $write_bcc.   </dd></dl>
<dl> 
<dt><b>reflow_space_quotes</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This option controls how quotes from format=flowed messages are displayed in the pager and when replying (with $text_flowed <i>unset</i>). When set, this option adds spaces after each level of quote marks, turning &quot;&gt;&gt;&gt;foo&quot; into &quot;&gt; &gt; &gt; foo&quot;.</dd> 
 
<dd><b>Note:</b> If $reflow_text is <i>unset</i>, this option has no effect. Also, this option does not affect replies when $text_flowed is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>reflow_text</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will reformat paragraphs in text/plain parts marked format=flowed. If <i>unset</i>, NeoMutt will display paragraphs unaltered from how they appear in the message body. See RFC3676 for details on the <i>format=flowed</i> format.</dd> 
 
<dd>Also see $reflow_wrap, and $wrap.   </dd></dl>
<dl> 
<dt><b>reflow_wrap</b></dt> 
<dd> <pre>Type: number
Default: 78</pre> </dd>
<dd>This variable controls the maximum paragraph width when reformatting text/plain parts when $reflow_text is <i>set</i>. When the value is 0, paragraphs will be wrapped at the terminal's right margin. A positive value sets the paragraph width relative to the left margin. A negative value set the paragraph width relative to the right margin.</dd> 
 
<dd>Be aware that the reformatted lines of a paragraph are still subject to $wrap. This means if $reflow_wrap is 40 and $wrap is 30, then the paragraph gets reformatted to 40 characters a line (due to $reflow_wrap) and afterwards each 40-character-line is split at 30 characters (due to $wrap), resulting in alternating line lengths of 30 and 10 characters.</dd> 
 
<dd>Also see $wrap.   </dd></dl>
<dl> 
<dt><b>reply_regex</b></dt> 
<dd> <pre>Type: regular expression
Default: &quot;^((re|aw|sv)(\[[0-9]+\])*:[ \t]*)*&quot;</pre> </dd>
<dd>A regular expression used to recognize reply messages when threading and replying. The default value corresponds to the standard Latin &quot;Re:&quot; prefix.</dd> 
 
<dd>This value may have been localized by the translator for your locale, adding other prefixes that are common in the locale. You can add your own prefixes by appending inside &quot;^(re)&quot;. For example: &quot;^(re|sv)&quot; or &quot;^(re|aw|sv)&quot;.</dd> 
 
<dd>The second parenthesized expression matches zero or more bracketed numbers following the prefix, such as &quot;Re[1]: &quot;. The initial &quot;\\[&quot; means a literal left-bracket character. Note the backslash must be doubled when used inside a double quoted string in the neomuttrc. &quot;[0-9]+&quot; means one or more numbers. &quot;\\]&quot; means a literal right-bracket. Finally the whole parenthesized expression has a &quot;*&quot; suffix, meaning it can occur zero or more times.</dd> 
 
<dd>The last part matches a colon followed by an optional space or tab. Note &quot;\t&quot; is converted to a literal tab inside a double quoted string. If you use a single quoted string, you would have to type an actual tab character, and would need to convert the double-backslashes to single backslashes.</dd> 
 
<dd>Note: the result of this regex match against the subject is stored in the header cache. Mutt isn't smart enough to invalidate a header cache entry based on changing $reply_regex, so if you aren't seeing correct values in the index, try temporarily turning off the header cache. If that fixes the problem, then once the variable is set to your liking, remove your stale header cache files and turn the header cache back on.   </dd></dl>
<dl> 
<dt><b>reply_self</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>unset</i> and you are replying to a message sent by you, NeoMutt will assume that you want to reply to the recipients of that message rather than to yourself.</dd> 
 
<dd>Also see the &quot;alternates&quot; command.   </dd></dl>
<dl> 
<dt><b>reply_to</b></dt> 
<dd> <pre>Type: quadoption
Default: ask-yes</pre> </dd>
<dd>If <i>set</i>, when replying to a message, NeoMutt will use the address listed in the Reply-to: header as the recipient of the reply. If <i>unset</i>, it will use the address in the From: header field instead. This option is useful for reading a mailing list that sets the Reply-To: header field to the list address and you want to send a private message to the author of a message.   </dd></dl>
<dl> 
<dt><b>reply_with_xorig</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable provides a toggle. When active, the From: header will be extracted from the current mail's 'X-Original-To:' header. This setting does not have precedence over &quot;reverse_real_name&quot;.</dd> 
 
<dd>Assuming 'fast_reply' is disabled, this option will prompt the user with a prefilled From: header.   </dd></dl>
<dl> 
<dt><b>resolve</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, the cursor in a list will be automatically advanced to the next (possibly undeleted) message/attachment/entry whenever a command that modifies the current message/attachment/entry is executed.</dd> 
 
<dd>Examples of such commands are tagging a message, deleting an entry, or saving an attachment.   </dd></dl>
<dl> 
<dt><b>resume_draft_files</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, draft files (specified by -H on the command line) are processed similarly to when resuming a postponed message. Recipients are not prompted for; send-hooks are not evaluated; no alias expansion takes place; user-defined headers and signatures are not added to the message.   </dd></dl>
<dl> 
<dt><b>resume_edited_draft_files</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, draft files previously edited (via -E -H on the command line) will have $resume_draft_files automatically set when they are used as a draft file again.</dd> 
 
<dd>The first time a draft file is saved, NeoMutt will add a header, X-Mutt-Resume-Draft to the saved file. The next time the draft file is read in, if NeoMutt sees the header, it will set $resume_draft_files.</dd> 
 
<dd>This option is designed to prevent multiple signatures, user-defined headers, and other processing effects from being made multiple times to the draft file.   </dd></dl>
<dl> 
<dt><b>reverse_alias</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable controls whether or not NeoMutt will display the &quot;personal&quot; name from your aliases in the index menu if it finds an alias that matches the message's sender. For example, if you have the following alias:  </dd> 
 
<dd> <pre>alias juser abd30425@somewhere.net (Joe User)
    </pre> </dd> 
 
<dd>and then you receive mail which contains the following header:  </dd> 
 
<dd> <pre>From: abd30425@somewhere.net
    </pre> </dd> 
 
<dd>It would be displayed in the index menu as &quot;Joe User&quot; instead of &quot;abd30425@somewhere.net.&quot; This is useful when the person's e-mail address is not human friendly.   </dd></dl>
<dl> 
<dt><b>reverse_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>It may sometimes arrive that you receive mail to a certain machine, move the messages to another machine, and reply to some the messages from there. If this variable is <i>set</i>, the default <i>From:</i> line of the reply messages is built using the address where you received the messages you are replying to <b>if</b> that address matches your &quot;alternates&quot;. If the variable is <i>unset</i>, or the address that would be used doesn't match your &quot;alternates&quot;, the <i>From:</i> line will use your address on the current machine.</dd> 
 
<dd>Also see the &quot;alternates&quot; command and $reverse_real_name.   </dd></dl>
<dl> 
<dt><b>reverse_real_name</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable fine-tunes the behavior of the $reverse_name feature.</dd> 
 
<dd>When it is <i>unset</i>, NeoMutt will remove the real name part of a matching address. This allows the use of the email address without having to also use what the sender put in the real name field.</dd> 
 
<dd>When it is <i>set</i>, NeoMutt will use the matching address as-is.</dd> 
 
<dd>In either case, a missing real name will be filled in afterwards using the value of $real_name.   </dd></dl>
<dl> 
<dt><b>rfc2047_parameters</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>set</i>, NeoMutt will decode RFC2047-encoded MIME parameters. You want to set this variable when NeoMutt suggests you to save attachments to files named like:  </dd> 
 
<dd> <pre>=?iso-8859-1?Q?file=5F=E4=5F991116=2Ezip?=
=?utf-8?Q?z=C4=99ta.png?=
    </pre> </dd> 
 
<dd>When this variable is <i>set</i> interactively, the change won't be active until you change folders.</dd> 
 
<dd>Note that this use of RFC2047's encoding is explicitly prohibited by the standard, but nevertheless encountered in the wild and produced by, e.g., Outlook.</dd> 
 
<dd>Also note that setting this parameter will <i>not</i> have the effect that NeoMutt <i>generates</i> this kind of encoding. Instead, NeoMutt will unconditionally use the encoding specified in RFC2231.   </dd></dl>
<dl> 
<dt><b>save_address</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will take the sender's full address when choosing a default folder for saving a mail. If $save_name or $force_name is <i>set</i> too, the selection of the Fcc folder will be changed as well.   </dd></dl>
<dl> 
<dt><b>save_empty</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, mailboxes which contain no saved messages will be removed when closed (the exception is $spool_file which is never removed). If <i>set</i>, mailboxes are never removed.</dd> 
 
<dd><b>Note:</b> This only applies to mbox and MMDF folders, NeoMutt does not delete MH and Maildir directories.   </dd></dl>
<dl> 
<dt><b>save_history</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable controls the size of the history (per category) saved in the $history_file file.</dd> 
 
<dd>Setting this to a value greater than $history is possible. However, there will never be more than $history entries to select from even if more are recorded in the history file.   </dd></dl>
<dl> 
<dt><b>save_name</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This variable controls how copies of outgoing messages are saved. When <i>set</i>, a check is made to see if a mailbox specified by the recipient address exists (this is done by searching for a mailbox in the $folder directory with the <i>username</i> part of the recipient address). If the mailbox exists, the outgoing message will be saved to that mailbox, otherwise the message is saved to the $record mailbox.</dd> 
 
<dd>Also see the $force_name variable.   </dd></dl>
<dl> 
<dt><b>save_unsubscribed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, info about unsubscribed newsgroups will be saved into &quot;newsrc&quot; file and into cache.   </dd></dl>
<dl> 
<dt><b>score</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When this variable is <i>unset</i>, scoring is turned off. This can be useful to selectively disable scoring for certain folders when the $score_threshold_delete variable and related are used.   </dd></dl>
<dl> 
<dt><b>score_threshold_delete</b></dt> 
<dd> <pre>Type: number
Default: -1</pre> </dd>
<dd>Messages which have been assigned a score equal to or lower than the value of this variable are automatically marked for deletion by NeoMutt. Since NeoMutt scores are always greater than or equal to zero, the default setting of this variable will never mark a message for deletion.   </dd></dl>
<dl> 
<dt><b>score_threshold_flag</b></dt> 
<dd> <pre>Type: number
Default: 9999</pre> </dd>
<dd>Messages which have been assigned a score greater than or equal to this variable's value are automatically marked &quot;flagged&quot;.   </dd></dl>
<dl> 
<dt><b>score_threshold_read</b></dt> 
<dd> <pre>Type: number
Default: -1</pre> </dd>
<dd>Messages which have been assigned a score equal to or lower than the value of this variable are automatically marked as read by NeoMutt. Since NeoMutt scores are always greater than or equal to zero, the default setting of this variable will never mark a message read.   </dd></dl>
<dl> 
<dt><b>search_context</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>For the pager, this variable specifies the number of lines shown before search results. By default, search results will be top-aligned.   </dd></dl>
<dl> 
<dt><b>send_charset</b></dt> 
<dd> <pre>Type: string list
Default: &quot;us-ascii:iso-8859-1:utf-8&quot;</pre> </dd>
<dd>A colon-delimited list of character sets for outgoing messages. NeoMutt will use the first character set into which the text can be converted exactly. If your $charset is not &quot;iso-8859-1&quot; and recipients may not understand &quot;UTF-8&quot;, it is advisable to include in the list an appropriate widely used standard character set (such as &quot;iso-8859-2&quot;, &quot;koi8-r&quot; or &quot;iso-2022-jp&quot;) either instead of or after &quot;iso-8859-1&quot;.</dd> 
 
<dd>In case the text can't be converted into one of these exactly, NeoMutt uses $charset as a fallback.   </dd></dl>
<dl> 
<dt><b>sendmail</b></dt> 
<dd> <pre>Type: command
Default: &quot;/usr/sbin/sendmail -oem -oi&quot;</pre> </dd>
<dd>Specifies the program and arguments used to deliver mail sent by NeoMutt. NeoMutt expects that the specified program interprets additional arguments as recipient addresses. NeoMutt appends all recipients after adding a -- delimiter (if not already present). Additional flags, such as for $use_8bit_mime, $use_envelope_from, $dsn_notify, or $dsn_return will be added before the delimiter.</dd> 
 
<dd><b>Note:</b> This command is invoked differently from most other commands in NeoMutt. It is tokenized by space, and invoked directly via <a href="/docs/linux/man/3-execvp/">execvp</a>(3) with an array of arguments - so commands or arguments with spaces in them are not supported. The shell is not used to run the command, so shell quoting is also not supported.</dd> 
 
<dd><b>See also:</b> $write_bcc.   </dd></dl>
<dl> 
<dt><b>sendmail_wait</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Specifies the number of seconds to wait for the $sendmail process to finish before giving up and putting delivery in the background.</dd> 
 
<dd>NeoMutt interprets the value of this variable as follows:</dd></dl> <dl> 
<dt>&gt;0</dt> 
<dd>number of seconds to wait for sendmail to finish before continuing</dd> 
<dt>0</dt> 
<dd>wait forever for sendmail to finish</dd> 
<dt>&lt;0</dt> 
<dd>always put sendmail in the background without waiting</dd>
<dd>Note that if you specify a value other than 0, the output of the child process will be put in a temporary file. If there is some error, you will be informed as to where to find the output.   </dd></dl>
<dl> 
<dt><b>shell</b></dt> 
<dd> <pre>Type: command
Default: &quot;/bin/sh&quot;</pre> </dd>
<dd>Command to use when spawning a subshell. If not specified, then the user's login shell from /etc/passwd is used.   </dd></dl>
<dl> 
<dt><b>show_multipart_alternative</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>When <i>set</i> to info, the multipart/alternative information is shown. When <i>set</i> to inline, all of the alternatives are displayed. When not set, the default behavior is to show only the chosen alternative.   </dd></dl>
<dl> 
<dt><b>show_new_news</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i>, news server will be asked for new newsgroups on entering the browser. Otherwise, it will be done only once for a news server. Also controls whether or not number of new articles of subscribed newsgroups will be then checked.   </dd></dl>
<dl> 
<dt><b>show_only_unread</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, only subscribed newsgroups that contain unread articles will be displayed in browser.   </dd></dl>
<dl> 
<dt><b>sidebar_component_depth</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>By default the sidebar will show the mailbox's path, relative to the $folder variable. This specifies the number of parent directories to hide from display in the sidebar. For example: If a maildir is normally displayed in the sidebar as dir1/dir2/dir3/maildir, setting sidebar_component_depth=2 will display it as dir3/maildir, having truncated the 2 highest directories.</dd> 
 
<dd><b>See also:</b> $sidebar_short_path   </dd></dl>
<dl> 
<dt><b>sidebar_delim_chars</b></dt> 
<dd> <pre>Type: string
Default: &quot;/.&quot;</pre> </dd>
<dd>This contains the list of characters which you would like to treat as folder separators for displaying paths in the sidebar.</dd> 
 
<dd>Local mail is often arranged in directories: 'dir1/dir2/mailbox'.  </dd> 
 
<dd> <pre>set sidebar_delim_chars='/'
    </pre> </dd> 
 
<dd>IMAP mailboxes are often named: 'folder1.folder2.mailbox'.  </dd> 
 
<dd> <pre>set sidebar_delim_chars='.'
    </pre> </dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_folder_indent, $sidebar_indent_string.   </dd></dl>
<dl> 
<dt><b>sidebar_divider_char</b></dt> 
<dd> <pre>Type: string
Default: &quot;|&quot;</pre> </dd>
<dd>The default is a Unicode vertical line.</dd> 
 
<dd>This specifies the characters to be drawn between the sidebar (when visible) and the other NeoMutt panels. ASCII and Unicode line-drawing characters are supported.</dd> 
 
<dd>The divider char can be set to an empty string for some extra space. If empty, setting the sidebar_background color may help distinguish the sidebar from other panels.   </dd></dl>
<dl> 
<dt><b>sidebar_folder_indent</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Set this to indent mailboxes in the sidebar.</dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_indent_string, $sidebar_delim_chars.   </dd></dl>
<dl> 
<dt><b>sidebar_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;%D%*  %n&quot;</pre> </dd>
<dd>This variable allows you to customize the sidebar display. This string is similar to $index_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%a</dt> 
<dd> <p>Alert: 1 if user is notified of new mail</p> </dd> 
<dt>%B</dt> 
<dd> <p>Name of the mailbox</p> </dd> 
<dt>%d</dt> 
<dd>* @ Number of deleted messages in the mailbox</dd> 
<dt>%D</dt> 
<dd> <p>Descriptive name of the mailbox</p> </dd> 
<dt>%F</dt> 
<dd>* Number of flagged messages in the mailbox</dd> 
<dt>%L</dt> 
<dd>* @ Number of messages after limiting</dd> 
<dt>%n</dt> 
<dd> <p>&quot;N&quot; if mailbox has new mail, &quot; &quot; (space) otherwise</p> </dd> 
<dt>%N</dt> 
<dd>* Number of unread messages in the mailbox (seen or unseen)</dd> 
<dt>%o</dt> 
<dd>* Number of old messages in the mailbox (unread, seen)</dd> 
<dt>%p</dt> 
<dd> <p>Poll: 1 if Mailbox is checked for new mail</p> </dd> 
<dt>%r</dt> 
<dd>* Number of read messages in the mailbox (read, seen)</dd> 
<dt>%S</dt> 
<dd>* Size of mailbox (total number of messages)</dd> 
<dt>%t</dt> 
<dd>* @ Number of tagged messages in the mailbox</dd> 
<dt>%Z</dt> 
<dd>* Number of new messages in the mailbox (unread, unseen)</dd> 
<dt>%!</dt> 
<dd> <p>&quot;!&quot; : one flagged message; &quot;!!&quot; : two flagged messages; &quot;n!&quot; : n flagged messages (for n &gt; 2). Otherwise prints nothing.</p> </dd> 
<dt>%&gt;X</dt> 
<dd> <p>Right justify the rest of the string and pad with &quot;X&quot;</p> </dd> 
<dt>%|X</dt> 
<dd> <p>Pad to the end of the line with &quot;X&quot;</p> </dd> 
<dt>%*X</dt> 
<dd> <p>Soft-fill with character &quot;X&quot; as pad</p> </dd>
<dd>* = Can be optionally printed if nonzero</dd> 
 
<dd>@ = Only applicable to the current folder</dd> 
 
<dd>In order to use %S, %N, %F, and %!, $mail_check_stats must be <i>set</i>. When thus set, a suggested value for this option is &quot;%B%&lt;F? [%F]&gt;%* %&lt;N?%N/&gt;%S&quot;.   </dd></dl>
<dl> 
<dt><b>sidebar_indent_string</b></dt> 
<dd> <pre>Type: string
Default: &quot;  &quot;</pre> </dd>
<dd>This specifies the string that is used to indent mailboxes in the sidebar. It defaults to two spaces.</dd> 
 
<dd><b>See also:</b> $sidebar_short_path, $sidebar_folder_indent, $sidebar_delim_chars.   </dd></dl>
<dl> 
<dt><b>sidebar_new_mail_only</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the sidebar will only display mailboxes containing new, or flagged, mail.</dd> 
 
<dd><b>See also:</b> sidebar_pin, $sidebar_non_empty_mailbox_only.   </dd></dl>
<dl> 
<dt><b>sidebar_next_new_wrap</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the &lt;sidebar-next-new&gt; command will not stop at the end of the list of mailboxes, but wrap around to the beginning. The &lt;sidebar-prev-new&gt; command is similarly affected, wrapping around to the end of the list.   </dd></dl>
<dl> 
<dt><b>sidebar_non_empty_mailbox_only</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the sidebar will only display mailboxes that contain one or more mails.</dd> 
 
<dd><b>See also:</b> $sidebar_new_mail_only, sidebar_pin.   </dd></dl>
<dl> 
<dt><b>sidebar_on_right</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When set, the sidebar will appear on the right-hand side of the screen.   </dd></dl>
<dl> 
<dt><b>sidebar_short_path</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>By default the sidebar will show the mailbox's path, relative to the $folder variable. Setting sidebar_shortpath=yes will shorten the names relative to the previous name. Here's an example:</dd></dl> <dl> 
<dt><b>shortpath=no</b></dt> 
<dd><b>shortpath=yes</b> <b>shortpath=yes, folderindent=yes, indentstr=&quot;..&quot;</b></dd> 
<dt>fruit</dt> 
<dd>fruit fruit</dd> 
<dt>fruit.apple</dt> 
<dd>apple ..apple</dd> 
<dt>fruit.banana</dt> 
<dd>banana ..banana</dd> 
<dt>fruit.cherry</dt> 
<dd>cherry ..cherry</dd>
<dd><b>See also:</b> $sidebar_delim_chars, $sidebar_folder_indent, $sidebar_indent_string, $sidebar_component_depth.   </dd></dl>
<dl> 
<dt><b>sidebar_sort</b></dt> 
<dd> <pre>Type: sort order
Default: unsorted</pre> </dd>
<dd>Specifies how to sort mailbox entries in the sidebar.</dd></dl> <dl> 
<dt><b>Value</b></dt> 
<dd><b>Sort by</b></dd> 
<dt>count</dt> 
<dd>Total message count</dd> 
<dt>desc</dt> 
<dd>Mailbox description</dd> 
<dt>flagged</dt> 
<dd>Count of flagged messages</dd> 
<dt>path</dt> 
<dd>Mailbox path (alphabetically)</dd> 
<dt>unread</dt> 
<dd>Count of unread messages</dd> 
<dt>unsorted</dt> 
<dd>The order the mailboxes were configured</dd>
</dl> <dl> 
<dt><b>Deprecated Value</b></dt> 
<dd><b>Use this instead</b></dd> 
<dt>alpha</dt> 
<dd>path</dd> 
<dt>mailbox-order</dt> 
<dd>unsorted</dd> 
<dt>name</dt> 
<dd>path</dd> 
<dt>new</dt> 
<dd>unread</dd>
</dl>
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
<dd>If <i>set</i>, a line containing &quot;-- &quot; (note the trailing space) will be inserted before your $signature. It is <b>strongly</b> recommended that you not <i>unset</i> this variable unless your signature contains just your name. The reason for this is because many software packages use &quot;-- \n&quot; to detect your signature. For example, NeoMutt has the ability to highlight the signature in a different color in the built-in pager.   </dd></dl>
<dl> 
<dt><b>sig_on_top</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, the signature will be included before any quoted or forwarded text. It is <b>strongly</b> recommended that you do not set this variable unless you really know what you are doing, and are prepared to take some heat from netiquette guardians.   </dd></dl>
<dl> 
<dt><b>signature</b></dt> 
<dd> <pre>Type: path
Default: &quot;~/.signature&quot;</pre> </dd>
<dd>Specifies the filename of your signature, which is appended to all outgoing messages. If the filename ends with a pipe (&quot;|&quot;), it is assumed that filename is a shell command and input should be read from its standard output.   </dd></dl>
<dl> 
<dt><b>simple_search</b></dt> 
<dd> <pre>Type: string
Default: &quot;~f %s | ~s %s&quot;</pre> </dd>
<dd>Specifies how NeoMutt should expand a simple search into a real search pattern. A simple search is one that does not contain any of the &quot;~&quot; pattern operators. See &quot;patterns&quot; for more information on search patterns.</dd> 
 
<dd>simple_search applies to several functions, e.g. &lt;delete-pattern&gt;, &lt;limit&gt;, searching in the index, and all of the index colors.</dd> 
 
<dd>For example, if you simply type &quot;joe&quot; at a search or limit prompt, NeoMutt will automatically expand it to the value specified by this variable by replacing &quot;%s&quot; with the supplied string. For the default value, &quot;joe&quot; would be expanded to: &quot;~f joe | ~s joe&quot;.   </dd></dl>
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
Default: &quot;(&gt;From )|(:[-^]?[][)(&gt;&lt;}{|/DP])&quot;</pre> </dd>
<dd>The <i>pager</i> uses this variable to catch some common false positives of $quote_regex, most notably smileys and not consider a line quoted text if it also matches $smileys. This mostly happens at the beginning of a line.   </dd></dl>
<dl> 
<dt><b>smime_ask_cert_label</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This flag controls whether you want to be asked to enter a label for a certificate about to be added to the database or not. It is <i>set</i> by default. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_ca_location</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>This variable contains the name of either a directory, or a file which contains trusted certificates for use with OpenSSL. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_certificates</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>Since for S/MIME there is no pubring/secring as with PGP, NeoMutt has to handle storage and retrieval of keys by itself. This is very basic right now, and keys and certificates are stored in two different directories, both named as the hash-value retrieved from OpenSSL. There is an index file which contains mailbox-address keyid pairs, and which can be manually edited. This option points to the location of the certificates. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_decrypt_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This format string specifies a command which is used to decrypt application/pkcs7-mime attachments.</dd> 
 
<dd>The OpenSSL command formats have their own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences similar to PGP's:</dd></dl> <dl> 
<dt>%a</dt> 
<dd>The algorithm used for encryption.</dd> 
<dt>%c</dt> 
<dd>One or more certificate IDs.</dd> 
<dt>%C</dt> 
<dd>CA location: Depending on whether $smime_ca_location points to a directory or file, this expands to &quot;-CApath $smime_ca_location&quot; or &quot;-CAfile $smime_ca_location&quot;.</dd> 
<dt>%d</dt> 
<dd>The message digest algorithm specified with $smime_sign_digest_alg.</dd> 
<dt>%f</dt> 
<dd>Expands to the name of a file containing a message.</dd> 
<dt>%i</dt> 
<dd>Intermediate certificates</dd> 
<dt>%k</dt> 
<dd>The key-pair specified with $smime_default_key</dd> 
<dt>%s</dt> 
<dd>Expands to the name of a file containing the signature part of a multipart/signed attachment when verifying it.</dd>
<dd>For examples on how to configure these formats, see the smime.rc in the samples/ subdirectory which has been installed on your system alongside the documentation. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_decrypt_use_default_key</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (default) this tells NeoMutt to use the default key for decryption. Otherwise, if managing multiple certificate-key-pairs, NeoMutt will try to use the mailbox-address to determine the key to use. It will ask you to supply a key, if it can't find one. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_default_key</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>This is the default key-pair to use for S/MIME operations, and must be set to the keyid (the hash-value that OpenSSL generates) to work properly.</dd> 
 
<dd>It will be used for encryption (see $postpone_encrypt and $smime_self_encrypt). If GPGME is enabled, this is the key id displayed by gpgsm.</dd> 
 
<dd>It will be used for decryption unless $smime_decrypt_use_default_key is <i>unset</i>.</dd> 
 
<dd>It will also be used for signing unless $smime_sign_as is set.</dd> 
 
<dd>(S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_encrypt_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to create encrypted S/MIME messages.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)</dd> 
 
<dd>Encrypt the message to $smime_default_key too. (S/MIME only)</dd> 
 
<dd><b>Note:</b> On Debian systems, this defaults to the first existing file in the following list: ~/.smime/ca-certificates.crt ~/.smime/ca-bundle.crt /etc/ssl/certs/ca-certificates.crt.   </dd></dl>
<dl> 
<dt><b>smime_encrypt_with</b></dt> 
<dd> <pre>Type: string
Default: &quot;aes256&quot;</pre> </dd>
<dd>This sets the algorithm that should be used for encryption. Valid choices are &quot;aes128&quot;, &quot;aes192&quot;, &quot;aes256&quot;, &quot;des&quot;, &quot;des3&quot;, &quot;rc2-40&quot;, &quot;rc2-64&quot;, &quot;rc2-128&quot;. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_cert_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to extract X509 certificates from a PKCS7 structure.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_cert_email_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to extract the mail address(es) used for storing X509 certificates, and for verification purposes (to check whether the certificate was issued for the sender's mailbox).</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_get_signer_cert_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to extract only the signers X509 certificate from a S/MIME signature, so that the certificate's owner may get compared to the email's &quot;From:&quot; field.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_import_cert_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to import a certificate via smime_keys.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. NOTE: %c and %k will default to $smime_sign_as if set, otherwise $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_is_default</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>The default behavior of NeoMutt is to use PGP on all auto-sign/encryption operations. To override and to use OpenSSL instead this must be <i>set</i>. However, this has no effect while replying, since NeoMutt will automatically select the same application that was used to sign/encrypt the original message. (Note that this variable can be overridden by unsetting $crypt_auto_smime.) (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_keys</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>Since for S/MIME there is no pubring/secring as with PGP, NeoMutt has to handle storage and retrieval of keys/certs by itself. This is very basic right now, and stores keys and certificates in two different directories, both named as the hash-value retrieved from OpenSSL. There is an index file which contains mailbox-address keyid pair, and which can be manually edited. This option points to the location of the private keys. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_pk7out_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to extract PKCS7 structures of S/MIME signatures, in order to extract the public X509 certificate(s).</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_self_encrypt</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, S/MIME encrypted messages will also be encrypted using the certificate in $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_as</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>If you have a separate key to use for signing, you should set this to the signing key. Most people will only need to set $smime_default_key. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to created S/MIME signatures of type multipart/signed, which can be read by all mail clients.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_sign_digest_alg</b></dt> 
<dd> <pre>Type: string
Default: &quot;sha256&quot;</pre> </dd>
<dd>This sets the algorithm that should be used for the signature message digest. Valid choices are &quot;md5&quot;, &quot;sha1&quot;, &quot;sha224&quot;, &quot;sha256&quot;, &quot;sha384&quot;, &quot;sha512&quot;. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_timeout</b></dt> 
<dd> <pre>Type: number
Default: 300</pre> </dd>
<dd>The number of seconds after which a cached passphrase will expire if not used. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_verify_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to verify S/MIME signatures of type multipart/signed.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smime_verify_opaque_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>This command is used to verify S/MIME signatures of type application/pkcs7-mime.</dd> 
 
<dd>This is a format string, see the $smime_decrypt_command command for possible <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences. (S/MIME only)   </dd></dl>
<dl> 
<dt><b>smtp_authenticators</b></dt> 
<dd> <pre>Type: string list
Default: &quot;&quot;</pre> </dd>
<dd>This is a colon-separated list of authentication methods NeoMutt may attempt to use to log in to an SMTP server, in the order NeoMutt should try them. Authentication methods are any SASL mechanism, e.g. &quot;plain&quot;, &quot;digest-md5&quot;, &quot;gssapi&quot; or &quot;cram-md5&quot;. This option is case-insensitive. If it is &quot;unset&quot; (the default) NeoMutt will try all available methods, in order from most-secure to least-secure. Support for the &quot;plain&quot; mechanism is bundled; other mechanisms are provided by an external SASL library (look for '+sasl' in the output of neomutt -v).</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set smtp_authenticators=&quot;digest-md5:cram-md5&quot;
    </pre>   </dd></dl>
<dl> 
<dt><b>smtp_oauth_refresh_command</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>The command to run to generate an OAUTH refresh token for authorizing your connection to your SMTP server. This command will be run on every connection attempt that uses the OAUTHBEARER or XOAUTH2 authentication mechanisms. See &quot;oauth&quot; for details.   </dd></dl>
<dl> 
<dt><b>smtp_pass</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Specifies the password for your SMTP account. If <i>unset</i>, NeoMutt will prompt you for your password when you first send mail via SMTP. See $smtp_url to configure NeoMutt to send mail via SMTP.</dd> 
 
<dd><b>Warning</b>: you should only use this option when you are on a fairly secure machine, because the superuser can read your neomuttrc even if you are the only one who can read the file.   </dd></dl>
<dl> 
<dt><b>smtp_url</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Defines the SMTP smarthost where sent messages should relayed for delivery. This should take the form of an SMTP URL, e.g.:  </dd> 
 
<dd> <pre>smtp[s]://[user[:pass]@]host[:port]
    </pre> </dd> 
 
<dd>where &quot;[...]&quot; denotes an optional part. Setting this variable overrides the value of the $sendmail variable.</dd> 
 
<dd>Also see $write_bcc.   </dd></dl>
<dl> 
<dt><b>smtp_user</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>The username for the SMTP server.</dd> 
 
<dd>This variable defaults to your user name on the local machine.   </dd></dl>
<dl> 
<dt><b>socket_timeout</b></dt> 
<dd> <pre>Type: number
Default: 30</pre> </dd>
<dd>Causes NeoMutt to timeout any socket connect/read/write operation (for IMAP, POP or SMTP) after this many seconds. A negative value causes NeoMutt to wait indefinitely.   </dd></dl>
<dl> 
<dt><b>sort</b></dt> 
<dd> <pre>Type: sort order
Default: date</pre> </dd>
<dd>Specifies how to sort messages in the &quot;index&quot; menu.</dd></dl> <dl> 
<dt><b>Value</b></dt> 
<dd><b>Sort by</b></dd> 
<dt>date</dt> 
<dd>The date the email was sent</dd> 
<dt>date-received</dt> 
<dd>When the message was delivered locally</dd> 
<dt>from</dt> 
<dd>The email's From field</dd> 
<dt>label</dt> 
<dd>The emails label</dd> 
<dt>score</dt> 
<dd>The email's score</dd> 
<dt>size</dt> 
<dd>The size of the email</dd> 
<dt>spam</dt> 
<dd>The email's spam score</dd> 
<dt>subject</dt> 
<dd>The email's subject</dd> 
<dt>threads</dt> 
<dd>Email threads</dd> 
<dt>to</dt> 
<dd>The email's To field</dd> 
<dt>unsorted</dt> 
<dd>The order the messages appear in the mailbox</dd>
</dl> <dl> 
<dt><b>Deprecated Value</b></dt> 
<dd><b>Use this instead</b></dd> 
<dt>date-sent</dt> 
<dd>date</dd> 
<dt>mailbox-order</dt> 
<dd>unsorted</dd>
<dd>You may optionally use the &quot;reverse-&quot; prefix to specify reverse sorting order, or the &quot;last-&quot; prefix to sort threads based on the corresponding attribute of the last descendant rather than the thread root. If both prefixes are in use, &quot;reverse-&quot; must come before &quot;last-&quot;. The &quot;last-&quot; prefix has no effect on a flat view.</dd> 
 
<dd>Any ties in the primary sort are broken by $sort_aux. When $use_threads is &quot;threads&quot; or &quot;reverse&quot;, $sort controls the sorting between threads, and $sort_aux controls the sorting within a thread.</dd> 
 
<dd>The values of &quot;threads&quot; and &quot;reverse-threads&quot; are legacy options, which cause the value of $sort_aux to also control sorting between threads, and they may not be used with the &quot;last-&quot; prefix. The preferred way to enable a threaded view is via $use_threads. This variable can also be set via the &lt;sort-mailbox&gt; and &lt;sort-reverse&gt; functions.</dd> 
 
<dd>Note: When $use_threads is &quot;threads&quot;, the last thread sorts to the bottom; when it is &quot;reversed&quot;, the last thread sorts to the top. The use of &quot;reverse-&quot; in $sort swaps which end the last thread will sort to.</dd> 
 
<dd>See the &quot;Use Threads Feature&quot; section for further explanation and examples, https://neomutt.org/feature/use-threads   </dd></dl>
<dl> 
<dt><b>sort_aux</b></dt> 
<dd> <pre>Type: sort order
Default: date</pre> </dd>
<dd>This provides a secondary sort for messages in the &quot;index&quot; menu, used when the $sort value is equal for two messages.</dd> 
 
<dd>When sorting by threads, this variable controls how subthreads are sorted within a single thread (for the order between threads, see $sort). This can be set to any value that $sort can, including with the use of &quot;reverse-&quot; and &quot;last-&quot; prefixes, except for variations using &quot;threads&quot; (in that case, NeoMutt will just use &quot;date&quot;). For instance,  </dd> 
 
<dd> <pre>set sort_aux=last-date-received
    </pre> </dd> 
 
<dd>would mean that if a new message is received in a thread, that subthread becomes the last one displayed (or the first, if you have &quot;set use_threads=reverse&quot;.) When using $use_threads, it is more common to use &quot;last-&quot; with $sort and not with $sort_aux.</dd> 
 
<dd>See the &quot;Use Threads Feature&quot; section for further explanation and examples, https://neomutt.org/feature/use-threads   </dd></dl>
<dl> 
<dt><b>sort_re</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>This variable is only useful when sorting by threads with $strict_threads <i>unset</i>. In that case, it changes the heuristic neomutt uses to thread messages by subject. With $sort_re <i>set</i>, neomutt will only attach a message as the child of another message by subject if the subject of the child message starts with a substring matching the setting of $reply_regex. With $sort_re <i>unset</i>, neomutt will attach the message whether or not this is the case, as long as the non-$reply_regex parts of both messages are identical.   </dd></dl>
<dl> 
<dt><b>spam_separator</b></dt> 
<dd> <pre>Type: string
Default: &quot;,&quot;</pre> </dd>
<dd>This variable controls what happens when multiple spam headers are matched: if <i>unset</i>, each successive header will overwrite any previous matches value for the spam label. If <i>set</i>, each successive match will append to the previous, using this variable's value as a separator.   </dd></dl>
<dl> 
<dt><b>spool_file</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;&quot;</pre> </dd>
<dd>If your spool mailbox is in a non-default place where NeoMutt can't find it, you can specify its location with this variable. The description from &quot;named-mailboxes&quot; may be used for the spool_file.</dd> 
 
<dd>If not specified, then the environment variables $MAIL and $MAILDIR will be checked.   </dd></dl>
<dl> 
<dt><b>ssl_ca_certificates_file</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>This variable specifies a file containing trusted CA certificates. Any server certificate that is signed with one of these CA certificates is also automatically accepted. (GnuTLS only)</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set ssl_ca_certificates_file=/etc/ssl/certs/ca-certificates.crt
    </pre>   </dd></dl>
<dl> 
<dt><b>ssl_ciphers</b></dt> 
<dd> <pre>Type: string
Default: &quot;&quot;</pre> </dd>
<dd>Contains a colon-separated list of ciphers to use when using SSL. For OpenSSL, see ciphers(1) for the syntax of the string.</dd> 
 
<dd>For GnuTLS, this option will be used in place of &quot;NORMAL&quot; at the start of the priority string. See <a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a>(3) for the syntax and more details. (Note: GnuTLS version 2.1.7 or higher is required.)   </dd></dl>
<dl> 
<dt><b>ssl_client_cert</b></dt> 
<dd> <pre>Type: path
Default: &quot;&quot;</pre> </dd>
<dd>The file containing a client certificate and its associated private key.   </dd></dl>
<dl> 
<dt><b>ssl_force_tls</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If this variable is <i>set</i>, NeoMutt will require that all connections to remote servers be encrypted. Furthermore it will attempt to negotiate TLS even if the server does not advertise the capability, since it would otherwise have to abort the connection anyway. This option supersedes $ssl_starttls.   </dd></dl>
<dl> 
<dt><b>ssl_min_dh_prime_bits</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>This variable specifies the minimum acceptable prime size (in bits) for use in any Diffie-Hellman key exchange. A value of 0 will use the default from the GNUTLS library. (GnuTLS only)   </dd></dl>
<dl> 
<dt><b>ssl_starttls</b></dt> 
<dd> <pre>Type: quadoption
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), NeoMutt will attempt to use STARTTLS on servers advertising the capability. When <i>unset</i>, NeoMutt will not attempt to use STARTTLS regardless of the server's capabilities.</dd> 
 
<dd><b>Note</b> that STARTTLS is subject to many kinds of attacks, including the ability of a machine-in-the-middle to suppress the advertising of support. Setting $ssl_force_tls is recommended if you rely on STARTTLS.   </dd></dl>
<dl> 
<dt><b>ssl_use_system_certs</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If set to <i>yes</i>, NeoMutt will use CA certificates in the system-wide certificate store when checking if a server certificate is signed by a trusted CA. (OpenSSL only)   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1_2</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> , NeoMutt will use TLSv1.2 when communicating with servers that request it.   </dd></dl>
<dl> 
<dt><b>ssl_use_tlsv1_3</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> , NeoMutt will use TLSv1.3 when communicating with servers that request it.   </dd></dl>
<dl> 
<dt><b>ssl_verify_dates</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), NeoMutt will not automatically accept a server certificate that is either not yet valid or already expired. You should only unset this for particular known hosts, using the &lt;account-hook&gt; function.   </dd></dl>
<dl> 
<dt><b>ssl_verify_host</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>If <i>set</i> (the default), NeoMutt will not automatically accept a server certificate whose host name does not match the host used in your folder URL. You should only unset this for particular known hosts, using the &lt;account-hook&gt; function.   </dd></dl>
<dl> 
<dt><b>ssl_verify_partial_chains</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>This option should not be changed from the default unless you understand what you are doing.</dd> 
 
<dd>Setting this variable to <i>yes</i> will permit verifying partial certification chains, i. e. a certificate chain where not the root, but an intermediate certificate CA, or the host certificate, are marked trusted (in $certificate_file), without marking the root signing CA as trusted.</dd> 
 
<dd>(OpenSSL 1.0.2b and newer only).   </dd></dl>
<dl> 
<dt><b>status_chars</b></dt> 
<dd> <pre>Type: character string
Default: &quot;-*%A&quot;</pre> </dd>
<dd>Controls the characters used by the &quot;%r&quot; indicator in $status_format.</dd></dl> <dl> 
<dt><b>Character</b></dt> 
<dd><b>Default</b> <b>Description</b></dd> 
<dt>1</dt> 
<dd>- Mailbox is unchanged</dd> 
<dt>2</dt> 
<dd>* Mailbox has been changed and needs to be resynchronized</dd> 
<dt>3</dt> 
<dd>% Mailbox is read-only, or will not be written when exiting. (You can toggle whether to write changes to a mailbox with the &lt;toggle-write&gt; operation, bound by default to &quot;%&quot;)</dd> 
<dt>4</dt> 
<dd>A Folder opened in attach-message mode. (Certain operations like composing a new mail, replying, forwarding, etc. are not permitted in this mode)</dd>
</dl> 
<dl> 
<dt><b>status_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;-%r-NeoMutt: %D [Msgs:%&lt;M?%M/&gt;%m%&lt;n? New:%n&gt;%&lt;o? Old:%o&gt;%&lt;d? Del:%d&gt;%&lt;F? Flag:%F&gt;%&lt;t? Tag:%t&gt;%&lt;p? Post:%p&gt;%&lt;b? Inc:%b&gt;%&lt;l? %l&gt;]---(%&lt;T?%T/&gt;%s/%S)-%&gt;-(%P)---&quot;</pre> </dd>
<dd>Controls the format of the status line displayed in the &quot;index&quot; menu. This string is similar to $index_format, but has its own set of <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequences:</dd></dl> <dl> 
<dt>%b</dt> 
<dd>* Number of mailboxes with new mail</dd> 
<dt>%d</dt> 
<dd>* Number of deleted messages</dd> 
<dt>%D</dt> 
<dd> <p>Description of the mailbox</p> </dd> 
<dt>%f</dt> 
<dd> <p>The full pathname of the current mailbox</p> </dd> 
<dt>%F</dt> 
<dd>* Number of flagged messages</dd> 
<dt>%h</dt> 
<dd> <p>Local hostname</p> </dd> 
<dt>%l</dt> 
<dd>* Size (in bytes) of the current mailbox (see formatstrings-size)</dd> 
<dt>%L</dt> 
<dd>* Size (in bytes) of the messages shown (i.e., which match the current limit) (see formatstrings-size)</dd> 
<dt>%m</dt> 
<dd>* The number of messages in the mailbox</dd> 
<dt>%M</dt> 
<dd>* The number of messages shown (i.e., which match the current limit)</dd> 
<dt>%n</dt> 
<dd>* Number of new messages in the mailbox (unread, unseen)</dd> 
<dt>%o</dt> 
<dd>* Number of old messages in the mailbox (unread, seen)</dd> 
<dt>%p</dt> 
<dd>* Number of postponed messages</dd> 
<dt>%P</dt> 
<dd> <p>Percentage of the way through the index</p> </dd> 
<dt>%r</dt> 
<dd> <p>Modified/read-only/won't-write/attach-message indicator, According to $status_chars</p> </dd> 
<dt>%R</dt> 
<dd>* Number of read messages in the mailbox (read, seen)</dd> 
<dt>%s</dt> 
<dd> <p>Current sorting mode ($sort)</p> </dd> 
<dt>%S</dt> 
<dd> <p>Current aux sorting method ($sort_aux)</p> </dd> 
<dt>%t</dt> 
<dd>* Number of tagged messages in the mailbox</dd> 
<dt>%T</dt> 
<dd>* Current threading mode ($use_threads)</dd> 
<dt>%u</dt> 
<dd>* Number of unread messages in the mailbox (seen or unseen)</dd> 
<dt>%v</dt> 
<dd> <p>NeoMutt version string</p> </dd> 
<dt>%V</dt> 
<dd>* Currently active limit pattern, if any</dd> 
<dt>%&gt;X</dt> 
<dd> <p>Right justify the rest of the string and pad with &quot;X&quot;</p> </dd> 
<dt>%|X</dt> 
<dd> <p>Pad to the end of the line with &quot;X&quot;</p> </dd> 
<dt>%*X</dt> 
<dd> <p>Soft-fill with character &quot;X&quot; as pad</p> </dd>
<dd>For an explanation of &quot;soft-fill&quot;, see the $index_format documentation.</dd> 
 
<dd>* = can be optionally printed if nonzero</dd> 
 
<dd>Some of the above sequences can be used to optionally print a string if their value is nonzero. For example, you may only want to see the number of flagged messages if such messages exist, since zero is not particularly meaningful. To optionally print a string based upon one of the above sequences, the following construct is used:</dd> 
 
<dd>%&lt;sequence_char?optional_string&gt;</dd> 
 
<dd>where <i>sequence_char</i> is a character from the table above, and <i>optional_string</i> is the string you would like printed if <i>sequence_char</i> is nonzero. <i>optional_string</i> <b>may</b> contain other sequences as well as normal text.</dd> 
 
<dd>Here is an example illustrating how to optionally print the number of new messages in a mailbox:</dd> 
 
<dd>%&lt;n?%n new messages&gt;</dd> 
 
<dd>You can also switch between two strings using the following construct:</dd> 
 
<dd>%&lt;sequence_char?if_string&amp;else_string&gt;</dd> 
 
<dd>If the value of <i>sequence_char</i> is non-zero, <i>if_string</i> will be expanded, otherwise <i>else_string</i> will be expanded.</dd> 
 
<dd>As another example, here is how to show either $sort and $sort_aux or $use_threads and $sort, based on whether threads are enabled with $use_threads:</dd> 
 
<dd>%&lt;T?%s/%S&amp;%T/%s&gt;</dd> 
 
<dd>You can force the result of any <a href="/docs/linux/man/3-printf/">printf</a>(3)-like sequence to be lowercase by prefixing the sequence character with an underscore (&quot;_&quot;) sign. For example, if you want to display the local hostname in lowercase, you would use: &quot;%_h&quot;.</dd> 
 
<dd>If you prefix the sequence character with a colon (&quot;:&quot;) character, NeoMutt will replace any dots in the expansion by underscores. This might be helpful with IMAP folders that don't like dots in folder names.   </dd></dl>
<dl> 
<dt><b>status_on_top</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Setting this variable causes the &quot;status bar&quot; to be displayed on the first line of the screen rather than near the bottom. If $help is <i>set</i> too, it'll be placed at the bottom.   </dd></dl>
<dl> 
<dt><b>strict_threads</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, threading will only make use of the &quot;In-Reply-To&quot; and &quot;References:&quot; fields when you $sort by message threads. By default, messages with the same subject are grouped together in &quot;pseudo threads.&quot;. This may not always be desirable, such as in a personal mailbox where you might have several unrelated messages with the subjects like &quot;hi&quot; which will get grouped together. See also $sort_re for a less drastic way of controlling this behavior.   </dd></dl>
<dl> 
<dt><b>suspend</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>unset</i>, NeoMutt won't stop when the user presses the terminal's <i>susp</i> key, usually &quot;^Z&quot;. This is useful if you run NeoMutt inside an xterm using a command like &quot;xterm -e neomutt&quot;.</dd> 
 
<dd>On startup NeoMutt tries to detect if it is the process session leader. If so, the default of suspend is &quot;no&quot; otherwise &quot;yes&quot;. This default covers the above mentioned use case of &quot;xterm -e neomutt&quot;.   </dd></dl>
<dl> 
<dt><b>text_flowed</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will generate &quot;format=flowed&quot; bodies with a content type of &quot;text/plain; format=flowed&quot;. This format is easier to handle for some mailing software, and generally just looks like ordinary text. To actually make use of this format's features, you'll need support in your editor.</dd> 
 
<dd>The option only controls newly composed messages. Postponed messages, resent messages, and draft messages (via -H on the command line) will use the content-type of the source message.</dd> 
 
<dd>Note that $indent_string is ignored when this option is <i>set</i>.   </dd></dl>
<dl> 
<dt><b>thorough_search</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Affects the ~b, ~B, and ~h search operations described in section &quot;patterns&quot;. If <i>set</i>, the headers and body/attachments of messages to be searched are decoded before searching. If <i>unset</i>, messages are searched as they appear in the folder.</dd> 
 
<dd>Users searching attachments or for non-ASCII characters should <i>set</i> this value because decoding also includes MIME parsing/decoding and possible character set conversions. Otherwise NeoMutt will attempt to match against the raw message received (for example quoted-printable encoded or with encoded headers) which may lead to incorrect search results.   </dd></dl>
<dl> 
<dt><b>thread_received</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If $strict_threads is <i>unset</i>, then messages may also be grouped by subject. Unlike threading by &quot;In-Reply-To:&quot; and &quot;References:&quot; header, grouping by subject does not imply a parent-child relation between two messages.</dd> 
 
<dd>To determine the ancestry between messages grouped by subject, NeoMutt uses their date: only newer messages can be descendants of older ones.</dd> 
 
<dd>When $thread_received is <i>set</i>, NeoMutt uses the date received rather than the date sent when comparing messages for the date.</dd> 
 
<dd>See also $strict_threads, and $sort_re.   </dd></dl>
<dl> 
<dt><b>tilde</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, the internal-pager will pad blank lines to the bottom of the screen with a tilde (&quot;~&quot;).   </dd></dl>
<dl> 
<dt><b>time_inc</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Along with $read_inc, $write_inc, and $net_inc, this variable controls the frequency with which progress updates are displayed. It suppresses updates less than $time_inc milliseconds apart. This can improve throughput on systems with slow terminals, or when running NeoMutt on a remote system.</dd> 
 
<dd>Also see the &quot;tuning&quot; section of the manual for performance considerations.   </dd></dl>
<dl> 
<dt><b>timeout</b></dt> 
<dd> <pre>Type: number
Default: 600</pre> </dd>
<dd>When NeoMutt is waiting for user input either idling in menus or in an interactive prompt, NeoMutt would block until input is present. Depending on the context, this would prevent certain operations from working, like checking for new mail or keeping an IMAP connection alive.</dd> 
 
<dd>This variable controls how many seconds NeoMutt will at most wait until it aborts waiting for input, performs these operations and continues to wait for input.</dd> 
 
<dd>A value of zero or less will cause NeoMutt to never time out.   </dd></dl>
<dl> 
<dt><b>tmp_dir</b></dt> 
<dd> <pre>Type: path
Default: &quot;/tmp&quot;</pre> </dd>
<dd>This variable allows you to specify where NeoMutt will place its temporary files needed for displaying and composing messages.</dd> 
 
<dd>If this variable is not set, the environment variable $TMPDIR is used. Failing that, then &quot;/tmp&quot; is used.   </dd></dl>
<dl> 
<dt><b>to_chars</b></dt> 
<dd> <pre>Type: character string
Default: &quot; +TCFLR&quot;</pre> </dd>
<dd>Controls the character used to indicate mail addressed to you.</dd></dl> <dl> 
<dt><b>Character</b></dt> 
<dd><b>Default</b> <b>Description</b></dd> 
<dt>1</dt> 
<dd>&lt;space&gt; The mail is <i>not</i> addressed to your address.</dd> 
<dt>2</dt> 
<dd>+ You are the only recipient of the message.</dd> 
<dt>3</dt> 
<dd>T Your address appears in the &quot;To:&quot; header field, but you are not the only recipient of the message.</dd> 
<dt>4</dt> 
<dd>C Your address is specified in the &quot;Cc:&quot; header field, but you are not the only recipient.</dd> 
<dt>5</dt> 
<dd>F Indicates the mail that was sent by <i>you</i>.</dd> 
<dt>6</dt> 
<dd>L Indicates the mail was sent to a mailing-list you subscribe to.</dd> 
<dt>7</dt> 
<dd>R Your address appears in the &quot;Reply-To:&quot; header field but none of the above applies.</dd>
</dl> 
<dl> 
<dt><b>toggle_quoted_show_levels</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>Quoted text may be filtered out using the &lt;toggle-quoted&gt; command. If set to a number greater than 0, then the &lt;toggle-quoted&gt; command will only filter out quote levels above this number.   </dd></dl>
<dl> 
<dt><b>trash</b></dt> 
<dd> <pre>Type: mailbox
Default: &quot;&quot;</pre> </dd>
<dd>If set, this variable specifies the path of the trash folder where the mails marked for deletion will be moved, instead of being irremediably purged.</dd> 
 
<dd>NOTE: When you delete a message in the trash folder, it is really deleted, so that you have a way to clean the trash.   </dd></dl>
<dl> 
<dt><b>ts_enabled</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether NeoMutt tries to set the terminal status line and icon name. Most terminal emulators emulate the status line in the window title.   </dd></dl>
<dl> 
<dt><b>ts_icon_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;M%&lt;n?AIL&amp;ail&gt;&quot;</pre> </dd>
<dd>Controls the format of the icon title, as long as &quot;$ts_enabled&quot; is set. This string is identical in formatting to the one used by &quot;$status_format&quot;.   </dd></dl>
<dl> 
<dt><b>ts_status_format</b></dt> 
<dd> <pre>Type: string
Default: &quot;NeoMutt with %&lt;m?%m messages&amp;no messages&gt;%&lt;n? [%n NEW]&gt;&quot;</pre> </dd>
<dd>Controls the format of the terminal status line (or window title), provided that &quot;$ts_enabled&quot; has been set. This string is identical in formatting to the one used by &quot;$status_format&quot;.   </dd></dl>
<dl> 
<dt><b>tunnel</b></dt> 
<dd> <pre>Type: command
Default: &quot;&quot;</pre> </dd>
<dd>Setting this variable will cause NeoMutt to open a pipe to a command instead of a raw socket. You may be able to use this to set up preauthenticated connections to your IMAP/POP3/SMTP server. Example:  </dd> 
 
<dd> <pre>set tunnel=&quot;ssh -q mailhost.net /usr/local/libexec/imapd&quot;
    </pre> </dd> 
 
<dd>Note: For this example to work you must be able to log in to the remote machine without having to enter a password.</dd> 
 
<dd>When set, NeoMutt uses the tunnel for all remote connections. Please see &quot;account-hook&quot; in the manual for how to use different tunnel commands per connection.   </dd></dl>
<dl> 
<dt><b>tunnel_is_secure</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will assume the $tunnel connection does not need STARTTLS to be enabled. It will also allow IMAP PREAUTH server responses inside a tunnel to proceed. This is appropriate if $tunnel uses ssh or directly invokes the server locally.</dd> 
 
<dd>When <i>unset</i>, NeoMutt will negotiate STARTTLS according to the ssl_starttls and ssl_force_tls variables. If ssl_force_tls is set, NeoMutt will abort connecting if an IMAP server responds with PREAUTH. This setting is appropriate if $tunnel does not provide security and could be tampered with by attackers.   </dd></dl>
<dl> 
<dt><b>uncollapse_jump</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will jump to the next unread message, if any, when the current thread is <i>un</i>collapsed.   </dd></dl>
<dl> 
<dt><b>uncollapse_new</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will automatically uncollapse any collapsed thread that receives a newly delivered message. When <i>unset</i>, collapsed threads will remain collapsed. The presence of the newly delivered message will still affect index sorting, though.   </dd></dl>
<dl> 
<dt><b>use_8bit_mime</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd><b>Warning:</b> do not set this variable unless you are using a version of sendmail which supports the -B8BITMIME flag (such as sendmail 8.8.x) or you may not be able to send mail.</dd> 
 
<dd>When <i>set</i>, NeoMutt will invoke $sendmail with the -B8BITMIME flag when sending 8-bit messages to enable ESMTP negotiation.   </dd></dl>
<dl> 
<dt><b>use_domain</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will qualify all local addresses (ones without the &quot;@host&quot; portion) with the value of $hostname. If <i>unset</i>, no addresses will be qualified.   </dd></dl>
<dl> 
<dt><b>use_envelope_from</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will set the <i>envelope</i> sender of the message. If $envelope_from_address is <i>set</i>, it will be used as the sender address. If <i>unset</i>, NeoMutt will attempt to derive the sender from the &quot;From:&quot; header.</dd> 
 
<dd>Note that this information is passed to sendmail command using the -f command line switch. Therefore setting this option is not useful if the $sendmail variable already contains -f or if the executable pointed to by $sendmail doesn't support the -f switch.   </dd></dl>
<dl> 
<dt><b>use_from</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will generate the &quot;From:&quot; header field when sending messages. If <i>unset</i>, no &quot;From:&quot; header field will be generated unless the user explicitly sets one using the &quot;my_hdr&quot; command.   </dd></dl>
<dl> 
<dt><b>use_ipv6</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will look for IPv6 addresses of hosts it tries to contact. If this option is <i>unset</i>, NeoMutt will restrict itself to IPv4 addresses. Normally, the default should work.   </dd></dl>
<dl> 
<dt><b>use_threads</b></dt> 
<dd> <pre>Type: enumeration
Default: unset</pre> </dd>
<dd>The style of threading used in the index. May be one of &quot;flat&quot; (no threading), &quot;threads&quot; (threaded, with subthreads below root message) or &quot;reverse&quot; (threaded, with subthreads above root message). For convenience, the value &quot;yes&quot; is a synonym for &quot;threads&quot;, and &quot;no&quot; is a synonym for &quot;flat&quot;.</dd> 
 
<dd>If this variable is never set, then $sort controls whether threading is used, $sort_aux controls both the sorting of threads and subthreads, and using &lt;sort-mailbox&gt; to select threads affects only $sort. Once this variable is set, attempting to set $sort to a value using &quot;threads&quot; will warn, the value of $sort controls the sorting between threads while $sort_aux controls sorting within a thread, and &lt;sort-mailbox&gt; toggles $use_threads.</dd> 
 
<dd>Example:  </dd> 
 
<dd> <pre>set use_threads=yes
    </pre> </dd> 
 
<dd>See the &quot;Use Threads Feature&quot; section for further explanation and examples.</dd> 
 
<dd><b>Note:</b> On Debian systems, this option is set by default to “threads” in /etc/neomuttrc.   </dd></dl>
<dl> 
<dt><b>user_agent</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>When <i>set</i>, NeoMutt will add a &quot;User-Agent:&quot; header to outgoing messages, indicating which version of NeoMutt was used for composing them.   </dd></dl>
<dl> 
<dt><b>wait_key</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>Controls whether NeoMutt will ask you to press a key after an external command has been invoked by these functions: &lt;shell-escape&gt;, &lt;pipe-message&gt;, &lt;pipe-entry&gt;, &lt;print-message&gt;, and &lt;print-entry&gt; commands.</dd> 
 
<dd>It is also used when viewing attachments with &quot;auto_view&quot;, provided that the corresponding mailcap entry has a <i>needsterminal</i> flag, and the external program is interactive.</dd> 
 
<dd>When <i>set</i>, NeoMutt will always ask for a key. When <i>unset</i>, NeoMutt will wait for a key only if the external command returned a non-zero status.   </dd></dl>
<dl> 
<dt><b>weed</b></dt> 
<dd> <pre>Type: boolean
Default: yes</pre> </dd>
<dd>When <i>set</i>, NeoMutt will weed headers when displaying, forwarding, or replying to messages.</dd> 
 
<dd>Also see $copy_decode_weed, $pipe_decode_weed, $print_decode_weed.   </dd></dl>
<dl> 
<dt><b>wrap</b></dt> 
<dd> <pre>Type: number
Default: 0</pre> </dd>
<dd>When set to a positive value, NeoMutt will wrap text at $wrap characters. When set to a negative value, NeoMutt will wrap text so that there are $wrap characters of empty space on the right side of the terminal. Setting it to zero makes NeoMutt wrap at the terminal width.</dd> 
 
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
<dt><b>write_bcc</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>Controls whether NeoMutt writes out the &quot;Bcc:&quot; header when preparing messages to be sent. Some MTAs, such as Exim and Courier, do not strip the &quot;Bcc:&quot; header; so it is advisable to leave this unset unless you have a particular need for the header to be in the sent message.</dd> 
 
<dd>If NeoMutt is set to deliver directly via SMTP(see $smtp_url), this option does nothing: NeoMutt will never write out the &quot;Bcc:&quot; header in this case.</dd> 
 
<dd>Note this option only affects the sending of messages. Fcc'ed copies of a message will always contain the &quot;Bcc:&quot; header if one exists.</dd> 
 
<dd><b>Note:</b> On Debian systems, exim4 and postfix strip BCC headers by default. The above warning applies to exim3 users, see /etc/neomuttrc.   </dd></dl>
<dl> 
<dt><b>write_inc</b></dt> 
<dd> <pre>Type: number
Default: 10</pre> </dd>
<dd>When writing a mailbox, a message will be printed every $write_inc messages to indicate progress. If set to 0, only a single message will be displayed before writing a mailbox.</dd> 
 
<dd>Also see the $read_inc, $net_inc and $time_inc variables and the &quot;tuning&quot; section of the manual for performance considerations.   </dd></dl>
<dl> 
<dt><b>x_comment_to</b></dt> 
<dd> <pre>Type: boolean
Default: no</pre> </dd>
<dd>If <i>set</i>, NeoMutt will add &quot;X-Comment-To:&quot; field (that contains full name of original article author) to article that followuped to newsgroup.   </dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b>neomutt</b>(1), <b>notmuch</b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7).</p>
<p>For further NeoMutt information:</p> <dl> 
<dt>• the full manual, <i>/usr/share/doc/neomutt/manual.</i>{<i>html</i>,<i>pdf</i>,<i>txt</i>}</dt> 
 
<dt>• the home page, &lt;https://neomutt.org&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Richard Russon and friends. Use &lt;neomutt-devel@neomutt.org&gt; to contact the developers.</p>
