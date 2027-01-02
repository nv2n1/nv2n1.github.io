---
title: "tin(5)"
name: "tin"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tin/"
description: "tin, rtin – related files"
---

<p>tin, rtin – related files</p>
 <h2>DESCRIPTION</h2>
<p>This man page describes the various (config) files and their formats used by the <b>tin</b>(1) newsreader. All files are expected to have unix style ('\n' aka LF) line endings.</p>
 <h2>FILES</h2>
<p><i>$MAILCAPS</i> <br/> <i>~/.mailcap</i> <br/> <i>/etc/mailcap</i> <br/> <i>/usr/etc/mailcap</i> <br/> <i>/usr/local/etc/mailcap</i> <br/> <i>/etc/mail/mailcap</i></p>

<p><b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) files as defined in <b>RFC 1524</b>. The mailcap files are read by <b>tin</b>(1) to determine how to display non-text messages at the local site. Any line that starts with &quot;#&quot; is a comment. Blank lines are ignored. Otherwise, each line defines a single mailcap entry for a single content type. Long lines may be continued by ending them with a backslash character, &quot;\&quot;.</p><p>Each individual mailcap entry consists of a content-type specification, a command to execute, and (possibly) a set of optional &quot;flag&quot; values.</p>
<p>The &quot;type&quot; field is simply any valid content type name. It is the string that will be matched against the ''Content-Type:'' header to decide if this is the mailcap entry that matches the current message. Additionally, the type field may specify a subtype or a wildcard to match all subtypes.</p>
<p>The &quot;command&quot; field is any UNIX command and is used to specify the interpreter for the given type of message. It will be passed to the shell via the <b><a href="/docs/linux/man/3-system/">system</a></b>(3) facility.</p>
<p>Semicolons and backslashes within the command or any flag field must be quoted with backslashes. If the field contains &quot;%s&quot;, those two characters will be replaced by the name of a file that contains the body of the message. If it contains &quot;%t&quot;, those two characters will be replaced by the content-type field, including the subtype, if any. If it contains &quot;%{&quot; followed by a parameter name and a closing &quot;}&quot;, then all those characters will be replaced by the value of the named parameter, if any, from the ''Content-Type:'' header. Finally, if the field contains &quot;\%&quot;, those two characters will be replaced by a single &quot;%&quot; character.</p>
<p>Besides the type and command field the following &quot;flags&quot; are defined:</p>
<dl> 
<dt><b>compose</b></dt> 
<dd>The &quot;compose&quot; field may be used to specify a program that can be used to compose a new body or body part in the given format. Its intended use is to support mail composing agents that support the composition of multiple types of mail using external composing agents. As with the view-command, the semantics of program execution are operating system dependent. The result of the composing program may be data that is not yet suitable for mail transport — that is, a Content-Transfer-Encoding may need to be applied to the data.</dd> 
<dt><b>composetyped</b></dt> 
<dd>The &quot;composetyped&quot; field is similar to the &quot;compose&quot; field, but is to be used when the composing program needs to specify the ''Content-Type:'' header field to be applied to the composed data. The &quot;compose&quot; field is simpler, and is preferred for use with existing (non-mail-oriented) programs for composing data in a given format. The &quot;composetyped&quot; field is necessary when the Content-Type information must include auxiliary parameters, and the composition program must then know enough about mail formats to produce output that includes the mail type information.</dd> 
<dt><b>edit</b></dt> 
<dd>The &quot;edit&quot; field may be used to specify a program that can be used to edit a body or body part in the given format. In many cases, it may be identical in content to the &quot;compose&quot; field, and shares the operating-system dependent semantics for program execution.</dd> 
<dt><b>print</b></dt> 
<dd>The &quot;print&quot; field may be used to specify a program that can be used to print a message or body part in the given format. As with the view-command, the semantics of program execution are operating system dependent.</dd> 
<dt><b>test</b></dt> 
<dd>The &quot;test&quot; field may be used to test some external condition (e.g., the machine architecture, or the window system in use) to determine whether the mailcap line applies. It specifies a program to be run to test some condition. The semantics of execution and of the value returned by the test program are operating system dependent. If the test fails, a subsequent mailcap entry should be sought. Multiple test fields are not permitted — since a test can call a program, it can already be arbitrarily complex.</dd> 
<dt><b>needsterminal</b></dt> 
<dd>The &quot;needsterminal&quot; field indicates that the view-command must be run on an interactive terminal. This is needed to inform window-oriented user agents that an interactive terminal is needed. (The decision is not left exclusively to the view-command because in some circumstances it may not be possible for such programs to tell whether or not they are on interactive terminals.) The needsterminal command should be assumed to apply to the compose and edit commands, too, if they exist. Note that this is NOT a test – it is a requirement for the environment in which the program will be executed, and should typically cause the creation of a terminal window when not executed on either a real terminal or a terminal window.</dd> 
<dt><b>copiousoutput</b></dt> 
<dd>The &quot;copiousoutput&quot; field indicates that the output from the view-command will be an extended stream of output and is to be interpreted as advice to the UA (User Agent mail-reading program) that the output should be either paged or made scroll-able. Note that it is probably a mistake if needsterminal and copiousoutput are both specified.</dd> 
<dt><b>description</b></dt> 
<dd>The &quot;description&quot; field simply provides a textual description, optionally quoted, that describes the type of data, to be used optionally by mail readers that wish to describe the data before offering to display it.</dd> 
<dt><b>textualnewlines</b></dt> 
<dd>The &quot;textualnewlines&quot; field, if set to any non-zero value, indicates that this type of data is line-oriented and that, if encoded in base64, all newlines should be converted to canonical form (CRLF) before encoding, and will be in that form after decoding. In general, this field is needed only if there is line-oriented data of some type other than text/* or non-line-oriented data that is a subtype of text.</dd> 
<dt><b>x11-bitmap</b></dt> 
<dd>The &quot;x11-bitmap&quot; field names a file, in X11 bitmap (xbm) format, which points to an appropriate icon to be used to visually denote the presence of this kind of data.</dd> 
<dt><b>nametemplate</b></dt> 
<dd>The &quot;nametemplate&quot; field gives a filename format, in which %s will be replaced by a short unique string to give the name of the temporary file to be passed to the viewing command. This is only expected to be relevant in environments where filename extensions are meaningful, e.g., one could specify that a GIF file being passed to a gif viewer should have a name ending in &quot;.gif&quot; by using &quot;nametemplate=%s.gif&quot;.</dd>
</dl>
<p><b>tin</b>(1) currently only respects the &quot;test&quot;, &quot;description&quot;, &quot;nametemplate&quot; and partly the &quot;needsterminal&quot; flags, all other flags are internally ignored. It also can't handle the &quot;%F&quot; and &quot;%n&quot; expansions yet.</p>
<dl> 
<dt>Example:</dt> 

</dl> <pre># mailcap file example
image/*;\

xv -8 -geometry +0 '%s';\
description=%{name} %t-Image;\
test=test &quot;$DISPLAY&quot; != &quot;&quot;;\
nametemplate=%s.IMAGE

message/rfc822;\

${PAGER:-&quot;more&quot;} '%s';\
edit=${EDITOR:-&quot;vi&quot;} '%s';\
compose=${EDITOR:-&quot;vi&quot;} '%s';\
print=a2ps '%s';\
needsterminal
</pre> <p><i>/etc/news/server</i></p>

<p>default NNTP-server to read news from if not reading from the local spool. ''<b>-g</b> <i>server</i>'', $<b>NNTPSERVER</b> have higher priority (in that order), the default server given at compile time has lower priority.</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.cancelsecret</i></p>

<p>secret to be used for cancel-locks (<b>RFC 8315</b>) if <b>tin</b>(1) is built with support for it. An empty secret file disables the cancel-lock creation in that case. This file should be readable only by the user.</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.mime.types</i> <br/> <i>/etc/mime.types</i> <br/> <i>/etc/tin/mime.types</i></p>

<p>mime type / filename extension pairs</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsauth</i></p>

<p>&quot;<i>nntpserver[:port]</i> <i>password</i> [<i>user</i>]&quot; pairs for NNTP servers that require authorization. If the password contains a space or a tab it must be enclosed in double quotes (&quot;). Usernames must not be enclosed in double quotes and thus can't contain spaces or tabs. Any line that starts with &quot;#&quot; is a comment. Blank lines are ignored. This file should be readable only for the user as it contains the user's unencrypted password for reading news!</p><dl> 
<dt><b>nntpserver</b></dt> 
<dd>full qualified domain name of the news server. Additionally, a port can be specified by appending :portnumber.</dd> 
<dt><b>password</b></dt> 
<dd>user's unencrypted password for reading news.</dd> 
<dt><b>user</b></dt> 
<dd>username on the news server if it differs from the local login. This field is optional.</dd> 
<dt>Example:</dt> 

</dl>
<p># sample .newsauth file
<br/>
news.example.org secret
<br/>
news.example.net arcane guest
<br/>
news.example.com &quot;top secret&quot; james.bond@example.com</p> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i></p>

<p>&quot;<i>newsgroupflag</i> [<i>article</i>[,<i>article</i> | -<i>article</i>]...]&quot; lines.</p><dl> 
<dt><b>newsgroup</b></dt> 
<dd>the name of the newsgroup.</dd> 
<dt><b>flag</b></dt> 
<dd>a flag indicating if the group is subscribed ':' or not '!'.</dd> 
<dt><b>article</b></dt> 
<dd>range of already read articles from that group; numbers separated by commas with sequential numbers collapsed with hyphens. Empty lines and lines which start with &quot;#&quot; are ignored and not written back.</dd> 
<dt>Example:</dt> 

</dl>
<p># sample .newsrc file
<br/>
news.software.b! 1–666,669
<br/>
news.software.nntp: 1–13245,13247,13249
<br/>
news.software.readers: 1–19567,19571–19597</p> 
<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/.oldnewsrc</i></pre>

<p>backup of <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.signature</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i></p>

<p>signature</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.sigfixed</i></p>

<p>fixed part of a randomly generated signature, this will be added first</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/.inputhistory</i></p>

<p>history of last used strings</p>
<p><i>${TIN_INDEX_MAILDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.mail/</i></p>

<p>mailgroups index files</p>

<pre><i>${TIN_INDEX_NEWSDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.news${NNTPSERVER:+&quot;-$NNTPSERVER&quot;}/</i></pre>

<p>newsgroups index files</p>
<p><i>${TIN_INDEX_SAVEDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.save/</i></p>

<p>saved newsgroups index files</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/active.mail</i></p>

<p>active file (&quot;<i>mailgroupname</i> <i>maxnum</i> <i>minnum</i> <i>mailspool</i>&quot; quadruples separated by spaces not tabs) of user's mailgroups (requires <b>tin</b>(1) to be built with mh-mail-handling support).</p><dl> 
<dt><b>mailgroupname</b></dt> 
<dd>must be the pathname of the mailbox relative to field #4 with '/' changed to '.'</dd> 
<dt><b>maxnum</b></dt> 
<dd>just put a large number here, something higher than the highest message in the mailbox</dd> 
<dt><b>minnum</b></dt> 
<dd>put 0 here</dd> 
<dt><b>mailspool</b></dt> 
<dd>path of mail spool directory. This must be the full pathname to the root of the mail folder area.</dd> 
<dt>Example:</dt> 

</dl>
<p>Mail.inbox 12345 00000 /home/foo
<br/>
Mail.outbox 23456 00000 /home/foo</p>
<p>This allows access to the 'inbox' and 'outbox' folders of user foo. They are accessed via /home/foo/Mail/inbox and /home/foo/Mail/outbox</p> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/active.save</i></p>

<p>active file of user's saved newsgroups, used by <b>tin -R</b>.</p>
<p><i>/etc/tin/attributes</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/attributes</i></p>

<p>The group attributes files may be used to override some global settings from <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i> on a per group basis. Order is important as last match counts; this allows one to refine attributes for narrowed scopes. Note that the <i>scope=&lt;grouplist&gt;</i> line has to be specified before the attributes are specified for that list and each attribute can only be set once per scope section. All attributes are set to a reasonable default so you only have to specify the attribute that you want to change. All toggle attributes are set by specifying ON/OFF. Otherwise, they function exactly as their global equivalents. The following group attributes are available:</p><dl> 
<dt><b>scope</b></dt> 
<dd>This changes the list of groups to which the attributes that follow will be applied. See the section NEWSGROUP LISTS &amp; WILDCARDS in <b>tin</b>(1) for the types of pattern that can be used here.</dd> 
<dt><b>add_posted_to_filter</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>advertising</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>alternative_handling</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>ask_for_metamail</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>auto_cc_bcc</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>auto_list_thread</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>auto_select</b></dt> 
<dd>Automatically perform the <b>GroupMarkUnselArtRead</b> ('<b>X</b>') command after entering the group.</dd> 
<dt><b>batch_save</b></dt> 
<dd>Can be used to override the global setting in tinrc on a per group basis. For more information read section AUTOMATIC MAILING AND SAVING NEW NEWS in <b>tin</b>(1).</dd> 
<dt><b>date_format</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>delete_tmp_files</b></dt> 
<dd>If this is set to ON, then saved article files that have been post-processed will be automatically deleted, otherwise the user will be asked whether to delete the post-processed files. Automatic processing of marked articles using <b>GroupAutoSave</b> ('<b>S</b>') will suppress prompting.</dd> 
<dt><b>editor_format</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>extquote_handling</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>fcc</b></dt> 
<dd>Mailbox to save sent mails. The format of the mailbox is controlled via the tinrc <b>mailbox_format</b> variable.</dd> 
<dt><b>followup_to</b></dt> 
<dd>Set ''Followup-To:'' header to the specified group(s).</dd> 
<dt><b>from</b></dt> 
<dd>Identical to the tinrc variable <b>mail_address</b></dd> 
<dt><b>getart_limit</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>group_catchup_on_exit</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>group_format</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>hide_inline_data</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>mail_8bit_header</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>mail_mime_encoding</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>maildir</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>mailing_list</b></dt> 
<dd>Used when a group is a mailing list. All responses to the group will be directed to this email address instead</dd> 
<dt><b>mark_ignore_tags</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>mark_saved_read</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>mime_forward</b></dt> 
<dd>Determines whether usenet articles are forwarded as attachment or inline. When set to OFF, the forwarded article will be included in the body of the mail, while setting this variable to ON will cause the article to be attached as a separate MIME part. Enabling <b>mime_forward</b> is particularly useful for articles consisting of multiple MIME parts such as PGP/MIME signed messages or being encoded in a different character set than your local one. It is also useful if the receiver should be able to operate on the entire forwarded article (i.e., view or save it without your comments). On the other hand, if you want to forward only some parts of the article or to insert 'inline' annotations, you might want to disable this option. Currently mime_forward is forced if the article to be attached is a multipart MIME article, this may change in a future version. Please note that for this option to have effect, the tinrc variable <b>interactive_mailer</b> has to be set to 0 (which is the default).</dd> 
<dt><b>mime_types_to_save</b></dt> 
<dd>A comma separated list of MIME major/minor Content-Types that will be saved when using the view/save and save/autosave features. A single * can be used to wildcard the major and/or minor type and a ! as the first character in an entry will negate it, eg: image/*,!image/bmp,!text/html. Default is */*</dd> 
<dt><b>news_headers_to_display</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>news_headers_to_not_display</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>news_quote_format</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>organization</b></dt> 
<dd>This can be used to set the article header field ''Organization:''. It overrides the setting (if any) of organization in <i>/etc/tin/tin.defaults</i> and $<b>ORGANIZATION</b> (or $<b>NEWSORG</b> on Apollo DomainOS). If it points to a readable file a random line from that file will be used. Note that some news servers might still overwrite the ''Organization:'' header.</dd> 
<dt><b>pos_first_unread</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>post_8bit_header</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>post_mime_encoding</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>post_process_type</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>post_process_view</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>print_header</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>process_only_unread</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>prompt_followupto</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>quote_chars</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>savedir</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>savefile</b></dt> 
 
