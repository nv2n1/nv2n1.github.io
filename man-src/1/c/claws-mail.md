---

title: "claws-mail(1)"
name: "claws-mail"
section: "1"
letter: "c"
url: "/docs/linux/man/1-claws-mail/"
description: "claws-mail – a GTK based fast email and news client"
---

<p>claws-mail – a GTK based fast email and news client</p>
 <h2>SYNOPSIS</h2>
<pre><code>claws-mail [options]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>Claws Mail is an email client (and news reader) based on GTK, running on the X Window System, and aiming for:</dt> 
<dd>• Quick response <br/> • Graceful, and sophisticated interface <br/> • Easy configuration, intuitive operation <br/> • Abundant features </dd> 
<dt>Currently implemented features include:</dt> 
<dd>• POP3 support <br/> • IMAP4rev1 support <br/> • integrated NetNews client <br/> • unlimited multiple account handling <br/> • thread display <br/> • filtering <br/> • MIME (attachments) <br/> • built-in image view <br/> • X-Face and (colour) Face support <br/> • multiple MH folder support <br/> • mbox importing / exporting <br/> • external editor support <br/> • message queueing <br/> • automatic mail checking <br/> • draft message function <br/> • template function <br/> • line-wrapping <br/> • clickable URI <br/> • XML-based address book <br/> • LDAP, vCard, and JPilot support <br/> • newly arrived and unread message management <br/> • Mew/Wanderlust-like key bind <br/> • printing <br/> • APOP authentication support <br/> • SMTP AUTH support <br/> • SSL support (POP3, SMTP, IMAP4rev1) <br/> • IPv6 support <br/> • drag &amp; drop (partially implemented) <br/> • GnuPG support <br/> • automake + autoconf support <br/> • internationalization of UI messages by gettext <br/> • support of many code sets, including UTF-8 (Unicode) <br/> • support for plugins </dd>
</dl>
<p>This list is not complete.</p>
 <h2>OPTIONS</h2>
