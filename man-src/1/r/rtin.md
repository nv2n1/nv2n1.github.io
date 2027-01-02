---
title: "rtin(1)"
name: "rtin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtin/"
description: "tin, rtin – Usenet newsreader"
---

<p>tin, rtin – Usenet newsreader</p> <h2>SYNOPSIS</h2>
<pre><code>tin [[-h|-H|-V] | [[-a] [-dlnq|-Q] [-ACkrTzxX]] [[-R|-S] -s News_dir] [-cuvZ] [-4|-6] [-o|-w|-N|-M address] [-D debug_level] [-F filter_file] [-G article_limit] [-f newsrc_file] [-g server[:port]] [-i proto_article] [-J tinrc_file] [-L Message-ID] [-m Mail_dir] [-p port] [-t timeout] [-I index_dir] [newsgroup[,...]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>tin</b> is a full-screen easy to use Usenet newsreader. It can read news locally (e.g., <i>/var/spool/news</i>) or remotely (<b>rtin</b> or <b>tin -r</b> option) via an NNTP (Network News Transport Protocol, <b>RFC 3977</b>) or NNTPS (<b>RFC 8143</b>) server. It will automatically utilize NOV <b>newsoverview</b>(5) style index files if available locally or via the NNTP [X]OVER command (<b>RFC 2980</b>, <b>RFC 3977</b>).</p>
<p><b>tin</b> has four separate levels of operation: Selection level, Group level, Thread level and Article level. Use the <b>Help</b> ('<b>h</b>') command to view a list of the commands available at a particular level.</p>
<p>On startup <b>tin</b> will show a list of the newsgroups found in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i>. An arrow '→' or highlighted bar will point to the first newsgroup. Move to a group by using the terminal arrow keys (terminal dependent) or <b>Down</b> ('<b>j</b>') and <b>Up</b> ('<b>k</b>'). Use PgUp/PgDn (terminal dependent) or <b>PageUp</b> ('<b>^U</b>') (CTRL-U) and <b>PageDown</b> ('<b>^D</b>') (CTRL-D) to page up/down. Enter a newsgroup by pressing '<b>&lt;CR&gt;</b>'.</p>
<p>The <b>GroupNextUnreadArtOrGrp</b> ('<b>&lt;TAB&gt;</b>') key enters the next newsgroup with unread articles.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution. No unread news available in batch mode.</dd> 
<dt><b>1</b></dt> 
<dd>Usage, syntax, configuration file or network error.</dd> 
<dt><b>2</b></dt> 
<dd>Unread news available (batch mode (''<b>-Z</b>'') only).</dd> 
<dt><b>3</b></dt> 
<dd>NNTP error.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Force connecting via IPv4 to the remote NNTP server. Only available when built with IPv6 support.</dd> 
<dt><b>-6</b></dt> 
<dd>Force connecting via IPv6 to the remote NNTP server. Only available when built with IPv6 support.</dd> 
<dt><b>-a</b></dt> 
<dd>Toggle ANSI color (default is off).</dd> 
<dt><b>-A</b></dt> 
<dd>Force authentication on initial connect. Only available when reading via NNTP. See also <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsauth</i> in <b>tin</b>(5).</dd> 
<dt><b>-c</b></dt> 
<dd>Create/update index files for every group in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> or file specified by the ''<b>-f</b>'' option and mark all articles as read.</dd> 
<dt><b>-C</b></dt> 
<dd>Use COMPRESS NNTP extension (<b>RFC 8054</b>) if available. See also <b>nntp_read_timeout_secs</b>, ''<b>-t</b>'' and the &quot;SECURITY&quot; and &quot;BUGS&quot; section.</dd> 
<dt><b>-d</b></dt> 
<dd>Don't load newsgroup descriptions and servers message of the day (interactive mode).</dd> 
<dt><b>-D</b><i> debug-level</i></dt> 
<dd>Enter debug-level, the levels can specified via number (should be avoided as it will be removed in the future) or name (case insensitive) as listed below. Use comma to give multiple levels, any combinations are allowed (e.g., ''<b>-D</b> <i>GNKSA,2,NNTP</i>''). If removal is requested it will be performed at startup and on normal termination (that is the files are only available while <b>tin</b> is running). <br/> <table> <tr> <td style="text-align: right;"><i>1</i></td> <td><i>NNTP</i></td> <td><i>NNTPS</i></td> </tr> <tr> <td style="text-align: right;"><i>2</i></td> <td><i>FILTER</i></td> <td><i>ARTS</i></td> </tr> <tr> <td style="text-align: right;"><i>4</i></td> <td><i>NEWSRC</i></td> <td><i>BITMAP</i></td> </tr> <tr> <td style="text-align: right;"><i>8</i></td> <td><i>THREADING</i></td> <td><i>REFS</i></td> </tr> <tr> <td style="text-align: right;"><i>16</i></td> <td><i>MEMORY</i></td> <td><i>MALLOC</i></td> </tr> <tr> <td style="text-align: right;"><i>32</i></td> <td><i>ATTRIBUTES</i></td> <td><i></i></td> </tr> <tr> <td style="text-align: right;"><i>64</i></td> <td><i>MISC</i></td> <td><i>GNKSA</i></td> <td><i>ACTIVE</i></td> </tr> <tr> <td style="text-align: right;"><i>127</i></td> <td><i>ALL</i></td> <td><i>EVERYTHING</i></td> </tr> <tr> <td style="text-align: right;"><i>128</i></td> <td><i>REMOVE</i></td> <td><i>DELETE</i></td> </tr> </table> <br/> For NNTP-level ''<b>-v</b>'' controls the verbosity of the output. Depending on the debug-level various files may be written to <i>$TMPDIR</i> and/or on screen output may be given. See also the &quot;SECURITY&quot; section!</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Use the specified file of subscribed to newsgroups in place of <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> or a file specified via <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i>.</dd> 
<dt><b>-F</b><i> file</i></dt> 
<dd>Use the specified filter file instead of <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.filter</i>.</dd> 
<dt><b>-g</b> <i>server</i>[:<i>port</i>]</dt> 
<dd>Use the server[:port] and newsrc specified in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i>. Only available when reading via NNTP. If you want to give a port with a plain IPv6 address, the address must be enclosed in square brackets.</dd> 
<dt><b>-G</b><i> article-limit</i></dt> 
<dd>Limit the number of articles/group to retrieve from the server. If <i>article-limit</i> is &gt; 0 not more than the last <i>article-limit</i> articles/group are fetched from the server. If <i>article-limit</i> is &lt; 0 <b>tin</b> will start fetching articles from your first unread minus absolute value of <i>article-limit</i>. Default is 0, which means no limit.</dd> 
<dt><b>-h</b></dt> 
<dd>Help listing all command-line options.</dd> 
<dt><b>-H</b></dt> 
<dd>Brief introduction to <b>tin</b> that is also shown the first time it is started.</dd> 
<dt><b>-i</b><i> proto_article</i></dt> 
<dd>Import (append) a proto article to the <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/postponed.articles</i> file. The proto article then can be posted via <b>Postponed</b> '(<b>O</b>', '<b>^O</b>') or ''<b>-w</b>'' or even '<b>-o</b>''. The proto article should not be MIME encoded and have at least the following headers: ''From:'', ''Subject:'' and ''Newsgroups:''. Be aware that if ''<b>-i</b>'' is used in conjunction with ''<b>-o</b>'' all pending postponed articles will be posted, not just the one given with ''<b>-i</b>''.</dd> 
<dt><b>-I</b><i> dir</i></dt> 
<dd>Directory in which to store newsgroup index files. Default is <i>${TIN_INDEX_NEWSDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.news</i>. This option has no effect if <b>tin</b> retrieves its index files via NNTP and <b>cache_overview_files</b> is turned off.</dd> 
<dt><b>-J</b><i> file</i></dt> 
<dd>Use the specified tinrc file instead of <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i>.</dd> 
<dt><b>-k</b></dt> 
<dd>Skip the certificate verification step for NNTPS connections and proceed without checking. This option implies ''<b>-T</b>''. See also the &quot;SECURITY&quot; section.</dd> 
<dt><b>-l</b></dt> 
<dd>Get number of articles per group from the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file. If reading via NNTP this is done with the LIST command (<b>RFC 3977</b>). This might result in incorrect article counts but is usually faster than the default which is to read the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file (either directly or via LIST) and then check the article count via NNTP GROUP command (<b>RFC 3977</b>) ''<b>-ln</b>''. If reading via NNTP and LIST COUNTS (<b>RFC 6048</b>) is available that is used instead as it gives more accurate article counts.</dd> 
<dt><b>-L</b></dt> 
<dd>Show the message with the given Message-ID if available. Only available when reading via NNTP.</dd> 
<dt><b>-m</b><i> dir</i></dt> 
<dd>Mailbox directory to use. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail</i>.</dd> 
<dt><b>-M</b><i> user</i></dt> 
<dd>Mail unread articles to specified user for later reading. For more information read section &quot;AUTOMATIC MAILING AND SAVING NEW NEWS&quot;.</dd> 
<dt><b>-n</b></dt> 
<dd>Only load groups from the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file that are subscribed to in the user's <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i>. This allows a noticeable speed up when connecting via a slow line, but <b>tin</b> may not be able to detect which groups are moderated. See also ''<b>-l</b>''.</dd> 
<dt><b>-N</b></dt> 
<dd>Mail unread articles to yourself for later reading. For more information read section &quot;AUTOMATIC MAILING AND SAVING NEW NEWS&quot;.</dd> 
<dt><b>-o</b></dt> 
<dd>Quick post all postponed articles and exit. In order for this to be really quick, it should be used with ''<b>-n</b>'' if possible.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>Port to use if reading via NNTP (default is 119 or 563 if NNTPS is enabled, see ''<b>-T</b>''). This also overrides the environment variables $<b>NNTPPORT</b> and $<b>NNTPSPORT</b> if set. Only available when reading via NNTP.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't check for new newsgroups and skip loading the servers message of the day.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quick start. Start <b>tin</b> as quickly as possible. Currently this is equivalent to ''<b>-dnq</b>''. See also the ''<b>-C</b>'' and ''<b>-G</b>'' command-line options.</dd> 
<dt><b>-r</b></dt> 
<dd>Read news remotely from the default NNTP server specified in the environment variable $<b>NNTPSERVER</b> or contained in the file <i>/etc/news/server</i>.</dd> 
<dt><b>-R</b></dt> 
<dd>Read news saved by the ''<b>-S</b>'' option.</dd> 
<dt><b>-s</b><i> dir</i></dt> 
<dd>Save/read articles to/in directory. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/News</i>.</dd> 
<dt><b>-S</b></dt> 
<dd>Save unread articles for later reading by the ''<b>-R</b>'' option. For more information read section &quot;AUTOMATIC MAILING AND SAVING NEW NEWS&quot;.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Override the <b>nntp_read_timeout_secs</b> setting. Default is 120 seconds, allowed maximum is 16383.</dd> 
<dt><b>-T</b></dt> 
<dd>Enable NNTPS (NNTP over TLS). This also overrides the environment variable $<b>NNTPSPORT</b> if set. Only available when reading via NNTP.</dd> 
<dt><b>-u</b></dt> 
<dd>Create/update index files for every group in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> or file specified by the ''<b>-f</b>'' option. This option is disabled if <b>tin</b> retrieves its index files via an NNTP server and <b>cache_overview_files</b> is turned off.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode for ''<b>-c</b>'', ''<b>-D</b>'', ''<b>-M</b>'', ''<b>-N</b>'', ''<b>-S</b>'', ''<b>-u</b>'', ''<b>-V</b>'' and ''<b>-Z</b>'' options. Can be used multiple times to increase verbosity.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and compilation options.</dd> 
<dt><b>-w</b></dt> 
<dd>Quick mode to post an article to a group and then exit. This option implies ''<b>-d</b>''. In order for this to be really quick, it should be used with ''<b>-n</b>'' if possible.</dd> 
<dt><b>-x</b></dt> 
<dd>No-posting mode. You cannot post articles if you use this option.</dd> 
<dt><b>-X</b></dt> 
<dd>No overwrite mode. <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> and files in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin</i> will not be overwritten but may be created if they don't exist. Should be used with ''<b>-x</b>'' if possible.</dd> 
<dt><b>-z</b></dt> 
<dd>Only start <b>tin</b> if there is any new/unread news. If there is news <b>tin</b> will position cursor at first group with unread news. Useful for putting in login file.</dd> 
<dt><b>-Z</b></dt> 
<dd>Check if there is any new/unread news and exit with appropriate status. If the ''<b>-v</b>'' option is specified the number of unread articles in each group is printed. An exit code 0 indicates no news, 1 that an error occurred and 2 that new/unread news exists. Useful for writing scripts.</dd>
</dl>
<p><b>tin</b> can also dynamically change its options by the <b>OptionMenu</b> ('<b>M</b>') command. Any changes are written to <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i>. For more information see section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; and <b>tin</b>(5).</p>
<p>A list of groups can be specified after the other command-line options. This can be useful if you wish to yank in or subscribe to a hand-picked subset of the active newsgroups. See the section &quot;NEWSGROUP LISTS &amp; WILDCARDS&quot; for the types of pattern that <b>tin</b> understands.</p>
<p>If you specify a single group-name, or a wildcard that matches a single group, then you will automatically enter that group. Otherwise the normal group selection screen will appear, but with all the matching groups present too, as though you had yanked just those groups in.</p>
<p>With the ''<b>-w</b>'' flag a given group-name is used as default group to post to. If more than one group or a wildcard is specified only the first group respectively the first group that matches is used.</p>
<p>Once you use <b>SelectYankActive</b> ('<b>y</b>') to yank in all active groups, or <b>SelectToggleReadDisplay</b> ('<b>r</b>') to toggle the read/unread status, then the command-line groups will be gone. You can use <b>SelectSyncWithActive</b> ('<b>Y</b>') to reread the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file and get them back.</p>
<p>NB: With the ''<b>-n</b>'' flag, if reading via NNTP it may happen that only unsubscribed groups in the <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file (or the newsrc-file given by the ''<b>-f</b>'' command-line switch or via <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i>) can be matched.</p>
<p>Command-line options have higher priority than attributes and tinrc options. Thus, command-line option takes precedence over configured values with the single exception that if a port is given for the newsserver in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i> it will override any port given on the command-line. The order of command-line options is not important. If they are mutual exclusive the one with the highest priority will be chosen and a warning may be given.</p> <h2>USAGE</h2> <h3>NEWS ADMINISTRATION</h3>
<p>Maintaining Netnews on large networks of machines can be a pretty time-consuming job as I discovered when I was given the job of maintaining our news system and news users.</p>
<p>A user starting <b>tin</b> for the first time can be automatically subscribed to a list of newsgroups that are deemed appropriate by the news administrator. The subscriptions file should be created in your news lib directory (i.e., <i>${TIN_LIBDIR:-NEWSLIBDIR}/subscriptions</i>) and should be world readable. If you read news via NNTP, then your news server must support the LIST SUBSCRIPTIONS command. It is part of the NNTP List Extensions (<b>RFC 6048</b>) and all modern servers should understand it.</p> <h3>SCREEN FORMAT</h3>
<p><b>tin</b> has four separate levels of operation: Selection level, Group level, Thread level and Article level.</p>
<p>At the Selection level the title displays (the name of the news server (with a &quot;[T]&quot;- or &quot;[k]&quot;-suffix if reading via NNTPS (insecurely)) and) the number of subscribed groups (containing new unread articles). The newsgroups are displayed in the middle of the screen usually with the number of unread articles displayed on the same line in front, but it can be customized via <b>select_format</b>.</p>

<pre>-&gt;M    1     2  comp.security.announce  Announcements from the CERT abou
  M    2     1  news.admin.announce     Announcements for news adminstra
       3    22  news.software.misc      News-related software other than
       4  1475  news.software.nntp      The Network News Transfer Protoc
  X    5   124  news.software.readers   Discussion of software used to r</pre>
<p>There may also be a character prefixing the line. An explanation follows:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>This group is unsubscribed. To see only your subscribed groups use the <b>SelectToggleReadDisplay</b> ('<b>r</b>') or <b>SelectYankActive</b> ('<b>y</b>') toggle keys.</dd> 
<dt><b>M</b></dt> 
<dd>This is a moderated group. Any posts you make will have to be approved by the group administrator before it will be made public. <b>tin</b> will ask for confirmation before you post to a moderated group.</dd> 
<dt><b>N</b></dt> 
<dd>This is a new newsgroup which has been created since you last used <b>tin</b>. New newsgroups are not subscribed to by default (However, see the $<b>AUTOSUBSCRIBE</b> / $<b>AUTOUNSUBSCRIBE</b> environment variables). Subscribe to it in the normal way if you wish the group to continue to appear in your Selection Menu. Simply ignore new newsgroups and they will be gone the next time you start <b>tin</b>. You will have to yank in all the groups to find them in a later session.</dd> 
<dt><b>D</b></dt> 
<dd>This group no longer exists. If you no longer wish to see this group then unsubscribe from it in the normal way. This flag will only appear if you have set <b>strip_bogus</b> to &quot;Mark with D on selection screen&quot; in the Options Menu.</dd> 
<dt><b>X</b></dt> 
<dd>You may no longer make posts to this group. Often a group will be superseded by a more appropriately named one.</dd> 
<dt><b>=</b></dt> 
<dd>This group has been renamed and you may no longer post to it. If you do, then you will receive an error from your news server telling you the correct group to post to.</dd>
</dl>
<p>At the Group level the title contains the name of the group, the number of conversation threads, the abbreviated threading method (<b>thread_articles</b>), the limit of articles to get (if set; <b>getart_limit</b>), the total number of (unread) articles (<b>art_marked_read</b> or <b>art_marked_unread</b>), the number of hot articles <b>art_marked_selected</b>, the number of read hot articles (if any; <b>art_marked_read_selected</b>), the number of recent articles (<b>art_marked_recent</b>) and the number of killed articles (<b>art_marked_killed</b>). I.e.:</p>

<pre>alt.sources (5B -50/23+ 0* 3o 0K)
</pre>
<p>The characters after the numbers depend on configuration and if the currently <b>show_only_unread_arts</b> is active or not. Some numbers could be missing if the specific option is not enabled. It might also contain an 'M', 'X' or '=' (see above; may not work with the ''<b>-n</b>'' command-line switch) if the group is moderated, set to no posting or postings to it get redirected.</p>
<p>If a thread has unread articles it is marked with <b>art_marked_unread</b> in front of the total number of articles in the thread. If there are recent articles within the thread it might be marked with <b>art_marked_recent</b> in front of the total number of articles in the thread — this is controlled by the <b>recent_time</b> option. If a thread has hot articles in it (see also section &quot;FILTERING ARTICLES&quot;) it's marked with <b>art_marked_selected</b> in front of the total number of articles in the thread. The display can be customized via <b>group_format</b>.</p>

<pre>de.admin.net-abuse.announce (11B 13+ 1* 1o 0K) M

-&gt;   1   +   3  108 bincancels in de.talk.sex        Christopher Lueg &lt;l
     2   +       69 EMP/ECP gecancelt. xynx. BI= 10  Henning Weede &lt;hwee
     3   o       93 EMP gecancelt. SouthBeach/Palms  Henning Weede &lt;hwee
     4   *      368 &lt;1997-11-12&gt; Fremdcancel-FAQ     Thomas Roessler &lt;ro</pre>
<p>At the Thread level the screen usually (depends on the threading method used) looks like this, but can be customized via <b>thread_format</b>:</p>

<pre>-&gt;   1      [   7]  What is this funny tree in the thre Robert F. Simmig
     2      [  12]  +-&gt;                                 Sephan Wagner &lt;s
     3      [ 230]  | `-&gt;Tin thread-level (was: What is Bob Johnson &lt;bob
     4      [  22]  `-&gt;tin threading menu               Brian Richardson</pre>
<p>At the Article level the page header has the following format:</p>

<pre>Sun, 28 Dec 1997 21:21:01   de.admin.news.groups       Thread   20 of 86
Lines 50   Re: EINSPRUCH zu RESULT:de.comm.mobil.ALL   Article  47 of 59
Urs Janssen &lt;urs@akk.org&gt;         at Arbeitskreis Kultur und Kommunikati
article-body</pre>
<p>The look of the Selection, Group and Thread level can be customized. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;.</p> <h3>COMMON MOVING KEYS</h3>
<p>This table shows the common keys used for moving around all levels within <b>tin</b>.</p> <pre>	ANSI/vt100	Other Terminals
Beg. of list/article	<b>Home</b>	<b>FirstPage</b> (<b>^</b>)
End of list/article	<b>End</b>	<b>LastPage</b> (<b>$</b>)
Page Up	<b>PgUp</b>	<b>PageUp</b> (<b>u</b>, <b>^U</b> or <b>^B</b>)
Page Down	<b>PgDn</b>	<b>PageDown</b> (<b>^D</b> or <b>^F</b> or <b>&lt;SPACE&gt;</b>)
Line Up	<b>Up arrow</b>	<b>Up</b> (<b>k</b> or <b>^P</b>)
Line Down	<b>Down arrow</b>	<b>Down</b> (<b>j</b> or <b>^N</b>)</pre> <h3>COMMON EDITING COMMANDS</h3>
<p>An <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) style editing package allows the easy editing of input strings. A history list allows the easy reuse of previously entered strings. In addition to the cursor keys, the following commands are available when editing a string:</p>
<dl> 
<dt><b>^A, ^E</b></dt> 
<dd>move to beginning or end of line, respectively.</dd> 
<dt><b>^F, ^B</b></dt> 
<dd>non-destructive move forward or back one location, respectively.</dd> 
<dt><b>^D</b></dt> 
<dd>delete the character currently under the cursor, or send EOF if no characters in the buffer.</dd> 
<dt><b>^H, &lt;DEL&gt;</b></dt> 
<dd>delete character left of the cursor.</dd> 
<dt><b>^K</b></dt> 
<dd>delete from cursor to end of line.</dd> 
<dt><b>^P, ^N</b></dt> 
<dd>move through history, previous and next, respectively.</dd> 
<dt><b>^L, ^R</b></dt> 
<dd>redraw the current line.</dd> 
<dt><b>&lt;CR&gt;</b></dt> 
<dd>places line on history list if non-blank, appends newline and returns to the caller.</dd> 
<dt><b>&lt;ESC&gt;</b></dt> 
<dd>aborts the present editing operation.</dd>
</dl> <h3>GLOBAL COMMANDS</h3>
<p>The following commands are available at all 4 menu levels and always have the same effect.</p>
<dl> 
<dt><b>ShellEscape '!'</b></dt> 
<dd>Shell escape. <b>ShellEscape</b> by itself will launch a shell, <b>ShellEscape</b> &lt;command&gt; will run an external &lt;command&gt;. This facility may have been disabled by the System Administrator.</dd> 
<dt><b>ToggleColor '&amp;'</b></dt> 
<dd>Toggle use of ANSI color.</dd> 
<dt><b>RedrawScr '^L'</b></dt> 
<dd>Redraw the current screen.</dd> 
<dt><b>ScrollUp '&lt;'</b></dt> 
<dd>Scroll screen up by one line.</dd> 
<dt><b>ScrollDown '&gt;'</b></dt> 
<dd>Scroll screen down by one line.</dd> 
<dt><b>Postponed 'O' '^O'</b></dt> 
<dd>Reload postponed article. If your system blocks the <b>Postponed</b> key you must quote it by pressing '<b>^V</b>' (CTRL-V) first. The postpone-menu offers the following actions: <b>PromptYes</b> ('<b>y</b>') = reload and spawn editor; <b>PostponeOverride</b> ('<b>Y</b>') = post article (without spawning editor); <b>PostponeAll</b> ('<b>A</b>') = post all postponed articles (without spawning editor); <b>PromptNo</b> ('<b>n</b>') = skip this article; <b>Quit</b> ('<b>q</b>') = quit postponed menu. Currently there is no 'simple' way to delete a postponed article from the postponed-file, you have to use the following command sequence instead: reload it with <b>Postponed</b>, enter editor with <b>PromptYes</b> ('<b>y</b>'), quit editor, discard posting with <b>Quit</b> ('<b>^O</b>''<b>y</b>''<b>q</b>'). See also ''<b>-o</b>'' command-line switch.</dd> 
<dt><b>Help 'h'</b></dt> 
<dd>Help screen of commands available on the current menu. You can use <b>SearchSubjF</b> ('<b>/</b>'), <b>SearchSubjB</b> ('<b>?</b>') and <b>SearchRepeat</b> ('<b>\</b>') to search on this screen. <b>Quit</b> ('<b>q</b>') returns to the menu.</dd> 
<dt><b>ToggleHelpDisplay 'H'</b></dt> 
<dd>Toggle the display of help mini menu at the bottom of the screen and posting etiquette after composing an article (<b>beginner_level</b>).</dd> 
<dt><b>DisplayPostHist 'W'</b></dt> 
<dd>List articles posted by user. The date posted, the newsgroup and the subject are listed. See the section &quot;POSTING HISTORY LISTING&quot; for more information.</dd> 
<dt><b>Version 'v'</b></dt> 
<dd>Print <b>tin</b> version information.</dd>
</dl> <h3>NEWSGROUP SELECTION COMMANDS</h3>
<dl> 
<dt><b>4</b></dt> 
<dd>Select group 4.</dd> 
<dt><b>MarkAncientArtRead '^E'</b></dt> 
<dd>Mark all articles in the current group older than a given time in days or a date string formatted according to <b>RFC 5322</b> as read.</dd> 
<dt><b>SelectResetNewsrc '^R'</b></dt> 
<dd>Reset <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file. This will destroy all records of which articles have been read, so use this carefully.</dd> 
<dt><b>SetRange '#'</b></dt> 
<dd>Choose a range of articles to be affected by the next command. See the section &quot;RANGES&quot; for more information.</dd> 
<dt><b>SelectSortActive '.'</b></dt> 
<dd>Sort the list of newsgroups.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>Search for a group by name and description (if displayed).</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>Backward search through the group names and descriptions.</dd> 
<dt><b>SelectReadGrp '^J' '&lt;CR&gt;'</b></dt> 
<dd>Read current group.</dd> 
<dt><b>SelectEnterNextUnreadGrp '&lt;TAB&gt;' 'n'</b></dt> 
<dd>Enter next group with unread news. Will wrap around to the beginning of the group selection list looking for unread groups.</dd> 
<dt><b>Catchup 'c'</b></dt> 
<dd>Make current group as all read [after confirmation] and move to the next group in the group selection list.</dd> 
<dt><b>CatchupNextUnread 'C'</b></dt> 
<dd>Mark current group as all read [after confirmation] and enter the next unread group in the group selection list.</dd> 
<dt><b>SelectToggleDescriptions 'd'</b></dt> 
<dd>Toggle display to show just the group name or the group name and the group descriptions.</dd> 
<dt><b>EditFilter 'E'</b></dt> 
<dd>Edit the filter file and reload it afterward.</dd> 
<dt><b>SelectGoto 'g'</b></dt> 
<dd>Choose a new group by name. This command can be used to access any group, even those not currently yanked in.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Toggle the display of the description of the current newsgroup in the last line. This will not be available if <b>tin</b> was started with the ''<b>-d</b>'' option.</dd> 
<dt><b>ToggleInverseVideo 'I'</b></dt> 
<dd>Toggle inverse video.</dd> 
<dt><b>ConnectionInfo 'J'</b></dt> 
<dd>Show details about current connection.</dd> 
<dt><b>LookupMessage 'L'</b></dt> 
<dd>Look up article by ''Message-ID:''. If none of the groups listed in the ''Newsgroups:''-header of the referenced article is available, just the contents of the ''Newsgroups:''-header will be displayed in the last line. At this level this command only works if reading via NNTP and the server supports [X]HDR (<b>RFC 2980</b>, <b>RFC 3977</b>) or XPAT (<b>RFC 2980</b>).</dd> 
<dt><b>SelectMoveGrp 'm'</b></dt> 
<dd>Move the current group within the group selection list. By entering '1' the group will become the first displayed group in the list, by entering '8' the eighth group in the list etc. By entering '$' the group will be the last group displayed.</dd> 
<dt><b>OptionMenu 'M'</b></dt> 
<dd>User configurable options menu (for more information see section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot;).</dd> 
<dt><b>SelectNextUnreadGrp 'N'</b></dt> 
<dd>Positions the cursor on the next group with unread articles in it.</dd> 
<dt><b>Quit 'q'</b></dt> 
<dd>Quit <b>tin</b> — ask the user to confirm if <b>confirm_choice</b> is set accordingly.</dd> 
<dt><b>QuitTin 'Q'</b></dt> 
<dd>Quit <b>tin</b> — don't ask the user to confirm.</dd> 
<dt><b>SelectToggleReadDisplay 'r'</b></dt> 
<dd>Toggle display of all subscribed to groups and just those groups containing unread articles. Command has no effect if groups were specified on the command-line when <b>tin</b> was started.</dd> 
<dt><b>BugReport 'R'</b></dt> 
<dd>Mail a bug report or comment to &lt;tin-bugs@tin.org&gt;. This is the best way of getting bugs fixed and features added/changed.</dd> 
<dt><b>SelectSubscribe 's'</b></dt> 
<dd>Subscribe to current group.</dd> 
<dt><b>SelectSubscribePat 'S'</b></dt> 
<dd>Subscribe to groups matching user specified pattern. See the section &quot;NEWSGROUP LISTS &amp; WILDCARDS&quot; for the types of pattern that <b>tin</b> understands.</dd> 
<dt><b>SelectUnsubscribe 'u'</b></dt> 
<dd>Unsubscribe to current group. This can be used to remove bogus groups. See <b>strip_bogus</b> in the &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; section.</dd> 
<dt><b>SelectUnsubscribePat 'U'</b></dt> 
<dd>Unsubscribe to groups matching user specified pattern. See the section &quot;NEWSGROUP LISTS &amp; WILDCARDS&quot; for the types of pattern that <b>tin</b> understands.</dd> 
<dt><b>Post 'w'</b></dt> 
<dd>Post an article to current group. If posting fails for some reason, you'll get the chance to <b>PostEdit</b> ('<b>e</b>') the article again, <b>PostPostpone</b> ('<b>o</b>') it for later processing (see also ''<b>-o</b>'' command-line switch) or discard it via <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>SelectQuitNoWrite 'X'</b></dt> 
<dd>Quit <b>tin</b> without saving any changes to the configuration.</dd> 
<dt><b>SelectYankActive 'y'</b></dt> 
<dd>Yanks in all groups. Toggles the displayed groups between all the groups in the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file and just those that are subscribed to in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i>.</dd> 
<dt><b>SelectSyncWithActive 'Y'</b></dt> 
<dd>Reread the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file to see if any new news has arrived since starting <b>tin</b>.</dd> 
<dt><b>SelectMarkGrpUnread 'z' 'Z'</b></dt> 
<dd>Mark all articles in the current group as unread.</dd>
</dl> <h3>GROUP INDEX COMMANDS</h3>
<p>All searches in this level are limited to unread articles if in <b>show_only_unread_arts</b> mode. <b>GroupToggleReadUnread</b> ('<b>r</b>') can be use toggle the setting right before/after the search.</p>
<dl> 
<dt><b>4</b></dt> 
<dd>Select article 4.</dd> 
<dt><b>MenuFilterSelect '^A'</b></dt> 
<dd>Auto select article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>MarkAncientArtRead '^E'</b></dt> 
<dd>Mark all articles in the current group older than a given time in days or a date string formatted according to <b>RFC 5322</b> as read.</dd> 
<dt><b>MenuFilterKill '^K'</b></dt> 
<dd>Kill article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>MarkFeedRead '^X'</b></dt> 
<dd>Mark current article, thread, range, auto-selected (hot) articles, articles matching pattern or tagged articles as read. A prompt asks which type should be marked.</dd> 
<dt><b>MarkFeedUnread '^W'</b></dt> 
<dd>Mark current article, thread, range, auto-selected (hot) articles, articles matching pattern or tagged articles as unread. A prompt asks which type should be marked.</dd> 
<dt><b>SetRange '#'</b></dt> 
<dd>Choose a range of articles to be affected by the next command. See the section &quot;RANGES&quot; for more information.</dd> 
<dt><b>LastViewed '-'</b></dt> 
<dd>Re-enter the last message that was viewed.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>Search forward for specified subject.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>Search backward for specified subject.</dd> 
<dt><b>GroupSelThd '*'</b></dt> 
<dd>Select current thread for later processing.</dd> 
<dt><b>GroupDoAutoSel '+'</b></dt> 
<dd>Selects all threads in current group. It is a shortcut for calling <b>GroupSelPattern</b> with a pattern of ''*''.</dd> 
<dt><b>GroupToggleThdSel '.'</b></dt> 
<dd>Toggle selection of current thread. If at least one unread article, (but not every unread article) in the current thread is selected, then all unread articles become selected.</dd> 
<dt><b>GroupSelThdIfUnreadSelected ';'</b></dt> 
<dd>For each thread in current group, if it at least one unread article is selected, all unread articles become selected. This is useful for auto-selection on author where reader wants to see entire thread.</dd> 
<dt><b>GroupSelPattern '='</b></dt> 
<dd>Prompts for a pattern with which to match on. All threads whose subjects match the pattern will be marked selected. A pattern of ''*'' will match all subjects. Entering just '<b>&lt;CR&gt;</b>' will reuse the last pattern that was entered.</dd> 
<dt><b>GroupReverseSel '@'</b></dt> 
<dd>Reverse all selections on all articles.</dd> 
<dt><b>GroupUndoSel '~'</b></dt> 
<dd>Undo all selections on all articles. It clears the toggle effect of <b>GroupMarkUnselArtRead</b> ('<b>X</b>') command. Thus after first doing a <b>GroupMarkUnselArtRead</b>, one can then do <b>GroupUndoSel</b> to reset articles. Thus, one can iteratively whittle down uninteresting threads.</dd> 
<dt><b>Pipe '|'</b></dt> 
<dd>Pipe current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles into command. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>QuickFilterSelect '['</b></dt> 
<dd>Auto select article(s) with a single key [after confirmation]. The defaults used for selection are based upon the following four tinrc config variables: <b>default_filter_select_case</b>, <b>default_filter_select_expire</b>, <b>default_filter_select_global</b> and <b>default_filter_select_header</b>. Read the section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; for a full explanation of these variables and &quot;FILTERING ARTICLES&quot; for more information on filtering.</dd> 
<dt><b>QuickFilterKill ']'</b></dt> 
<dd>Kill article(s) with a single key [after confirmation]. The defaults used for killing are based upon the following four tinrc config variables: <b>default_filter_kill_case</b>, <b>default_filter_kill_expire</b>, <b>default_filter_kill_global</b> and <b>default_filter_kill_header</b>. Read the section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; for a full explanation of these variables and &quot;FILTERING ARTICLES&quot; for more information on filtering.</dd> 
<dt><b>GroupReadBasenote '^J' '&lt;CR&gt;'</b></dt> 
<dd>Read current article.</dd> 
<dt><b>GroupNextUnreadArtOrGrp '&lt;TAB&gt;'</b></dt> 
<dd>View next unread article or group.</dd> 
<dt><b>SearchAuthF 'a'</b></dt> 
<dd>Author forward search. This searches for articles with a specific ''From:'' line.</dd> 
<dt><b>SearchAuthB 'A'</b></dt> 
<dd>Author backward search. Otherwise, see <b>SearchAuthF</b> ('<b>a</b>') above.</dd> 
<dt><b>SearchBody 'B'</b></dt> 
<dd>Search the body of all articles in group (can be slow). You can abort the search using <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>Catchup 'c'</b></dt> 
<dd>Mark all articles as read [after confirmation] then return to the group selection list. Move cursor to next group.</dd> 
<dt><b>CatchupNextUnread 'C'</b></dt> 
<dd>Mark all articles as read [after confirmation] and enter the next group with unread news.</dd> 
<dt><b>GroupToggleSubjDisplay 'd'</b></dt> 
<dd>Cycle the display of the author through all the possible options for the tinrc variable <b>show_author</b>.</dd> 
<dt><b>GroupCancel 'D'</b></dt> 
<dd>Cancel (delete) or supersede (overwrite) the current article. It must have been posted by the same user. The cancel message can be seen in the newsgroup 'control' or 'control.cancel'.</dd> 
<dt><b>EditFilter 'E'</b></dt> 
<dd>Edit the filter file and reload it afterward.</dd> 
<dt><b>GroupGoto 'g'</b></dt> 
<dd>Choose a new group by name. This command can be used to access any group, even those not currently yanked in.</dd> 
<dt><b>GroupToggleGetartLimit 'G'</b></dt> 
<dd>Toggle article/group limit.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Display the subject of the first article in the current thread in the last line.</dd> 
<dt><b>ToggleInverseVideo 'I'</b></dt> 
<dd>Toggle inverse video.</dd> 
<dt><b>ConnectionInfo 'J'</b></dt> 
<dd>Show details about current connection.</dd> 
<dt><b>GroupMarkThdRead 'K'</b></dt> 
<dd>Mark article/thread as read and move onto the next unread article/thread. If a range of articles/threads is set, the range will be marked as read instead of the current article/thread. When tagged articles/threads are present, a prompt asks how to proceed.</dd> 
<dt><b>GroupListThd 'l'</b></dt> 
<dd>Open the thread under the current cursor position.</dd> 
<dt><b>LookupMessage 'L'</b></dt> 
<dd>Look up article by ''Message-ID:''. If not reading via NNTP or the server neither supports [X]HDR (<b>RFC 2980</b>, <b>RFC 3977</b>) nor XPAT (<b>RFC 2980</b>), only the IDs in the current group are searched.</dd> 
<dt><b>GroupMail 'm'</b></dt> 
<dd>Mail current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to someone. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>OptionMenu 'M'</b></dt> 
<dd>User configurable options menu (for more information see section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot;).</dd> 
<dt><b>GroupNextGroup 'n'</b></dt> 
<dd>Go to next group.</dd> 
<dt><b>GroupNextUnreadArt 'N'</b></dt> 
<dd>Go to the next unread article.</dd> 
<dt><b>Print 'o'</b></dt> 
<dd>Send current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to printer. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>GroupPrevGroup 'p'</b></dt> 
<dd>Go to previous group.</dd> 
<dt><b>GroupPrevUnreadArt 'P'</b></dt> 
<dd>Go to previous unread article.</dd> 
<dt><b>Quit 'q'</b></dt> 
<dd>Return to previous level.</dd> 
<dt><b>QuitTin 'Q'</b></dt> 
<dd>Quit <b>tin</b> — don't ask the user to confirm.</dd> 
<dt><b>GroupToggleReadUnread 'r'</b></dt> 
<dd>Toggle the display between all articles and unread articles.</dd> 
<dt><b>BugReport 'R'</b></dt> 
<dd>Mail a bug report or comment to &lt;tin-bugs@tin.org&gt;. This is the best way of getting bugs fixed and features added/changed.</dd> 
<dt><b>GroupSave 's'</b></dt> 
<dd>Save current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>GroupAutoSave 'S'</b></dt> 
<dd>Save marked articles automatically without further prompting.</dd> 
<dt><b>GroupTag 't'</b></dt> 
<dd>Toggle tag-status of current article / thread for <b>GroupMail</b> ('<b>m</b>') / <b>Pipe</b> ('<b>|</b>') / <b>Print</b> ('<b>o</b>') / <b>GroupSave</b> ('<b>s</b>') / <b>GroupRepost</b> ('<b>x</b>').</dd> 
<dt><b>GroupTagParts 'T'</b></dt> 
<dd>Automatically tag/untag all the parts of the current multi-part message in order.</dd> 
<dt><b>GroupToggleThreading 'u'</b></dt> 
<dd>Cycle the threading mode through no threading, threading by subject, threading by references, threading on both subject and references, group multipart articles into a thread (''Subject:'' based).</dd> 
<dt><b>GroupUntag 'U'</b></dt> 
<dd>Untag all articles that were tagged.</dd> 
<dt><b>Post 'w'</b></dt> 
<dd>Post an article to the current group. If posting fails for some reason, you'll get the chance to edit the article again via <b>PostEdit</b> ('<b>e</b>'), postpone it for later processing via <b>PostPostpone</b> ('<b>o</b>') (see also ''<b>-o</b>'' command-line switch) or discard it via <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>GroupRepost 'x'</b></dt> 
<dd>Repost an already posted article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to another newsgroup(s). Useful for reposting from global to local newsgroups. Do not use this to crosspost your own articles.</dd> 
<dt><b>GroupMarkUnselArtRead 'X'</b></dt> 
<dd>Mark all unread articles that have not been selected as read, redraw screen to reflect changes and put index at the first thread to begin reading. Pressing <b>GroupMarkUnselArtRead</b> ('<b>X</b>') again will toggle back to the way it was before. See <b>GroupUndoSel</b> ('<b>~</b>') command for clearing the toggle effect, leaving the group will also clear the toggle effect and make the changes permanent.</dd> 
<dt><b>MarkArtUnread 'z'</b></dt> 
<dd>Mark current article as unread.</dd> 
<dt><b>MarkThdUnread 'Z'</b></dt> 
<dd>Mark current thread as unread. If a range of threads is set, the range will be marked as unread instead of the current thread. When tagged threads are present, a prompt asks how to proceed.</dd>
</dl> <h3>THREAD LISTING COMMANDS</h3>
<dl> 
<dt><b>4</b></dt> 
<dd>Select article 4 within thread.</dd> 
<dt><b>MenuFilterSelect '^A'</b></dt> 
<dd>Auto select article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>MenuFilterKill '^K'</b></dt> 
<dd>Kill article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>MarkFeedRead '^X'</b></dt> 
<dd>Mark current article, thread, range, auto-selected (hot) articles, articles matching pattern or tagged articles as read. A prompt asks which type should be marked.</dd> 
<dt><b>MarkFeedUnread '^W'</b></dt> 
<dd>Mark current article, thread, range, auto-selected (hot) articles, articles matching pattern or tagged articles as unread. A prompt asks which type should be marked.</dd> 
<dt><b>SetRange '#'</b></dt> 
<dd>Choose a range of articles to be affected by the next command. See the section &quot;RANGES&quot; for more information.</dd> 
<dt><b>LastViewed '-'</b></dt> 
<dd>Re-enter the last message that was viewed.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>Search forward for specified subject.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>Search backward for specified subject.</dd> 
<dt><b>ThreadSelArt '*'</b></dt> 
<dd>Select current thread for later processing.</dd> 
<dt><b>ThreadToggleArtSel '.'</b></dt> 
<dd>Toggle selection of current article.</dd> 
<dt><b>ThreadReverseSel '@'</b></dt> 
<dd>Reverse article selections.</dd> 
<dt><b>ThreadUndoSel '~'</b></dt> 
<dd>Undo all selections on current thread.</dd> 
<dt><b>Pipe '|'</b></dt> 
<dd>Pipe current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles into command. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>ThreadReadArt '^J' '&lt;CR&gt;'</b></dt> 
<dd>Read current article within thread.</dd> 
<dt><b>ThreadReadNextArtOrThread '&lt;TAB&gt;'</b></dt> 
<dd>View next unread article within thread.</dd> 
<dt><b>SearchAuthF 'a'</b></dt> 
<dd>Author forward search. This searches for articles with a specific ''From:'' line. The search will wrap over into the next thread if nothing is found in the current one.</dd> 
<dt><b>SearchAuthB 'A'</b></dt> 
<dd>Author backward search. Otherwise, see <b>SearchAuthF</b> ('<b>a</b>') above.</dd> 
<dt><b>SearchBody 'B'</b></dt> 
<dd>Search the body of all articles in group (can be slow). You can abort the search using <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>Catchup 'c'</b></dt> 
<dd>Mark thread as read [after confirmation] and return to the group index page. Move cursor to next thread.</dd> 
<dt><b>CatchupNextUnread 'C'</b></dt> 
<dd>Mark thread as read [after confirmation] and enter the next thread containing unread news.</dd> 
<dt><b>ThreadToggleSubjDisplay 'd'</b></dt> 
<dd>Cycle the display of the author through all the possible options for the tinrc variable <b>show_author</b>.</dd> 
<dt><b>ThreadCancel 'D'</b></dt> 
<dd>Cancel (delete) or supersede (overwrite) the current article. It must have been posted by the same user. The cancel message can be seen in the newsgroup 'control' or 'control.cancel'.</dd> 
<dt><b>EditFilter 'E'</b></dt> 
<dd>Edit the filter file and reload it afterward.</dd> 
<dt><b>ThreadFollowupQuote 'f'</b></dt> 
<dd>Post a followup to the current article with a copy of the article included.</dd> 
<dt><b>ThreadFollowup 'F'</b></dt> 
<dd>Post a followup to the current article without a copy of the article included.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Display the subject of the current article in the last line.</dd> 
<dt><b>ToggleInverseVideo 'I'</b></dt> 
<dd>Toggle inverse video.</dd> 
<dt><b>ConnectionInfo 'J'</b></dt> 
<dd>Show details about current connection.</dd> 
<dt><b>ThreadMarkArtRead 'K'</b></dt> 
<dd>Mark article as read and move onto the next unread article. If a range of articles is set, the range will be marked as read instead of the current article. When tagged articles are present, a prompt asks how to proceed.</dd> 
<dt><b>LookupMessage 'L'</b></dt> 
<dd>Look up article by ''Message-ID:''. If not reading via NNTP or the server neither supports [X]HDR (<b>RFC 2980</b>, <b>RFC 3977</b>) nor XPAT (<b>RFC 2980</b>), only the IDs in the current group are searched.</dd> 
<dt><b>ThreadMail 'm'</b></dt> 
<dd>Mail current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to someone. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>Print 'o'</b></dt> 
<dd>Send current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to printer. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>Quit 'q'</b></dt> 
<dd>Return to previous level.</dd> 
<dt><b>QuitTin 'Q'</b></dt> 
<dd>Quit <b>tin</b> — don't ask the user to confirm.</dd> 
<dt><b>BugReport 'R'</b></dt> 
<dd>Mail a bug report or comment to &lt;tin-bugs@tin.org&gt;. This is the best way of getting bugs fixed and features added/changed.</dd> 
<dt><b>ThreadSave 's'</b></dt> 
<dd>Save current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>ThreadAutoSave 'S'</b></dt> 
<dd>Save marked articles automatically without further prompting.</dd> 
<dt><b>ThreadTag 't'</b></dt> 
<dd>Toggle tag status of current article for mailing, piping, printing, saving or reposting.</dd> 
<dt><b>ThreadTagParts 'T'</b></dt> 
<dd>Automatically tag/untag all the parts of the current multi-part message in order.</dd> 
<dt><b>ThreadUntag 'U'</b></dt> 
<dd>Untag all tagged threads.</dd> 
<dt><b>Post 'w'</b></dt> 
<dd>Post an article to the current group. If posting fails for some reason, you'll get the chance to edit the article again via <b>PostEdit</b> ('<b>e</b>'), postpone it for later processing via <b>PostPostpone</b> ('<b>o</b>') (see also ''<b>-o</b>'' command-line switch) or discard it via <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>MarkArtUnread 'z'</b></dt> 
<dd>Mark current article in thread as unread. If a range of articles is set, the range will be marked as unread instead of the current article. When tagged articles are present, a prompt asks how to proceed.</dd> 
<dt><b>MarkThdUnread 'Z'</b></dt> 
<dd>Mark all articles in thread as unread.</dd>
</dl> <h3>ARTICLE VIEWER COMMANDS</h3>
<dl> 
<dt><b>0</b></dt> 
<dd>Read the first (base) article in this thread.</dd> 
<dt><b>4</b></dt> 
<dd>Read response 4 in this thread.</dd> 
<dt><b>MenuFilterSelect '^A'</b></dt> 
<dd>Auto select article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>PageReplyQuoteHeaders '^E'</b></dt> 
<dd>Reply through mail to the author of the current article with a copy of the article with all headers included.</dd> 
<dt><b>PagePGPCheckArticle '^G'</b></dt> 
<dd>Perform <b>pgp</b>(1) / <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) operations on article. This expects inline pgp (<b>RFC 9580</b>) and not MIME pgp (<b>RFC 3156</b>).</dd> 
<dt><b>PageToggleRaw '^H'</b></dt> 
<dd>Toggles the display mode (raw including all headers vs. cooked).</dd> 
<dt><b>MenuFilterKill '^K'</b></dt> 
<dd>Kill article(s) using a menu. Read the section &quot;FILTERING ARTICLES&quot; for more information.</dd> 
<dt><b>PageToggleTabs '^T'</b></dt> 
<dd>Toggle the TAB width between 4 and 8 characters.</dd> 
<dt><b>PageFollowupQuoteHeaders '^W'</b></dt> 
<dd>Post a followup to the current article with a copy of the article with all headers included.</dd> 
<dt><b>PageToggleTex2iso '&quot;'</b></dt> 
<dd>Toggle TeX to ISO decoding for current article. The default behavior is taken from the <b>tex2iso_conv</b> variable in the tinrc file.</dd> 
<dt><b>PageToggleAllHeaders '*'</b></dt> 
<dd>Toggles the display of all headers vs. headers in <b>news_headers_to_display</b>.</dd> 
<dt><b>PageArticleInfo '''</b></dt> 
<dd>Detailed MIME information of the article.</dd> 
<dt><b>PageToggleRot '%'</b></dt> 
<dd>Toggle ROT-13 decoding for this article.</dd> 
<dt><b>PageToggleInlineData '('</b></dt> 
<dd>Toggle the display data sections outside of MIME, e.g. uuencoded or yenc data. The default behavior is taken from the <b>hide_inline_data</b> variable in the tinrc file.</dd> 
<dt><b>PageReveal ')'</b></dt> 
<dd>The form feed character (^L) is often used to hide 'spoilers' that the reader may not initially wish to see when viewing an article. Any text after a form feed is not displayed. This key-press acts like a reveal key and turns the hidden text back on. Scrolling down will also reveal the text, scrolling up will hide it again.</dd> 
<dt><b>LastViewed '-'</b></dt> 
<dd>Re-enter the last message that was viewed.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>Forward search the text of this article.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>Backward search the text of this article.</dd> 
<dt><b>PageSkipIncludedText ':'</b></dt> 
<dd>Skip to the end of the next quoted text-block in this article. Quoted text is everything which matches <b>quote_regex</b>, <b>quote_regex2</b> or <b>quote_regex3</b>.</dd> 
<dt><b>PageTopThd '&lt;'</b></dt> 
<dd>Go to the first article in the current thread.</dd> 
<dt><b>PageBotThd '&gt;'</b></dt> 
<dd>Go to the last article in the current thread.</dd> 
<dt><b>PageToggleHighlight '_'</b></dt> 
<dd>Toggle word highlighting on/off.</dd> 
<dt><b>PageToggleVerbatim ','</b></dt> 
<dd>Cycle through the various options of <b>verbatim_handling</b>.</dd> 
<dt><b>Pipe '|'</b></dt> 
<dd>Pipe current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles into command. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>QuickFilterSelect '['</b></dt> 
<dd>Auto select article(s) with a single key. The defaults used for selection are set based upon the following four tinrc config variables: <b>default_filter_select_case</b>, <b>default_filter_select_expire</b>, <b>default_filter_select_global</b> and <b>default_filter_select_header</b> Read the section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; for a full explanation of these variables and &quot;FILTERING ARTICLES&quot; for more information on filtering.</dd> 
<dt><b>QuickFilterKill ']'</b></dt> 
<dd>Kill article(s) with a single key. The defaults used for killing are based upon the following four tinrc config variables: <b>default_filter_kill_case</b>, <b>default_filter_kill_expire</b>, <b>default_filter_kill_global</b> and <b>default_filter_kill_header</b>. Read the section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot; for a full explanation of these variables and &quot;FILTERING ARTICLES&quot; for more information on filtering.</dd> 
<dt><b>PageNextThd '^J' '&lt;CR&gt;'</b></dt> 
<dd>Go to next base article.</dd> 
<dt><b>PageNextUnread '&lt;TAB&gt;'</b></dt> 
<dd>Go to next unread article. If the tinrc variable <b>goto_next_unread</b> doesn't contain PageNextUnread, then this key will first page through the current article.</dd> 
<dt><b>SearchAuthF 'a'</b></dt> 
<dd>Author forward search.</dd> 
<dt><b>SearchAuthB 'A'</b></dt> 
<dd>Author backward search.</dd> 
<dt><b>SearchBody 'B'</b></dt> 
<dd>Search the body of all articles in group (can be slow). You can abort the search using <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>Catchup 'c'</b></dt> 
<dd>Mark the current thread as read [after confirmation] and return to the previous menu. Move cursor to next item.</dd> 
<dt><b>CatchupNextUnread 'C'</b></dt> 
<dd>Mark the rest of the current thread as read [after confirmation] and enter the next thread with unread articles.</dd> 
<dt><b>PageCancel 'D'</b></dt> 
<dd>Cancel (delete) or supersede (overwrite) the current article. It must have been posted by the same user. The cancel message can be seen in the newsgroup 'control' or 'control.cancel'.</dd> 
<dt><b>PageEditArticle 'e'</b></dt> 
<dd>Edit the current article. This is restricted to mailgroups and saved news.</dd> 
<dt><b>EditFilter 'E'</b></dt> 
<dd>Edit the filter file and reload it afterward.</dd> 
<dt><b>PageFollowupQuote 'f'</b></dt> 
<dd>Post a followup to the current article with a copy of the article included.</dd> 
<dt><b>PageFollowup 'F'</b></dt> 
<dd>Post a followup to the current article without including a copy of the article.</dd> 
<dt><b>PageFirstPage 'g'</b></dt> 
<dd>Go to the start of the article.</dd> 
<dt><b>PageLastPage 'G'</b></dt> 
<dd>Go to the end of the article.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Display the subject of the current article in the last line.</dd> 
<dt><b>ToggleInverseVideo 'I'</b></dt> 
<dd>Toggle inverse video.</dd> 
<dt><b>ConnectionInfo 'J'</b></dt> 
<dd>Show details about current connection.</dd> 
<dt><b>PageKillThd 'K'</b></dt> 
<dd>Mark rest of thread as read and move onto the next unread thread.</dd> 
<dt><b>PageListThd 'l'</b></dt> 
<dd>Show the thread menu that the current article is a part of.</dd> 
<dt><b>LookupMessage 'L'</b></dt> 
<dd>Look up article by ''Message-ID:''. If not reading via NNTP or the server neither supports [X]HDR (<b>RFC 2980</b>, <b>RFC 3977</b>) nor XPAT (<b>RFC 2980</b>), only the IDs in the current group are searched.</dd> 
<dt><b>PageMail 'm'</b></dt> 
<dd>Mail current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to someone. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>OptionMenu 'M'</b></dt> 
<dd>User configurable options menu (for more information see section &quot;GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES&quot;).</dd> 
<dt><b>PageNextArt 'n'</b></dt> 
<dd>Go to the next article.</dd> 
<dt><b>PageNextUnreadArt 'N'</b></dt> 
<dd>Go to the next unread article.</dd> 
<dt><b>Print 'o'</b></dt> 
<dd>Send current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to printer. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>PagePrevArt 'p'</b></dt> 
<dd>Go to the previous article.</dd> 
<dt><b>PagePrevUnreadArt 'P'</b></dt> 
<dd>Go to the previous unread article.</dd> 
<dt><b>Quit 'q'</b></dt> 
<dd>Return to the previous level.</dd> 
<dt><b>QuitTin 'Q'</b></dt> 
<dd>Quit <b>tin</b> — don't ask the user to confirm.</dd> 
<dt><b>PageReplyQuote 'r'</b></dt> 
<dd>Reply through mail to the author of the current article with a copy of the article included.</dd> 
<dt><b>PageReply 'R'</b></dt> 
<dd>Reply through mail to the author of the current article without including the original article.</dd> 
<dt><b>PageSave 's'</b></dt> 
<dd>Save current article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information.</dd> 
<dt><b>PageAutoSave 'S'</b></dt> 
<dd>Save marked articles automatically without further prompting.</dd> 
<dt><b>PageTag 't'</b></dt> 
<dd>Toggle tag status of current article for mailing, piping, printing, saving or reposting.</dd> 
<dt><b>PageGroupSel 'T'</b></dt> 
<dd>Return to group selection level.</dd> 
<dt><b>PageGotoParent 'u'</b></dt> 
<dd>Go to parent article.</dd> 
<dt><b>PageViewUrl 'U'</b></dt> 
<dd>Display a list of URLs in the current article. See the section &quot;URL LISTING&quot; for more information.</dd> 
<dt><b>PageViewAttach 'V'</b></dt> 
<dd>Display a list of attachments of the current article. See the section &quot;ATTACHMENT LISTING&quot; for more information.</dd> 
<dt><b>Post 'w'</b></dt> 
<dd>Post an article to the current group. If posting fails for some reason, you'll get the chance to edit the article again via <b>PostEdit</b> ('<b>e</b>'), postpone it for later processing via <b>PostPostpone</b> ('<b>o</b>') (see also ''<b>-o</b>'' command-line switch) or discard it via <b>Quit</b> ('<b>q</b>').</dd> 
<dt><b>PageRepost 'x'</b></dt> 
<dd>Repost an already posted article / thread / auto-selected (hot) articles / articles matching pattern / tagged articles to another newsgroup(s). Useful for reposting from global to local newsgroups. Do not use this to crosspost your own articles.</dd> 
<dt><b>MarkArtUnread 'z'</b></dt> 
<dd>Mark article as unread.</dd> 
<dt><b>MarkThdUnread 'Z'</b></dt> 
<dd>Mark the current thread as unread.</dd>
</dl> <h3>URL LISTING</h3>
<p><b>PageViewUrl</b> ('<b>U</b>') displays a list of URLs in the current article. Besides the common moving keys, the following commands are available:</p> <dl> 
<dt><b>UrlSelect '^J' '&lt;CR&gt;'</b></dt> 
<dd>The current URL will be prompted and opened using the <b>url_handler</b>. '<b>&lt;ESC&gt;</b>' or no input will skip the URL.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>URL forward search.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>URL backward search.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>ShellEscape '!'</b></dt> 
<dd>Shell escape.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Toggle the display of the current URL in the last line.</dd> 
<dt><b>Help 'h'</b></dt> 
<dd>Help screen of commands available.</dd> 
<dt><b>ToggleHelpDisplay 'H'</b></dt> 
<dd>Toggle the display of help mini menu at the bottom of the screen and posting etiquette after composing an article (<b>beginner_level</b>).</dd>
</dl> <h3>ATTACHMENT LISTING</h3>
<p><b>PageViewAttach</b> ('<b>V</b>') displays a list of attachments of the current article. Besides the common moving keys, the following commands are available:</p> <dl> 
<dt><b>AttachPipe 'p'</b></dt> 
<dd>Pipe attachment into command.</dd> 
<dt><b>AttachSave 's'</b></dt> 
<dd>Save current attachment / tagged attachments to disk.</dd> 
<dt><b>AttachSelect '^J' '&lt;CR&gt;'</b></dt> 
<dd>View attachment.</dd> 
<dt><b>AttachTag 't'</b></dt> 
<dd>Tag one or more attachments for saving.</dd> 
<dt><b>AttachTagPattern '='</b></dt> 
<dd>Prompts for a pattern to match. All attachments whose name/description or content type/transfer encoding match the pattern will be tagged.</dd> 
<dt><b>AttachToggleTagged '@'</b></dt> 
<dd>Reverse tagging of all attachments.</dd> 
<dt><b>AttachUntag 'U'</b></dt> 
<dd>Untag all tagged attachments.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>Attachment forward search.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>Attachment backward search.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>GlobalPipe '|'</b></dt> 
<dd>Pipe attachment into command. Uses the raw attachment, no decoding is done.</dd> 
<dt><b>ShellEscape '!'</b></dt> 
<dd>Shell escape.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Toggle the display of the name/description of the current attachment in the last line.</dd> 
<dt><b>Help 'h'</b></dt> 
<dd>Help screen of commands available.</dd> 
<dt><b>ToggleHelpDisplay 'H'</b></dt> 
<dd>Toggle the display of help mini menu at the bottom of the screen and posting etiquette after composing an article (<b>beginner_level</b>).</dd>
</dl> <h3>POSTING HISTORY LISTING</h3>
<p><b>DisplayPostHist</b> ('<b>W</b>') displays a list of all previous posted articles stored in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/posted</i>. The following information is shown: a time stamp in &quot;dd-mm-yy&quot;-format, a single letter indicating the action which initiated the message, the group names (eventually shortened, see also <b>abbreviate_groupname</b>) or a mail address the message was sent to and the subject of the message. Besides the common moving keys, the following commands are available:</p> <dl> 
<dt><b>PostedArticlesSelect '^J' '&lt;CR&gt;'</b></dt> 
<dd>The article with the current ''Message-ID:'' will be opened if available. Note that this requires that the ''Message-ID:'' of the article was recorded in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/posted</i> which may not always be the case. If using NNTP and the internal inews (<b>inews_prog</b> set to &quot;--internal&quot;) and either the server proposes a ''Message-ID:'' during the POST (<b>RFC 3977</b>) command or <b>tin</b> is built to generate ''Message-ID:'' this should be the case. With an external inews (and reading from local spool) it is not.</dd> 
<dt><b>SearchSubjF '/'</b></dt> 
<dd>URL forward search.</dd> 
<dt><b>SearchSubjB '?'</b></dt> 
<dd>URL backward search.</dd> 
<dt><b>SearchRepeat '\'</b></dt> 
<dd>Repeat the previous search.</dd> 
<dt><b>ShellEscape '!'</b></dt> 
<dd>Shell escape.</dd> 
<dt><b>ToggleInfoLastLine 'i'</b></dt> 
<dd>Toggle the display of the current ''Message-ID:'' in the last line.</dd> 
<dt><b>Help 'h'</b></dt> 
<dd>Help screen of commands available.</dd> 
<dt><b>ToggleHelpDisplay 'H'</b></dt> 
<dd>Toggle the display of help mini menu at the bottom of the screen and posting etiquette after composing an article (<b>beginner_level</b>).</dd>
</dl> <h3>GLOBAL OPTIONS MENU AND TINRC CONFIGURABLE VARIABLES</h3>
<p>At startup, <b>tin</b> reads in the configuration files (see also <b>tin</b>(5)). They contain a list of variables that can be used to configure the way <b>tin</b> works. If it exists, the global configuration file, <i>/etc/tin/tinrc</i> is read. After that, the user's own configuration file is read from <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i>. The global file is useful for distributing system-wide defaults to new users who have no private tinrc yet.</p>
<p>The variables are user configurable by editing <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i> directly. Most of them can also be set in the GLOBAL OPTIONS MENU which is accessed by pressing <b>OptionMenu</b> ('<b>M</b>') at all levels. It allows the user to customize the behavior of <b>tin</b>. The options are saved to the file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i> when you exit <b>tin</b> so don't edit the file directly whilst <b>tin</b> is running.</p>
<p>In the options menu use the cursor keys in the usual way to move around. Use <b>ConfigSelect</b> ('<b>^J</b>' or '<b>&lt;CR&gt;</b>') to 'open' the option you wish to change. You will need to enter a new value or use '<b>&lt;SPACE&gt;</b>' to toggle the available options. <b>ConfigSelect</b> will save the new value, '<b>&lt;ESC&gt;</b>' will abort without saving changes.</p>
<p>As with the other menus, <b>RedrawScr</b> ('<b>^L</b>') will redraw the screen. You can use <b>SearchSubjF</b> ('<b>/</b>'), <b>SearchSubjB</b> ('<b>?</b>') and <b>SearchRepeat</b> ('<b>\</b>') to search for a specific option. Use <b>Quit</b> ('<b>q</b>') to exit the option menu and keep your changes. Use <b>QuitTin</b> ('<b>Q</b>') to exit without keeping your changes.</p>
<p>The options menu provides access to the attributes menu for the current group by the <b>ConfigToggleAttrib</b> ('<b>&lt;TAB&gt;</b>') command. Pressing <b>ConfigToggleAttrib</b> again toggles back to the options menu. For more information see section &quot;ATTRIBUTES MENU AND GROUP ATTRIBUTES&quot;.</p>
<p>The <b>ConfigScopeMenu</b> ('<b>S</b>') command brings up the scopes menu. For more information see section &quot;SCOPES MENU&quot;.</p>
<p>Finally, the <b>ConfigServerrcMenu</b> ('<b>s</b>') command brings up the serverrc menu where values from <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i> can be changed. For more information see section &quot;SERVERRC MENU&quot;.</p>
<p>Here is a full list of all the available variables. The name in round brackets is the name of the corresponding setting in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i>.</p>
<dl> 
<dt><b>Abbreviate long newsgroup names (abbreviate_groupname)</b></dt> 
<dd>If ON abbreviate long newsgroup names at group selection level and article level (if necessary) like this: news.software.readers → n.software.readers → n.s.readers → n.s.r. Default is OFF.</dd> 
<dt><b>Add posted articles to filter (add_posted_to_filter)</b></dt> 
<dd>If ON add posted articles which start a new thread to filter for highlighting follow-ups. Default is ON.</dd> 
<dt><b>Insert ''User-Agent:''-header (advertising)</b></dt> 
<dd>Turn ON advertising in header (''User-Agent:''). Default is ON.</dd> 
<dt><b>Skip multipart/alternative parts (alternative_handling)</b></dt> 
<dd>If ON strip multipart/alternative messages automatically. Default is ON.</dd> 
<dt><b>Character to show deleted articles (art_marked_deleted)</b></dt> 
<dd>The character used to show that an article was deleted. Default is 'D'.</dd> 
<dt><b>Character to show inrange articles (art_marked_inrange)</b></dt> 
<dd>The character used to show that an article is in a range. Default is '#'.</dd> 
<dt><b>Character to show returning arts (art_marked_return)</b></dt> 
<dd>The character used to show that an article will return as an unread article when the group is next entered. Default is '-'.</dd> 
<dt><b>Character to show selected articles (art_marked_selected)</b></dt> 
<dd>The character used to show that an article/thread is auto-selected (hot). Default is '*'.</dd> 
<dt><b>Character to show recent articles (art_marked_recent)</b></dt> 
<dd>The character used to show that an article/thread is recent (not older than X days). See also <b>recent_time</b>. Default is 'o'.</dd> 
<dt><b>Character to show unread articles (art_marked_unread)</b></dt> 
<dd>The character used to show that an article has not been read. Default is '+'.</dd> 
<dt><b>Character to show read articles (art_marked_read)</b></dt> 
<dd>The character used to show that an article was read. Default is ' '.</dd> 
<dt><b>Character to show killed articles (art_marked_killed)</b></dt> 
<dd>The character used to show that an article was killed. Default is 'K'. <b>kill_level</b> must be set accordingly.</dd> 
<dt><b>Character to show read selected arts (art_marked_read_selected)</b></dt> 
<dd>The character used to show that an article was hot before it was read. Default is ':'. <b>kill_level</b> must be set accordingly.</dd> 
<dt><b>Ask before using MIME viewer (ask_for_metamail)</b></dt> 
<dd>If ON <b>tin</b> will ask before using a MIME viewer (<b>metamail_prog</b>) to display MIME messages. This only occurs if a MIME viewer is set. Default is OFF.</dd> 
<dt><b>Format string for the Attachment level (attachment_format)</b></dt> 
<dd>Format string <b>tin</b> uses for Attachment level representation. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;%t%s%e%c%d&quot;.</dd> 
<dt><b>Send you a cc and/or bcc automatically (auto_cc_bcc)</b></dt> 
<dd>Automatically put your name in the ''Cc:'' (1) or ''Bcc:'' (2) field or to both (3) fields when mailing an article. Default is 'No' (0).</dd> 
<dt><b>List thread using right arrow key (auto_list_thread)</b></dt> 
<dd>If ON automatically list thread when entering it using right arrow key. Default is ON.</dd> 
<dt><b>Reconnect to server automatically (auto_reconnect)</b></dt> 
<dd>Default is OFF.</dd> 
<dt><b>Save articles in batch mode (batch_save)</b></dt> 
<dd>If set ON articles/threads will be saved in batch mode when save ''<b>-S</b>'' or mail ''<b>-M</b>, <b>-N</b>'' is specified on the command line. Default is ON.</dd> 
<dt><b>Show mini menu &amp; posting etiquette (beginner_level)</b></dt> 
<dd>If set ON a mini menu of the most useful commands will be displayed at the bottom of the screen for each level. Also a short posting etiquette will be displayed after composing an article. Default is ON.</dd> 
<dt><b>Cache NNTP overview files locally (cache_overview_files)</b></dt> 
<dd>If ON, create local copies of NNTP overview files. This can be used to considerably speed up accessing large groups when using a slow connection. See also &quot;INDEX FILES&quot; and <b>getart_limit</b>. Default is OFF.</dd> 
<dt><b>Compress locally cached NNTP overview files (compress_overview_files)</b></dt> 
<dd>If ON, locally cached NNTP overview files (<b>cache_overview_files</b>) are saved in compressed form (<b>RFC 1952</b>). Useful to reduce local disk space used. Default is OFF.</dd> 
<dt><b>Hash algorithm for cancel-locks (cancel_lock_algo)</b></dt> 
<dd>Use this hash algorithm for cancel-locks (<b>RFC 8315</b>). Only available when built with cancel-lock support. none disables the generation of cancel-locks. Valid values are none, sha1, sha256 and sha512. Default is sha1. See also <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.cancelsecret</i> in <b>tin</b>(5).</dd> 
<dt><b>Catchup read groups when quitting (catchup_read_groups)</b></dt> 
<dd>If set ON the user is asked when quitting if all groups read during the current session should be marked read. Default is OFF.</dd> 
<dt><b>Standard background color (col_back)</b></dt> 
<dd>Standard background color</dd> 
<dt><b>Color of quoted text from external sources (col_extquote)</b></dt> 
<dd>Color of quoted text from external sources</dd> 
<dt><b>Color of sender (From:) (col_from)</b></dt> 
<dd>Color of sender (From:)</dd> 
<dt><b>Color of article header lines (col_head)</b></dt> 
<dd>Color of header-lines</dd> 
<dt><b>Color of help text (col_help)</b></dt> 
<dd>Color of help pages</dd> 
<dt><b>Color for inverse text (background) (col_invers_bg)</b></dt> 
<dd>Color of background for inverse text</dd> 
<dt><b>Color for inverse text (foreground) (col_invers_fg)</b></dt> 
<dd>Color of foreground for inverse text</dd> 
<dt><b>Color of status messages (col_message)</b></dt> 
<dd>Color of status messages in last line</dd> 
<dt><b>Color of highlighting with _dash_ (col_markdash)</b></dt> 
<dd>Color of words emphasized like _this_. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Color of highlighting with /slash/ (col_markslash)</b></dt> 
<dd>Color of words emphasized like /this/. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Color of highlighting with *stars* (col_markstar)</b></dt> 
<dd>Color of words emphasized like *this*. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Color of highlighting with -stroke- (col_markstroke)</b></dt> 
<dd>Color of words emphasized like -this-. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Color of mini help menu (col_minihelp)</b></dt> 
<dd>Color of mini help menu</dd> 
<dt><b>Color of actual news header fields (col_newsheaders)</b></dt> 
<dd>Color of actual news header fields</dd> 
<dt><b>Standard foreground color (col_normal)</b></dt> 
<dd>Standard foreground color</dd> 
<dt><b>Color of quoted lines (col_quote)</b></dt> 
<dd>Color of quoted lines</dd> 
<dt><b>Color of twice quoted line (col_quote2)</b></dt> 
<dd>Color of twice quoted lines</dd> 
<dt><b>Color of &gt;=3 times quoted line (col_quote3)</b></dt> 
<dd>Color of &gt;=3 times quoted lines</dd> 
<dt><b>Color of response counter (col_response)</b></dt> 
<dd>Color of response counter. This is the text that says &quot;Response x of y&quot; in the article viewer.</dd> 
<dt><b>Color of signatures (col_signature)</b></dt> 
<dd>Color of signatures</dd> 
<dt><b>Color of negative score (col_score_neg)</b></dt> 
<dd>Color of negative score</dd> 
<dt><b>Color of positive score (col_score_pos)</b></dt> 
<dd>Color of positive score</dd> 
<dt><b>Color of urls highlight (col_urls)</b></dt> 
<dd>Color of urls highlight</dd> 
<dt><b>Color of verbatim blocks (col_verbatim)</b></dt> 
<dd>Color of verbatim blocks</dd> 
<dt><b>Color of article subject lines (col_subject)</b></dt> 
<dd>Color of article subject</dd> 
<dt><b>Color of text lines (col_text)</b></dt> 
<dd>Color of text-lines</dd> 
<dt><b>Color of help/mail sign (col_title)</b></dt> 
<dd>Color of help/mail sign</dd> 
<dt><b>Which actions require confirmation (confirm_choice)</b></dt> 
<dd>Ask for manual confirmation to protect the user.</dd>
</dl> <ul> <li><b>commands</b> Ask for confirmation before executing certain dangerous commands (e.g., <b>Catchup</b> ('<b>c</b>')). Commands that this affects are marked in this manual with '[after confirmation]'. Default is commands &amp; quit.</li> <li><b>quit</b> You'll be asked to confirm that you wish to exit <b>tin</b> when you use the <b>Quit</b> ('<b>q</b>') command.</li> <li><b>select</b> Ask for confirmation before marking all not selected (with <b>GroupMarkUnselArtRead</b> ('<b>X</b>') command) articles as read.</li>
</ul> <dl> 
<dt><b>Format string for display of dates (date_format)</b></dt> 
<dd>Format string used for date representation. A description of the different format options can be found in <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). <b>tin</b> uses <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) when available and supports most format options in its fallback code. Default is &quot;%a, %d %b %Y %H:%M:%S&quot;.</dd> 
<dt><b>(default_art_search)</b></dt> 
 
<dt><b>(default_author_search)</b></dt> 
 
<dt><b>(default_config_search)</b></dt> 
<dd>The last article/author/config option that was searched for.</dd> 
<dt><b>(default_filter_days)</b></dt> 
<dd>Default is 28.</dd> 
<dt><b>(default_filter_kill_case)</b></dt> 
<dd>Default for quick (1 key) kill filter case. ON = filter case sensitive, OFF = ignore case. Default is OFF.</dd> 
<dt><b>(default_filter_kill_expire)</b></dt> 
<dd>Default for quick (1 key) kill filter expire. ON = limit to <b>default_filter_days</b>, OFF = don't ever expire. Default is OFF.</dd> 
<dt><b>(default_filter_kill_global)</b></dt> 
<dd>Default for quick (1 key) kill filter global. ON=apply to all groups, OFF=apply to current group. Default is ON.</dd> 
<dt><b>(default_filter_kill_header)</b></dt> 
<dd>Default for quick (1 key) kill filter header.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>''Subject:'' (case sensitive)</dd> 
<dt>1</dt> 
<dd>''Subject:'' (ignore case)</dd> 
<dt>2</dt> 
<dd>''From:'' (case sensitive)</dd> 
<dt>3</dt> 
<dd>''From:'' (ignore case)</dd> 
<dt>4</dt> 
<dd>''Message-ID:'' &amp; full ''References:'' line</dd> 
<dt>5</dt> 
<dd>''Message-ID:'' &amp; last ''References:'' entry only</dd> 
<dt>6</dt> 
<dd>''Message-ID:'' entry only</dd> 
<dt>7</dt> 
<dd>''Lines:''</dd>
</dl> <dl> 
<dt><b>(default_filter_select_case)</b></dt> 
<dd>Default for quick (1 key) auto-selection filter case. ON=filter case sensitive, OFF=ignore case. Default is OFF.</dd> 
<dt><b>(default_filter_select_expire)</b></dt> 
<dd>Default for quick (1 key) auto-selection filter expire. ON = limit to <b>default_filter_days</b>, OFF = don't ever expire. Default is OFF.</dd> 
<dt><b>(default_filter_select_global)</b></dt> 
<dd>Default for quick (1 key) auto-selection filter global. ON=apply to all groups, OFF=apply to current group. Default is ON.</dd> 
<dt><b>(default_filter_select_header)</b></dt> 
<dd>Default for quick (1 key) auto-selection filter header.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>''Subject:'' (case sensitive)</dd> 
<dt>1</dt> 
<dd>''Subject:'' (ignore case)</dd> 
<dt>2</dt> 
<dd>''From:'' (case sensitive)</dd> 
<dt>3</dt> 
<dd>''From:'' (ignore case)</dd> 
<dt>4</dt> 
<dd>''Message-ID:'' &amp; full ''References:'' line</dd> 
<dt>5</dt> 
<dd>''Message-ID:'' &amp; last ''References:'' entry only</dd> 
<dt>6</dt> 
<dd>''Message-ID:'' entry only</dd> 
<dt>7</dt> 
<dd>''Lines:''</dd>
</dl> <dl> 
<dt><b>(default_goto_group)</b></dt> 
 
<dt><b>(default_group_search)</b></dt> 
 
<dt><b>(default_mail_address)</b></dt> 
 
<dt><b>(default_move_group)</b></dt> 
 
<dt><b>(default_pattern)</b></dt> 
 
<dt><b>(default_pipe_command)</b></dt> 
 
<dt><b>(default_post_newsgroups)</b></dt> 
 
<dt><b>(default_post_subject)</b></dt> 
 
<dt><b>(default_range_group)</b></dt> 
 
<dt><b>(default_range_select)</b></dt> 
 
<dt><b>(default_range_thread)</b></dt> 
 
<dt><b>(default_repost_group)</b></dt> 
 
<dt><b>(default_save_file)</b></dt> 
 
<dt><b>(default_save_mode)</b></dt> 
 
<dt><b>(default_select_pattern)</b></dt> 
 
<dt><b>(default_shell_command)</b></dt> 
 
<dt><b>(default_subject_search)</b></dt> 
 
<dt><b>Don't break words when wrapping (dont_break_words)</b></dt> 
<dd>Do not break long lines inside a word. This applies to the body except for verbatim blocks. See also <b>wrap_column</b>. Default is OFF.</dd> 
<dt><b>Draw → instead of highlighted bar (draw_arrow)</b></dt> 
<dd>Allows groups/articles to be selected by an arrow '→' if set ON or by a highlighted bar if set OFF. Default is OFF.</dd> 
<dt><b>Invocation of your editor (editor_format)</b></dt> 
<dd>The format string used to create the editor start command with parameters. Default is '%E +%N %F' with %E=Editor, %N=Linenumber and %F=Filename (e.g., /bin/vi +7 .article). See also $<b>VISUAL</b> and $<b>EDITOR</b> under &quot;ENVIRONMENT&quot;.</dd> 
<dt><b>Detection of external quotes (extquote_handling)</b></dt> 
<dd>If ON quotes from external sources will be detected. Default is OFF.</dd> 
<dt><b>Regex used to show external quotes (extquote_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_extquote</b>. If <b>extquote_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Force redraw after certain commands (force_screen_redraw)</b></dt> 
<dd>Specifies whether a screen redraw should always be done after certain external commands. Default is OFF.</dd> 
<dt><b>Number of articles to get (getart_limit)</b></dt> 
<dd>If <b>getart_limit</b> is &gt; 0 not more than the last <b>getart_limit</b> articles/group are fetched from the server. If <b>getart_limit</b> is &lt; 0 <b>tin</b> will start fetching articles from your first unread minus absolute value of <b>getart_limit</b>. Note that setting <b>getart_limit</b> to anything except 0 disables <b>cache_overview_files</b>. Default is 0, which means no limit.</dd> 
<dt><b>Catchup group using left key (group_catchup_on_exit)</b></dt> 
<dd>If ON catchup group when leaving with the left arrow key. Default is ON.</dd> 
<dt><b>Format string for the Group level (group_format)</b></dt> 
<dd>Format string <b>tin</b> uses for Group level representation. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;%n %m %R %L  %s  %F&quot;.</dd> 
<dt><b>Go to the next unread article with (goto_next_unread)</b></dt> 
<dd>Which keys <b>tin</b> should accept to jump to the next unread article. Possible is any combination of <b>PageDown</b> and <b>PageNextUnread</b>. When <b>PageDown</b> is set, <b>tin</b> jumps to the next article at the end of the current one. When <b>PageNextUnread</b> is set, <b>tin</b> jumps immediately to the next article when <b>PageNextUnread</b> ('<b>&lt;TAB&gt;</b>') is pressed. Default is <b>PageNextUnread</b>.</dd> 
<dt><b>Display none mime data as an attachment (hide_inline_data)</b></dt> 
<dd>If set to '<b>Nothing</b>' (0) then raw data is displayed. If set to '<b>Complete UU/YENC</b>' (1) then sections of uuencoded or yenc data will be shown with a single tag line showing the size and filename (much the same as a MIME attachment). If set to '<b>Any UU/YENC</b>' (2) then any line that looks like uuencoded or yenc data will be folded into a tag line. This is useful when uuencoded or yenc data is split across more than one article but can also lead to false positives. If set to '<b>Inline PGP</b>' (4) then any inline PGP data is hidden. If set to '<b>Shar</b>' (8) then shar-archives are hidden, this should be used with care as it may hide other shell snippets and any following text as well. This setting can also be toggled in the article viewer via <b>PageToggleUue</b> ('<b>(</b>'). Default is 'Nothing' (0). The possible values are:</dd>
</dl> <table> <tr> <td style="text-align: right;">0</td> <td><b>Nothing</b></td> </tr> <tr> <td style="text-align: right;">1</td> <td><b>Complete UU/YENC</b></td> </tr> <tr> <td style="text-align: right;">2</td> <td><b>Any UU/YENC</b></td> </tr> <tr> <td style="text-align: right;">4</td> <td><b>Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">5</td> <td><b>Complete UU/YENC &amp; Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">6</td> <td><b>Any UU/YENC &amp; Inline PGP</b></td> </tr> <tr> <td style="text-align: right;">8</td> <td><b>Shar</b></td> </tr> <tr> <td style="text-align: right;">9</td> <td><b>Complete UU/YENC &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">10</td> <td><b>Any UU/YENC &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">12</td> <td><b>Inline PGP &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">13</td> <td><b>Compl. UU/YENC &amp; PGP &amp; Shar</b></td> </tr> <tr> <td style="text-align: right;">15</td> <td><b>Hide all</b></td> </tr>
</table> <dl> 
<dt><b>Regex used to hide matching lines (hideline_regex)</b></dt> 
<dd>A regular expression to hide matching lines in pager. Could be used to hide excessive quoting, e.g. via '^&gt;\s?&gt;\s?&gt;'. If left blank, no lines will be hidden. This option does not affect lines within verbatim blocks and is applied after <b>trim_article_body</b> and <b>suppress_soft_hyphens</b>.</dd> 
<dt><b>External inews (inews_prog)</b></dt> 
<dd>Path, name and options of external <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1). If you are reading via NNTP the default value is &quot;--internal&quot; (use built-in NNTP inews), else it is &quot;inews -h&quot;. The article is passed to <b>inews_prog</b> on STDIN via '&lt; article'.</dd> 
<dt><b>(info_in_last_line)</b></dt> 
<dd>If ON, show current group description or article subject in the last line (not in the global menu) — <b>ToggleInfoLastLine</b> ('<b>i</b>') toggles setting. This facility is useful as the full width of the screen is available to display long subjects. Default is OFF.</dd> 
<dt><b>Use interactive mail reader (interactive_mailer)</b></dt> 
<dd>Interactive mailreader: if greater than 0 your mailreader will be invoked earlier for reply so you can use more of its features (e.g., MIME, pgp, ...). 1 means include headers, 2 means don't include headers (old use_mailreader_i=ON option). 0 turns off usage. This option has to suit <b>mailer_format</b>. Default is 0.</dd> 
<dt><b>Use inverse video for page headers (inverse_okay)</b></dt> 
<dd>If ON use inverse video for page headers and URL highlighting. Default is ON.</dd> 
<dt><b>Keep failed arts in ~/dead.articles (keep_dead_articles)</b></dt> 
<dd>If ON keep all failed postings in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/dead.articles</i> besides keeping the last failed posting in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/dead.article</i>. Default is ON.</dd> 
<dt><b>Keep expired filter rules in file (keep_expired_filters)</b></dt> 
<dd>If ON keep expired filter rules in the file, but no longer evaluate them. Default is OFF.</dd> 
<dt><b>Filter which articles (kill_level)</b></dt> 
<dd>This option controls the processing and display of articles that are killed. There are 3 options:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Kill only unread arts</b> is the 'traditional' behavior of <b>tin</b>. Only unread articles are killed once only by marking them read. As filtering only happens on unread articles with <b>kill_level</b> set to 0, <b>art_marked_killed</b> and <b>art_marked_read_selected</b> are only shown once. When you reenter the group the mark will be gone.</dd> 
<dt>1</dt> 
<dd><b>Kill all arts &amp; show with K</b> will process all articles in the group and therefore there is a processing overhead when using this option. Killed articles are threaded as normal but they will be marked with <b>art_marked_killed</b>.</dd> 
<dt>2</dt> 
<dd><b>Kill all arts and never show</b> will process all articles in the group and therefore there is a processing overhead when using this option. Killed articles simply does not get displayed at all.</dd>
</dl><p>Default is 0 (<b>Kill only unread arts</b>).</p><dl> 
<dt><b>Use 8-bit characters in mail headers (mail_8bit_header)</b></dt> 
<dd>Allows 8-bit characters unencoded in the header of mail message. Default is OFF. Turning it ON is effective only if <b>mail_mime_encoding</b> is also set to 8bit. Leaving it OFF is safe for most users and compliant to Internet Mail Standard (<b>RFC 5322</b> and <b>RFC 2047</b>).</dd> 
<dt><b>Mail address (mail_address)</b></dt> 
<dd>User's mail address (and full name), if not username@host. This is used when creating articles, sending mail and when <b>pgp</b>(1) / <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) signing (<b>RFC 9580</b>).</dd> 
<dt><b>MIME encoding in mail messages (mail_mime_encoding)</b></dt> 
<dd>MIME encoding of the body in mail message, if necessary (8bit, base64, quoted-printable, 7bit). Default is quoted-printable.</dd> 
<dt><b>Quote line when mailing (mail_quote_format)</b></dt> 
<dd>Format of quote line when replying (via mail) to an article (%A=Address, %D=Date, %F=Fullname+Address, %G=Groupname, %M=Message-ID, %N=Fullname, %C=Firstname, %I=Initials). If the article has multiple addresses, only the first is evaluated. Default is &quot;In article %M you wrote:&quot;</dd> 
<dt><b>Format of the mailbox (mailbox_format)</b></dt> 
<dd>Select one of the following mailbox-formats: MBOXO (default, except on SCO), MBOXRD or MMDF (default on SCO). See <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) and <b>RFC 4155</b> for more details on MBOXO and MBOXRD and <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5) for more details about MMDF.</dd> 
<dt><b>Mail directory (maildir)</b></dt> 
<dd>The directory where articles/threads are to be saved in <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) format. This feature is mainly for use with the <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1) mail program. It allows the user to save articles/threads/groups simply by giving '=' as the filename to save to. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail</i>.</dd> 
<dt><b>Invocation of your mail command (mailer_format)</b></dt> 
<dd>The format string used to create the mailer command with parameters that is used for mailing articles to other people. Default is '%M &quot;%T&quot; &lt; %F' (e.g., /bin/mail &quot;iain&quot; &lt; ~/.article). The flexible format allows other mailers with different command-line parameters to be used such as <br/> <pre>sendmail -oem -t &lt; %F
mutt -H %F
claws-mail --compose &quot;mailto:%T?subject=%S&amp;insert=%F&quot;</pre> <b>interactive_mailer</b> must be set adequate. The following substitutions are supported: <br/> <pre>%F	filename
%M	default_mailer
%S	subject-field
%T	to-filed
%U	username
%%	%</pre> </dd> 
<dt><b>'Mark as (un)read' ignores tags (mark_ignore_tags)</b></dt> 
<dd>When this is ON, the <b>GroupMarkThdRead</b> ('<b>K</b>'), <b>ThreadMarkArtRead</b> ('<b>K</b>'), <b>MarkThdUnread</b> ('<b>Z</b>') at Group level and <b>MarkArtUnread</b> ('<b>z</b>') at Thread level functions mark just the current article or thread, ignoring other tagged, (un)read articles. When OFF, the same function presents a menu with choices of the current thread or article, all tagged, unread articles, or nothing.</dd> 
<dt><b>Mark saved articles/threads as read (mark_saved_read)</b></dt> 
<dd>If ON mark articles that are saved as read. Default is ON.</dd> 
<dt><b>Viewer program for MIME articles (metamail_prog)</b></dt> 
<dd>Path, name and options of external <b>metamail</b>(1) program used to view non-textual parts of articles. To use the built-in viewer, set to --internal. This is the default value when <b>metamail</b>(1) is not installed. Leave it blank if you don't want any automatic viewing of non-textual attachments. The <b>PageViewAttach</b> ('<b>V</b>') command can always be used to manually view any attachments. See also <b>ask_for_metamail</b>.</dd> 
<dt><b>MM_CHARSET (mm_charset)</b></dt> 
<dd>Charset supported locally, which is also used for MIME header (charset parameter and charset name in header encoding) in mail and news postings. If <b>MIME_STRICT_CHARSET</b> is defined at compile time, text in charset other than the value of this parameter is considered not displayable and represented as '?'. Otherwise, all character sets are regarded as compatible with the display. If it's not set, the value of the environment variable $<b>MM_CHARSET</b> is used. US-ASCII or compile-time default is used in case neither of them is defined. If your system supports <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>(), this option is disabled and you should use <b>mm_network_charset</b> instead.</dd> 
<dt><b>MM_NETWORK_CHARSET (mm_network_charset)</b></dt> 
<dd>Charset used for posting and MIME headers; replaces <b>mm_charset</b>. Conversion between <b>mm_network_charset</b> and local charset (determined via <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3)) is done via <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) or <b>ucnv_*</b>(). If none of these functions are available on your system this option is disabled and you have to use <b>mm_charset</b> instead. <b>mm_network_charset</b> is limited to one of the following charsets: <br/> US-ASCII, ISO-8859-{1,2,3,4,5,7,9,10,13,14,15,16}, KOI8-{R,U,RU}, EUC-{CN,JP,KR,TW}, ISO-2022-{CN,CN-EXT,JP,JP-1,JP-2}, Big5, UTF-8 <br/> Not all values might work on your system, see <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) for more details. If it's not set, the value of the environment variable $<b>MM_CHARSET</b> is used. US-ASCII or compile-time default is used in case neither of them is defined.</dd> 
<dt><b>Attribute of highlighting with _dash_ (mono_markdash)</b></dt> 
<dd>Character attribute of words emphasized like _this_. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Attribute of highlighting with /slash/ (mono_markslash)</b></dt> 
<dd>Character attribute of words emphasized like /this/. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Attribute of highlighting with *stars* (mono_markstar)</b></dt> 
<dd>Character attribute of words emphasized like *this*. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>Attribute of highlighting with -stroke- (mono_markstroke)</b></dt> 
<dd>Character attribute of words emphasized like -this-. It depends on your terminal which attributes are usable. See also <b>word_h_display_marks</b> and <b>word_highlight</b>.</dd> 
<dt><b>(newnews)</b></dt> 
<dd>These are internal timers used by <b>tin</b> to keep track of new newsgroups. Do not change them unless you understand what they are for.</dd> 
<dt><b>Display these header fields (or *) (news_headers_to_display)</b></dt> 
<dd>Which news headers you wish to see. If you want to see _all_ the headers, place an '*' as this value. This is the only way a wildcard can be used. If you enter 'X-' as the value, you will see all headers beginning with 'X-' (like X-Alan or X-Pape). You can list more than one by delimiting with spaces. Not defining anything turns off this option.</dd> 
<dt><b>Do not display these header fields (news_headers_to_not_display)</b></dt> 
<dd>Same as <b>news_headers_to_display</b> except it denotes the opposite. An example of using both options might be if you thought 'X-' headers were A Good Thing(tm), but thought Alan and Pape were miscreants... well then you would do something like this: <b>news_headers_to_display=X-</b> <b>news_headers_to_not_display=X-Alan X-Pape</b> Not defining anything turns off this option.</dd> 
<dt><b>Quote line when following up (news_quote_format)</b></dt> 
<dd>Format of quote line when posting/following up an article (%A=Address, %D=Date, %F=Fullname+Address, %G=Groupname, %M=Message-ID, %N=Fullname, %C=Firstname, %I=Initials). If the article has multiple addresses, only the first is evaluated. Default is &quot;%F wrote:&quot;.</dd> 
<dt><b>NNTP read timeout in seconds (nntp_read_timeout_secs)</b></dt> 
<dd>Time in seconds to wait for a response from the server. Default is 120. Setting this to 0 means no timeout. As if you use the &quot;<b>-C</b>&quot; option in conjunction with a low value for <b>nntp_read_timeout_secs</b> may result in a timeout (and disconnect in batch mode) when connecting to large servers or entering large groups, because the timer is set when the command is sent to the server and that needs some time to compress the large response, the value should not be set too small.</dd> 
<dt><b>Unicode normalization form (normalization_form)</b></dt> 
<dd>The normalization form <b>tin</b> should use to normalize Unicode input. The possible values are:</dd>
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
</dl><p>Some normalization modes are only available if they are supported by the library <b>tin</b> uses to do the normalization. NFC should be used if possible (<b>RFC 5198</b>).</p><dl> 
<dt><b>Format string for the display of mime header at Article level (page_mime_format)</b></dt> 
<dd>Format string <b>tin</b> uses for mime header at Page level. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;[-- %T%S%*n%z%*l%!c%!d%*e --]&quot;.</dd> 
<dt><b>Format string for the display of uue header at Article level (page_uue_format)</b></dt> 
<dd>Format string <b>tin</b> uses for uue header at Page level. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;[-- %T%S%*n%I%!d%*e --]&quot;.</dd> 
<dt><b>Format string for the display of yenc header at Article level (page_yenc_format)</b></dt> 
<dd>Format string <b>tin</b> uses for yenc header at Page level. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;[-- %*N%!d%I [%F%G]%V%W%X --]&quot;.</dd> 
<dt><b>Go to first unread article in group (pos_first_unread)</b></dt> 
<dd>If ON put cursor at first unread article in group otherwise at last article. Default is ON.</dd> 
<dt><b>Use 8-bit characters in news headers (post_8bit_header)</b></dt> 
<dd>Allows 8-bit characters unencoded in the header of a news article, if set this also disables the generation of MIME-headers when they are usually required. Default is OFF. Only enacted if <b>post_mime_encoding</b> is also set to 8bit. In a number of local hierarchies where 8-bit characters are used, using unencoded (raw) 8-bit characters in header is acceptable and sometimes even recommended so that you need to check the convention adopted in the local hierarchy of your interest to determine what to do with this and <b>post_mime_encoding</b>.</dd> 
<dt><b>MIME encoding in news messages (post_mime_encoding)</b></dt> 
<dd>MIME encoding of the body in news message, if necessary. (8bit, base64, quoted-printable, 7bit). Default is 8bit, which leads to no encoding. base64 and quoted-printable are usually undesired on usenet.</dd> 
<dt><b>View post-processed files (post_process_view)</b></dt> 
<dd>If ON, then <b>tin</b> will start an appropriate viewer program to display any files that were post processed and uudecoded. The program is determined using the <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) file. Default is ON.</dd> 
<dt><b>Post process saved articles (post_process_type)</b></dt> 
<dd>This specifies whether to perform post processing on saved articles. Because the shell archive may contain commands you may not want to be executed, be careful when extracting shell archives. The following values are allowed:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>No</b> (default), no post processing is done.</dd> 
<dt>1</dt> 
<dd><b>Shell archives</b>, unpacking of multi-part <b><a href="/docs/linux/man/1-shar/">shar</a></b>(1) files only.</dd> 
<dt>2</dt> 
<dd><b>Yes</b>, binary attachments and data will be decoded and saved.</dd>
</dl> <dl> 
<dt><b>Filename to be used for storing posted articles (posted_articles_file)</b></dt> 
<dd>Keep posted articles in given file. If the given filename does not contain any expandable strings it will be prefixed with <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail/</i>. If no filename is set then postings will not be saved. See the section &quot;MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES&quot; for more information about the various expansion characters. Default is 'posted'.</dd> 
<dt><b>Print all headers when printing (print_header)</b></dt> 
<dd>If ON, then the full article header is sent to the printer. Otherwise only the ''Subject:'' and ''From:'' fields are output. Default is OFF.</dd> 
<dt><b>Printer program with options (printer)</b></dt> 
<dd>The printer program with options that is to be used to print articles. The default is <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1) for BSD machines and <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1) for SysV machines. Printing from <b>tin</b> may have been disabled by the System Administrator.</dd> 
<dt><b>Process only unread articles (process_only_unread)</b></dt> 
<dd>If ON only save/print/pipe/mail unread articles (tagged articles excepted). Default is OFF.</dd> 
<dt><b>Show empty Followup-To in editor (prompt_followupto)</b></dt> 
<dd>If ON show empty ''Followup-To:'' header when editing an article. Default is OFF.</dd> 
<dt><b>Characters used as quote-marks (quote_chars)</b></dt> 
<dd>The character used in quoting included text to article followups and mail replies. The '_' character represents a blank character and is replaced with ' ' when read, %I is replaced by author's initials. If the article has multiple addresses, only the first is evaluated. Default is '&gt;_'.</dd> 
<dt><b>Quoting behavior (quote_style)</b></dt> 
<dd>How articles should be quoted when following up or replying to them. There are a number of things that can be done: empty lines can be quoted, signatures can be quoted and <b>quote_chars</b> can be compressed when quoting multiple times (for example, '&gt; &gt; &gt;' will be turned into '&gt;&gt;&gt;'). The default is to compress quotes, and to quote empty lines. <br/> When you are viewing an article in raw mode ('<b>^H</b>'), and follow up or reply to it, the signature will be quoted even if it otherwise would be not. If <b>show_signatures</b> is off, then the signature will never be quoted.</dd> 
<dt><b>Regex used to show quoted lines (quote_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote</b>. If <b>quote_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Regex used to show twice quoted l. (quote_regex2)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote2</b>. If <b>quote_regex2</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Regex used to show &gt;= 3 times q.l. (quote_regex3)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching lines are shown in <b>col_quote3</b>. If <b>quote_regex3</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Article recentness time limit (recent_time)</b></dt> 
<dd>If set to 0, this feature is deactivated, otherwise it means the number of days. Default is 2.</dd> 
<dt><b>Render BiDi (render_bidi)</b></dt> 
<dd>If ON <b>tin</b> does the rendering of bi-directional text. If OFF <b>tin</b> leaves the rendering of bi-directional text to the terminal. Default is OFF.</dd> 
<dt><b>Interval in seconds to reread active (reread_active_file_secs)</b></dt> 
<dd>The news <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file is reread at regular intervals to show if any new news has arrived. Default is 1200. Setting this to 0 will disable this feature.</dd> 
<dt><b>Directory to save arts/threads in (savedir)</b></dt> 
<dd>Directory where articles/threads are saved. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/News</i>.</dd> 
<dt><b>Character to show global scopes (scope_marked_global)</b></dt> 
<dd>The character used to show that a scope was read from the global attributes file. Default is '!'.</dd> 
<dt><b>Char to show global scope matches (scope_marked_global_match)</b></dt> 
<dd>The character used to show that a scope was read from the global attributes file and the current group matches. Default is ':'.</dd> 
<dt><b>Character to show local scopes (scope_marked_local)</b></dt> 
<dd>The character used to show that a scope was read from the local attributes file. Default is ' '.</dd> 
<dt><b>Char to show local scope matches (scope_marked_local_match)</b></dt> 
<dd>The character used to show that a scope was read from the local attributes file and the current group matches. Default is '*'.</dd> 
<dt><b>Score limit (kill) (score_limit_kill)</b></dt> 
<dd>If the score of an article is below or equal this value the article gets marked as killed.</dd> 
<dt><b>Score limit (select) (score_limit_select)</b></dt> 
<dd>If the score of an article is above or equal this value the article gets marked as hot.</dd> 
<dt><b>Default score to kill articles (score_kill)</b></dt> 
<dd>Score of an article which should be killed, this must be &lt;= <b>score_limit_kill</b>.</dd> 
<dt><b>Default score to select articles (score_select)</b></dt> 
<dd>Score of an article which should be marked hot, this must be &gt;= <b>score_limit_select</b>.</dd> 
<dt><b>Number of lines to scroll in pager (scroll_lines)</b></dt> 
<dd>The number of lines that will be scrolled up/down in the article pager when using cursor-up/down. The default is 1 (line-by-line). Set to 0 to get traditional <b>tin</b> page-by-page scrolling. Set to -1 to get page-by-page scrolling where the top/bottom line is carried over onto the next page. This setting supersedes show_last_line_prev_page=ON. Set to -2 to get half-page scrolling. This setting supersedes <b>full_page_scroll</b>=OFF.</dd> 
<dt><b>Format string for the Selection level (select_format)</b></dt> 
<dd>Format string <b>tin</b> uses for Selection level representation. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;%f %n %U  %G  %d&quot;.</dd> 
<dt><b>In group and thread level, show author by (show_author)</b></dt> 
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
<dt><b>Show description of each newsgroup (show_description)</b></dt> 
<dd>If ON show a short group description text after newsgroup name at the group selection level. The ''<b>-d</b>'' command-line flag will override the setting and turn descriptions off. The text used is taken from the <i>${TIN_LIBDIR:-NEWSLIBDIR}/newsgroups</i> file and if supported (requires <b>tin</b> to be built with mh-mail-handling support) from <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/mailgroups</i> for mailgroups. Default is ON.</dd> 
<dt><b>Function for sorting articles (sort_function)</b></dt> 
<dd>Function used for sorting articles. Default is 0.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Use <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) for sorting.</dd> 
<dt>1</dt> 
<dd>Use <b><a href="/docs/linux/man/3-heapsort/">heapsort</a></b>(3) for sorting. This might be faster in large groups with long threads (somewhat presorted data).</dd>
</dl> <dl> 
<dt><b>Show help/mail sign in level titles (show_help_mail_sign)</b></dt> 
<dd>Allows you to select whether <b>tin</b> shows a help indication, a new mail indication, both, or neither in the various level titles. Default is 3.</dd>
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
<dt><b>Show only unread articles (show_only_unread_arts)</b></dt> 
<dd>If ON show only new/unread articles otherwise show all articles. Default is ON.</dd> 
<dt><b>Show only groups with unread arts (show_only_unread_groups)</b></dt> 
<dd>If ON show only subscribed groups that contain unread articles. Default is OFF.</dd> 
<dt><b>Display signatures (show_signatures)</b></dt> 
<dd>If OFF don't show signatures when displaying articles. Default is ON.</dd> 
<dt><b>Display article info in pager (show_art_info)</b></dt> 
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
<dt><b>Prepend signature with '\n-- \n' (sigdashes)</b></dt> 
<dd>If ON prepend the signature with sigdashes. Default is ON.</dd> 
<dt><b>Create signature from path/command (sigfile)</b></dt> 
<dd>The path that specifies the signature file to use when posting, following up to or replying to an article. If the path is a directory then the signature will be randomly generated from files that are in the specified directory. If the path starts with a ! the program the path points to will be executed to generate a signature. In order to pass the group name to the program, %G can be specified. This will be replaced by the name of the current newsgroup. --none will suppress any signature. Default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i>.</dd> 
<dt><b>Add signature when reposting (signature_repost)</b></dt> 
<dd>If ON add signature to reposted articles. Default is ON.</dd> 
<dt><b>Regex used to highlight /slashes/ (slashes_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markslash</b> or <b>mono_markslash</b>. If <b>slashes_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Sort articles by (sort_article_type)</b></dt> 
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
<dt><b>Sort threads by (sort_threads_type)</b></dt> 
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
<dt><b>Spamtrap warning address parts (spamtrap_warning_addresses)</b></dt> 
<dd>Set this option to a list of comma-separated strings to be warned if you are replying to an article by mail where the e-mail address contains one of these strings. The matching is case-insensitive. Example: <p><i>spam,delete,remove</i></p> </dd> 
<dt><b>Regex used to highlight *stars* (stars_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markstar</b> or <b>mono_markstar</b>. If <b>stars_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Strip blanks of end of lines (strip_blanks)</b></dt> 
<dd>Strips the blanks from the end of each line therefore speeding up the display when reading on a slow terminal or via modem. Default is ON.</dd> 
<dt><b>Remove bogus groups from newsrc (strip_bogus)</b></dt> 
<dd>Bogus groups are groups that are present in your <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file that no longer exist on the news server. There are 3 options. 0 means do nothing &amp; always keep bogus groups. 1 means bogus groups will be permanently removed. 2 means that bogus groups will appear on the Group Selection Menu, prefixed with a 'D'. This allows you to unsubscribe from them as and when you wish. Default is 0 (Always Keep).</dd> 
<dt><b>No unsubscribed groups in newsrc (strip_newsrc)</b></dt> 
<dd>If ON, then unsubscribed groups will be permanently removed from your <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i> file. Default is OFF.</dd> 
<dt><b>Regex with Subject prefixes (strip_re_regex)</b></dt> 
<dd>A regular expression to find Subject prefixes like &quot;Re:&quot; to remove. If <b>strip_re_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>Regex with Subject suffixes (strip_was_regex)</b></dt> 
<dd>A regular expression to find Subject suffixes like &quot;(was:&quot; to remove. If <b>strip_was_regex</b> is blank, then <b>tin</b>(1) uses a built-in default.</dd> 
<dt><b>Regex used to highlight -strokes- (strokes_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markstroke</b> or <b>mono_markstroke</b>. If <b>strokes_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Wrap around threads on next unread (wrap_on_next_unread)</b></dt> 
<dd>If enabled a search for the next unread article will wrap around all articles to find also previous unread articles. If disabled the search stops at the end of the thread list. Default is ON.</dd> 
<dt><b>Display &quot;a as Umlaut-a (tex2iso_conv)</b></dt> 
<dd>If ON, show &quot;a as Umlaut-a, etc. Default is OFF. This behavior can also be toggled in the article viewer via <b>PageToggleTex2iso</b> ('<b>&quot;</b>').</dd> 
<dt><b>Thread articles by (thread_articles)</b></dt> 
<dd>Defines which threading method to use. It's possible to set the threading type on a per group basis by setting the group attribute variable <b>thread_arts</b> to 0 – 4 in the file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/attributes</i>. (See also &quot;ATTRIBUTES MENU AND GROUP ATTRIBUTES&quot;.) The default is Both Subject and References. The choices are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>None</b>, don't thread.</dd> 
<dt>1</dt> 
<dd><b>Subject</b>, thread on ''Subject:'' only.</dd> 
<dt>2</dt> 
<dd><b>References</b>, thread on ''References:'' only.</dd> 
<dt>3</dt> 
<dd><b>Both Subject and References</b>, thread on ''References:'' then ''Subject:'' (default).</dd> 
<dt>4</dt> 
<dd><b>Multipart Subject</b>, thread multipart articles on ''Subject:''.</dd> 
<dt>5</dt> 
<dd><b>Percentage Match</b>, thread base upon a partial character match on ''Subject:''.</dd>
</dl> <dl> 
<dt><b>Catchup thread by using left key (thread_catchup_on_exit)</b></dt> 
<dd>If ON catchup group/thread when leaving with the left arrow key. Default is ON.</dd> 
<dt><b>Format string for the Thread level (thread_format)</b></dt> 
<dd>Format string <b>tin</b> uses for Thread level representation. See the section &quot;CUSTOMIZING THE SCREEN FORMAT&quot;. Default is &quot;%n %m  [%L]  %T  %F&quot;.</dd> 
<dt><b>Matchingness of a thread (thread_perc)</b></dt> 
<dd>How closely the subjects must match for two threads to be considered part of the same thread. This is a percentage and the default is 75%.</dd> 
<dt><b>Score of a thread (thread_score)</b></dt> 
<dd>How the total score of a thread is computed. Default is 0, the maximum score in this thread.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>Max</b>, the maximum score in this thread.</dd> 
<dt>1</dt> 
<dd><b>Sum</b>, the sum of all scores in this thread.</dd> 
<dt>2</dt> 
<dd><b>Average</b>, the average score in this thread.</dd>
</dl> <dl> 
<dt><b>CA certificate file (tls_ca_cert_file)</b></dt> 
<dd>The name of file containing all trusted CA certificates used for NNTPS (<b>RFC 8143</b>) connections. If left empty the system default will be used.</dd> 
<dt><b>Transliteration (translit)</b></dt> 
<dd>If ON append //TRANSLIT to the first argument of <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3) to enable transliteration. This means that when a character cannot be represented in the target character set, it can be approximated through one or several similarly looking characters. On systems where this extension doesn't exist, this option is disabled. Default is OFF.</dd> 
<dt><b>How to treat blank lines (trim_article_body)</b></dt> 
<dd>Allows you to select how <b>tin</b> treats blank lines in article bodies. Default is 0. This option does not affect lines within verbatim blocks and is applied before <b>hideline_regex</b>.</dd>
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
<dt><b>Suppress soft hyphens (suppress_soft_hyphens)</b></dt> 
<dd>If ON remove soft hyphens in non verbatim blocks of articles when they are displayed in a UTF-8 locale. The character SOFT HYPHEN (U+00AD) is an invisible format character that merely indicates a preferred intraword line break position. However, some terminal emulators display a space or a hyphen, for example, in the place of the soft hyphen. This setting can be used to improve the display of those articles. Default is OFF.</dd> 
<dt><b>Regex used to highlight _underline_ (underscores_regex)</b></dt> 
<dd>A regular expression that will be applied when reading articles. All matching words are shown in <b>col_markdash</b> or <b>mono_markdash</b>. If <b>underscores_regex</b> is blank, then <b>tin</b> uses a built-in default.</dd> 
<dt><b>Remove ~/.article after posting (unlink_article)</b></dt> 
<dd>If ON remove <i>~/.article</i> after posting. Default is ON.</dd> 
<dt><b>Program that opens URLs (url_handler)</b></dt> 
<dd>The program that will be run when launching URLs in the article viewer using <b>PageViewUrl</b> ('<b>U</b>'). The actual URL will be appended. Default is <b>url_handler.pl</b>.</dd> 
<dt><b>URL highlighting in message body (url_highlight)</b></dt> 
<dd>Enable highlighting URLs in message body. Default is ON.</dd> 
<dt><b>Use ANSI color (use_color)</b></dt> 
<dd>If enabled <b>tin</b> uses ANSI-colors. Default is OFF.</dd> 
<dt><b>Use scroll keys on keypad (use_keypad)</b></dt> 
<dd>Default is OFF.</dd> 
<dt><b>Use mouse in xterm (use_mouse)</b></dt> 
<dd>Allows the mouse button support in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) to be enabled/disabled. Default is OFF.</dd> 
<dt><b>Use slrnface to show ''X-Face:''s (use_slrnface)</b></dt> 
<dd>If enabled <b>tin</b> uses <b>slrnface</b>(1) to interpret the ''X-Face:'' header. For this option to have any effect, <b>tin</b> must be running in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) and <b>slrnface</b>(1) must be in your $<b>PATH</b>. Default is OFF.</dd> 
<dt><b>Use UTF-8 graphics (utf8_graphics)</b></dt> 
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
<dt><b>Regex for begin of a verbatim block (verbatim_begin_regex)</b></dt> 
<dd>A regular expression that <b>tin</b> will use to find the begin of a verbatim block.</dd> 
<dt><b>Regex for end of a verbatim block (verbatim_end_regex)</b></dt> 
<dd>A regular expression that <b>tin</b> will use to find the end of a verbatim block.</dd> 
<dt><b>Detection and display of verbatim blocks (verbatim_handling)</b></dt> 
<dd>Allows you to select how <b>tin</b> treats verbatim blocks in article bodies. Default is 1.</dd>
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
<dt><b>Wildcard matching (wildcard)</b></dt> 
<dd>Allows you to select how <b>tin</b> matches strings. The default is 0 and uses the <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3) notation, which is how this has traditionally been handled. Setting this to 1 allows you to use <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) compatible regular expressions <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) or <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3) (see also <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1) and <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3) or <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3)). You will probably want to update your filter file if you use this regularly. NB: Newsgroup names will always be matched using the <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3) notation.</dd> 
<dt><b>What to display instead of mark (word_h_display_marks)</b></dt> 
<dd>Should the leading and ending stars, slashes, strokes and dashes also be displayed, even when they are highlighting marks?</dd>
</dl> <dl> 
<dt>0</dt> 
<dd><b>no</b></dd> 
<dt>1</dt> 
<dd>yes, <b>display mark</b></dd> 
<dt>2</dt> 
<dd>print a <b>space</b> instead</dd>
</dl> <dl> 
<dt><b>Word highlighting in message body (word_highlight)</b></dt> 
<dd>Enable word highlighting. See <b>word_h_display_marks</b> for the options available. If <b>use_color</b> is enabled the colors specified in <b>col_markdash</b>, <b>col_markslash</b>, <b>col_markstar</b> and <b>col_markstroke</b> are used for word highlighting else the character attributes specified in <b>mono_markdash</b>, <b>mono_markslash</b>, <b>mono_markstar</b> and <b>mono_markstroke</b> are used. Default is ON.</dd> 
<dt><b>Page line wrap column (wrap_column)</b></dt> 
<dd>Sets the column at which a displayed article body should be wrapped. If this value is equal to 0, it defaults to the current screen width. If this value is greater than your current screen width and <b>dont_break_words</b> is unset the part off-screen is not displayed. Thus setting this option to a large value can be used to disable wrapping. If this value is negative the wrap margin is the current screen width plus the given value (as long as the result is still positive, otherwise it will fall back to the current screen width). Default is 0, wrapping at the current screen width.</dd> 
<dt><b>Quote line when crossposting (xpost_quote_format)</b></dt> 
<dd>Format is the same as for <b>news_quote_format</b>, this is used when answering to a crossposting to several groups with no ''Followup-To:'' set.</dd>
</dl> <h3>ATTRIBUTES MENU AND GROUP ATTRIBUTES</h3>
<p><b>tin</b> allows certain attributes to be set on a per group basis. If it exists, the global attributes file, <i>${TIN_LIBDIR:-NEWSLIBDIR}/attributes</i> is read. After that, the user's own attributes file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/attributes</i> is read. The global attributes file is useful for distributing system-wide defaults to new users who have no private attributes file yet.</p>
<p>Note that the <i>scope=&lt;grouplist&gt;</i> line has to be specified before the attributes are specified for that list. All attributes are set to a reasonable default so you only have to specify the attribute that you want to change (e.g., <b>savedir</b>). All toggle attributes are set by specifying ON/OFF. Otherwise, these function exactly the same as their global equivalents. For more details see <b>tin</b>(5).</p>
<p>Attributes can also be changed from the attributes menu which can be accessed by <b>ConfigToggleAttrib</b> ('<b>&lt;TAB&gt;</b>') from the options menu or <b>ScopeSelect</b> ('<b>^J</b>' or '<b>&lt;CR&gt;</b>') from the scopes menu. The attributes menu looks and behaves very similar to the options menu. The title shows the current scope. Attributes set in the current scope are marked with '+' to the left of the attributes number.</p>
<p>If the current scope corresponds exactly to the name of the current group, e.g. after switching to the attributes menu from the options menu using <b>ConfigToggleAttrib</b> ('<b>&lt;TAB&gt;</b>'), attributes that originate from the global attributes file (<i>${TIN_LIBDIR:-NEWSLIBDIR}/attributes</i>) are marked with '!' to the left of the attributes number. This is helpful for identifying such attributes and overriding them if necessary.</p>
<p>Besides the keys for moving around and changing values known from the options menu the attributes menu provides the following command: <b>ConfigResetAttrib</b> ('<b>r</b>') which resets an attribute to a default value.</p> <h3>SCOPES MENU</h3>
<p>The scopes menu (accessible from the options menu with <b>ConfigScopeMenu</b> ('<b>S</b>')) shows all scopes read from the global and local attributes file. Scopes from the global attributes file are marked with <b>scope_marked_global</b> ('<b>!</b>') to the left of the scope number, scopes from the local attributes file are marked with <b>scope_marked_local</b> ('<b> </b>'). When the scopes menu is accessed from the group, thread, or article level, scopes where the current group matches are marked with <b>scope_marked_global_match </b> ('<b>:</b>') for scopes from the global attributes file and with <b>scope_marked_local_match</b> ('<b>*</b>') for scopes from the local attributes file.</p>
<p>In addition to the common moving keys the following commands are available: <b>ScopeSelect</b> ('<b>^J</b>' or '<b>&lt;CR&gt;</b>') enter the attributes menu for the current scope, <b>ScopeEditAttributesFile</b> ('<b>E</b>') edit the local attributes file, <b>ScopeAdd</b> ('<b>a</b>') add a new scope, <b>ScopeDelete</b> ('<b>d</b>') delete the current scope, <b>ScopeMove</b> ('<b>m</b>') move the current scope to a new position, <b>ScopeRename</b> ('<b>r</b>') rename the current scope. Note that delete (<b>ScopeDelete</b>), rename (<b>ScopeRename</b>) and move (<b>ScopeMove</b>) are not available for global scopes. <b>ToggleHelpDisplay</b> ('<b>H</b>') toggles the help mini menu at the bottom of the screen and posting etiquette after composing an article (<b>beginner_level</b>).</p> <h3>SERVERRC MENU</h3>
<p>The serverrc menu (accessible from the options menu with <b>ConfigServerrcMenu</b> ('<b>s</b>')) can be used to change the server specific settings which are stored in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i>. Changing the value of <b>cache_overview_files</b>, <b>compress_overview_files</b> or <b>nntp_pipeline_limit</b> will be become effective immediately for all groups visited after the change. Changing any other values, i.e. <b>add_cmd_line_opts</b> or <b>disabled_nntp_cmds</b>, do require a restart to take effect.</p> <h3>FILTERING ARTICLES</h3>
<p>When there is a subject or an author which you are either very interested in, or find completely uninteresting, you can easily instruct <b>tin</b> to <i>auto-select</i> or <i>auto-kill</i> articles that match <i>rules</i> that you specify. This can be anything from the name of the author to the number of lines in an article.</p>
<p>When <b>tin</b> starts up the user's kill-file <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/filter</i> or the file specified via ''<b>-F</b>'' is read (see also <b>tin</b>(5) ). Each time a newsgroup is entered the rules are applied and articles killed or selected when they meet certain criteria.</p>
<p>The degree to which rules are applied depend on the <b>kill_level</b> tinrc setting. By default killed articles will only be marked read. Adjust <b>kill_level</b> for more aggressive processing. Articles that match an auto-selection rule are marked with a ''*''.</p>
<p>Filtering rules can be manually entered into <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/filter</i> (but don't do this whilst running <b>tin</b> else you will lose your changes) or by using an on-screen menu within <b>tin</b>.</p>
<p>The filtering capabilities of <b>tin</b> have been significantly enhanced over previous versions to include scoring and better pattern matching. It is recommended that you read the file <i>filtering</i> in the <b>tin</b> documentation directory. This file can also be read online at <br/> &lt;http://bzr.tin.org/doc/filtering&gt;.</p>
<p>Note that there are two different ways to match strings (see <b>wildcard</b> tinrc variable): via wildmats or via regular expressions. The later is more complex but offers significantly more options. If you intend to change the matching type from one to the other, the rules in the filter file need to be changed manually first. For switching from wildmats to regexp there is a helper script <b>w2r.pl</b>(1) in the tools dir and online at <br/> &lt;http://bzr.tin.org/tools/w2r.pl&gt;.</p>
<p>As regular expressions do provide options which are not available with wildmats there is no helper script for such a switch. If you switch to regular expressions, stay with them. They are powerful and fast.</p>
<p>The on-screen filtering menu is accessed by pressing <b>MenuFilterKill</b> ('<b>^K</b>') or <b>MenuFilterSelect</b> ('<b>^A</b>') at the Group and Article levels. It allows the user to kill or select an article that matches the current ''Subject:'' line, ''From:'' line or a string entered by the user. The user entered string can be applied to the ''Subject:'', ''From:'', ''Message-ID:'', ''References:'', ''Xref:'' or ''Path:'' line of an article. The filter can be limited to the current newsgroup or it can apply to all newsgroups. Once entered the user can abort the command and not save the new filter, edit the full filter file or save filter.</p> <h3>POSTING ARTICLES</h3>
<p><b>tin</b> allows posting of articles, follow-up to already posted articles and replying direct through mail to the author of an article.</p>
<p>Use the <b>Post</b> ('<b>w</b>') command to post an article to a newsgroup. After entering the post subject the default editor (i.e., <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1)) or the editor specified by the $<b>VISUAL</b> or $<b>EDITOR</b> environment variable will be started and the article can be entered. To crosspost articles simply add a comma and the name of the newsgroup(s) to the end of the ''Newsgroups:'' line at the beginning of the article. After saving and exiting the editor you are asked if you wish to a)bort posting the article, e)dit the article again or p)ost the article to the specified newsgroup(s).</p>
<p>Use the <b>DisplayPostHist</b> ('<b>W</b>') command to display a history of the articles you have posted. The date the article was posted, which newsgroups the article was posted to and the articles subject line are displayed. See the section &quot;POSTING HISTORY LISTING&quot; for more information.</p>
<p>Use the <b>PageFollowupQuote</b> ('<b>f</b>'), <b>PageFollowup</b> ('<b>F</b>') or <b>PageFollowupQuoteHeaders</b> ('<b>^W</b>') command to post a follow-up article to an already posted article. The <b>PageFollowupQuote</b> command will copy the text of the original article into the editor. The <b>PageFollowupQuoteHeaders</b> command will copy the text and all headers of the original article into the editor. The editing procedure is the same as when posting an article with the <b>Post</b> ('<b>w</b>') command.</p>
<p>Use the <b>PageReplyQuote</b> ('<b>r</b>'), <b>PageReply</b> ('<b>R</b>') or <b>PageReplyQuoteHeaders</b> ('<b>^E</b>') command to reply direct through mail to the author of an already posted article. The <b>PageReplyQuote</b> command will copy the text of the original article into the editor. The <b>PageReplyQuoteHeaders</b> command will copy the text and all headers of the original article into the editor. The editing procedure is the same as when posting an article with the <b>Post</b> ('<b>w</b>') command. After saving and exiting the editor you are asked if you wish to abort sending the article via <b>PostAbort</b> ('<b>a</b>'), edit the article again via <b>PostEdit</b> ('<b>e</b>') or send the article to the author via <b>PostSend</b> ('<b>s</b>').</p> <h3>CUSTOMIZING THE ARTICLE QUOTE STRING</h3>
<p>When posting a followup to an article or replying direct to the author of an article via email the text of the article can be quoted. The beginning of the quoted text can contain information about the quoted article (e.g., Name and the Message-ID of the article). If the article has multiple addresses, only the first is evaluated. To allow for different situations, certain information from the article can be used in the quoted string. The following variables are expanded if found in the tinrc variables <b>mail_quote_format</b>, <b>news_quote_format</b> or <b>xpost_quote_format</b>:</p> <pre><b>%A</b>	Address (Email)
<b>%D</b>	Date (uses <b>date_format</b>)
<b>%F</b>	Full address (%N &lt;%A&gt;)
<b>%G</b>	Groupname
<b>%M</b>	Message-ID
<b>%N</b>	Fullname of author
<b>%C</b>	Firstname of author
<b>%I</b>	Initials of author</pre><p>e.g.,</p><pre>mail_quote_format=On %D in %G you wrote:
news_quote_format=In %M, %F wrote:
</pre><p>would expand to:</p><pre>On Tue, 21 Sep 1993 09:45:51 in alt.sources you wrote:
In &lt;abcINN123@example.org&gt;, Joe Bar &lt;joe@example.org&gt; wrote:
</pre><p>The quoted text section of an article is marked by a preceding quote string at the beginning of each quoted line. The default quote string is set to '&gt;_'. The default can be changed by setting the tinrc variable <b>quote_chars</b> to ones own preference. (Note that '_' underline is used to represent a space).</p><h3>MAILING PIPING PRINTING REPOSTING AND SAVING ARTICLES</h3>
<p>The command interface to <b>GroupMail</b>, <b>PageMail</b>, <b>PostMail</b> or <b>ThreadMail</b> ('<b>m</b>'), <b>Pipe</b> ('<b>|</b>'), <b>Print</b> ('<b>o</b>'), <b>PageRepost</b> or <b>GroupRepost</b> ('<b>x</b>') and <b>GroupSave</b>, <b>PageSave</b> or <b>ThreadSave</b> ('<b>s</b>' and <b>GroupAutoSave</b>, <b>PageAutoSave</b> or <b>ThreadAutoSave</b> '<b>S</b>') articles is the same for ease of use.</p>
<p>Auto-saving with <b>*AutoSave</b> ('<b>S</b>') is a special case and operates only on marked articles. They will be processed without any further prompting according to the default save parameters defined in tinrc or by any attributes set for the current group.</p>
<p>Otherwise, the initial prompt will ask you to select which article, thread, hot (auto-selected), regular expression pattern, tagged articles you wish to mail, pipe etc.</p>
<p>Tagged articles must have already been tagged with a <b>*Tag</b> ('<b>t</b>') command. All tagged articles can be untagged by a <b>*Untag</b> ('<b>U</b>') untag command.</p>
<p>If a regular expression pattern is selected you are asked to enter a pattern (e.g., to match all articles subject lines containing 'net News' you enter &quot;net News&quot;). Any articles that match the entered expression will be mailed, piped etc. See also the <b>wildcard</b> tinrc variable for advanced pattern matching options.</p>
<p>Various expansion characters are recognized when entering the directory and file to save to. Environment variables (prefixed with '$') and user home directories (prefixed by '~' or '~username') can be specified. Environment variables can themselves contain other special characters.</p>
<p>To save articles to a mailbox enter '=&lt;mailbox name&gt;' when asked for the save filename. If you enter just '=' then articles will be saved to a mailbox with the name of the current newsgroup (eg, alt.sources). See <b>maildir</b>.</p>
<p>To save in savedir/&lt;news.group.name&gt;/&lt;filename&gt; format enter '+&lt;filename&gt;'. See <b>savedir</b>. Like '+' %G is expanded to the current news.group.name but without <b>savedir</b> prefixed. %P is expanded to the news.group.name with all '.' replaced by '/'.</p>
<p>If saving multiple files at once the filename (if not referring to a mailbox) will be extended by &quot;.num&quot; where &quot;num&quot; is at least a 3-digit number counting up from 1. Environment variables are allowed within a filename (e.g., <i>$SOURCES/dir/filename</i>).</p>
<p>When saving articles you can specify whether the saved files should be post processed. A default process type can be set via <b>post_process_type</b>.</p> <h3>AUTOMATIC MAILING AND SAVING NEW NEWS</h3>
<p><b>tin</b> allows new/unread news articles to be mailed (''<b>-M</b>'' and ''<b>-N</b>'' option) or saved (''<b>-S</b>'' option) in batch mode for later reading. Useful when going on holiday and you don't want to return and find that expire has removed a whole load of unread articles. Best to run via <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) everyday while away, after which you will be mailed a report of which articles were mailed/saved from which newsgroups and the total number of articles mailed/saved. Articles are saved in a private news structure under your <b>savedir</b> directory (default is <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/News</i>). Be careful of using this option if you read a lot of groups because you could overflow your filesystem.</p>
<p>When using ''<b>-S</b>'' together with a given directory to save to (''<b>-s</b>'' option), the same directory must be specified when reading the articles by ''<b>-R</b>''.</p>
<p>If you only want to save some of your groups use the <b>batch_save</b> tinrc variable. Set to ON or OFF in tinrc to enable/disable saving of all groups and then use the <b>batch_save</b> attribute to fine tune which groups you want to have saved. For example, if you want to save most of your groups, then set <b>batch_save</b> to ON in tinrc and selectively turn off the ones you don't want using attributes.</p>
<dl> 
<dt><b>tin -M iain -c -f newsrc.mail</b></dt> 
<dd>(mail any unread articles in newsgroups specified in file newsrc.mail to the local user iain and mark them as read)</dd> 
<dt><b>tin -S -c -f newsrc.save</b></dt> 
<dd>(save any unread articles in newsgroups specified in file newsrc.save and mark them as read)</dd> 
<dt><b>tin -R</b></dt> 
<dd>(read any articles saved by <b>tin -S</b>)</dd>
</dl> <h3>RANGES</h3>
<p>A range is simply a group of items marked using the <b>SetRange</b> (<b>'#'</b>) key. Certain <b>tin</b> commands will operate on a range if one exists rather than just the current item. A range is an expression of the form &lt;min&gt;–&lt;max&gt;, e.g., 10–15 will highlight items 10 through 15 on the current screen. Other than absolute numeric positions, '.' can be used in place of the current cursor position and '$' can be used to mean the highest number available. Entering '0' at the prompt undoes the previously entered range selection. Currently the only commands that understand ranges are <b>GroupMarkThdRead</b> ('<b>K</b>'), <b>MarkArtUnread</b> ('<b>z</b>') and <b>MarkThdUnread</b> ('<b>Z</b>').</p> <h3>NEWSGROUP LISTS &amp; WILDCARDS</h3>
<p>Several places in <b>tin</b> allow you to specify a list of newsgroups. These include command-line groups, (un)subscribe groups, the AUTO[UN]SUBSCRIBE mechanism. The scope= attributes file tag and the filter file group= tag also use the same syntax. <b>tin</b> interprets this variable similarly to <b>rn</b>(1). It contains a list of patterns, separated by commas and possibly prefixed with exclamation points. An exclamation point negates the meaning of a match on this pattern, and can be used to cancel certain matches. See <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3) for details about the understood patterns. Some examples:</p>
<p><i>alt.config,news.*,!news.test</i></p>
<p>Matches alt.config and everything in the 'news' hierarchy except news.test</p>
<p>See the explanation for the $<b>AUTOSUBSCRIBE</b> and $<b>AUTOUNSUBSCRIBE</b> variables for further examples.</p> <h3>INTERACTIVE SEARCH</h3>
<p>Depending on the setting of the <b>wildcard</b> tinrc variable there are currently a few limitations for interactive searches <b>SearchSubjF</b> ('<b>/</b>'), <b>SearchSubjB</b> ('<b>?</b>'), <b>SearchAuthF</b> ('<b>a</b>'), <b>SearchAuthB</b> ('<b>A</b>'), <b>SearchBody</b> ('<b>B</b>') and <b>SearchRepeat</b> ('<b>\</b>') one should be aware of.</p>
<p>Wildmat searches automatically enclose the search string in asterisks ('*'), simulating substring searches. This behavior is fixed and cannot be altered.</p>
<p>Regex searches automatically replace spaces (' ') and/or tabs ('\t') in the search string with the '\s' meta-character, which matches any whitespace character. This behavior cannot be prevented. Also regex searches are case insensitive by default. To enforce case sensitivity, prefix the search pattern by one of the following: '<b>(?^)</b>' or '<b>(?-i)</b>'.</p>
<p>If Unicode normalization is available, search patterns are normalized according to the <b>normalization_form</b> tinrc variable.</p> <h3>SIGNATURES</h3>
<p><b>tin</b> will recognize a signature in either <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.signature</i> or <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i>. If <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.signature</i> exists, then the signature will be pulled into the editor for mail commands only. A signature in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.signature</i> will not be pulled into the editor for posting commands since <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1) will append the signature itself.</p>
<p>A signature in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i> will be pulled into the editor for both posting and mailing commands.</p>
<p>The following is an example of a <i>.Sig</i> file:</p> <pre>NAMES  Joe Bar &lt;joe@example.org&gt;
SNAIL  Musterweg 12, 99999 Notreal, Germany
</pre> <p><b>tin</b> also has the capability to generate random signatures on a per-newsgroup basis if so desired. The way to accomplish this is to specify the default signature or the group attribute sigfile as a directory. If for example the sigfile path is <i>/usr/iain/.sigs</i> and <i>.sigs</i> is a directory then <b>tin</b> will select a random signature from any file that is in the directory <i>.sigs</i> (note: one signature per numbered file). A random signature can also consist of a fixed part signature that can contain your name, address etc. followed by the random sig. The fixed part of the random sig is read from the file <i>$HOME/.sigfixed</i>.</p> <h3>CUSTOMIZING THE SCREEN FORMAT</h3>
<p>The look of the Selection, Group and Thread level can be customized via format strings. These format strings define the content and the position of each element on the screen. Variables are used within the format strings as placeholders. If the article has multiple addresses, only the first is evaluated. The following variables are available:</p>

<pre><b>%D</b>        date
<b>%F</b>        from, name and/or address
<b>%G</b>        newsgroup name
<b>%I</b>        initials
<b>%L</b>        line count
<b>%M</b>        message-id
<b>%R</b>        number of responses in thread
<b>%S</b>        score
<b>%T</b>        thread tree
<b>%U</b>        unread count
<b>%d</b>        newsgroup description
<b>%f</b>        newsgroup flag
<b>%m</b>        article marks
<b>%n</b>        current group/thread/article number
<b>%s</b>        subject
<b>%%</b>        %</pre><p>Not all variables can be used in each level. The following table provides an overview:</p>

<pre>	<b>select_format</b>	<b>group_format</b>	<b>thread_format</b>
<b>%D</b>		X	X
<b>%F</b>		X	X
<b>%G</b>	X
<b>%I</b>		X	X
<b>%L</b>		X	X
<b>%M</b>		X	X
<b>%R</b>		X
<b>%S</b>		X	X
<b>%T</b>			X
<b>%U</b>	X
<b>%d</b>	X
<b>%f</b>	X
<b>%m</b>		X	X
<b>%n</b>	X	X	X
<b>%s</b>		X
<b>%%</b>	X	X	X</pre><p>Defaults for the format strings:</p>

<pre><b>select_format</b>:	&quot;<b>%f %n %U  %G  %d</b>&quot;
<b>group_format</b>:	&quot;<b>%n %m %R %L  %s  %F</b>&quot;
<b>thread_format</b>:	&quot;<b>%n %m  [%L]  %T  %F</b>&quot;</pre><p><b>show_description</b> controls whether the newsgroup description is shown or not. The description can also be toggled with <b>SelectToggleDescriptions</b> ('<b>d</b>').</p>
<p>The information displayed with '<b>%F</b>' depends on the value of <b>show_author</b>. <b>GroupToggleSubjDisplay</b> resp. <b>ThreadToggleSubjDisplay</b> ('<b>d</b>') switches through all available options.</p>
<p>For date representation '<b>%D</b>' uses <b>date_format</b>. It is possible to specify a different date format in round brackets (e.g., '<b>%(%d %b %y %H:%M)D</b>'). See <b>date_format</b> for more details.</p>
<p>The length of each item (except '<b>%%</b>') can be defined with a positive number after the '<b>%</b>'. The following example displays the score in the thread level 10 characters wide: '<b>%10S</b>'.</p>
<p>If the newsgroup name is displayed together with the newsgroup description, the width of the newsgroup name can be controlled via an optional comma separated second value (e.g., '<b>%60,20G</b>'). It is valid to omit the first value (e.g., ('<b>%,20G</b>')). If no second value is given, <b>tin</b> uses a default value of 32.</p>
<p>Some variables do have a default width which may lead to truncation. Truncation for variables which contain only numbers happens by dividing the value with a sufficient power of ten and adding a SI suffix to the result, that is the variable holds a value of 54321 and the width for the variable is 4 the result will be &quot;54 k&quot;. If that's undesired you have to specify a larger width manually, e.g., '<b>%6n</b>'. Here is an overview of the defaults:</p>

<pre>Variable	width
<b>%I</b>	 3
<b>%L</b>	 4
<b>%M</b>	10
<b>%R</b>	 3
<b>%S</b>	 6
<b>%U</b>	 5
<b>%n</b>	 4</pre><p>If no length is given for '<b>%D</b>', the length is determined by the format string for the date and the date of the current day. If the date format string contains weekdays or months names it may happen that the date is longer than determined in the first pass. In this case, the date is truncated before display. This occurs, for example, if the current month is May and the article to which the date is displayed was posted in December. In such cases it might be useful to determine the maximum length manually and specify the length in the format string.</p>
<p>In case the format string contains '<b>%G</b>' and '<b>%d</b>' and no length are given, <b>tin</b> determines the longest newsgroup name and uses this length for '<b>%G</b>'. The remaining space will be used for '<b>%d</b>'.</p>
<p>When the format string contains the specifier '<b>%F</b>' and '<b>%s</b>' resp. '<b>%T</b>' and no length is given, '<b>%F</b>' will use one third and '<b>%s</b>' resp. '<b>%T</b>' will use two third of the available space.</p>
<p>In addition, a minimum or a maximum screen width can be defined for each item (except '<b>%%</b>'). In this case, the item will only be displayed when the screen is wider resp. smaller than specified. This comes in handy to not overload a small screen but have maximum information on a large screen. The minimum screen width has to be specified by a positive number preceded by an '<b>&gt;</b>', the maximum screen width has to be specified by a positive number preceded by an '<b>&lt;</b>'. In the following example <b>tin</b> will display the score only if the screen is wider than 100 characters: '<b>%&gt;100S</b>'.</p>
<p>If both the length and the minimum or maximum screen width should be specified for an item, the length must be the first parameter and the minimum or maximum screen width must be the second one. The following example displays the score with a length of 10 characters only if the screen is wider than 100 characters: '<b>%10&gt;100S</b>'. A second length can be specified for '<b>%F</b>' and '<b>%s</b>' resp. '<b>%T</b>', separated by a colon, which is used if the minimum or maximum screen width is not reached. If no length is specified after the colon, the item is displayed even if the minimum screen width is not reached and the length is calculated as if no minimum (or maximum) screen width had been specified. In the following example <b>tin</b> will display the subject with a length of 60 characters if the screen is wider than 100 characters, otherwise a length of 40 characters is used: '<b>%60&gt;100:40s</b>'.</p>
<p>The look of the Attachment level and the mime, uue and yenc header at Page level can be customized too via format strings. The following variables are available:</p>

<pre><b>%C</b>        Charset
<b>%c</b>        Like %C but with description
<b>%D</b>        Line count
<b>%d</b>        Like %D but with description
<b>%E</b>        Content encoding
<b>%e</b>        Like %E but with description
<b>%F</b>        Current YENC part
<b>%f</b>        Like %F but with description
<b>%G</b>        Total number of YENC parts
<b>%g</b>        Like %G but with description
<b>%I</b>        Complete/incomplete UUE/YENC part indicator
<b>%L</b>        Language
<b>%l</b>        Like %L but with description
<b>%N</b>        Name
<b>%n</b>        Like %N but with description
<b>%S</b>        Content subtype
<b>%s</b>        Like %S but with description
<b>%T</b>        Content type
<b>%t</b>        Like %T but with description
<b>%V</b>        Size of the current YENC part in bytes
<b>%v</b>        Like %V but with description
<b>%W</b>        Total size of all YENC parts in bytes
<b>%w</b>        Like %W but with description
<b>%X</b>        CRC checksum of current yenc part
<b>%x</b>        Like %X but with description
<b>%Z</b>        Size in bytes
<b>%z</b>        Like %Z but with description
<b>%%</b>        %</pre><p>Not all items can be used in each variable. The following table provides an overview:</p>

<table> <tr> <td><b></b></td> <td><b>attachment_format</b></td> <td><b>page_mime_format</b></td> <td><b>page_uue_format</b></td> <td><b>page_yenc_format</b></td> </tr> <tr> <td><b>%C</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;"></td> </tr> <tr> <td><b>%c</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;"></td> </tr> <tr> <td><b>%D</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%d</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%E</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%e</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%F</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%f</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%G</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%g</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%I</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%L</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;"></td> </tr> <tr> <td><b>%l</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;"></td> </tr> <tr> <td><b>%N</b></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%n</b></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%S</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%s</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%T</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%t</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%V</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%v</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%W</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%w</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%X</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%x</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%Z</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%z</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr> <tr> <td><b>%%</b></td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> <td style="text-align: center;">X</td> </tr>
</table>
<p>By default, the string is not truncated. If it exceeds the screen width, it is wrapped. If the % sign is followed by an exclamation mark ('!') for uppercase letters, the element is omitted if there is not enough space. If the % sign is followed by an asterisk ('*') for a lowercase letter, the description is omitted if there is not enough space. If the % sign is followed by an exclamation mark ('!') for a lowercase letter, the description is omitted first and then the content. The shortening is always from right to left, first the description is omitted and when no more description is displayed, the content is omitted. If %T and %S, %F and %G or %V and %W follow each other directly a '/' will be inserted in between. %Z will always have one decimal point and may have a one letter bi-suffix.</p>
<p>Defaults for the format strings:</p>

<pre><b>attachment_format</b>:	&quot;<b>%T%S%E%C%d</b>&quot;
<b>page_mime_format</b>:		&quot;<b>[-- %T%S%*n%z%*l%!c%!d%*e --]</b>&quot;
<b>page_uue_format</b>:		&quot;<b>[-- %T%S%*n%I%!d%*e --]</b>&quot;
<b>page_yenc_format</b>:		&quot;<b>[-- %*N%!d%I [%F%G]%V%W%X --]</b>&quot;</pre> <h3>TIPS AND TRICKS</h3>
<p><b>tin</b> can be pretty much be navigated by using the four cursor keys. The left arrow key goes up a level, the right arrow key goes down a level, the up arrow key goes up a line and the down arrow key goes down a line.</p>
<p>The following newsgroups provide useful information concerning news software: <br/> —news.software.readers (info. about news user agents tin, rn, nn, slrn etc.) —news.software.nntp (info. about NNTP) —news.answers (Frequently Asked Questions (FAQ) about many different themes)</p>
<p>Many prompts within <b>tin</b> offer a default choice that the cursor is positioned on. By pressing '<b>&lt;CR&gt;</b>' the default value is taken. Most prompts can be aborted by pressing '<b>&lt;ESC&gt;</b>'.</p>
<p>When <b>tin</b> is run in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) it will resize itself each time the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x) is resized.</p>
<p><b>tin</b> will reread the <i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i> file at set intervals (<b>reread_active_file_secs</b>) to show any newly arrived news.</p>
<p>If you find large number of new newsgroups cluttering up your screen, pressing <b>SelectToggleReadDisplay</b> ('<b>r</b>') will make them go away.</p> <h3>XTERM BUTTONS</h3>
<p>If the environment variable <b>$TERM</b> is set to <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x), then button pressing can be used to select groups and articles. In this discussion, the buttons are assumed to be assigned conventionally (i.e., Button1 is the left button).</p>
<p>In general (i.e., for the group, thread and article menus),</p>
<dl> 
<dt>Button1 (left)</dt> 
<dd>enters next (lower) level if you click on an article, otherwise pages down.</dd> 
<dt>Button2 (center)</dt> 
<dd>returns to the previous (upper) level if you click on an article, otherwise pages up.</dd> 
<dt>Button3 (right)</dt> 
<dd>positions on the article line under mouse cursor, or pages down if you've clicked outside the list of articles.</dd>
</dl>
<p>In the group selection menu, if the mouse is pointing at a group then:</p>
<dl> 
<dt>left button</dt> 
<dd>moves to and selects the group pointed at, just like <b>SelectReadGrp</b> ('<b>&lt;CR&gt;</b>').</dd> 
<dt>center button</dt> 
<dd>quits the program, just like <b>Quit</b> ('<b>q</b>').</dd> 
<dt>right button</dt> 
<dd>moves to the group pointed at.</dd>
</dl>
<p>In the article menu, if the mouse is pointing at an article (or thread) then:</p>
<dl> 
<dt>left button</dt> 
<dd>reads the article pointed at, just like <b>GroupReadBasenote</b> ('<b>&lt;CR&gt;</b>'), or the thread, just like <b>GroupListThd</b> ('<b>l</b>').</dd> 
<dt>center button</dt> 
<dd>exits the menu, catching up on the group if you have <b>group_catchup_on_exit</b> set in your configuration, just like <b>Quit</b> ('<b>q</b>').</dd> 
<dt>right button</dt> 
<dd>moves to the article (or thread) pointed at.</dd>
</dl>
<p>In the thread menu, if the mouse is pointing at an article then:</p>
<dl> 
<dt>left button</dt> 
<dd>reads article pointed at, just like <b>ThreadReadArt</b> ('<b>&lt;CR&gt;</b>').</dd> 
<dt>center button</dt> 
<dd>exits the menu, catching up on the thread if you have <b>thread_catchup_on_exit</b> set in your configuration, just like <b>Quit</b> ('<b>q</b>').</dd> 
<dt>right button</dt> 
<dd>moves to the article pointed at.</dd>
</dl>
<p>In other menus and areas button pressing reverts back to usual cut and paste of <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x), but after one click of any button.</p> <h3>INDEX FILES</h3>
<p>If your news server supports NOV index files (see <b>newsoverview</b>(5), most modern installations will) and you have a fast connection to your news server then this section can be ignored.</p>
<p>If your news server doesn't support NOV index files or you have a very slow connection to your news server then <b>tin</b> can cache the index for each newsgroup if <b>cache_overview_files</b> is set to ON. Note that this cache can use up large amounts of disk space if you read a lot of groups and/or high traffic groups. To reduce the amount of disk space used, <b>compress_overview_files</b> can be set to ON. Be aware that the use of <b>getart_limit</b> will disable <b>cache_overview_files</b>.</p>
<p>Each user creates/updates his/her own index files that are stored in <i>${TIN_INDEX_NEWSDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.news/</i>. If you are reading via NNTP then the news server name will be appended to keep the indexes for different servers separate. If you are reading off the local spool and local overview files already exist then turning on caching will have no effect. Likewise unless you see significant delays entering a group when reading via NNTP then turning on caching will have little or no effect.</p>
<p>Entering a group the first time tends to be slow because the index file must be built from scratch. To alleviate the slowness start <b>tin</b> to create all index files for the groups you subscribe to with <b>tin -u -v</b> and go for a coffee. Subsequent readings of a group will only need to do incremental updating of the index file and will be much faster as only new articles will need to be cached.</p>
<p>As indexing might take some time you may want to run <b>tin</b> from the system batcher <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) with the ''<b>-u</b>'' option:</p>
 <pre>30 6 * * * /usr/local/bin/tin -u
</pre> <p>If you are low on local disk space you should consider to manually purge cached data for groups you are not reading anymore with something like:</p>
 <pre>find ${TIN_INDEX_NEWSDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.news* \
-type f -name &quot;[0-9]*.[0-9]&quot; -atime +28 | xargs rm -f
</pre> <h2>FILES</h2>
<p>For a detailed description see <b>tin</b>(5).</p>
<p><i>$MAILCAPS</i> <br/> <i>~/.mailcap</i> <br/> <i>/etc/mailcap</i> <br/> <i>/usr/etc/mailcap</i> <br/> <i>/usr/local/etc/mailcap</i> <br/> <i>/etc/mail/mailcap</i></p>
<p><i>/etc/news/server</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.cancelsecret</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.mime.types</i> <br/> <i>/etc/mime.types</i> <br/> <i>/etc/tin/mime.types</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsauth</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i></p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/.oldnewsrc</i></pre>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.signature</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.Sig</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.sigfixed</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/.inputhistory</i></p>
<p><i>${TIN_INDEX_MAILDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.mail/</i></p>

<pre><i>${TIN_INDEX_NEWSDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.news${NNTPSERVER:+&quot;-$NNTPSERVER&quot;}/</i></pre>
<p><i>${TIN_INDEX_SAVEDIR:-&quot;${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin&quot;}/.save/</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/active.mail</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/active.save</i></p>
<p><i>/etc/tin/attributes</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/attributes</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/filter</i></p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/keymap${${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}:+&quot;.${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}&quot;}</i>
<i>/etc/tin/keymap${${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}:+&quot;.${LC_ALL:-&quot;${LC_MESSAGES:-&quot;${LC_CTYPE:-&quot;$LANG&quot;}&quot;}&quot;}&quot;}</i></pre>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/mailgroups</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/newsrctable</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/posted</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/Mail/posted</i></p>
<p><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/postponed.articles</i></p>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/motd</i></pre>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/msglog</i></pre>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/newsgroups</i></pre>

<pre><i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i></pre>
<p><i>/etc/tin/tinrc</i> <br/> <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/tinrc</i></p>
<p><i>/etc/tin/tin.defaults</i></p>
<p><i>/usr/local/share/locale/${LC_MESSAGES}/LC_MESSAGES/tin.mo</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}&quot;/&quot;${TIN_ACTIVEFILE:-active}</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/active.times</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/newsgroups</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/organization</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/overview.fmt</i></p>
<p><i>${TIN_LIBDIR:-NEWSLIBDIR}/subscriptions</i></p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TINRC</b></dt> 
<dd>Define this variable if you want to specify command-line options that <b>tin</b> should be started with to save typing them each time it is started. The contents of the environment variable are added to the front of the command-line options before it is parsed therefore allowing an option specified on the command-line to override the same option specified in the environment.</dd> 
<dt><b>TIN_HOMEDIR</b></dt> 
<dd>Define this variable if you do not want the <i>.tin</i> directory in <i>$HOME/</i>. E.g., if you want all <b>tin</b>'s private files in <i>/tmp/.tin</i> you would set $<b>TIN_HOMEDIR</b> to <i>/tmp</i>.</dd> 
<dt><b>TIN_INDEX_NEWSDIR</b></dt> 
<dd>Define this variable if you do not want the <i>.news</i> directory in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/</i>. E.g., if you want all <b>tin</b>'s news index files in <i>/tmp/.news</i> you would set $<b>TIN_INDEX_NEWSDIR</b> to <i>/tmp</i>.</dd> 
<dt><b>TIN_INDEX_MAILDIR</b></dt> 
<dd>Define this variable if you do not want the <i>.mail</i> directory in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/</i>. E.g., if you want all <b>tin</b>'s mail index files in <i>/tmp/.mail</i> you would set $<b>TIN_INDEX_MAILDIR</b> to <i>/tmp</i>.</dd> 
<dt><b>TIN_INDEX_SAVEDIR</b></dt> 
<dd>Define this variable if you do not want the <i>.save</i> directory in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/</i>. E.g., if you want all <b>tin</b>'s save index files in <i>/tmp/.save</i> you would set $<b>TIN_INDEX_SAVEDIR</b> to <i>/tmp</i>.</dd> 
<dt><b>TIN_LIBDIR</b></dt> 
<dd>Define this variable if you want to override the <b>NEWSLIBDIR</b> path that was compiled into the <b>tin</b> binary, default is <i>/usr/lib/news</i>. If <b>tin</b> is running in NNTP mode setting this variable has no effect.</dd> 
<dt><b>TIN_SPOOLDIR</b></dt> 
<dd>Define this variable if you want to override the <b>SPOOLDIR</b> path that was compiled into the <b>tin</b> binary, default is <i>/var/spool/news</i>. If <b>tin</b> is running in NNTP mode setting this variable has no effect.</dd> 
<dt><b>TIN_NOVROOTDIR</b></dt> 
<dd>Define this variable if you want to override the <b>NOVROOTDIR</b> path that was compiled into the <b>tin</b> binary, default is <b>SPOOLDIR</b> (see above). If <b>tin</b> is running in NNTP mode setting this variable has no effect.</dd> 
<dt><b>TIN_NOVFILENAME</b></dt> 
<dd>Define this variable if you want to override the <b>OVERVIEW_FILE</b> filename that was compiled into the <b>tin</b> binary, default is <i>.overview</i>. If <b>tin</b> is running in NNTP mode setting this variable has no effect.</dd> 
<dt><b>TIN_ACTIVEFILE</b></dt> 
<dd>Define this variable if you want to override the <b>NEWSLIBDIR/active</b> path that was compiled into the <b>tin</b> binary. If <b>tin</b> is running in NNTP mode setting this variable has no effect. If $<b>TIN_LIBDIR</b> is set it is prepended to $<b>TIN_ACTIVEFILE</b>.</dd> 
<dt><b>NNTPSERVER</b></dt> 
<dd>The default NNTP server to remotely read news from. This variable only needs to be set if the ''<b>-r</b>'' command-line option is specified and the file <i>/etc/news/server</i> does not exist. The ''<b>-g</b>'' command line option overrides $<b>NNTPSERVER</b>.</dd> 
<dt><b>NNTPPORT</b></dt> 
<dd>The NNTP TCP-port to read news from. This variable only needs to be set if the TCP-port is not 119 (the default). The ''<b>-p</b>'' command-line option does override $<b>NNTPPORT</b>.</dd> 
<dt><b>NNTPSPORT</b></dt> 
<dd>The NNTPS TCP-port to read news from. This variable only needs to be set if the TCP-port is not 563 (the default). The ''<b>-p</b>'' and ''<b>-T</b>'' command-line options do override $<b>NNTPSPORT</b>.</dd> 
<dt><b>DISTRIBUTION</b></dt> 
<dd>Set the article header field ''Distribution:'' to the contents of the variable instead of the system default.</dd> 
<dt><b>ISO2ASC</b></dt> 
<dd>Set the ISO to ASCII charset decoding table character to use in decoding an article text. Values can range from -1 to 5.</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>no conversion</dd> 
<dt><b>0</b></dt> 
<dd>universal table for many languages</dd> 
<dt><b>1</b></dt> 
<dd>single-spacing universal table</dd> 
<dt><b>2</b></dt> 
<dd>table for Danish, Dutch, German, Norwegian and Swedish</dd> 
<dt><b>3</b></dt> 
<dd>table for Danish, Finnish, Norwegian and Swedish using the appropriate ISO 646 variant</dd> 
<dt><b>4</b></dt> 
<dd>table with <b>RFC 1345</b> codes in brackets</dd> 
<dt><b>5</b></dt> 
<dd>table for printers that allow overstriking with backspace</dd>
</dl> <dl> 
<dt><b>ORGANIZATION</b></dt> 
<dd>Set the article header field ''Organization:'' to the contents of the variable instead of the system default. If it points to a readable file a random line from that file will be used. If reading news on an Apollo DomainOS machine the environment variable $<b>NEWSORG</b> has to be used instead of $<b>ORGANIZATION</b>.</dd> 
<dt><b>NEWSORG (DomainOS)</b></dt> 
<dd>DomainOS specific, same as $<b>ORGANIZATION</b> on other OSs (see above).</dd> 
<dt><b>REPLYTO</b></dt> 
<dd>Set the article header field ''Reply-To:'' to the return address specified by the variable. This is useful if you wish to receive replies at a different address.</dd> 
<dt><b>NAME</b></dt> 
<dd>Overrides the full name given in the gecos-field in <i>/etc/passwd</i>, see also <b>mail_address</b>.</dd> 
<dt><b>REALNAME</b></dt> 
<dd>Same as $<b>NAME</b> but with lower priority.</dd> 
<dt><b>HOME</b></dt> 
<dd>Pathname of the user's home directory. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more info.</dd> 
<dt><b>MAILER</b></dt> 
<dd>This variable has precedence over the default mailer that is used in all mailing operations within <b>tin</b>.</dd> 
<dt><b>MAIL</b></dt> 
<dd>Full path to the user's mailbox.</dd> 
<dt><b>MAILPATH</b></dt> 
<dd>A colon-separated list of filenames which are checked for new mail. This overrides the $<b>MAIL</b> variable.</dd> 
<dt><b>MAILDIR</b></dt> 
<dd>Full path to the user's maildir folder. This is only evaluated if neither $<b>MAILPATH</b> nor $<b>MAIL</b> are set.</dd> 
<dt><b>VISUAL</b></dt> 
<dd>This variable has precedence over the default editor (i.e., <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1)) that is used in all editing operations within <b>tin</b> (e.g., posting, replying, follow-ups, ...). Evaluation order is <i>${VISUAL:-&quot;${EDITOR:-vi}&quot;}</i>. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more info.</dd> 
<dt><b>EDITOR</b></dt> 
<dd>If $<b>VISUAL</b> is unset, then this variable is looked up for a default editor. If $<b>EDITOR</b> and $<b>VISUAL</b> are both unset, <b>tin</b> uses the systems default editor (i.e., <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1) on UNIX-systems). See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more info.</dd> 
<dt><b>AUTOSUBSCRIBE</b></dt> 
<dd>A new group is checked against the list of patterns; if it matches, <b>tin</b> subscribes the user to the group without further query. See the section &quot;NEWSGROUP LISTS &amp; WILDCARDS&quot; for an explanation of the valid syntax. For example, setting <p><i>AUTOSUBSCRIBE=comp.os.unix.*,talk.*,!talk.politics.*</i></p> <p>will automatically subscribe the user to all new groups in the comp.os.unix hierarchy, and all talk groups other than talk.politics groups (which will be queried for as usual). Of course this does not work if <b>tin</b> is started with the ''<b>-X</b>'' command-line switch.</p> </dd> 
<dt><b>AUTOUNSUBSCRIBE</b></dt> 
<dd>Is handled like the $<b>AUTOSUBSCRIBE</b> variable, but groups matching the list are unsubscribed from without further query. For example, setting <p><i>AUTOUNSUBSCRIBE=alt.flame.*,u*,!uk.*</i></p> <p>will automatically unsubscribe the user from all new alt.flame groups and all groups starting with u (university groups) other than UK groups (which will be queried for as usual).</p> </dd> 
<dt><b>TMPDIR</b></dt> 
<dd>A pathname of a directory made available for <b>tin</b> to create temporary files.</dd> 
<dt><b>MAILCAPS</b></dt> 
<dd>This variable can be used to override the default path search for <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) files. See also <b>tin</b>(5).</dd> 
<dt><b>NOMETAMAIL</b></dt> 
<dd>Set this variable to disable the use of <b>metamail</b>(1) or a replacement (e.g., metamutt).</dd> 
<dt><b>MM_CHARSET</b></dt> 
<dd>MIME character set used if not configured via the tinrc variable <b>mm_charset</b>.</dd> 
<dt><b>ISPELL</b></dt> 
<dd>Set this variable to point to <b>ispell</b>(1) or a replacement and its cmd-line options.</dd> 
<dt><b>PGPOPTS</b></dt> 
<dd>Define any additional options that you wish to pass to your <b>pgp</b>(1) or <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) program.</dd> 
<dt><b>PGPPATH</b></dt> 
<dd>Override the name of the <b>pgp</b>(1) directory in $<b>HOME</b> that holds your keys etc..</dd> 
<dt><b>GNUPGHOME</b></dt> 
<dd>Override the name of the <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) directory in $<b>HOME</b> that holds your keys etc..</dd> 
<dt><b>LC_CTYPE</b></dt> 
<dd>This variable determines the <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) category for character handling functions. Usually it determines the character classes for pattern matching character classification and case conversion. Currently this is not true for <b>tin</b> (which temporary unsets $<b>LC_CTYPE</b> right before any match is done to avoid confusion). Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>][<i>@modifier</i>]. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>Formats of informative and diagnostic messages and interactive responses. Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>][<i>@modifier</i>]. See <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) and <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LC_NUMERIC</b></dt> 
<dd>Numeric value formats. Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>][<i>@modifier</i>]. See <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) and <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LC_TIME</b></dt> 
<dd>Date and time formats. Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>][<i>@modifier</i>]. See <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) and <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LC_ALL</b></dt> 
<dd>This variable overrides the value of the $<b>LANG</b> variable and any other $<b>LC_</b> variable. Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>]. See <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) and <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LANG</b></dt> 
<dd>This variable determines the <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5) category for any category not specifically selected with a variable starting with $<b>LC_</b>. Its value should be of the form <i>language</i>[<i>_territory</i>][<i>.codeset</i>]. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>This variable defines a priority list for translations. Whenever a translation is not available the next language from the list is tried. Its value should be of the form <i>language:language[:language]</i>. Requires $<b>LC_ALL</b> or $<b>LANG</b> to be set. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>COLUMNS</b></dt> 
<dd>A decimal integer &gt; 0 used to indicate the user's preferred width in column positions for the terminal screen or window. If this variable is unset or null, the implementation determines the number of columns, appropriate for the terminal or window. When $<b>COLUMNS</b> is set, any terminal-width information implied by $<b>TERM</b> will be overridden. Users and portable applications should not set $<b>COLUMNS</b> unless they wish to override the system selection and produce output unrelated to the terminal characteristics.</dd> 
<dt><b>LINES</b></dt> 
<dd>A decimal integer &gt; 0 used to indicate the user's preferred number of lines on a page or the vertical screen or window size in lines. A line in this case is a vertical measure large enough to hold the tallest character in the character set being displayed. If this variable is unset or null, the implementation determines the number of lines, appropriate for the terminal or window. When $<b>LINES</b> is set, any terminal-height information implied by $<b>TERM</b> will be overridden. Users and portable applications should not set $<b>LINES</b> unless they wish to override the system selection.</dd> 
<dt><b>TERM</b></dt> 
<dd>The type of terminal in use. This is used when looking up termcap sequences. See <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5) for more information.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>Display name, pointing to the X server; required for xface.</dd> 
<dt><b>WINDOWID</b></dt> 
<dd>Used for determining terminal's X window id; required for xface. Should be set by the terminal emulator.</dd> 
<dt><b>SHELL</b></dt> 
<dd>The pathname of the user's login shell. Used to set <b>default_shell_command</b>.</dd> 
<dt><b>XDG_RUNTIME_DIR</b></dt> 
<dd>The pathname of the user's dir to put non-essential run time files into.</dd>
</dl> <h2>SIGNALS</h2>
<p><b>tin</b> handles a couple of signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Terminate gracefully.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Terminate gracefully.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Terminate gracefully but do not restore terminal (tty).</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Write out <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.newsrc</i>-file.</dd>
</dl> <h2>SECURITY</h2>
<p>If <b>tin</b> is started in debug mode (''<b>-D</b> <i>level</i>'') it will create world readable files in <b>$TMPDIR</b> which may contain sensitive data like the users NNTP password in clear text (if running verbose). On multiuser-systems <b>$TMPDIR</b> should be set to a safe location before starting <b>tin</b> in (verbose) debug mode (e.g., <b>TMPDIR=$HOME tin -vD NNTP</b>).</p>
<p>Using the ''<b>-k</b>'' option to skip certificate verification makes the session insecure as the server's certificate is not checked; avoid this option whenever possible.</p>
<p>If the server does not initially require authentication but supports compression and compression is requested, <b>tin</b> will exit when authentication is required later on. Using the ''<b>-A</b>'' command-line option in conjunction with ''<b>-C</b>'' circumvents this behavior.</p> <h2>CONFORMING TO</h2>
<p><b>tin</b> does conform to the Base Definitions volume of IEEE Std 1003.1-2008, Section 12, Utility Conventions (Utility Argument Syntax, Utility Syntax Guidelines).</p> <h2>NOTES</h2>
<p>Regular expression support is provided by the PCRE library package <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) or <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3) which is open source software, written by Philip Hazel, and copyright © by the University of Cambridge, England. <br/> &lt;https://www.pcre.org/&gt;</p> <h2>CAVEATS</h2>
<p>Any existing global configuration files in <i>/etc/tin/</i> are not updated automatically, as an ordinary user normally has no write permission at that location.</p>
 <h2>BUGS</h2>
<p><b>CNews NNTPd</b>, <b>noffle</b>(1) (&lt;= V1.0-pre5) and <b>NewsCache</b> (&lt;= V1.1.91) can't handle pipelined GROUP commands (<b>RFC 3977</b>). If you run into trouble with any of the mentioned historical servers set <b>nntp_pipeline_limit</b> in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i> to 1.</p>
<p>Early versions of <b>NNTPCache</b> (&lt;= 2.3.2) and <b>Leafnode</b> (&lt;= 1.6) had a buggy LISTGROUP implementation. If you run into trouble with any of the mentioned historical servers use the ''<b>-n</b>'' command-line flag (or disable LISTGROUP via <b>disabled_nntp_cmds</b> in <i>${TIN_HOMEDIR:-&quot;$HOME&quot;}/.tin/$NNTPSERVER/serverrc</i>).</p>
<p>Using the ''<b>-C</b>'' (COMPRESS) flag with <b>INN nnrpd</b> versions between 2.6.1 and 2.7.1 (both incl.) may cause <b>tin</b> to hang and later timeout when used in conjunction with the ''<b>-n</b>'' flag or when posting. This has been fixed in <b>INN nnrpd</b> version 2.7.2. As a workaround simply don't use ''<b>-C</b>''.</p>
<p>Before mailing a bug-report to &lt;tin-bugs@tin.org&gt; please check if you are using the latest (stable) release, and if not, please upgrade first! Have a look at the doc/TODO file for known bugs. If you still think you've found a bug, please use the <b>BugReport</b> ('<b>R</b>') function and write in English. Please do NOT enclose a core-file in your bug-report until we request it.</p> <h2>HISTORY</h2>
<p><b>tin</b> is based on the <b>tass</b>(1) newsreader that was developed by Rich Skrenta and posted to alt.sources in March 1991; its first version was released on August 23rd 1991. <b>tass</b>(1) itself was heavily influenced by notesfiles a public domain UNIX version of PLATO Notes, developed at the University of Illinois by Ray Essick and Rob Kolstad in 1982. For a version overview see <br/> &lt;http://www.tin.org/history.html&gt;.</p> <h2>CREDITS</h2>
<dl> 
<dt>Rich Skrenta</dt> 
<dd>author of <b>tass</b>(1) v3.2 which this newsreader used as its base.</dd> 
<dt>Bill Davidsen</dt> 
<dd>author of envarg.c environment variable reading routine.</dd> 
<dt>Mike Gleason</dt> 
<dd>author of sigfile.c random signature generation routines.</dd> 
<dt>Markus Kuhn &lt;Markus.Kuhn@cl.cam.ac.uk&gt;</dt> 
<dd>author of langinfo.c, charset.c and iso2asc.txt ISO-8859-1 documentation.</dd> 
<dt>Arnold D. Robbins</dt> 
<dd>author of strftime.c date formatting routine.</dd> 
<dt>Rich Salz</dt> 
<dd>author of wildmat.c pattern matching and parsdate.y date parsing routines.</dd> 
<dt>Dave Taylor</dt> 
<dd>author of curses.c from the <b>elm</b>(1) mailreader.</dd> 
<dt>Chris Thewalt</dt> 
<dd>author of getline.c <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) style editing routine.</dd> 
<dt>Steven Madsen</dt> 
<dd>for adding <b>pgp</b>(1) (Pretty Good Privacy) support.</dd> 
<dt>Philip Hazel &lt;ph10@cam.ac.uk&gt;</dt> 
<dd>for <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3), <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3) (Perl-compatible regular expression library).</dd> 
<dt>Mark Martinec &lt;mark.martinec@ijs.si&gt;</dt> 
<dd>for <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3) fallbacks.</dd> 
<dt>Gary S. Brown</dt> 
<dd>for <b>crc32</b>() fallback.</dd> 
<dt>Enrik Berkhan</dt> 
<dd>for the NNTPS (NNTP over TLS) and COMPRESS implementation and its preconditions.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Iain Lea &lt;iain@bricbrac.de&gt;</dt> 

</dl> <h2>MAINTAINER</h2>
<dl> 
<dt>Urs Janssen &lt;urs@tin.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>elm</b>(1), <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1), <b>ispell</b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b>metamail</b>(1), <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b>noffle</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1), <b>pgp</b>(1), <b>rn</b>(1), <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1), <b><a href="/docs/linux/man/1-shar/">shar</a></b>(1), <b>slrnface</b>(1), <b>tass</b>(1), <b><a href="/docs/linux/man/1-unshar/">unshar</a></b>(1), <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1), <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1), <b>w2r.pl</b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1x), <b><a href="/docs/linux/man/3-heapsort/">heapsort</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3), <b><a href="/docs/linux/man/3-pcre2/">pcre2</a></b>(3), <b><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></b>(3), <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3), <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3), <b><a href="/docs/linux/man/3-wildmat/">wildmat</a></b>(3), <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5), <b>newsoverview</b>(5), <b>tin</b>(5), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b>RFC 1345</b>, <b>RFC 1524</b>, <b>RFC 1952</b>, <b>RFC 2045</b>, <b>RFC 2046</b>, <b>RFC 2047</b>, <b>RFC 2231</b>, <b>RFC 2980</b>, <b>RFC 3156</b>, <b>RFC 3977</b>, <b>RFC 4155</b>, <b>RFC 4643</b>, <b>RFC 5198</b>, <b>RFC 5322</b>, <b>RFC 5536</b>, <b>RFC 5537</b>, <b>RFC 6048</b>, <b>RFC 6838</b>, <b>RFC 8054</b>, <b>RFC 8143</b>, <b>RFC 8315</b>, <b>RFC 9580</b></p>