<dt><b>show_art_info</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>show_author</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>show_only_unread_arts</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>show_signatures</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>sigdashes</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>sigfile</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>signature_repost</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>sort_article_type</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>sort_threads_type</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>tex2iso_conv</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>thread_articles</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>thread_catchup_on_exit</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>thread_format</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>thread_perc</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>trim_article_body</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>suppress_soft_hyphens</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>verbatim_handling</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>wrap_on_next_unread</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>x_body</b></dt> 
<dd>A piece of text that will be added at the start of a message body. If this string starts with a / or ~ then it is assumed to be the name of a file containing the text to insert. If the string starts with a ! then what follows is assumed to be the path to a program to be executed to generate the content. %G is expanded to the current news.group.name and %P is expanded to the news.group.name with all '.' replaced by '/'.</dd> 
<dt><b>x_comment_to</b></dt> 
<dd>Insert ''X-Comment-To:'' header, this is only useful in FIDO groups.</dd> 
<dt><b>x_headers</b></dt> 
<dd>A string including header-name and the contents of the header that will be automatically added when posting. If the string starts with a / or ~ then it is assumed to be the name of a file containing the header and its content to be inserted. If the string starts with a ! then what follows is assumed to be the path to a program to be executed to generate the header and its content. %G is expanded to the current news.group.name and %P is expanded to the news.group.name with all '.' replaced by '/'.</dd> 
<dt><b>quick_kill_scope</b></dt> 
<dd>A comma-separated list of newsgroup patterns (wildmat-style) to which groups the filter rule added by <b>QuickFilterKill</b> will be applied. If unset the default from the tinrc variable <b>default_filter_kill_global</b> will be used.</dd> 
<dt><b>quick_kill_expire</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_kill_expire</b></dd> 
<dt><b>quick_kill_case</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_kill_case</b></dd> 
<dt><b>quick_kill_header</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_kill_header</b></dd> 
<dt><b>quick_select_scope</b></dt> 
<dd>A comma-separated list of newsgroup patterns (wildmat-style) to which groups the filter rule added by <b>QuickFilterSelect</b> will be applied. If unset the default from the tinrc variable <b>default_filter_select_global</b> will be used.</dd> 
<dt><b>quick_select_expire</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_select_expire</b></dd> 
<dt><b>quick_select_case</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_select_case</b></dd> 
<dt><b>quick_select_header</b></dt> 
<dd>Identical to the tinrc variable <b>default_filter_select_header</b></dd> 
<dt><b>ispell</b></dt> 
<dd>Path and options for <b>ispell</b>(1)-like spell-checker, e.g., &quot;aspell --mode=email --dont-backup check&quot;</dd> 
<dt><b>mm_network_charset</b></dt> 
<dd>Identical to the tinrc variable of the same name</dd> 
<dt><b>undeclared_charset</b></dt> 
<dd>Assume (broken) articles without MIME charset declaration have this charset — default is US-ASCII. This attribute works only on systems with working <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>(), others might have to compile <b>tin</b>(1) with --disable-mime-strict-charset.</dd> 
<dt><b>undeclared_cs_guess</b></dt> 
<dd>Guess charset for (broken) articles without MIME charset declaration. This attribute works only on systems with working <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>() and <b>ucsdet_getName</b>() from libicui18n. Default is 0. The possible values are:</dd>
</dl> <table> <tr> <td style="text-align: right;">0</td> <td><b>don't guess undeclared charset</b></td> </tr> <tr> <td style="text-align: right;">1</td> <td><b>guess if not set via undeclared_charset</b></td> </tr> <tr> <td style="text-align: right;">2</td> <td><b>always guess undeclared charset</b></td> </tr>
</table> <dl> 
<dt>Example:</dt> 

</dl> <pre># include extra headers
# assume ISO-8859-1 as charset if no charset is declared
# in all but fido7.* groups
scope=*,!fido7.*
x_headers=~/.tin/headers
undeclared_charset=ISO-8859-1
# in *sources* set post process type to shar only
scope=*sources*
post_process_type=1
# in *binaries* turn on full post processing,
# remove tmp files and set Followup-To: poster
scope=*binaries*
post_process_type=2
delete_tmp_files=ON
followup_to=poster
# in fido.* newsgroups change quote_chars
# and add X-Comment-To: line
scope=fido.*
quote_chars=%I&gt;_
x_comment_to=ON
# in fido7.* newsgroups guess charset
scope=fido7.*
undeclared_cs_guess=1
# in *.test newsgroups, don't append signature
# and preset Subject
scope=*.test
sigfile=--none
x_headers=Subject: test - ignore - no reply
# assume ISO-2022-JP-2 as charset
scope=fj.*,japan.*
undeclared_charset=ISO-2022-JP-2</pre> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/filter</i></p>

<p>The filter file is used to assign scores to certain articles. Based on the score an article can be filtered out (hidden) or marked hot. The tinrc variables <b>score_limit_kill</b> and <b>score_limit_select</b> are the limits that must be crossed to mark an article as killed or selected. Empty lines or lines beginning with a '#' are ignored. Multiple matching-rules in the same scope are all applied individually and not only when they all hit at the same time (logical OR not AND).</p><dl> 
<dt><b>comment</b></dt> 
<dd>Every entry (rule) in the filter file might get a comment. Multiple lines are allowed (but only for comments yet). Every line must start with the &quot;comment=&quot; keyword. Comments must appear first in the rule. Comment lines placed within a rule will be moved to the beginning of the next rule. This might be changed in the future. Don't use '#' to mark comments as those lines are ignored and your comments will get lost on the next write of the file.</dd> 
<dt><b>group</b></dt> 
<dd>A comma-separated list of newsgroup patterns in wildmat-style to which groups the filter rule will be applied. This line is mandatory!</dd> 
<dt><b>case</b></dt> 
<dd>0=case-sensitive, 1=case-insensitive</dd> 
<dt><b>score</b></dt> 
<dd>Score value of the rule; can also be one of the magic words &quot;kill&quot; or &quot;hot&quot;.</dd> 
<dt><b>subj</b></dt> 
<dd>Match against ''Subject:''. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>from</b></dt> 
<dd>Match against ''From:''. <b>tin</b>(1) converts the contents of the ''From:'' header to an old style e-mail address, e.g., ''some@body.example (John Doe)'' instead of ''John Doe &lt;some@body.example&gt;'', before trying to match the patterns in the filter rule. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>msgid</b></dt> 
<dd>Match against ''Message-ID:'' and full ''References:''. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>msgid_last</b></dt> 
<dd>Match against ''Message-ID:'' and last ''References:'' entry (direct responses) only. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>msgid_only</b></dt> 
<dd>Match against ''Message-ID:''. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>refs_only</b></dt> 
<dd>Match against ''References:''. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>lines</b></dt> 
<dd>Match against ''Lines:'', &lt;num matches less than, &gt;num matches more than.</dd> 
<dt><b>gnksa</b></dt> 
<dd>Match against ''From:'' address parser return codes. &lt;num matches less than, &gt;num matches more than the returned numeric value. GNKSA_LOCAL_DOMAIN_LITERAL or GNKSA_INVALID_DOMAIN are only returned if <b>disable_gnksa_domain_check</b> in <i>/etc/tin/tin.defaults</i> is set to OFF. As the built-in domain list may be outdated this should be considered carefully. GNKSA_ILLEGAL_LABEL_BEGNUM is only returned if <b>tin</b>(1) was compiled with ENFORCE_RFC1034 defined which is usually not the case. <br/> <pre>	internal codes
<b>  0</b> GNKSA_OK
<b>  1</b> GNKSA_INTERNAL_ERROR
	general syntactical errors
<b>100</b> GNKSA_LANGLE_MISSING
<b>101</b> GNKSA_LPAREN_MISSING
<b>102</b> GNKSA_RPAREN_MISSING
<b>103</b> GNKSA_ATSIGN_MISSING
<b>104</b> GNKSA_RANGLE_MISSING
	FQDN part syntax and semantics errors
<b>200</b> GNKSA_SINGLE_DOMAIN
<b>201</b> GNKSA_INVALID_DOMAIN
<b>202</b> GNKSA_ILLEGAL_DOMAIN
<b>203</b> GNKSA_UNKNOWN_DOMAIN
<b>204</b> GNKSA_INVALID_FQDN_CHAR
<b>205</b> GNKSA_ZERO_LENGTH_LABEL
<b>206</b> GNKSA_ILLEGAL_LABEL_LENGTH
<b>207</b> GNKSA_ILLEGAL_LABEL_HYPHEN
<b>208</b> GNKSA_ILLEGAL_LABEL_BEGNUM
<b>209</b> GNKSA_BAD_DOMAIN_LITERAL
<b>210</b> GNKSA_LOCAL_DOMAIN_LITERAL
<b>211</b> GNKSA_RBRACKET_MISSING
	localpart syntactical errors
<b>300</b> GNKSA_LOCALPART_MISSING
<b>301</b> GNKSA_INVALID_LOCALPART
<b>302</b> GNKSA_ZERO_LENGTH_LOCAL_WORD
	realname part syntactical errors
<b>400</b> GNKSA_ILLEGAL_UNQUOTED_CHAR
<b>401</b> GNKSA_ILLEGAL_QUOTED_CHAR
<b>402</b> GNKSA_ILLEGAL_ENCODED_CHAR
<b>403</b> GNKSA_BAD_ENCODE_SYNTAX
<b>404</b> GNKSA_ILLEGAL_PAREN_CHAR
<b>405</b> GNKSA_INVALID_REALNAME
<b>406</b> GNKSA_MISSING_REALNAME</pre> </dd> 
<dt><b>xref</b></dt> 
<dd>Match against ''Xref:'' line. Before any matching is done the line is turned into the same format ''Newsgroups:'' has: it is turned into a comma separated newsgroup list with all other information (i.e., the article counter) removed. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>path</b></dt> 
<dd>Match against ''Path:'' line. This may not work on some servers. The matching type used (wildmat or regex) depends on the setting of the tinrc variable <b>wildcard</b>.</dd> 
<dt><b>time</b></dt> 
<dd>time_t value when rule expires</dd> 
<dt>Example:</dt> 

</dl> <pre>comment=mark all articles about tin, rtin,
comment=tind, ktin or cdtin as hot
group=*
case=1
score=hot
subj=\b(cd|[rk]?)?tin(d|pre)?[-.0–9]*\b
comment=downscore postings in nsr from google based on
comment=message-id or path, if both hit they end up with
comment=a score of -66 which is enough to mark them killed
group=news.software.readers
case=1
score=-33
path=.googlegroups.com!not-for-mail$
msgid_only=@googlegroups.com&gt;</pre> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/keymap${${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}:+&quot;.${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}&quot;}</i></p>
<p><i>/etc/tin/keymap${${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}:+&quot;.${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}&quot;}</i></p>