<p><b> --compose</b> [address] <br/> <b> --compose-from-file</b> file <br/> <b> --subscribe</b> uri <br/> <b> --attach</b> file1 [file2]... <br/> <b> --insert</b> file1 [file2]... <br/> <b> --import-mbox</b> file <br/> <b> --receive</b> <br/> <b> --receive-all</b> <br/> <b> --cancel-receiving</b> <br/> <b> --cancel-sending</b> <br/> <b> --search</b> folder type request [recursive] <br/> <b> --send</b> <br/> <b> --status</b> <br/> <b> --status</b> folder[/subfolder] <br/> <b> --status-full</b> <br/> <b> --status-full</b> folder[/subfolder] <br/> <b> --statistics</b> <br/> <b> --reset-statistics</b> <br/> <b> --select</b> [#mh/mailbox/]folder[/msg|/msgid], a file:// uri or an absolute path <br/> <b> --online</b> <br/> <b> --offline</b> <br/> <b> --exit</b> <br/> <b> --debug</b> <br/> <b> --toggle-debug</b> <br/> <b> --help</b> <br/> <b> --version</b> <br/> <b> --version-full</b> <br/> <b> --config-dir</b> <br/> <b> --alternate-config-dir</b> directory <br/> <b> --geometry</b> [WxH][+X+Y]</p>
 <h2>FILES</h2>
<dl> 
<dt><b>$HOME/Mail</b></dt> 
<dd>Default directory for mail storage.</dd> 
<dt><b>$PREFIX/share/claws-mail</b></dt> 
<dd>Global program directory.</dd> 
<dt><b>$PREFIX/share/claws-mail/manual</b></dt> 
<dd>Manual files in HTML, PDF, PostScript and plain text format.</dd> 
<dt><b>$PREFIX/share/claws-mail/themes</b></dt> 
<dd>Global themes directory.</dd> 
<dt><b>$PREFIX/lib/claws-mail/plugins</b></dt> 
<dd>Directory for plugins.</dd> 
<dt><b>$PREFIX/include/claws-mail</b></dt> 
<dd>Directory for header files.</dd> 
<dt><b>$HOME/.claws-mail</b></dt> 
<dd>Default directory for user's configuration files directory.</dd> 
<dt><b>$HOME/.claws-mail/imapcache/*</b></dt> 
<dd>IMAP caches.</dd> 
<dt><b>$HOME/.claws-mail/addrbook/*</b></dt> 
<dd>Addressbook files.</dd> 
<dt><b>$HOME/.claws-mail/autofaces/*</b></dt> 
<dd>Automatic Faces and X-Faces files for accounts.</dd> 
<dt><b>$HOME/.claws-mail/certs/*</b></dt> 
<dd>SSL certificates received from mail servers.</dd> 
<dt><b>$HOME/.claws-mail/tagsdb</b></dt> 
<dd>Tags directory.</dd> 
<dt><b>$HOME/.claws-mail/templates</b></dt> 
<dd>User-defined templates directory.</dd> 
<dt><b>$HOME/.claws-mail/themes</b></dt> 
<dd>User's themes directory.</dd> 
<dt><b>$HOME/.claws-mail/accountrc</b></dt> 
<dd>Configuration for account(s).</dd> 
<dt><b>$HOME/.claws-mail/actionsrc</b></dt> 
<dd>User-defined custom actions.</dd> 
<dt><b>$HOME/.claws-mail/addrbook/attributesrc</b></dt> 
<dd>User-defined address book custom attributes.</dd> 
<dt><b>$HOME/.claws-mail/claws.log</b></dt> 
<dd>Claws Mail logfile.</dd> 
<dt><b>$HOME/.claws-mail/clawsrc</b></dt> 
<dd>Main configuration file.</dd> 
<dt><b>$HOME/.claws-mail/command_history</b></dt> 
<dd>User-specified commands.</dd> 
<dt><b>$HOME/.claws-mail/customheaderrc</b></dt> 
<dd>Configuration for custom headers for sending mail.</dd> 
<dt><b>$HOME/.claws-mail/dispheaderrc</b></dt> 
<dd>Configuration for custom display of headers in message view.</dd> 
<dt><b>$HOME/.claws-mail/extraheaderrc</b></dt> 
<dd>Editable extra headers to be added to compose window combobox.</dd> 
<dt><b>$HOME/.claws-mail/folderitemrc</b></dt> 
<dd>All folders' attributes.</dd> 
<dt><b>$HOME/.claws-mail/folderlist.xml</b></dt> 
<dd>Folder hierarchy listing.</dd> 
<dt><b>$HOME/.claws-mail/matcherrc</b></dt> 
<dd>Filtering and Processing function configuration.</dd> 
<dt><b>$HOME/.claws-mail/menurc</b></dt> 
<dd>Menu shortcut-key configuration.</dd> 
<dt><b>$HOME/.claws-mail/messagesearch_history</b></dt> 
<dd>User-specified searches in message bodies.</dd> 
<dt><b>$HOME/.claws-mail/quicksearch_history</b></dt> 
<dd>User-specified quick-search list.</dd> 
<dt><b>$HOME/.claws-mail/messagesearch_history</b></dt> 
<dd>User-specified searches in message bodies.</dd> 
<dt><b>$HOME/.claws-mail/oauth2rc</b></dt> 
<dd>Oauth2 configuration.</dd> 
<dt><b>$HOME/.claws-mail/summary*_history</b></dt> 
<dd>User-specified searches in message list.</dd> 
<dt><b>$HOME/.claws-mail/passwordstorerc</b></dt> 
<dd>User saved passwords.</dd> 
<dt><b>$HOME/.claws-mail/tagsrc</b></dt> 
<dd>User-specified tag list.</dd> 
<dt><b>$HOME/.claws-mail/toolbar*.xml</b></dt> 
<dd>User-defined custom toolbars.</dd> 
<dt><b>%TEMP%\claws-win32.log </b><i>(Windows only)</i></dt> 
<dd>Claws Mail output file when --debug is enabled. If %TEMP% is not set it defaults to windows directory (usually C:\Windows) or C:\ if windows directory is not available.</dd> 
<dt><b>%APPDATA%\Claws-mail\claws.log </b><i>(Windows only)</i></dt> 
<dd>Claws Mail log file.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<p>claws-mail</p>
<p>Alternatively you can run it with the following options:</p>
<dl> 
<dt><b>--compose</b> [address]</dt> 
<dd>To open a Compose window.</dd> 
<dt><b>--compose</b> &quot;mailto:<i>%t</i>?subject=<i>%s</i>&amp;cc=<i>%c</i>&amp;body=<i>%b</i>&quot;</dt> 
<dd>This syntax can be used in web-browsers and CLI to open a pre-populated Compose window. Possible fields after the destination recipient are: subject, from, cc, bcc, in-reply-to, body, insert (insert a file in body part, needs an absolute path), attach (attach a file, needs an absolute path, see also: --attach).</dd> 
<dt><b>--compose-from-file</b> file</dt> 
<dd>Open composition window with data from the given file. Use - as file name for reading from standard input. Content format: headers first (To: header required) until an empty line is found, then mail body until end of file.</dd> 
<dt><b>--subscribe</b> uri</dt> 
<dd>Subscribe to the given URI if possible.</dd> 
<dt><b>--attach</b> file1 [file2]...</dt> 
<dd>Open composition window with specified files attached.</dd> 
<dt><b>--insert</b> file1 [file2]...</dt> 
<dd>Open composition window with specified files inserted.</dd> 
<dt><b>--receive</b></dt> 
<dd>Receive new messages.</dd> 
<dt><b>--receive-all</b></dt> 
<dd>Receive new messages from all accounts.</dd> 
<dt><b>--cancel-receiving</b></dt> 
<dd>Cancel receiving of messages.</dd> 
<dt><b>--cancel-sending</b></dt> 
<dd>Cancel sending of messages.</dd> 
<dt><b>--search</b> folder type request [recursive]</dt> 
<dd>Searches mail: <br/> folder ex.: &quot;#mh/Mailbox/inbox&quot; or &quot;Mail&quot; <br/> type: s[ubject],f[rom],t[o],e[xtended],m[ixed] or g: tag <br/> request: search string <br/> recursive: false if arg. starts with 0, n, N, f or F</dd> 
<dt><b>--send</b></dt> 
<dd>Send all queued messages.</dd> 
<dt><b>--status</b></dt> 
<dd>Show the total number of messages: <br/> [new][unread][unread answers to marked][total]</dd> 
<dt><b>--status</b> folder[/subfolder]</dt> 
<dd>Show the total number of messages in the specified folder: <br/> [new][unread][unread answers to marked][total]</dd> 
<dt><b>--status-full</b></dt> 
<dd>Show the total number of messages per folder: <br/> [new][unread][unread answers to marked][total]</dd> 
<dt><b>--status-full</b> folder[/subfolder]</dt> 
<dd>Show the total number of messages int the specified folder: <br/> [new][unread][unread answers to marked][total]</dd> 
<dt><b>--statistics</b></dt> 
<dd>Show session statistics.</dd> 
<dt><b>--reset-statistics</b></dt> 
<dd>Reset session statistics.</dd> 
<dt><b>--select</b> #mh/Mailbox/inbox/123</dt> 

</dl>
<p><br/>
<b>--select</b> file://home/johndoe/Mail/inbox/123
<br/>
<b>--select</b> /home/johndoe/Mail/inbox/123</p><p>On startup, jump to the specified folder/message.</p>
<dl> 
<dt><b>--online</b></dt> 
<dd>Start Claws Mail in (or switch to, if already running) online mode.</dd> 
<dt><b>--offline</b></dt> 
<dd>Start Claws Mail in (or switch to, if already running) offline mode.</dd> 
<dt><b>--exit</b></dt> 
<dd>Exit Claws Mail.</dd> 
<dt><b>--debug</b></dt> 
<dd>For debug mode (on Windows systems output is written to a file instead of standard error output, see <b>Windows only</b> on <b>FILES</b> section).</dd> 
<dt><b>--toggle-debug</b></dt> 
<dd>Toggle debug mode of the running Claws Mail instance.</dd> 
<dt><b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version number.</dd> 
<dt><b>--version-full</b></dt> 
<dd>Display version number and compiled-in features.</dd> 
<dt><b>--config-dir</b></dt> 
<dd>Display the CONFIG-DIR.</dd> 
<dt><b>--alternate-config-dir</b> dir</dt> 
<dd>Start Claws Mail with the configuration stored in the [dir] directory.</dd> 
<dt><b>--geometry</b> [WxH][+X+Y]</dt> 
<dd>Set initial X geometry of main window.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CLAWS_NO_CRASH</b></dt> 
<dd>If defined disables crash dialog (only if Claws Mail has been built with crash dialog feature enabled).</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>Default host and display number to use.</dd> 
<dt><b>ETPANSERVER</b>, <b>ETPANPORT</b></dt> 
<dd>When using a tunnel command to open server connections these temporary variables are set to the server name and server port respectively in the environment of the running command.</dd> 
<dt><b>GPG_AGENT_INFO</b></dt> 
<dd>The information to access the GPG agent if using GPG agent is enabled in GPG plugin preferences (this is usually set by the agent when launched, otherwise it likely means the GPG agent is not running).</dd> 
<dt><b>G_BROKEN_FILENAMES</b></dt> 
<dd>Assumes that filenames are in the locale encoding rather than in UTF-8.</dd> 
<dt><b>HOME</b></dt> 
<dd>Full path of the user's home directory.</dd> 
<dt><b>LC_ALL</b>, <b>LC_CTYPE</b>, <b>LANG</b></dt> 
<dd>Locale to use for non-windows systems (the first one not empty is used).</dd> 
<dt><b>PILOT_CHARSET</b></dt> 
<dd>If defined overrides default J-Pilot charset (CP1252).</dd> 
<dt><b>POSIXLY_CORRECT</b></dt> 
<dd>If defined regular expressions matching follows POSIX standards.</dd> 
<dt><b>SESSION_MANAGER</b></dt> 
<dd>If defined tries to use the Session Manager (only if Claws Mail has been built with libSM feature enabled).</dd> 
<dt><b>SHELL</b></dt> 
<dd>If defined overrides default shell &quot;sh&quot; used by Spamassassin plugin to launch spamc wrappers.</dd> 
<dt><b>SSL_CERT_DIR</b></dt> 
<dd>Use this CA certificates directory instead known system directories.</dd> 
<dt><b>SSL_CERT_FILE</b></dt> 
<dd>Use this CA certificates file instead of searching known system files.</dd> 
<dt><b>USER</b></dt> 
<dd>Used to initialize default &quot;user_id&quot; preference in newly created accounts.  </dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>You can search for existing bugs and report new ones on Claws Mail bugzilla:</dt> 
<dd>&lt;https://www.thewildbeast.co.uk/claws-mail/bugzilla/&gt;  </dd>
</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>1999-2022 The Claws Mail team and Hiroyuki Yamamoto</dt> 

</dl>
<p>Portions are also Copyright: <br/> (C) 2007-2009 g10 Code GmbH <br/> (C) 1999-2005 Nullsoft, Inc. <br/> (C) 1991-1993, 1996-2000, 2001 Free Software Foundation, Inc. <br/> (C) 2001 Thomas Link, Hiroyuki Yamamoto <br/> (C) 1995-1997 Peter Mattis and Spencer Kimball <br/> (C) 1995-1997 Peter Mattis, Spencer Kimball, Josh MacDonald <br/> (C) 1997-1998 Jay Painter &lt;jpaint@serv.net&gt;&lt;jpaint@gimp.org&gt; <br/> (C) 1999-2003 Michael Natterer &lt;mitch@gimp.org&gt; <br/> (C) 2000 Evan Martin <br/> (C) 1998 Lars Hamann and Stefan Jeske <br/> (C) 2005, 2006, 2007, 2009 GNOME Foundation <br/> (C) 2004-2006 Christian Hammond <br/> (C) 2003-2004 Pawel Salek <br/> (C) 2001, 2002 - DINH Viet Hoa <br/> (C) 1999-2000, Gael Roualland &lt;gael.roualland@iname.com&gt; <br/> (C) 1998-2002 Sendmail, Inc. <br/> (C) 2007-2008 Juha Kautto (juha at xfce.org) <br/> (C) 1994-2002 World Wide Web Consortium <br/> (C) 1999 Graham Davison <br/> (C) 1999 Eric Busboom <br/> (C) 2000, Eric Busboom, http://www.softwarestudio.org <br/> (C) 2002-2007 Randall Hand &lt;yerase@yerot.com&gt; <br/> (C) 2001 by Werner Koch &lt;dd9jn@gnu.org&gt; <br/> (C) 2004 Apache Software Foundation <br/> (C) 2008 Mikkel Kamstrup Erlandsen <br/> (C) 2002 Red Hat, Inc.; Copyright 1998, 2001 Tim Janik <br/> (C) 2008-2009 Christian Hammond, David Trowbridge <br/> (C) 2003-2005 Lars Lindner &lt;lars.lindner@gmx.net&gt; <br/> (C) 2004,2005 Nathan J. Conrad &lt;t98502@users.sourceforge.net&gt; <br/> (C) 2004 Karl Soderstrom &lt;ks@xanadunet.net&gt; <br/> (C) 2000 Helix Code, Inc. (www.helixcode.com)</p>
 <h2>LICENSE</h2>
<dl> 
<dt>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</dt> 
 
<dt>See COPYING file on toplevel distribution directory for more license details.</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt><i>The Claws Mail Team</i></dt> 

</dl>

<p>Holger Berndt 			&lt;berndth@users.sf.net&gt;
<br/>
Tristan Chabredier		&lt;wwp@claws-mail.org&gt;
<br/>
Darko Koruga 			&lt;darko@users.sf.net&gt;
<br/>
Ricardo Mones Lastra 	&lt;ricardo@mones.org&gt;
<br/>
Paul Mangan 			&lt;paul@claws-mail.org&gt;
<br/>
Salvatore De Paolis 	&lt;iwkse@claws-mail.org&gt;
<br/>
Michael Rasmussen		&lt;mir@datanom.net&gt;</p>

<dl> 
<dt><i>Previous team members</i></dt> 

</dl>

<p>Hoà Viêt Dinh, Keith Edmunds, Match Grun, Melvin Hadasht, Oliver Haertel, Christoph Hohmann, Alfons Hoogervorst, Andrej Kacian, Werner Koch, Charles Lehner, Colin Leroy, Thorsten Maerz, Pawel Pekala, Leandro A. F. Pereira, Luke Plant, Martin Schaaf, Carsten Schurig, Fabien Vantard, Sergey Vlasov and Hiroyuki Yamamoto.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt>Claws Mail Homepage</dt> 
<dd>&lt;https://www.claws-mail.org&gt;</dd> 
<dt>Claws Mail frequently asked questions</dt> 
<dd>&lt;https://www.claws-mail.org/faq&gt;</dd> 
<dt>Claws Mail online manual</dt> 
<dd>&lt;https://www.claws-mail.org/manual&gt;</dd> 
<dt>Claws Mail plugins</dt> 
<dd>&lt;https://www.claws-mail.org/plugins.php&gt;</dd> 
<dt><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></i>(1).</dt> 

</dl>
