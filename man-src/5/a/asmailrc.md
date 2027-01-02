---
title: "asmailrc(5)"
name: "asmailrc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-asmailrc/"
description: "asmailrc – the asmail resource file"
---

<p><b>asmailrc</b> - the asmail resource file</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.asmailrc</code></pre><h2>DESCRIPTION</h2>
<p>The <b>asmailrc</b> is a resource file that describes the configuration of the <b>asmail</b>(1) program.</p> <h2>RESOURCE FILE SYNTAX</h2>
<p>The syntax is based on grouping relevant options with <b>{}</b> (curly braces). The keyword before the opening brace tells <b>asmail</b> what this section is related to. The keywords in one section may be invalid or have different semantics in another section.</p>
<p>All keywords are case-insensitive, so there is no difference between &quot;mailbox&quot; and &quot;Mailbox&quot;. However, the values you give to the file names, user names and so on are case-sensitive as is usual on Unix systems. Comments start with the <b>#</b> (hash sign) and run until the end of the line. Comments and blank lines are ignored.</p>
<p>There are two main sections within the resource file. Each of them may be completely omitted, as well as other sections and settings may be omitted. <b>asmail</b> will try to use default values for everything you do not specify.</p>
<p>The later values overwrite earlier values. It is perfectly acceptable to specify any option twice and the last value will be used. One exception from this is the <b>animate{}</b> section where pixmap files are added to the list by multiple occurences of the keywords.</p>
<p>Section name must be followed by <b>{</b> (opening brace) on the same line. The end of a section is signalled by <b>}</b> (closing brace) alone on a line.</p>
<dl> 
<dt>x11</dt> 

</dl>
<p>The top-level section describing the GUI settings.</p>
<dl> 
<dt>mailbox</dt> 

</dl>
<p>The top-level section describing the mailboxes to be monitored</p>
<dl> 
<dt>stat</dt> 

</dl>
<p>The section may appear within the <b>x11{}</b> section. This section describes what statistics should be shown on the screen.</p>
<dl> 
<dt>animate</dt> 

</dl>
<p>The section may appear within the <b>x11{}</b> section. This section describes the pixmaps that will be used instead of the default ones and the settings for the animation.</p> <h2>x11 section</h2>
<p>The x11 section specifies how the application looks on the screen. There may be multiple <b>x11{}</b> sections, the settings from all of them are merged and later settings overwrite earlier settings.</p>
<dl> 
<dt>beep [yes|no]</dt> 

</dl>
<p>When <b>beep</b> is on, the tool will signal arrival of new e-mail by the system beep via the system speaker.</p><p>Default is <b>yes</b>.</p> <dl> 
<dt>shape [yes|no]</dt> 

</dl>
<p>Specifies whether the <b>Shape</b> extensions of X11 will be used for drawing the pixmaps that are specified by <i>frame</i>, <i>nomail</i>, <i>old</i> and <i>new</i> keywords in the settings file.</p><p>When the Shape extensions are used, the tool will use the transparency settings of the pixmaps. That is, when a pixmap contains transparent pixels, those pixels will become actually transparent on the screen. With the Shape extensions disabled, the transparent pixels will show up filled with the background color.</p>
<p>The <b>Shape</b> extension is rather expensive on the CPU power and may slow down things a lot on a slow machine.</p>
<p>Default is <b>no</b>.</p> <dl> 
<dt>on_mouse_left comand &amp;</dt> 

</dl>
<p>The <b>command</b> will be executed when the application window is clicked with the left mouse button.</p><p>Default is <b>none</b>.</p> <dl> 
<dt>on_mouse_middle comand &amp;</dt> 

</dl>
<p>Same as <b>on_mouse_left</b> for the middle mouse button.</p>
<dl> 
<dt>on_mouse_right comand &amp;</dt> 

</dl>
<p>Same as <b>on_mouse_left</b> for the right mouse button.</p>
<dl> 
<dt>on_new_mail command &amp;</dt> 

</dl>
<p>The <b>command</b> will be executed once for each mailbox when the e-mail arrives to that mailbox.</p><p>Default is <b>none</b>.</p> <h2>mailbox section</h2>
<p>The resource file should contain as many <b>mailbox{}</b> sections as the number of mailboxes you want to monitor. Each section will create a separate monitor for the given mailbox.</p>
<dl> 
<dt>type [ mbox | maildir | mh | pop3 | imap ]</dt> 