<p>Keymap-file, containing &quot;<i>keyname</i> <i>value</i> <i>[value]</i>&quot; pairs separated by spaces or tabs. If the keymap-file named with full specified <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) is not found, less specific ones are looked for. Various parts will be stripped off the name, in the following order codeset, normalized codeset, territory and modifier when looking for the keymap-file. Below is a list of all rebindable keynames and their defaults. If a keyname is bound to NULL it is unassigned.</p>
<pre><b>ShellEscape</b>	!
<b>SetRange</b>	#
<b>LastPage</b>	$
<b>ToggleColor</b>	&amp;
<b>LastViewed</b>	-
<b>SearchRepeat</b>	\
<b>SearchSubjF</b>	/
<b>SearchSubjB</b>	?
<b>SearchAuthB</b>	A
<b>SearchBody</b>	B
<b>CatchupNextUnread</b>	C
<b>EditFilter</b>	E
<b>ToggleHelpDisplay</b>	H
<b>ToggleInverseVideo</b>	I
<b>ConnectionInfo</b>	J
<b>LookupMessage</b>	L
<b>OptionMenu</b>	M
<b>Postponed</b>	O	^O
<b>QuitTin</b>	Q
<b>BugReport</b>	R
<b>DisplayPostHist</b>	W
<b>MarkThrUnread</b>	Z
<b>FirstPage</b>	^
<b>SearchAuthF</b>	a
<b>Catchup</b>	c
<b>Help</b>	h
<b>ToggleInfoLastLine</b>	i
<b>Down</b>	j	^N
<b>Up</b>	k	^P
<b>Print</b>	o
<b>Quit</b>	q
<b>Version</b>	v
<b>Post</b>	w
<b>MarkArtUnread</b>	z
<b>QuickFilterSelect</b>	[
<b>QuickFilterKill</b>	]
<b>Pipe</b>	|
<b>ScrollUp</b>	&lt;
<b>ScrollDown</b>	&gt;
<b>PageUp</b>	b	^B	^U
<b>PageDown</b>	^D	^F	SPACE
<b>RedrawScr</b>	^L
<b>Postponed</b>	^O
<b>MenuFilterSelect</b>	^A
<b>MenuFilterKill</b>	^K
<b>MarkFeedRead</b>	^X
<b>MarkFeedUnread</b>	^W
<b>MarkAncientArtRead</b>	^E

<b>AttachSelect</b>	^J	^M
<b>AttachPipe</b>	p
<b>AttachSave</b>	s
<b>AttachTag</b>	t
<b>AttachUntag</b>	U
<b>AttachTagPattern</b>	=
<b>AttachToggleTagged</b>	@

<b>ConfigToggleAttrib</b>	TAB
<b>ConfigSelect</b>	^J	^M
<b>ConfigLastPage</b>	G
<b>ConfigNoSave</b>	Q
<b>ConfigScopeMenu</b>	S
<b>ConfigServerrcMenu</b>	s
<b>ConfigFirstPage</b>	g
<b>ConfigResetAttrib</b>	r

<b>FeedTag</b>	T
<b>FeedArt</b>	a
<b>FeedHot</b>	h
<b>FeedPat</b>	p
<b>FeedRepost</b>	r
<b>FeedSupersede</b>	s
<b>FeedThd</b>	t

<b>FilterEdit</b>	e
<b>FilterSave</b>	s

<b>GroupNextUnreadArtOrGrp</b>	TAB
<b>GroupReadBasenote</b>	^J	^M
<b>GroupSelThd</b>	*
<b>GroupDoAutoSel</b>	+
<b>GroupToggleThdSel</b>	.
<b>GroupSelThdIfUnreadSelected</b>	;
<b>GroupSelPattern</b>	=
<b>GroupReverseSel</b>	@
<b>GroupCancel</b>	D
<b>GroupToggleGetartLimit</b>	G
<b>GroupMarkThdRead</b>	K
<b>GroupNextUnreadArt</b>	N
<b>GroupPrevUnreadArt</b>	P
<b>GroupAutoSave</b>	S
<b>GroupTagParts</b>	T
<b>GroupUntag</b>	U
<b>GroupMarkUnselArtRead</b>	X
<b>GroupToggleSubjDisplay</b>	d
<b>GroupGoto</b>	g
<b>GroupListThd</b>	l
<b>GroupMail</b>	m
<b>GroupNextGroup</b>	n
<b>GroupPrevGroup</b>	p
<b>GroupToggleReadUnread</b>	r
<b>GroupSave</b>	s
<b>GroupTag</b>	t
<b>GroupToggleThreading</b>	u
<b>GroupRepost</b>	x
<b>GroupUndoSel</b>	~

<b>HelpLastPage</b>	G
<b>HelpFirstPage</b>	g

<b>PageReplyQuoteHeaders</b>	^E
<b>PagePGPCheckArticle</b>	^G
<b>PageToggleRaw</b>	^H
<b>PageNextUnread</b>	TAB
<b>PageNextThd</b>	^J	^M
<b>PageToggleTabs</b>	^T
<b>PageFollowupQuoteHeaders</b>	^W
<b>PageToggleTex2iso</b>	&quot;
<b>PageToggleAllHeaders</b>	*
<b>PageArticleInfo</b>	'
<b>PageToggleRot</b>	%
<b>PageToggleUue</b>	(
<b>PageReveal</b>	)
<b>PageSkipIncludedText</b>	:
<b>PageTopThd</b>	&lt;
<b>PageBotThd</b>	&gt;
<b>PageCancel</b>	D
<b>PageFollowup</b>	F
<b>PageLastPage</b>	G
<b>PageKillThd</b>	K
<b>PageNextUnreadArt</b>	N
<b>PagePrevUnreadArt</b>	P
<b>PageReply</b>	R
<b>PageAutoSave</b>	S
<b>PageGroupSel</b>	T
<b>PageViewUrl</b>	U
<b>PageViewAttach</b>	V
<b>PageToggleHighlight</b>	_
<b>PageToggleVerbatim</b>	,
<b>PageEditArticle</b>	e
<b>PageFollowupQuote</b>	f
<b>PageFirstPage</b>	g
<b>PageListThd</b>	l
<b>PageMail</b>	m
<b>PageNextArt</b>	n
<b>PagePrevArt</b>	p
<b>PageReplyQuote</b>	r
<b>PageSave</b>	s
<b>PageTag</b>	t
<b>PageGotoParent</b>	u
<b>PageRepost</b>	x

<b>PgpEncSign</b>	b
<b>PgpEncrypt</b>	e
<b>PgpIncludekey</b>	i
<b>PgpSign</b>	s

<b>PostAbort</b>	a
<b>PostContinue</b>	c
<b>PostCancel</b>	d
<b>PostEdit</b>	e
<b>PostPGP</b>	g
<b>PostIspell</b>	i
<b>PostIgnore</b>	i
<b>PostMail</b>	m
<b>PostPostpone</b>	o
<b>PostPost</b>	p	y
<b>PostSupersede</b>	s
<b>PostSend</b>	s	y

<b>PostedArticlesSelect</b>	^J	^M

<b>PostponeOverride</b>	Y
<b>PostponeAll</b>	A

<b>PromptYes</b>	y	Y
<b>PromptNo</b>	n	N

<b>PProcNone</b>	n
<b>PProcShar</b>	s
<b>PProcYes</b>	y

<b>SaveAppendFile</b>	a
<b>SaveOverwriteFile</b>	o

<b>SelectEnterNextUnreadGrp</b>	TAB	n
<b>SelectReadGrp</b>	^J	^M
<b>SelectResetNewsrc</b>	^R
<b>SelectSortActive</b>	.
<b>SelectNextUnreadGrp</b>	N
<b>SelectSubscribePat</b>	S
<b>SelectUnsubscribePat</b>	U
<b>SelectQuitNoWrite</b>	X
<b>SelectSyncWithActive</b>	Y
<b>SelectToggleDescriptions</b>	d
<b>SelectGoto</b>	g
<b>SelectMoveGrp</b>	m
<b>SelectToggleReadDisplay</b>	r
<b>SelectSubscribe</b>	s
<b>SelectUnsubscribe</b>	u
<b>SelectYankActive</b>	y
<b>SelectMarkGrpUnread</b>	z	Z

<b>ScopeSelect</b>	^J	^M
<b>ScopeEditAttributesFile</b>	E
<b>ScopeAdd</b>	a
<b>ScopeDelete</b>	d
<b>ScopeMove</b>	m
<b>ScopeRename</b>	r

<b>ThreadReadNextArtOrThread</b>	TAB
<b>ThreadReadArt</b>	^J	^M
<b>ThreadSelArt</b>	*
<b>ThreadToggleArtSel</b>	.
<b>ThreadReverseSel</b>	@
<b>ThreadCancel</b>	D
<b>ThreadFollowup</b>	F
<b>ThreadMarkArtRead</b>	K
<b>ThreadAutoSave</b>	S
<b>ThreadUntag</b>	U
<b>ThreadToggleSubjDisplay</b>	d
<b>ThreadFollowupQuote</b>	f
<b>ThreadMail</b>	m
<b>ThreadSave</b>	s
<b>ThreadTag</b>	t
<b>ThreadTagParts</b>	T
<b>ThreadUndoSel</b>	~

<b>UrlSelect</b>	^J	^M</pre> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/mailgroups</i></p>

<p>This file provides short descriptions of each mailgroup. (requires <b>tin</b>(1) to be built with mh-mail-handling support). Each line consist of two tab-separated fields &quot;<i>mailgroupname</i> <i>one-line description</i>&quot;.</p><dl> 
<dt><b>mailgroupname</b></dt> 
<dd>is the name of the newsgroup</dd> 
<dt><b>description</b></dt> 
<dd>is a short single-line description of the group</dd>
</dl> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i></p>

<p>&quot;<i>nntpserver[:port]</i> <i>newsrc</i> [<i>shortname</i> [<i>...</i>]]&quot; pairs to use with the ''<b>-g</b>'' command-line switch. The matching is case-insensitive and any line that starts with &quot;#&quot;, &quot;;&quot; or &quot; &quot; is treated as a comment. This is only available if reading via NNTP.</p><dl> 
<dt><b>nntpserver</b></dt> 
<dd>full qualified domain name of the news server. Plain IPv6 address must be enclosed in square brackets. Additionally, a port can be specified by appending :portnumber. Be aware that if a port is given it will override any port given with ''<b>-g</b>'' or ''<b>-p</b>'' or implied by ''<b>-T</b>'' or ''<b>-k</b>'' or set via $<b>NNTPPORT</b>. The string &quot;default&quot; or &quot;*&quot; acts as wildcard to match any name, such a line should be placed last.</dd> 
<dt><b>newsrc</b></dt> 
<dd>related newsrc. A file specified via ''<b>-f</b>'' has a higher priority.</dd> 
<dt><b>shortname</b></dt> 
<dd>nickname(s) for the nntpserver. Nicknames must not contain &quot;:&quot; and must be unique.</dd> 
<dt>Example:</dt> 

</dl>
<p># sample newsrctable file
<br/>
news.tin.org .newsrc-tin.org tinorg
<br/>
news.example.org /tmp/nrc-ex example ex
<br/>
[::1]:1119 /tmp/localhost6–1119 lh6
<br/>
# catch all rules should go last
<br/>
# with the more specific one on top
<br/>
*:563 ~/.tin/newsrcs/${NNTPSERVER-localhost}:563/newsrc
<br/>
* ~/.tin/newsrcs/${NNTPSERVER-localhost}/newsrc</p> <p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/posted</i></p>

<p>Posting history. The file is written by <b>tin</b>(1) and used by <b>DisplayPostHist</b> ('<b>W</b>') command. It should not be altered manually. Any line that starts with &quot;#&quot; is a comment. Blank lines are ignored. All other lines shall consist of at least four pipe-separated fields, starting with a time stamp &quot;dd-mm-yy&quot;, a single letter indicating the action which initiated the message, a group name or a mail address the message was sent to, the subject of the message and optionally the messages ''Message-ID'' if known.</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail/posted</i></p>

<p>Copy of all posted articles in <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) format. The filename can be changed by setting <b>posted_articles_file</b>.</p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/postponed.articles</i></p>

<p>Pool of postponed articles. This file is in <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) format.</p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/motd</i></pre>

<p>This file is a copy of the servers message of the day (MOTD) message. It is automatically created on startup except when using the ''<b>-Q</b>'' command-line option and is unlinked on exit.</p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/msglog</i></pre>

<p>File to store $<b>NNTPSERVER</b> related info- and error-messages. The file is overwritten on startup and meant for debugging.</p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/newsgroups</i></pre>

<p>This file is a copy of the servers newsgroups file which provides short descriptions of each newsgroup. It is automatically updated on startup except when using the ''<b>-X</b>''or ''<b>-q</b>'' command-line option and an old copy exists. Each line consist of two tab-separated fields &quot;<i>group.name</i>	<i>one-line description</i>&quot;.</p><dl> 
<dt><b>group.name</b></dt> 
<dd>is the name of the newsgroup</dd> 
<dt><b>one-line description</b></dt> 
<dd>is a short single-line description of the group</dd>
</dl> 
<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i></pre>

<p>File to store $<b>NNTPSERVER</b> related data via a list of &quot;<i>variable</i>=<i>value</i>&quot; pairs. Currently there are only a few variables, and some are not meant to be changed by the user. See also <b>ConfigServerrcMenu</b> ('<b>s</b>') in section &quot;SERVERRC MENU&quot; in <b>tin</b>(1).</p><dl> 
<dt><b>version</b></dt> 
<dd>Internal version number.</dd> 
<dt><b>add_cmd_line_opts</b></dt> 
<dd>Additional command-line options. Acts like $<b>TINRC</b> but server specific. Be aware that the file is read after the command-line options and may override them. The allowed options are currently limited to ''<b>-4</b>'', ''<b>-6</b>'', ''<b>-A</b>'', ''<b>-C</b>'', ''<b>-d</b>'', ''<b>-G</b> <i>limit</i>'', ''<b>-k</b>'', ''<b>-n</b>'', ''<b>-p</b> <i>port</i>'', ''<b>-q</b>'', ''<b>-Q</b>'', ''<b>-t</b> <i>timeout</i>'', ''<b>-T</b>'' and ''<b>-x</b>''. The default is unset.</dd> 
<dt><b>disabled_nntp_cmds</b></dt> 
<dd>A comma separated list of NNTP commands which should be avoided. This can be used to work around some buggy servers and usually should left blank. Switching off XHDR also switches off HDR and vice versa. The following commands can be disabled: <br/> <pre>AUTHINFO SASL
CAPABILITIES
COMPRESS DEFLATE
HDR
LIST COUNTS
LIST DISTRIB.PATS
LIST DISTRIBUTIONS
LIST HEADERS
LIST MOTD
LIST NEWSGROUPS
LIST OVERVIEW.FMT
LIST SUBSCRIPTIONS
LISTGROUP
NEWGROUPS
NEXT
OVER
XHDR
XOVER
XPAT</pre> </dd> 
<dt><b>nntp_pipeline_limit</b></dt> 
<dd>Number of pipelined NNTP commands to send. Set to 1 if server does not support pipelining. Default is 50. Allowed maximum is 256.</dd> 
<dt><b>cache_overview_files</b></dt> 
<dd>Identical to the tinrc variable of the same name but overrides it. Be aware that the serverrc variable will not be promoted to the tinrc, but the tinrc variable will be promoted to the serverrc if changed in the <b>OptionMenu</b> ('<b>M</b>').</dd> 
<dt><b>compress_overview_files</b></dt> 
<dd>Identical to the tinrc variable of the same name but overrides it. Be aware that the serverrc variable will not be promoted to the tinrc, but the tinrc variable will be promoted to the serverrc if changed in the <b>OptionMenu</b> ('<b>M</b>').</dd> 
<dt><b>motd_hash</b></dt> 
<dd>Internal hash of the servers MOTD, so displaying it can be skipped if it is unchanged.</dd> 
<dt><b>last_newnews</b></dt> 
<dd>Internal timestamp used by <b>tin</b>(1) to keep track of new newsgroups on the server.</dd>
</dl> <p><i>/etc/tin/tinrc</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i></p>

<p>At startup, <b>tin</b>(1) reads in the configuration file. This contains a list of &quot;<i>variable</i>=<i>value</i>&quot; pairs that can be used to configure the way <b>tin</b>(1) works. <i>value</i> strings are limited to 1022 chars and will be discarded if exceeding this limit. If it exists, the global configuration file, <i>${TIN_LIBDIR:-NEWSLIBDIR}/tinrc</i> is read first. After that, the user's own configuration file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i> is read. The global file is useful for distributing system-wide defaults to new users who have no private tinrc yet (see also <b>/etc/tin/tin.defaults</b>).</p><dl> 
<dt><b>abbreviate_groupname</b></dt> 
<dd>If ON abbreviate long newsgroup names at group selection level and article level (if necessary) like this: news.software.readers → n.software.readers → n.s.readers → n.s.r. Default is OFF.</dd> 
<dt><b>add_posted_to_filter</b></dt> 
<dd>If ON add posted articles which start a new thread to filter for highlighting follow-ups. Default is ON.</dd> 
<dt><b>advertising</b></dt> 
<dd>Turn ON advertising in header (''User-Agent:''). Default is ON.</dd> 
<dt><b>alternative_handling</b></dt> 
<dd>If ON strip multipart/alternative messages automatically. Default is ON.</dd> 
<dt><b>art_marked_deleted</b></dt> 
<dd>The character used to show that an article was deleted. Default is 'D'.</dd> 
<dt><b>art_marked_inrange</b></dt> 
<dd>The character used to show that an article is in a range. Default is '#'.</dd> 
<dt><b>art_marked_return</b></dt> 
<dd>The character used to show that an article will return as an unread article when the group is next entered. Default is '-'.</dd> 
<dt><b>art_marked_selected</b></dt> 
<dd>The character used to show that an article/thread is auto-selected (hot). Default is '*'.</dd> 
<dt><b>art_marked_recent</b></dt> 
<dd>The character used to show that an article/thread is recent (not older than X days). See also <b>recent_time</b>. Default is 'o'.</dd> 
<dt><b>art_marked_unread</b></dt> 
<dd>The character used to show that an article has not been read. Default is '+'.</dd> 
<dt><b>art_marked_read</b></dt> 
<dd>The character used to show that an article was read. Default is ' '.</dd> 
<dt><b>art_marked_killed</b></dt> 
<dd>The character used to show that an article was killed. Default is 'K'. <b>kill_level</b> must be set accordingly.</dd> 
<dt><b>art_marked_read_selected</b></dt> 
<dd>The character used to show that an article was hot before it was read. Default is ':'. <b>kill_level</b> must be set accordingly.</dd> 
<dt><b>Ask before using MIME viewer (ask_for_metamail)</b></dt> 
<dd>If ON <b>tin</b>(1) will ask before using a MIME viewer (<b>metamail_prog</b>) to display MIME messages. This only occurs if a MIME viewer is set. Default is OFF.</dd> 
<dt><b>attachment_format</b></dt> 
<dd>Format string <b>tin</b>(1) uses for Attachment level representation. Default is &quot;%t%s%e%c%d&quot;.</dd> 
<dt><b>auto_cc_bcc</b></dt> 
<dd>Automatically put your name in the ''Cc:'' (1) or ''Bcc:'' (2) field or to both (3) fields when mailing an article. Default is 'No' (0).</dd> 
<dt><b>auto_list_thread</b></dt> 
<dd>If ON automatically list thread when entering it using right arrow key. Default is ON.</dd> 
<dt><b>auto_reconnect</b></dt> 
<dd>Reconnect to server automatically. Default is OFF.</dd> 
<dt><b>batch_save</b></dt> 
<dd>If set ON articles/threads will be saved in batch mode when save ''<b>-S</b>'' or mail ''<b>-M</b>'', ''<b>-N</b>'' is specified on the command-line. Default is ON.</dd> 
<dt><b>beginner_level</b></dt> 
<dd>If set ON a mini menu of the most useful commands will be displayed at the bottom of the screen for each level. Also a short posting etiquette will be displayed after composing an article. Default is ON.</dd> 
<dt><b>cache_overview_files</b></dt> 
<dd>If ON, create local copies of NNTP overview files. This can be used to considerably speed up accessing large groups when using a slow connection. Default is OFF.</dd> 
<dt><b>compress_overview_files</b></dt> 
<dd>If ON, locally cached NNTP overview files (<b>cache_overview_files</b>) are saved in compressed form (<b>RFC 1952</b>). Useful to reduce local disk space used. Default is OFF.</dd> 
<dt><b>cancel_lock_algo</b></dt> 
<dd>Use this hash algorithm for cancel-locks (<b>RFC 8315</b>). Only available when built with cancel-lock support. none disables the generation of cancel-locks. Valid values are none, sha1, sha256 and sha512. Default is sha1.</dd> 
<dt><b>catchup_read_groups</b></dt> 
<dd>If set ON the user is asked when quitting if all groups read during the current session should be marked read. Default is OFF.</dd> 
<dt><b>col_back</b></dt> 
<dd>Standard background color</dd> 
<dt><b>col_extquote</b></dt> 
<dd>Color of quoted text from external sources</dd> 
<dt><b>col_from</b></dt> 
<dd>Color of sender (From:)</dd> 
<dt><b>col_head</b></dt> 
<dd>Color of header-lines</dd> 
<dt><b>col_help</b></dt> 
<dd>Color of help pages</dd> 
<dt><b>col_invers_bg</b></dt> 
<dd>Color of background for inverse text</dd> 
<dt><b>col_invers_fg</b></dt> 
<dd>Color of foreground for inverse text</dd> 
<dt><b>col_markdash</b></dt> 
<dd>Color of words emphasized like _this_. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>col_markslash</b></dt> 
<dd>Color of words emphasized like /this/. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>col_markstar</b></dt> 
<dd>Color of words emphasized like *this*. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>col_markstroke</b></dt> 
<dd>Color of words emphasized like -this-. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>col_message</b></dt> 
<dd>Color of status messages in last line</dd> 
<dt><b>col_minihelp</b></dt> 
<dd>Color of mini help menu</dd> 
<dt><b>col_newsheaders</b></dt> 
<dd>Color of actual news header fields</dd> 
<dt><b>col_normal</b></dt> 
<dd>Standard foreground color</dd> 
<dt><b>col_quote</b></dt> 
<dd>Color of quoted lines</dd> 
<dt><b>col_quote2</b></dt> 
<dd>Color of twice quoted lines</dd> 
<dt><b>col_quote3</b></dt> 
<dd>Color of &gt;=3 times quoted lines</dd> 
<dt><b>col_response</b></dt> 
<dd>Color of response counter. This is the text that says &quot;Response x of y&quot; in the article viewer.</dd> 
<dt><b>col_signature</b></dt> 
<dd>Color of signatures</dd> 
<dt><b>col_score_neg</b></dt> 
<dd>Color of negative score</dd> 
<dt><b>col_score_pos</b></dt> 
<dd>Color of positive score</dd> 
<dt><b>col_urls</b></dt> 
<dd>Color of urls highlight</dd> 
<dt><b>col_verbatim</b></dt> 
<dd>Color of verbatim blocks</dd> 
<dt><b>col_subject</b></dt> 
<dd>Color of article subject</dd> 
<dt><b>col_text</b></dt> 
<dd>Color of text-lines</dd> 
<dt><b>col_title</b></dt> 
<dd>Color of help/mail sign</dd> 
<dt><b>confirm_choice</b></dt> 
<dd><b>tin</b>(1) can ask for manual confirmation to protect the user. Available choices: <br/> <b>commands</b>: Ask for confirmation before executing certain dangerous commands (e.g., <b>Catchup</b> ('<b>c</b>')). Commands that this affects are marked in this manual with '[after confirmation]'. <p><b>quit</b>: You'll be asked to confirm that you wish to exit <b>tin</b>(1) when you use the <b>Quit</b> ('<b>q</b>') command.</p> <p><b>select</b>: Ask for confirmation before marking all not selected (with <b>GroupMarkUnselArtRead</b> ('<b>X</b>') command) articles as read. <br/> Default is commands &amp; quit.</p> </dd> 
<dt><b>date_format</b></dt> 
<dd>Format string used for date representation. A description of the different format options can be found at <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). <b>tin</b>(1) uses <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) when available and supports most format options in his fallback code. Default is &quot;%a, %d %b %Y %H:%M:%S&quot;.</dd> 
<dt><b>default_art_search</b></dt> 
 
<dt><b>default_author_search</b></dt> 
 
<dt><b>default_config_search</b></dt> 
<dd>The last article/author/config option that was searched for.</dd> 
<dt><b>default_filter_days</b></dt> 
<dd>Default is 28.</dd> 
<dt><b>default_filter_kill_case</b></dt> 
<dd>Default for quick (1 key) kill filter case. ON = filter case sensitive, OFF = ignore case. Default is OFF.</dd> 
<dt><b>default_filter_kill_expire</b></dt> 
<dd>Default for quick (1 key) kill filter expire. ON = limit to <b>default_filter_days</b>, OFF = don't ever expire. Default is OFF.</dd> 
<dt><b>default_filter_kill_global</b></dt> 
<dd>Default for quick (1 key) kill filter global. ON=apply to all groups, OFF=apply to current group. Default is ON.</dd> 
<dt><b>default_filter_kill_header</b></dt> 
<dd>Default for quick (1 key) kill filter header. <br/> <table> <tr> <td style="text-align: right;">0</td> <td>''Subject:'' (case sensitive)</td> </tr> <tr> <td style="text-align: right;">1</td> <td>''Subject:'' (ignore case)</td> </tr> <tr> <td style="text-align: right;">2</td> <td>''From:'' (case sensitive)</td> </tr> <tr> <td style="text-align: right;">3</td> <td>''From:'' (ignore case)</td> </tr> <tr> <td style="text-align: right;">4</td> <td>''Message-ID:'' &amp; full ''References:'' line</td> </tr> <tr> <td style="text-align: right;">5</td> <td>''Message-ID:'' &amp; last ''References:'' entry only</td> </tr> <tr> <td style="text-align: right;">6</td> <td>''Message-ID:'' entry only</td> </tr> <tr> <td style="text-align: right;">7</td> <td>''Lines:''</td> </tr> </table></dd> 
<dt><b>default_filter_select_case</b></dt> 
<dd>Default for quick (1 key) auto-selection filter case. ON=filter case sensitive, OFF=ignore case. Default is OFF.</dd> 
<dt><b>default_filter_select_expire</b></dt> 
<dd>Default for quick (1 key) auto-selection filter expire. ON = limit to <b>default_filter_days</b>, OFF = don't ever expire. Default is OFF.</dd> 
<dt><b>default_filter_select_global</b></dt> 
<dd>Default for quick (1 key) auto-selection filter global. ON=apply to all groups, OFF=apply to current group. Default is ON.</dd> 
<dt><b>default_filter_select_header</b></dt> 
<dd>Default for quick (1 key) auto-selection filter header. <br/> <table> <tr> <td style="text-align: right;">0</td> <td>''Subject:'' (case sensitive)</td> </tr> <tr> <td style="text-align: right;">1</td> <td>''Subject:'' (ignore case)</td> </tr> <tr> <td style="text-align: right;">2</td> <td>''From:'' (case sensitive)</td> </tr> <tr> <td style="text-align: right;">3</td> <td>''From:'' (ignore case)</td> </tr> <tr> <td style="text-align: right;">4</td> <td>''Message-ID:'' &amp; full ''References:'' line</td> </tr> <tr> <td style="text-align: right;">5</td> <td>''Message-ID:'' &amp; last ''References:'' entry only</td> </tr> <tr> <td style="text-align: right;">6</td> <td>''Message-ID:'' entry only</td> </tr> <tr> <td style="text-align: right;">7</td> <td>''Lines:''</td> </tr> </table></dd> 
<dt><b>default_goto_group</b></dt> 
 