</dl>
<p>The type of the mailbox. <b>mbox</b> is the standard UNIX mailbox file. <b>maildir</b> is the newer Maildir format. <b>mh</b> is the mH mail directory format. <b>pop3</b> is for the mailboxes on POP3 servers. <b>imap</b> is a mailbox on the IMAP server.</p><p>Depending on the type of the mailbox, some settings may take effect while others will be silently ignored.</p>
<p>The following keywords are useful for the <b>mbox</b>: <br/> <b>file</b> <b>update</b> <b>unread-is-new</b></p>
<p>The following keywords are useful for the <b>maildir</b>: <br/> <b>file</b> <b>update</b></p>
<p>The following keywords are useful for the <b>mh</b>: <br/> <b>file</b> <b>update</b> <b>unread-is-new</b> <b>use-mh-sequences</b></p>
<p>The following keywords are useful for the <b>pop3</b>: <br/> <b>update</b> <b>auth</b> <b>server</b> <b>user</b> <b>password</b> <b>timeout</b></p>
<p>The following keywords are useful for the <b>imap</b>: <br/> <b>update</b> <b>server</b> <b>user</b> <b>password</b> <b>mailbox</b> <b>ssl</b> <b>trustedCaDir</b> <b>timeout</b> <b>persistent</b></p>
 <dl> 
<dt>file file-name</dt> 

</dl>
<p>For <b>mbox</b>, <b>mh</b> and <b>maildir</b>, specifies the location of the mailbox in the filesystem.</p><p>Default: <b>none</b>.</p>
<p>Note: if no <b>mailbox</b> section is present in the configuration file or no configuration file is found, the value of the environment variable <b>$MAIL</b> will be used as the location of the UNIX <b>mailbox</b> format mail file.</p> <dl> 
<dt>update period</dt> 

</dl>
<p>Specifies the period between two updates of this mailbox. The mailbox will be updated <b>period</b> seconds after the previous update is finished.</p><p>Default: <b>10</b>.</p> <dl> 
<dt>unread-is-new [ yes | no ]</dt> 

</dl>
<p>For <b>mbox</b> and <b>mh</b>, specifies whether the messages which are flagged as unread are counted as new messages.</p><p>Default: <b>no</b>.</p> <dl> 
<dt>use-mh-sequences [ yes | no ]</dt> 

</dl>
<p>For <b>mh</b>, specifies whether asmail should parse the .mh_sequences file in this mH mail directory to count new messages. If this option is set to &quot;no&quot;, then asmail will parse every message in the mH directory searching for &quot;Status&quot; headers.</p><p>Default: <b>no</b>.</p> <dl> 
<dt>auth plain md5</dt> 

</dl>
<p>Specifies the type of authentication allowed for the POP3 service. <b>plain</b> stands for the cleartext password authentication, <b>md5</b> stands for the APOP authentication using MD5 hashes. You can specify either of them or both.</p><p>If both are allowed and the server supports APOP, first APOP will be tried.</p>
<p>Default: <b>plain md5</b>.</p> <dl> 
<dt>server server-name</dt> 

</dl>
<p>The server name to connect to.</p><p>Default: none.</p> <dl> 
<dt>user user-name</dt> 

</dl>
<p>Your user name on the server.</p><p>Default: none.</p> <dl> 
<dt>password your-password</dt> 

</dl>
<p>Your password on the server.</p><p>Default: none.</p> <dl> 
<dt>mailbox mailbox-name</dt> 

</dl>
<p>Your mailbox on the server. This is only useful with IMAP servers, you can specify an alternative to the standard &quot;INBOX&quot; value.</p><p>Default: <b>INBOX</b> for IMAP, none for the rest.</p> <dl> 
<dt>timeout server-timeout</dt> 

</dl>
<p>The connection to the server will time out after <b>server-timeout</b> seconds waiting for the answer.</p><p>Default: <b>60</b>.</p> <dl> 
<dt>ssl [ yes | no ]</dt> 

</dl>
<p>Use an encrypted connection to the IMAP server.</p><p>Default: <b>no</b>.</p> <dl> 
<dt>trustedCaDir directory</dt> 

</dl>
<p>A directory that contains trusted certificate authorities. This is used to verify a server's certificate when negotiating an encrypted connection.</p><p>Default: none.</p> <dl> 
<dt>persistent [ yes | no ]</dt> 