<dt><b>default_group_search</b></dt> 
 
<dt><b>default_mail_address</b></dt> 
 
<dt><b>default_move_group</b></dt> 
 
<dt><b>default_pattern</b></dt> 
 
<dt><b>default_pipe_command</b></dt> 
 
<dt><b>default_post_newsgroups</b></dt> 
 
<dt><b>default_post_subject</b></dt> 
 
<dt><b>default_range_group</b></dt> 
 
<dt><b>default_range_select</b></dt> 
 
<dt><b>default_range_thread</b></dt> 
 
<dt><b>default_repost_group</b></dt> 
 
<dt><b>default_save_file</b></dt> 
 
<dt><b>default_save_mode</b></dt> 
 
<dt><b>default_select_pattern</b></dt> 
 
<dt><b>default_shell_command</b></dt> 
 
<dt><b>default_subject_search</b></dt> 
 
<dt><b>dont_break_words</b></dt> 
<dd>Do not break long lines inside a word. This applies to the body except for verbatim blocks. See also <b>wrap_column</b>. Default is OFF.</dd> 
<dt><b>draw_arrow</b></dt> 
<dd>Allows groups/articles to be selected by an arrow '→' if set ON or by a highlighted bar if set OFF. Default is OFF.</dd> 
<dt><b>editor_format</b></dt> 
<dd>The format string used to create the editor start command with parameters. Default is '%E +%N %F' with %E=Editor, %N=Linenumber and %F=Filename (e.g., /bin/vi +7 .article). See also $<b>VISUAL</b> and $<b>EDITOR</b> under &quot;ENVIRONMENT&quot; in <b>tin</b>(1)</dd> 
<dt><b>extquote_handling</b></dt> 
<dd>If ON quotes from external sources will be detected. Default is OFF.</dd> 
<dt><b>extquote_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_extquote</b>. If <b>extquote_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>force_screen_redraw</b></dt> 
<dd>Specifies whether a screen redraw should always be done after certain external commands. Default is OFF.</dd> 
<dt><b>getart_limit</b></dt> 
<dd>If <b>getart_limit</b> is &gt; 0 not more than the last <b>getart_limit</b> articles/group are fetched from the server. If <b>getart_limit</b> is &lt; 0 <b>tin</b>(1) will start fetching articles from your first unread minus absolute value of <b>getart_limit</b>. Note that setting <b>getart_limit</b> to anything except 0 disables <b>cache_overview_files</b>. Default is 0, which means no limit.</dd> 
<dt><b>goto_next_unread</b></dt> 
<dd>Which keys <b>tin</b>(1) should accept to jump to the next unread article. Possible is any combination of <b>PageDown</b> and <b>PageNextUnread</b>. When <b>PageDown</b> is set <b>tin</b>(1) jumps to the next article at the end of the current one. When <b>PageNextUnread</b> is set <b>tin</b>(1) jumps immediately to the next article when <b>PageNextUnread</b> ('<b>&lt;TAB&gt;</b>') is pressed. Default is <b>PageNextUnread</b>.</dd> 
<dt><b>group_catchup_on_exit</b></dt> 
<dd>If ON catchup group when leaving with the left arrow key. Default is ON.</dd> 
<dt><b>group_format</b></dt> 
<dd>The format string used for the Group level. Default is &quot;%n %m %R %L  %s  %F&quot;. The following substitutions are supported: <br/> <pre>%D date
%F from, name and/or address
%I initials
%L line count
%M message-id
%R number of responses in thread
%S score
%m article marks
%n current thread number
%s subject
%% %</pre> </dd> 
<dt><b>hide_inline_data</b></dt> 
<dd>If set to '<b>Nothing</b>' (0) then raw data is displayed. If set to '<b>Complete UU/YENC</b>' (1) then sections of uuencoded or yenc data will be shown with a single tag line showing the size and filename (much the same as a MIME attachment). If set to '<b>Any UU/YENC</b>' (2) then any line that looks like uuencoded or yenc data will be folded into a tag line. This is useful when uuencoded or yenc data is split across more than one article but can also lead to false positives. If set to '<b>Inline PGP</b>' (4) then any inline PGP data is hidden. If set to '<b>Shar</b>' (8) then shar-archives are hidden, this should be used with care as it may hide other shell snippets and any following text as well. This setting can also be toggled in the article viewer via <b>PageToggleUue</b> ('<b>(</b>'). Default is 'Nothing' (0). The possible values are:</dd>
</dl> <table> <tr> <td style="text-align: right;">0</td> <td><b>Nothing</b></td> </tr> <tr> <td style="text-align: right;">1</td> <td><b>Complete UU/YENC</b></td> </tr> <tr> <td style="text-align: right;">2</td> <td><b>Any UU/YENC</b></td> </tr> <tr> <td style="text-align: right;">4</td> <td><b>Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">5</td> <td><b>Complete UU/YENC &amp; Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">6</td> <td><b>Any UU/YENC &amp; Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">8</td> <td><b>Shar</b></td> </tr> <tr> <td style="text-align: right;">9</td> <td><b>Complete UU/YENC &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">10</td> <td><b>Any UU/YENC &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">12</td> <td><b>Inline PGP &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">13</td> <td><b>Compl. UU/YENC &amp; PGP &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">15</td> <td><b>Hide all</b></td> </tr>
</table> <dl> 
<dt><b>hideline_regex</b></dt> 
<dd>A regular expression to hide matching lines in pager. Could be used to hide excessive quoting, e.g. via '^&gt;\s?&gt;\s?&gt;'. If left blank, no lines will be hidden. This option does not affect lines within verbatim blocks and is applied after <b>trim_article_body</b> and <b>suppress_soft_hyphens</b>.</dd> 
<dt><b>inews_prog</b></dt> 
<dd>Path, name and options of external <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1). If you are reading via NNTP the default value is &quot;--internal&quot; (use built-in NNTP inews), else it is &quot;inews -h&quot;. The article is passed to <b>inews_prog</b> on STDIN via '&lt; article'.</dd> 
<dt><b>info_in_last_line</b></dt> 
<dd>If ON, show current group description or article subject in the last line (not in the global menu) — <b>ToggleInfoLastLine</b> ('<b>i</b>') toggles setting. This facility is useful as the full width of the screen is available to display long subjects. Default is OFF.</dd> 
<dt><b>interactive_mailer</b></dt> 
<dd>If greater than 0 your mailreader will be invoked earlier for reply so you can use more of its features (e.g., MIME, pgp, ...). 1 means include headers, 2 means don't include headers (old use_mailreader_i=ON option). 0 turns off usage. This option has to suit <b>mailer_format</b>. Default is 0.</dd> 
<dt><b>inverse_okay</b></dt> 
<dd>If ON use inverse video for page headers and URL highlighting. Default is ON.</dd> 
<dt><b>keep_dead_articles</b></dt> 
<dd>If ON keep all failed postings in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/dead.articles</i> besides keeping the last failed posting in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/dead.article</i>. Default is ON.</dd> 
<dt><b>keep_expired_filters</b></dt> 
<dd>If ON keep expired filter rules in the file, but no longer evaluate them. Default is OFF.</dd> 
<dt><b>kill_level</b></dt> 
<dd>This option controls the processing and display of articles that are killed. There are 3 options, default is 0 (<b>Kill only unread arts</b>).</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Kill only unread arts</b> is the 'traditional' behavior of <b>tin</b>(1). Only unread articles are killed once only by marking them read. As filtering only happens on unread articles with <b>kill_level</b> set to 0, <b>art_marked_killed</b> and <b>art_marked_read_selected</b> are only shown once. When you reenter the group the mark will be gone.</dd> 
<dt>1</dt> 
<dd><b>Kill all arts &amp; show with K</b> will process all articles in the group and therefore there is a processing overhead when using this option. Killed articles are threaded as normal but they will be marked with <b>art_marked_killed</b>.</dd> 
<dt>2</dt> 
<dd><b>Kill all arts and never show</b> will process all articles in the group and therefore there is a processing overhead when using this option. Killed articles simply does not get displayed at all.</dd>
</dl> <dl> 
<dt><b>mail_8bit_header</b></dt> 
<dd>Allows 8-bit characters unencoded in the header of mail message. Default is OFF. Turning it ON is effective only if <b>mail_mime_encoding</b> is also set to 8bit. Leaving it OFF is safe for most users and compliant to Internet Mail Standard (<b>RFC 5322</b> and <b>RFC 2047</b>).</dd> 
<dt><b>mail_address</b></dt> 
<dd>User's mail address (and full name), if not username@host. This is used when creating articles, sending mail and when <b>pgp</b>(1) signing.</dd> 
<dt><b>mail_mime_encoding</b></dt> 
<dd>MIME encoding of the body in mail message, if necessary (8bit, base64, quoted-printable, 7bit). Default is quoted-printable.</dd> 
<dt><b>mail_quote_format</b></dt> 
<dd>Format of quote line when replying (via mail) to an article (%A=Address, %D=Date, %F=Fullname+Address, %G=Groupname, %M=Message-ID, %N=Fullname, %C=Firstname, %I=Initials). If the article has multiple addresses, only the first is evaluated. Default is &quot;In article %M you wrote:&quot;</dd> 
<dt><b>mailbox_format</b></dt> 
<dd>Select one of the following mailbox-formats: MBOXO (default, except on SCO), MBOXRD or MMDF (default on SCO). See <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) and <b>RFC 4155</b> for more details on MBOXO and MBOXRD and <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5) for more details about MMDF.</dd> 
<dt><b>maildir</b></dt> 
<dd>The directory where articles/threads are to be saved in <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) format. This feature is mainly for use with the <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1) mail program. It allows the user to save articles/threads/groups simply by giving '=' as the filename to save to. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail</i>.</dd> 
<dt><b>mailer_format</b></dt> 
<dd>The format string used to create the mailer command with parameters that is used for mailing articles to other people. Default is '%M &quot;%T&quot; &lt; %F' (e.g., /bin/mail &quot;iain&quot; &lt; ~/.article). The flexible format allows other mailers with different command-line parameters to be used such as <br/> <pre>sendmail -oem -t &lt; %F
mutt -H %F
claws-mail --compose &quot;mailto:%T?subject=%S&amp;insert=%F&quot;</pre> <b>interactive_mailer</b> must be set adequate. The following substitutions are supported: <br/> <pre>%F filename
%M default_mailer
%S subject-field
%T to-filed
%U username
%% %</pre> </dd> 
<dt><b>mark_saved_read</b></dt> 
<dd>If ON mark articles that are saved as read. Default is ON.</dd> 
<dt><b>mark_ignore_tags</b></dt> 
<dd>When this is ON, the <b>GroupMarkThdRead</b> ('<b>K</b>'), <b>ThreadMarkArtRead</b> ('<b>K</b>'), <b>MarkThdUnread</b> ('<b>Z</b>') at Group level and <b>MarkArtUnread</b> ('<b>z</b>') at Thread level functions mark just the current article or thread, ignoring other tagged, (un)read articles. When OFF, the same function presents a menu with choices of the current thread or article, all tagged, unread articles, or nothing.</dd> 
<dt><b>metamail_prog</b></dt> 
<dd>Path, name and options of external <b>metamail</b>(1) program used to view non-textual parts of articles. To use the built-in viewer, set to --internal. This is the default value when <b>metamail</b>(1) is not installed. Leave it blank if you don't want any automatic viewing of non-textual attachments. The <b>PageViewAttach</b> ('<b>V</b>') command can always be used to manually view any attachments. See also <b>ask_for_metamail</b>.</dd> 
<dt><b>mm_charset</b></dt> 
<dd>Charset supported locally, which is also used for MIME header (charset parameter and charset name in header encoding) in mail and news postings. If <b>MIME_STRICT_CHARSET</b> is defined at compile time, text in charset other than the value of this parameter is considered not displayable and represented as '?'. Otherwise, all character sets are regarded as compatible with the display. If it's not set, the value of the environment variable $<b>MM_CHARSET</b> is used. US-ASCII or compile-time default is used in case neither of them is defined. If your system supports <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>(), this option is disabled and you should use <b>mm_network_charset</b> instead.</dd> 
<dt><b>mm_network_charset</b></dt> 
<dd>Charset used for posting and MIME headers; replaces <b>mm_charset</b>. Conversion between <b>mm_network_charset</b> and local charset (determined via <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3)) is done via <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>(). If none of these functions are available on your system this option is disabled and you have to use <b>mm_charset</b> instead. <b>mm_network_charset</b> is limited to one of the following charsets: <br/> US-ASCII, ISO-8859-{1,2,3,4,5,7,9,10,13,14,15,16}, KOI8-{R,U,RU}, EUC-{CN,JP,KR,TW}, ISO-2022-{CN,CN-EXT,JP,JP-1,JP-2}, Big5, UTF-8 <br/> Not all values might work on your system, see <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) for more details. If it's not set, the value of the environment variable $<b>MM_CHARSET</b> is used. US-ASCII or compile-time default is used in case neither of them is defined.</dd> 
<dt><b>mono_markdash</b></dt> 
<dd>Character attribute of words emphasized like _this_. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>. Default is 2 (best highlighting). The possible values are:</dd>
</dl> <table> <tr> <td style="text-align: right;">0</td> <td><b>normal</b></td> </tr> <tr> <td style="text-align: right;">1</td> <td><b>underline</b></td> </tr> <tr> <td style="text-align: right;">2</td> <td><b>best highlighting</b></td> </tr> <tr> <td style="text-align: right;">3</td> <td><b>reverse video</b></td> </tr> <tr> <td style="text-align: right;">4</td> <td><b>blinking</b></td> </tr> <tr> <td style="text-align: right;">5</td> <td><b>half bright</b></td> </tr> <tr> <td style="text-align: right;">6</td> <td><b>bold</b></td> </tr>
</table> <dl> 
<dt><b>mono_markslash</b></dt> 
<dd>Character attribute of words emphasized like /this/. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>. Default is 5 (half bright). See <b>mono_markdash</b> for the possible values.</dd> 
<dt><b>mono_markstar</b></dt> 
<dd>Character attribute of words emphasized like *this*. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>. Default is 6 (bold). See <b>mono_markdash</b> for the possible values.</dd> 
<dt><b>mono_markstroke</b></dt> 
<dd>Character attribute of words emphasized like -this-. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>. Default is 3 (reverse video). See <b>mono_markdash</b> for the possible values.</dd> 
<dt><b>newnews</b></dt> 
<dd>These are internal timers used by <b>tin</b>(1) to keep track of new newsgroups. Do not change them unless you understand what they are for.</dd> 
<dt><b>news_headers_to_display</b></dt> 
<dd>Which news headers you wish to see. If you want to see _all_ the headers, place an '*' as this value. This is the only way a wildcard can be used. If you enter 'X-' as the value, you will see all headers beginning with 'X-' (like X-Alan or X-Pape). You can list more than one by delimiting with spaces. Not defining anything turns off this option.</dd> 
<dt><b>news_headers_to_not_display</b></dt> 
<dd>Same as <b>news_headers_to_display</b> except it denotes the opposite. An example of using both options might be if you thought 'X-' headers were A Good Thing(tm), but thought Alan and Pape were miscreants... well then you would do something like this: <b>news_headers_to_display=X-</b> <b>news_headers_to_not_display=X-Alan X-Pape</b> Not defining anything turns off this option.</dd> 
<dt><b>news_quote_format</b></dt> 
<dd>Format of quote line when posting/following up an article (%A=Address, %D=Date, %F=Fullname+Address, %G=Groupname, %M=Message-ID, %N=Fullname, %C=Firstname, %I=Initials). If the article has multiple addresses, only the first is evaluated. Default is &quot;%F wrote:&quot;.</dd> 
<dt><b>nntp_read_timeout_secs</b></dt> 
<dd>Time in seconds to wait for a response from the server. Default is 120.</dd> 
<dt><b>normalization_form</b></dt> 
<dd>The normalization form which should be used to normalize Unicode input. The possible values are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>None</b>: no normalization</dd> 
<dt>1</dt> 
<dd><b>NFKC</b>: Compatibility Decomposition, followed by Canonical Composition</dd> 
<dt>2</dt> 
<dd><b>NFKD</b>: Compatibility Decomposition</dd> 
<dt>3</dt> 
<dd><b>NFC</b>: Canonical Decomposition, followed by Canonical Composition</dd> 
<dt>4</dt> 
<dd><b>NFD</b>: Canonical Decomposition</dd> 
<dt>5</dt> 
<dd><b>NFKC_CF</b>: Compatibility Decomposition, followed by Canonical Composition and Case Folding</dd>
</dl>
<p>Some normalization modes are only available if they are supported by the library <b>tin</b>(1) uses to do the normalization. NFC should be used if possible (<b>RFC 5198</b>).</p><dl> 
<dt><b>page_mime_format</b></dt> 
<dd>Format string <b>tin</b>(1) uses for mime header at Page level. Default is &quot;[-- %T%S%*n%z%*l%!c%!d%*e --]&quot;.</dd> 
<dt><b>page_uue_format</b></dt> 
<dd>Format string <b>tin</b>(1) uses for uue header at Page level. Default is &quot;[-- %T%S%*n%I%!d%*e --]&quot;.</dd> 
<dt><b>page_yenc_format</b></dt> 
<dd>Format string <b>tin</b>(1) uses for yenc header at Page level. Default is &quot;[-- %*N%!d%I [%F%G]%V%W%X --]&quot;.</dd> 
<dt><b>pos_first_unread</b></dt> 
<dd>If ON put cursor at first unread article in group otherwise at last article. Default is ON.</dd> 
<dt><b>post_8bit_header</b></dt> 
<dd>Allows 8-bit characters unencoded in the header of a news article, if set this also disables the generation of MIME-headers when they are usually required. Default is OFF. Only enacted if <b>post_mime_encoding</b> is also set to 8bit. In a number of local hierarchies where 8-bit characters are used, using unencoded (raw) 8-bit characters in header is acceptable and sometimes even recommended so that you need to check the convention adopted in the local hierarchy of your interest to determine what to do with this and <b>post_mime_encoding</b>.</dd> 
<dt><b>post_mime_encoding</b></dt> 
<dd>MIME encoding of the body in news message, if necessary. (8bit, base64, quoted-printable, 7bit). Default is 8bit, which leads to no encoding. base64 and quoted-printable are usually undesired on usenet.</dd> 
<dt><b>post_process_view</b></dt> 
<dd>If ON, then <b>tin</b>(1) will start an appropriate viewer program to display any files that were post processed and uudecoded. The program is determined using the <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) file. Default is ON.</dd> 
<dt><b>post_process_type</b></dt> 
<dd>This specifies whether to perform post processing on saved articles. Because the shell archive may contain commands you may not want to be executed, be careful when extracting shell archives. The following values are allowed:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>No</b> (default), no post processing is done.</dd> 
<dt>1</dt> 
<dd><b>Shell archives</b>, unpacking of multi-part <b><a href="/docs/linux/man/1-shar/">shar</a></b>(1) files only.</dd> 
<dt>2</dt> 
<dd><b>Yes</b>, binary attachments and data will be decoded and saved.</dd>
</dl> <dl> 
<dt><b>posted_articles_file</b></dt> 
<dd>Keep posted articles in given file. If the given filename does not contain any expandable strings it will be prefixed with <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail/</i>. If no filename is set then postings will not be saved. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information about the various expansion characters. Default is 'posted'.</dd> 
<dt><b>print_header</b></dt> 
<dd>If ON, then the full article header is sent to the printer. Otherwise only the ''Subject:'' and ''From:'' fields are output. Default is OFF.</dd> 
<dt><b>printer</b></dt> 
<dd>The printer program with options that is to be used to print articles. The default is <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1) for BSD machines and <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1) for SysV machines. Printing from <b>tin</b>(1) may have been disabled by the System Administrator.</dd> 
<dt><b>process_only_unread</b></dt> 
<dd>If ON only save/print/pipe/mail unread articles (tagged articles excepted). Default is OFF.</dd> 
<dt><b>prompt_followupto</b></dt> 
<dd>If ON show empty ''Followup-To:'' header when editing an article. Default is OFF.</dd> 
<dt><b>quote_chars</b></dt> 
<dd>The character used in quoting included text to article followups and mail replies. The '_' character represents a blank character and is replaced with ' ' when read, %I is replaced by author's initials. If the article has multiple addresses, only the first is evaluated. Default is '&gt;_'.</dd> 
<dt><b>quote_style</b></dt> 
<dd>This bit coded integer value controls how articles are to be quoted when following up or replying to them. Any of the following options can be combined by adding all relevant values. Default is 5, which means that quote characters are compressed and empty lines are quoted.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Nothing special</b> Non empty lines are quoted.</dd> 
<dt>1</dt> 
<dd><b>Compress quotes</b> Compress quote characters together when quoting multiple times (for example, '&gt; &gt; &gt;' will be turned into '&gt;&gt;&gt;'). This option is on by default.</dd> 
<dt>2</dt> 
<dd><b>Quote Signatures</b> This option is off by default. Signatures are always quoted regardless of this option when you are viewing an article in raw mode <b>PageToggleRaw</b> ('<b>^H</b>') and followup or reply to it. Signatures are never quoted regardless of this option when <b>show_signatures</b> is off.</dd> 
<dt>4</dt> 
<dd><b>Quote empty lines</b> This option is on by default.</dd>
</dl> <dl> 
<dt><b>quote_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote</b>. If <b>quote_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>quote_regex2</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote2</b>. If <b>quote_regex2</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>quote_regex3</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote3</b>. If <b>quote_regex3</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>recent_time</b></dt> 
<dd>If set to 0, this feature is deactivated, otherwise it means the number of days. Default is 2.</dd> 
<dt><b>render_bidi</b></dt> 
<dd>If ON <b>tin</b>(1) does the rendering of bi-directional text. If OFF <b>tin</b>(1) leaves the rendering of bi-directional text to the terminal. Default is OFF.</dd> 
<dt><b>reread_active_file_secs</b></dt> 
<dd>The news <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file is reread at regular intervals to show if any new news has arrived. Default is 1200. Setting this to 0 will disable this feature.</dd> 
<dt><b>savedir</b></dt> 
<dd>Directory where articles/threads are saved. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/News</i>.</dd> 
<dt><b>scope_marked_global</b></dt> 
<dd>The character used to show that a scope was read from the global attributes file. Default is '!'.</dd> 
<dt><b>scope_marked_global_match</b></dt> 
<dd>The character used to show that a scope was read from the global attributes file and the current group matches. Default is ':'.</dd> 
<dt><b>scope_marked_local</b></dt> 
<dd>The character used to show that a scope was read from the local attributes file. Default is ' '.</dd> 
<dt><b>scope_marked_local_match</b></dt> 
<dd>The character used to show that a scope was read from the local attributes file and the current group matches. Default is '*'.</dd> 
<dt><b>score_limit_kill</b></dt> 
<dd>If the score of an article is below or equal this value the article gets marked as killed.</dd> 
<dt><b>score_limit_select</b></dt> 
<dd>If the score of an article is above or equal this value the article gets marked as hot.</dd> 
<dt><b>score_kill</b></dt> 
<dd>Score of an article which should be killed, this must be &lt;= <b>score_limit_kill</b>.</dd> 
<dt><b>score_select</b></dt> 
<dd>Score of an article which should be marked hot, this must be &gt;= <b>score_limit_select</b>.</dd> 
<dt><b>scroll_lines</b></dt> 
<dd>The number of lines that will be scrolled up/down in the article pager when using cursor-up/down. The default is 1 (line-by-line). Set to 0 to get traditional <b>tin</b>(1) page-by-page scrolling. Set to -1 to get page-by-page scrolling where the top/bottom line is carried over onto the next page. This setting supersedes <b>show_last_line_prev_page</b>=ON. Set to -2 to get half-page scrolling. This setting supersedes <b>full_page_scroll</b>=OFF.</dd> 
<dt><b>select_format</b></dt> 
<dd>The format string used for the Selection level. Default is &quot;%f %n %U  %G  %d&quot;. The following substitutions are supported: <br/> <pre>%G group name
%U unread count
%d description
%f group flag
%n current group number
%% %</pre> </dd> 
<dt><b>sort_function</b></dt> 
<dd>Function used for sorting articles. Default is 0.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Use <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) for sorting.</dd> 
<dt>1</dt> 
<dd>Use <b><a href="/docs/linux/man/3-heapsort/">heapsort</a></b>(3) for sorting. This might be faster in large groups with long threads (somewhat presorted data).</dd>
</dl> <dl> 
<dt><b>show_author</b></dt> 
<dd>Which information about the author should be shown. Default is 2, authors full name.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>None</b>, only the ''Subject:'' line will be displayed.</dd> 
<dt>1</dt> 
<dd><b>Address</b>, ''Subject:'' line &amp; the address part of the ''From:'' line are displayed.</dd> 
<dt>2</dt> 
<dd><b>Full Name</b>, ''Subject:'' line &amp; the authors full name part of the ''From:'' line are displayed (default).</dd> 
<dt>3</dt> 
<dd><b>Address and Name</b>, ''Subject:'' line &amp; all of the ''From:'' line are displayed.</dd>
</dl> <dl> 
<dt><b>show_art_info</b></dt> 
<dd>Show additional information about the article at the page level. The article's score can be displayed in the lower left corner (see also <b>col_score_neg</b> and <b>col_score_pos</b>), and the article's language, if detectable, can be displayed in the page header to the right of the line count. If the language is prefixed by a '~' the value is guessed, if it is prefixed by a '+' the value is inherited. If possible, a language tag is converted to the name of the language. In this case, the tag is specified in round brackets after the name. Default is 0.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>None</b>, don't show article's score or language.</dd> 
<dt>1</dt> 
<dd><b>Article score</b>, show only the article's score.</dd> 
<dt>2</dt> 
<dd><b>Article language</b>, show only the article's language.</dd> 
<dt>3</dt> 
<dd><b>Score and language</b>, show both, article's score and language.</dd>
</dl> <dl> 
<dt><b>show_description</b></dt> 
<dd>If ON show a short group description text after newsgroup name at the group selection level. The ''<b>-d</b>'' command-line flag will override the setting and turn descriptions off. The text used is taken from the <i>${TIN_LIBDIR:-NEWSLIBDIR}/newsgroups</i> file and if supported (requires <b>tin</b>(1) to be built with mh-mail-handling support) from <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/mailgroups</i> for mailgroups. Default is ON.</dd> 
<dt><b>show_help_mail_sign</b></dt> 
<dd>Allows you to select whether <b>tin</b>(1) shows a help indication, a new mail indication, both, or neither in the various level titles. Default is 3.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Don't show help or mail sign</b>.</dd> 
<dt>1</dt> 
<dd><b>Show only help sign</b>.</dd> 
<dt>2</dt> 
<dd><b>Show only mail sign if new mail</b>, show only the mail sign, and only if new mail has arrived.</dd> 
<dt>3</dt> 
<dd><b>Show mail if new mail else help s.</b>, show mail sign if new mail has arrived otherwise show help sign.</dd>
</dl> <dl> 
<dt><b>show_only_unread_arts</b></dt> 
<dd>If ON show only new/unread articles otherwise show all articles. Default is ON.</dd> 
<dt><b>show_only_unread_groups</b></dt> 
<dd>If ON show only subscribed groups that contain unread articles. Default is OFF.</dd> 
<dt><b>show_signatures</b></dt> 
<dd>If OFF don't show signatures when displaying articles. Default is ON.</dd> 
<dt><b>sigdashes</b></dt> 
<dd>If ON prepend the signature with sigdashes. Default is ON.</dd> 
<dt><b>sigfile</b></dt> 
<dd>The path that specifies the signature file to use when posting, following up to or replying to an article. If the path is a directory then the signature will be randomly generated from files that are in the specified directory. If a file named <i>.sigfixed</i> does exist in that dir or <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.sigfixed</i> does exist it will be prepended to the chosen signature (first match counts). If the path starts with a ! the program the path points to will be executed to generate a signature. In order to pass the group name to the program, %G can be specified. This will be replaced by the name of the current newsgroup. --none will suppress any signature. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i>. See also <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.sigfixed</i>.</dd> 
<dt><b>signature_repost</b></dt> 
<dd>If ON add signature to reposted articles. Default is ON.</dd> 
<dt><b>slashes_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markslash</b> or <b>mono_markslash</b>. If <b>slashes_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>sort_article_type</b></dt> 
<dd>This specifies how articles should be sorted. Sort by ascending Date (6) is the default. The following sort types are allowed:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Nothing</b>, don't sort articles.</dd> 
<dt>1</dt> 
<dd><b>Subject: (descending)</b>, sort articles by ''Subject:'' field descending.</dd> 
<dt>2</dt> 
<dd><b>Subject: (ascending)</b>, sort articles by ''Subject:'' field ascending.</dd> 
<dt>3</dt> 
<dd><b>From: (descending)</b>, sort articles by ''From:'' field descending.</dd> 
<dt>4</dt> 
<dd><b>From: (ascending)</b>, sort articles by ''From:'' field ascending.</dd> 
<dt>5</dt> 
<dd><b>Date: (descending)</b>, sort articles by ''Date:'' field descending.</dd> 
<dt>6</dt> 
<dd><b>Date: (ascending)</b>, sort articles by ''Date:'' field ascending (default).</dd> 
<dt>7</dt> 
<dd><b>Score (descending)</b>, sort articles by filtering score descending.</dd> 
<dt>8</dt> 
<dd><b>Score (ascending)</b>, sort articles by filtering score ascending.</dd> 
<dt>9</dt> 
<dd><b>Lines: (descending)</b>, sort articles by ''Lines:'' field descending.</dd> 
<dt>10</dt> 
<dd><b>Lines: (ascending)</b>, sort articles by ''Lines:'' field ascending.</dd>
</dl> <dl> 
<dt><b>sort_threads_type</b></dt> 
<dd>This specifies how threads will be sorted. Sort by descending Score (1) is the default. The following sort types are allowed:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Nothing</b>, don't sort threads.</dd> 
<dt>1</dt> 
<dd><b>Score (descending)</b>, sort threads by filtering score descending (default).</dd> 
<dt>2</dt> 
<dd><b>Score (ascending)</b>, sort threads by filtering score ascending.</dd> 
<dt>3</dt> 
<dd><b>Last posting date (descending)</b>, sort threads by date of last posting descending.</dd> 
<dt>4</dt> 
<dd><b>Last posting date (ascending)</b>, sort threads by date of last posting ascending.</dd>
</dl> <dl> 
<dt><b>spamtrap_warning_addresses</b></dt> 
<dd>Set this option to a list of comma-separated strings to be warned if you are replying to an article by mail where the e-mail address contains one of these strings. The matching is case-insensitive. Example: <p><i>spam,delete,remove</i></p> </dd> 
<dt><b>stars_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markstar</b> or <b>mono_markstar</b>. If <b>stars_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>strip_blanks</b></dt> 
<dd>Strips the blanks from the end of each line therefore speeding up the display when reading on a slow terminal or via modem. Default is ON.</dd> 
<dt><b>strip_bogus</b></dt> 
<dd>Bogus groups are groups that are present in your <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file that no longer exist on the news server. There are 3 options. 0 means do nothing &amp; always keep bogus groups. 1 means bogus groups will be permanently removed. 2 means that bogus groups will appear on the Group Selection Menu, prefixed with a 'D'. This allows you to unsubscribe from them as and when you wish. Default is 0 (Always Keep).</dd> 
<dt><b>strip_newsrc</b></dt> 
<dd>If ON, then unsubscribed groups will be permanently removed from your <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file. Default is OFF.</dd> 
<dt><b>strip_re_regex</b></dt> 
<dd>A regular expression to find Subject prefixes like &quot;Re:&quot; to remove. If <b>strip_re_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>strip_was_regex</b></dt> 
<dd>A regular expression to find Subject suffixes like &quot;(was:&quot; to remove. If <b>strip_was_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>strokes_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markstroke</b> or <b>mono_markstroke</b>. If <b>strokes_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>tex2iso_conv</b></dt> 
<dd>Decode German style TeX umlaut codes to ISO If ON, show &quot;a as Umlaut-a, etc. Default is OFF. This behavior can also be toggled in the article viewer via <b>PageToggleTex2iso</b> ('<b>&quot;</b>').</dd> 
<dt><b>thread_articles</b></dt> 
<dd>Defines which threading method to use. The choices are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Don't thread</dd> 
<dt>1</dt> 
<dd>Thread on Subject only</dd> 
<dt>2</dt> 
<dd>Thread on References only</dd> 
<dt>3</dt> 
<dd>Thread on References then Subject (default)</dd> 
<dt>4</dt> 
<dd>Thread multipart articles on Subject</dd> 
<dt>5</dt> 
<dd>Thread on Percentage Match of the Subjects</dd>
</dl>
<p>It's also possible to set the threading type on a per group basis by setting the group attribute variable <b>thread_articles</b> to 0 – 5 in the file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/attributes</i>.</p><dl> 
<dt><b>thread_format</b></dt> 
<dd>The format string used for the Thread level. Default is &quot;%n %m  [%L]  %T  %F&quot;. The following substitutions are supported: <br/> <pre>%D	date
%F	from, name and/or address
%I	initials
%L	line count
%M	message-id
%S	score
%T	thread tree
%m	article marks
%n	current article number
%%	%</pre> </dd> 
<dt><b>thread_perc</b></dt> 
<dd>Defines how close the subjects must match while threading by Percentage Match for threads to be considered part of a single thread. This value is in the range 0 to 100. The default is 75.</dd> 
<dt><b>thread_catchup_on_exit</b></dt> 
<dd>If ON catchup group/thread when leaving with the left arrow key. Default is ON.</dd> 
<dt><b>thread_score</b></dt> 
<dd>How the total score of a thread is computed. Default is 0, the maximum score in this thread.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Max</b>, the maximum score in this thread.</dd> 
<dt>1</dt> 
<dd><b>Sum</b>, the sum of all scores in this thread.</dd> 
<dt>2</dt> 
<dd><b>Average</b>, the average score in this thread.</dd>
</dl> <dl> 
<dt><b>tls_ca_cert_file</b></dt> 
<dd>The name of file containing all trusted CA certificates used for NNTPS (<b>RFC 8143</b>) connections. If left empty the system default will be used.</dd> 
<dt><b>translit</b></dt> 
<dd>If ON append //TRANSLIT to the first argument of <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) to enable transliteration. This means that when a character cannot be represented in the target character set, it can be approximated through one or several similarly looking characters. On systems where this extension doesn't exist, this option is disabled. Default is OFF.</dd> 
<dt><b>trim_article_body</b></dt> 
<dd>Allows you to select how <b>tin</b>(1) treats blank lines in article bodies. Default is 0. This option does not affect lines within verbatim blocks and is applied before <b>hideline_regex</b>.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Don't trim article body</b>, do nothing.</dd> 
<dt>1</dt> 
<dd><b>Skip leading blank lines</b>.</dd> 
<dt>2</dt> 
<dd><b>Skip trailing blank lines</b>.</dd> 
<dt>3</dt> 
<dd><b>Skip leading and trailing blank l.</b>, skip leading and trailing blank lines.</dd> 
<dt>4</dt> 
<dd><b>Compact multiple between text</b>, replace multiple blank lines between text blocks with one blank line.</dd> 
<dt>5</dt> 
<dd><b>Compact multiple and skip leading</b>, 4 + 1</dd> 
<dt>6</dt> 
<dd><b>Compact multiple and skip trailing</b>, 4 + 2</dd> 
<dt>7</dt> 
<dd><b>Compact mltpl., skip lead. &amp; trai.</b>, 4 + 3</dd>
</dl> <dl> 
<dt><b>suppress_soft_hyphens</b></dt> 
<dd>If ON remove soft hyphens (U+00AD) from non verbatim blocks when displaying articles. Default is OFF.</dd> 
<dt><b>underscores_regex</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markdash</b> or <b>mono_markdash</b>. If <b>underscores_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>unlink_article</b></dt> 
<dd>If ON remove <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.article</i> after posting. Default is ON.</dd> 
<dt><b>url_handler</b></dt> 
<dd>The program that will be run when launching URLs in the article viewer using <b>PageViewUrl</b> ('<b>U</b>'). The actual URL will be appended. Default is <b>url_handler.pl</b>.</dd> 
<dt><b>url_highlight</b></dt> 
<dd>Enable highlighting URLs in message body. Default is ON.</dd> 
<dt><b>use_color</b></dt> 
<dd>If enabled <b>tin</b>(1) uses ANSI-colors. Default is OFF.</dd> 
<dt><b>use_keypad</b></dt> 
<dd>Use scroll keys on keypad. Default is OFF.</dd> 
<dt><b>use_mouse</b></dt> 
<dd>Allows the mouse button support in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) to be enabled/disabled. Default is OFF.</dd> 
<dt><b>use_slrnface</b></dt> 
<dd>If enabled <b>slrnface</b>(1) will be used to interpret the ''X-Face:'' header. For this option to have any effect, <b>tin</b>(1) must be running in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) and <b>slrnface</b>(1) must be in your $<b>PATH</b>. Default is OFF.</dd> 
<dt><b>utf8_graphics</b></dt> 
<dd>Use UTF-8 characters for indicator ('→'), thread/attachment tree and ellipsis ('...'). Default is 0.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Don't use UTF-8 characters</b>.</dd> 
<dt>1</dt> 
<dd><b>for ellipsis</b>. Use UTF-8 characters for ellipsis.</dd> 
<dt>2</dt> 
<dd><b>for indicator and tree</b>. Use UTF-8 characters for indicator and thread/attachment tree.</dd> 
<dt>3</dt> 
<dd><b>for ..., indicator and tree</b>. Use UTF-8 characters for ellipsis, indicator and thread/attachment tree.</dd>
</dl> <dl> 
<dt><b>verbatim_begin_regex</b></dt> 
<dd>A regular expression that <b>tin</b>(1) will use to find the begin of a verbatim block. Default is #v+</dd> 
<dt><b>verbatim_end_regex</b></dt> 
<dd>A regular expression that <b>tin</b>(1) will use to find the end of a verbatim block. Default is #v-</dd> 
<dt><b>verbatim_handling</b></dt> 
<dd>Allows you to select how <b>tin</b>(1) treats verbatim blocks in article bodies. Default is 1.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Don't detect verbatim blocks</b>. Do nothing.</dd> 
<dt>1</dt> 
<dd><b>Detect and show verbatim blocks</b>. Detect and show verbatim blocks, including begin and end marks.</dd> 
<dt>2</dt> 
<dd><b>Detect, hide begin and end marks</b>. Detect and show verbatim blocks, hide begin and end marks.</dd> 
<dt>3</dt> 
<dd><b>Don't show verbatim blocks</b>. Detect verbatim blocks and hide them completely.</dd>
</dl> <dl> 
<dt><b>wildcard</b></dt> 
<dd>Allows you to select how <b>tin</b>(1) matches strings. The default is 0 and uses the <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3) notation, which is how this has traditionally been handled. Setting this to 1 allows you to use <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) compatible regular expressions <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) or <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3). (see also <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1) and <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3) or <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3)). You will probably want to update your filter file if you use this regularly. NB: Newsgroup names will always be matched using the <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3) notation.</dd> 
<dt><b>word_h_display_marks</b></dt> 
<dd>Should the leading and ending stars, slashes, strokes and dashes also be displayed, even when they are highlighting marks?</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>no</b></dd> 
<dt>1</dt> 
<dd>yes, <b>display mark</b></dd> 
<dt>2</dt> 
<dd>print a <b>space</b> instead</dd>
</dl> <dl> 
<dt><b>word_highlight</b></dt> 
<dd>Enable word highlighting. See <b>word_h_display_marks</b> for the options available. If <b>use_color</b> is enabled the colors specified in <b>col_markdash</b>, <b>col_markslash</b>, <b>col_markstar</b> and <b>col_markstroke</b> are used for word highlighting else the character attributes specified in <b>mono_markdash</b>, <b>mono_markslash</b>, <b>mono_markstar</b> and <b>mono_markstroke</b> are used. Default is ON.</dd> 
<dt><b>wrap_column</b></dt> 
<dd>Sets the column at which a displayed article body should be wrapped. If this value is equal to 0, it defaults to the current screen width. If this value is greater than your current screen width and <b>dont_break_words</b> is unset the part off-screen is not displayed. Thus setting this option to a large value can be used to disable wrapping. If this value is negative the wrap margin is the current screen width plus the given value (as long as the result is still positive, otherwise it will fall back to the current screen width). Default is 0, wrapping at the current screen width.</dd> 
<dt><b>wrap_on_next_unread</b></dt> 
<dd>If enabled a search for the next unread article will wrap around all articles to find also previous unread articles. If disabled the search stops at the end of the thread list. Default is ON.</dd> 
<dt><b>xpost_quote_format</b></dt> 
<dd>Format is the same as for <b>news_quote_format</b>, this is used when answering to a crossposting to several groups with no ''Followup-To:'' set.</dd>
</dl> <p><i>/etc/tin/tin.defaults</i></p>

<p>Yet another global configuration file with &quot;<i>variable</i>=<i>value</i>&quot; pairs. This one is for the more general options which usually can't be controlled via <i>${TIN_LIBDIR:-NEWSLIBDIR}/tinrc</i> and/or <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i> like resetting (to override the built-in default) the <i>newslibdir</i>.</p><dl> 
<dt><b>domainname</b></dt> 
<dd>Sets a global domain name used in From lines</dd> 
<dt><b>organization</b></dt> 
<dd>Defines the name of your organization. $<b>ORGANIZATION</b> overrides any specified value.</dd> 
<dt><b>newslibdir</b></dt> 
<dd>Defines the default place for some configuration files, common values are <i>/usr/lib/news</i>, <i>/var/lib/news</i>, <i>/usr/local/lib/news</i> or <i>/news/db</i>. $<b>TIN_LIBDIR</b> overrides any specified value.</dd> 
<dt><b>bugaddress</b></dt> 
<dd>Defines the email address to which users can send bug reports using a built-in function. The default points to a developers mailing list located at tin.org. You might want to change this address to one of your local administration if you want to deal with your lusers problems on your own.</dd> 
<dt><b>inewsdir</b></dt> 
<dd>Defines the directory containing the <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1) executable.</dd> 
<dt><b>mm_charset</b></dt> 
<dd>Default charset to be used in MIME's ''Content-Type:'' header. $<b>MM_CHARSET</b> overrides any specified value.</dd> 
<dt><b>post_mime_encoding</b></dt> 
<dd>Default encoding scheme used in MIME articles. 8bit might be the best value.</dd> 
<dt><b>mail_mime_encoding</b></dt> 
<dd>Default encoding scheme used in MIME letters. quoted-printable is a good choice here.</dd> 
<dt><b>disable_gnksa_domain_check</b></dt> 
<dd>Allow unregistered top level domains. As the list of valid TLDs is no longer actively maintained the default was changed to ON starting with <b>tin</b>(1) version 2.1.5</dd> 
<dt><b>disable_sender</b></dt> 
<dd>Don't generate a ''Sender:'' header. This has an effect only if <b>inews_prog</b> is set to --internal.</dd> 
<dt><b>spooldir</b></dt> 
<dd>Base of your newsspool (Bnews, Cnews and INN traditional spool style), common values are <i>/var/spool/news</i>, <i>/usr/spool/news</i>, <i>/news/spool</i>. $<b>TIN_SPOOLDIR</b> overrides any specified value.</dd> 
<dt><b>overviewdir</b></dt> 
<dd>Base of your NOV database <b>newsoverview</b>(5) (tradspool style; might be the same dir as <i>spooldir</i>), common values are <i>/var/spool/overview</i>, <i>/usr/spool/overview</i>, <i>/news/overview</i>. $<b>TIN_NOVROOTDIR</b> overrides any specified value.</dd> 
<dt><b>overviewfile</b></dt> 
<dd>Name of a single overview file, common values are <i>.overview</i> or <i>over.view</i>. $<b>TIN_NOVFILENAME</b> overrides any specified value.</dd> 
<dt><b>overviewfmtfile</b></dt> 
<dd>Full pathname of your newssystem's overview.fmt file; usually the file resides in <i>newslibdir</i> and is named <i>overview.fmt</i>, so you only have to change this setting if your configuration differs.</dd> 
<dt><b>activefile</b></dt> 
<dd>Full pathname of your newssystem's active file; usually the file resides in <i>newslibdir</i> and is named <i>active</i>, so you only have to change this setting if your configuration differs. $<b>TIN_ACTIVEFILE</b> overrides any specified value.</dd> 
<dt><b>activetimesfile</b></dt> 
<dd>Full pathname of your newssystem's active.times file; usually the file resides in <i>newslibdir</i> and is named <i>active.times</i>, so you only have to change this setting if your configuration differs.</dd> 
<dt><b>newsgroupsfile</b></dt> 
<dd>Full pathname of your newssystem's newsgroups file; usually the file resides in <i>newslibdir</i> and is named <i>newsgroups</i>, so you only have to change this setting if your configuration differs.</dd> 
<dt><b>subscriptionsfile</b></dt> 
<dd>Full pathname of your newssystem's subscriptions file; usually the file resides in <i>newslibdir</i> and is named <i>subscriptions</i>, so you only have to change this setting if your configuration differs.</dd>
</dl> <p><i>/usr/local/share/locale/$LC_MESSAGES/LC_MESSAGES/tin.mo</i></p>