</dl>
<p>The connection to the server can be either opened once and kept open or the connection can be opened and closed every time we need to check for the e-mail status, i.e. every <b>update period</b> seconds. If you do not want the connection set-up and login procedure to execute every time, set this to <b>yes</b>.</p><p>Default: <b>no</b>.</p> <h2>stat section</h2>
<p>This section relates to the representation on the screen of mailbox status and counters. There are the following elements in this representation:</p>
<p> <br/> <b>mailbox state</b> <br/> A letter <b>R</b> appears whenever the mailbox is <br/> being updated.</p>
<p> <br/> <b>error state</b> <br/> A letter appears that shows the error state of <br/> the mailbox. <br/> The letters may be folowing: <br/> <b>L</b> - login procedure failed <br/> <b>T</b> - timeout while waiting for server response <br/> <b>C</b> - connection problem <br/> <b>F</b> - general fault indication <br/> When an error is indicated, <b>asmail</b> prints a <br/> descriptive message on the standard output.</p>
<p> <br/> <b>number of messages</b> <br/> The number of messages is represented by two numbers, <br/> for the number of new messages and the total number <br/> of messages.</p>
<p>The statistics may be displayed for each of the mailboxes separately as well as for the total of all mailboxes. When the total is displayed, the indicators of the mailbox state and the error state will report if any of mailboxes are updated or have errors.</p>
<dl> 
<dt>each [ yes | no ]</dt> 

</dl>
<p>Whether the tool should display a line of statistics for each of the mailboxes separately.</p><p>Default: <b>no</b>.</p> <dl> 
<dt>total [ yes | no ]</dt> 

</dl>
<p>Whether the tool should display the summary line for the total number of messages in all mailboxes.</p><p>Default: <b>yes</b>.</p> <dl> 
<dt>status [ yes | no ]</dt> 

</dl>
<p>Whether the status indicator should preceed every line describing the number of messages in a mailbox and the total.</p><p>Default: <b>yes</b>.</p> <dl> 
<dt>old [ yes | no ]</dt> 

</dl>
<p>Whether the status indicator should display the number of old (read) messages in the mailbox.</p><p>Default: <b>yes</b>.</p> <dl> 
<dt>new [ yes | no ]</dt> 

</dl>
<p>Whether the status indicator should display the number of new (unread) messages in the mailbox.</p><p>Default: <b>yes</b>.</p> <dl> 
<dt>delimiter characters</dt> 

</dl>
<p>The <b>characters</b> are used to separate the number of new messages from the number of old messages in the display.</p><p>Default: <b>&quot;/&quot;</b>.</p> <dl> 
<dt>x pixels</dt> 

</dl>
<p>Start the status indicator at <b>pixels</b> offset horizontally from the top left corner.</p><p>Default: <b>0</b>.</p> <dl> 
<dt>y pixels</dt> 

</dl>
<p>Start the status indicator at <b>pixels</b> offset vertically from the top left corner.</p><p>Default: <b>52</b>.</p> <dl> 
<dt>font font-specification</dt> 

</dl>
<p>Use the <b>font-specification</b> for the status indicator.</p><p>Default: <b>-*-*-medium-r-normal--10-*-*-*-*-*-*-*</b>.</p> <dl> 
<dt>color name</dt> 

</dl>
<p>Use the specified color for the status indicator. The color may be a single word or multiple words surrounded by quotes.</p><p>Default: <b>black</b>.</p> <h2>animate section</h2>
<p>The section describes the animation presented on the screen. Basically, you can supply a number of XPM files in this section and the tool will happily cycle through them. There are three states: <b>nomail</b>, <b>old</b>, <b>new</b>. For each state, you add as many XPM files as you like. If there is only one file, <b>asmail</b> will not really cycle through it, only display once, saving thus the system resources.</p>
<dl> 
<dt>refresh refresh-rate</dt> 

</dl>
<p>The supplied XPM files are cycled through every <b>refresh-rate</b> number of 1/100th of a second.</p><p>Default: <b>10</b>.</p> <dl> 
<dt>nomail xpm-file</dt> 

</dl>
<p>Add this <b>xpm-file</b> to the animation of display to represent the state of empty mailbox.</p>
<dl> 
<dt>old xpm-file</dt> 

</dl>
<p>Add this <b>xpm-file</b> to the animation of display to represent the state of mailbox with only read mail.</p>
<dl> 
<dt>new xpm-file</dt> 

</dl>
<p>Add this <b>xpm-file</b> to the animation of display to represent the state of mailbox when there is new e-mail in it.</p>
<dl> 
<dt>frame xpm-file</dt> 