<p>translation into language specified in $<b>LC_ALL</b>, $<b>LC_MESSAGES</b> or $<b>LANG</b></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i></p>

<p>This file lists the newsgroups that the local site receives. Each newsgroup should be listed only once. Each line specifies one group; within each newsgroup, articles are assigned unique names, which are monotonically increasing numbers.</p><p>If an article is posted to newsgroups not mentioned in this file, those newsgroups are ignored. If no valid newsgroups are specified, the article is rejected.</p>
<p>Each line consists of four space-separated fields &quot;<i>name</i> <i>highmark</i> <i>lowmark</i> <i>flags</i>&quot;.</p>
<dl> 
<dt><b>name</b></dt> 
<dd>is the name of the newsgroup</dd> 
<dt><b>highmark</b></dt> 
<dd>is the highest article number that has been used in that newsgroup</dd> 
<dt><b>lowmark</b></dt> 
<dd>is the lowest article number in the group; this number is not guaranteed to be accurate, and should only be taken to be a hint. Note that because of article cancellations, there may be gaps in the numbering sequence. If the lowest article number is greater than the highest article number, then there are no articles in the newsgroup.</dd> 
<dt><b>flags</b></dt> 
<dd>can be one of those</dd>
</dl> <dl> 
<dt><b>y</b></dt> 
<dd>local postings are allowed</dd> 
<dt><b>n</b></dt> 
<dd>no local postings are allowed, only remote ones</dd> 
<dt><b>m</b></dt> 
<dd>the group is moderated and all postings must be approved</dd> 
<dt><b>j</b></dt> 
<dd>articles in this group are not kept, but only passed on</dd> 
<dt><b>x</b></dt> 
<dd>articles cannot be posted to this newsgroup</dd> 
<dt><b>=foo.bar</b></dt> 
<dd>articles are locally filed into the ''foo.bar'' group</dd>
</dl> <p><b>tin</b>(1) only tries to read the file if you read directly from the local spool, if you read news via NNTP, <b>tin</b>(1) uses the LIST (<b>RFC 3977</b>) or LIST COUNTS (<b>RFC 6048</b>) command instead.</p> <p><i>${TIN_LIBDIR:-NEWSLIBDIR}/active.times</i></p>

<p>This file provides a chronological record of when newsgroups are created. It is normally updated by the local news server (e.g., <b><a href="/docs/linux/man/8-innd/">innd</a></b>(8)) whenever a new group is created. Each line consist of three space-separated fields &quot;<i>name</i> <i>time</i> <i>creator</i>&quot;.</p><dl> 
<dt><b>name</b></dt> 
<dd>is the name of the newsgroup</dd> 
<dt><b>time</b></dt> 
<dd>is the time when the group was created, expressed as the number of seconds since the Epoch.</dd> 
<dt><b>creator</b></dt> 
<dd>is the electronic mail address of the person who created the group.</dd>
</dl>
<p><b>tin</b>(1) only tries to read the file if you read directly from the local spool, if you read news via NNTP, <b>tin</b>(1) uses the NEWGROUPS (<b>RFC 3977</b>) command instead.</p> <p><i>${TIN_LIBDIR:-NEWSLIBDIR}/newsgroups</i></p>

<p>This file provides short descriptions of each newsgroup. It is normally updated by the local news server (e.g., <b><a href="/docs/linux/man/8-innd/">innd</a></b>(8)) whenever a new group is created. Each line consist of two tab-separated fields &quot;<i>group.name</i>	<i>one-line description</i>&quot;.</p><dl> 
<dt><b>group.name</b></dt> 
<dd>is the name of the newsgroup</dd> 
<dt><b>one-line description</b></dt> 
<dd>is a short single-line description of the group</dd>
</dl>
<p><b>tin</b>(1) only tries to read the file if you read directly from the local spool, if you read news via NNTP, <b>tin</b>(1) uses the LIST NEWSGROUPS (<b>RFC 3977</b>) command instead.</p> <p><i>${TIN_LIBDIR:-NEWSLIBDIR}/organization</i></p>

<p>This file might hold a default organization to be used in the ''Organization:'' header. $<b>ORGANIZATION</b> has a higher priority if set.</p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/overview.fmt</i></p>

<p>This file specifies the organization of the news overview database (see also <b>newsoverview</b>(5)). The order of lines in this file is important; it determines the order in which the fields will appear in the database. See also <b>overview.fmt</b>(5). <b>tin</b>(1) only tries to read the file if you read directly from the local spool, if you read news via NNTP, <b>tin</b>(1) uses the LIST OVERVIEW.FMT (<b>RFC 3977</b>) command instead.</p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/subscriptions</i></p>

<p>This file contains a list of newsgroups — one per line — which the client should subscribe to when the user has no ${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc for the news server. <b>tin</b>(1) only tries to read the file if you read directly from the local spool, if you read news via NNTP, <b>tin</b>(1) uses the LIST SUBSCRIPTIONS (<b>RFC 6048</b>) command instead.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-inews/">inews</a></b>(1), <b>ispell</b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b>metamail</b>(1), <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1), <b>pgp</b>(1), <b>rn</b>(1), <b><a href="/docs/linux/man/1-shar/">shar</a></b>(1), <b>slrnface</b>(1), <b>tin</b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x), <b><a href="/docs/linux/man/3-heapsort/">heapsort</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3), <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3), <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3), <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/3-system/">system</a></b>(3), <b><a href="/docs/linux/man/5-active/">active</a></b>(5), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5), <b>newsoverview</b>(5), <b>overview.fmt</b>(5), <b><a href="/docs/linux/man/8-innd/">innd</a></b>(8), <b>RFC 1524</b>, <b>RFC 1952</b>, <b>RFC 2045</b>, <b>RFC 2046</b>, <b>RFC 2047</b>, <b>RFC 2231</b>, <b>RFC 2980</b>, <b>RFC 3977</b>, <b>RFC 4155</b>, <b>RFC 4643</b>, <b>RFC 5198</b>, <b>RFC 5322</b>, <b>RFC 5536</b>, <b>RFC 5537</b>, <b>RFC 6048</b>, <b>RFC 6838</b>, <b>RFC 8143</b>, <b>RFC 8315</b></p>