</dl>
<p>Use this <b>xpm-file</b> as the background image. The background image may use transparency. You can specify more than one but only the first one will be used.</p><p>You can specify the keyword <b>none</b> instead of the name of the file to be used for the frame. The result will be no frame at all around the applet window.</p> <h2>EXAMPLE</h2><p> x11 { <br/> beep no <br/> on_mouse_left aterm -e bash -c pine &amp; <br/> on_new_mail cat /usr/local/share/asmail/sounds/drip.au &gt; /dev/audio &amp; <br/> shape yes <br/> stat { <br/> each yes <br/> total yes <br/> delimiter &quot; &quot; <br/> x 5 <br/> y 2 <br/> font -*-helvetica-bold-r-*-*-10-*-*-*-*-*-*-* <br/> color black <br/> } <br/> animate { <br/> refresh 10 <br/> nomail /usr/local/share/asmail/pixmaps/e-no.xpm <br/> old /usr/local/share/asmail/pixmaps/e0.xpm <br/> new /usr/local/share/asmail/pixmaps/e1.xpm <br/> new /usr/local/share/asmail/pixmaps/e2.xpm <br/> new /usr/local/share/asmail/pixmaps/e3.xpm <br/> new /usr/local/share/asmail/pixmaps/e4.xpm <br/> new /usr/local/share/asmail/pixmaps/e5.xpm <br/> new /usr/local/share/asmail/pixmaps/e6.xpm <br/> new /usr/local/share/asmail/pixmaps/e7.xpm <br/> new /usr/local/share/asmail/pixmaps/e8.xpm <br/> new /usr/local/share/asmail/pixmaps/e9.xpm <br/> new /usr/local/share/asmail/pixmaps/e10.xpm <br/> new /usr/local/share/asmail/pixmaps/e11.xpm <br/> new /usr/local/share/asmail/pixmaps/e12.xpm <br/> new /usr/local/share/asmail/pixmaps/e13.xpm <br/> new /usr/local/share/asmail/pixmaps/e14.xpm <br/> new /usr/local/share/asmail/pixmaps/e15.xpm <br/> new /usr/local/share/asmail/pixmaps/e16.xpm <br/> new /usr/local/share/asmail/pixmaps/e17.xpm <br/> new /usr/local/share/asmail/pixmaps/e18.xpm <br/> new /usr/local/share/asmail/pixmaps/e19.xpm <br/> new /usr/local/share/asmail/pixmaps/e20.xpm <br/> new /usr/local/share/asmail/pixmaps/e21.xpm <br/> new /usr/local/share/asmail/pixmaps/e22.xpm <br/> new /usr/local/share/asmail/pixmaps/e23.xpm <br/> new /usr/local/share/asmail/pixmaps/e24.xpm <br/> new /usr/local/share/asmail/pixmaps/e25.xpm <br/> new /usr/local/share/asmail/pixmaps/e26.xpm <br/> new /usr/local/share/asmail/pixmaps/e27.xpm <br/> new /usr/local/share/asmail/pixmaps/e28.xpm <br/> new /usr/local/share/asmail/pixmaps/e29.xpm <br/> new /usr/local/share/asmail/pixmaps/e30.xpm <br/> } <br/> }</p>
<p> <br/> mailbox { <br/> type mbox <br/> file /var/spool/mail/albert <br/> update 5 <br/> unread-is-new no <br/> }</p>
<p> <br/> mailbox { <br/> type maildir <br/> file /home/albert/MailDir <br/> update 5 <br/> }</p>
<p> <br/> mailbox { <br/> type mh <br/> file /home/albert/mhmail <br/> update 5 <br/> unread-is-new yes <br/> use-mh-sequences yes <br/> }</p>
<p> <br/> mailbox { <br/> type pop3 <br/> auth plain md5 <br/> server example.com <br/> user yourname <br/> password yourpassword <br/> update 120 <br/> timeout 30 <br/> }</p>
<p> <br/> mailbox { <br/> type imap <br/> server example.org <br/> user yourname <br/> password yourpassword <br/> update 60 <br/> timeout 30 <br/> ssl yes <br/> trustedCaDir /etc/openssl/certs/myCa/ <br/> }</p>
 <h2>FILES</h2>
<p><i>~/.asmailrc</i></p> <h2>SEE ALSO</h2>
<p><b>asmail</b>(1)</p> <h2>COPYRIGHTS</h2>
<p>Copyright (c) 2002-2007 Albert Dorofeev &lt;albert@tigr.net&gt;</p>
<p>Distributed under GNU General Public License v2 ; see LICENSE file for more informations.</p> <h2>AUTHORS</h2>
<p>Albert &quot;Tigr&quot; Dorofeev &lt;albert@tigr.net&gt;</p>
<p>See the README file for credits.</p>
