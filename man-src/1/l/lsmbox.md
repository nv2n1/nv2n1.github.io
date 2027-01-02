---
title: "lsmbox(1)"
name: "lsmbox"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsmbox/"
description: "lsmbox – list number of total, old unread, and new messages for the specified mailbox(es)"
---

<p>lsmbox – list number of total, old unread, and new messages for the specified mailbox(es)</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsmbox [OPTION]... [MAILBOX]...</code></pre><h2>DESCRIPTION</h2>
<p><b>lsmbox</b> lists the number of messages in a mailbox. Both total, unread but old, and new messages can be listed, for one or several mailbox files. Non-existing or empty mailboxes will be silently ignored. If the program has been compiled with curses support, you can execute a predefined command on a mailbox by choosing that mailbox using the cursor keys and pressing enter. If the program has been compiled with ncurses, the command can also be executed by clicking on the mailbox with the mouse-pointer.</p>
<p>By default, <b>lsmbox</b> will look in <i>$MAIL</i> (if defined) or <i>/var/spool/mail/USERNAME</i> for the inbox, and in <i>$HOME/Mail/</i> for other mailboxes. This can be overridden by changing the default paths in <i>$HOME/.lsmboxrc</i>. See <b>lsmboxrc</b>(5) for further details. If $HOME is not defined on your system, the program will look in the current directory for mailboxes.</p>
<p>If no mailbox is given as an argument, the program will default to listing information about the mailboxes listed in <i>$HOME/.lsmboxrc</i>. If no default mailboxes have been specified in that file, or if that file does not exist, the program will abort with an error.</p>
<p>A filename of <i>!</i> denotes your inbox. A leading (&quot;=&quot;) or (&quot;+&quot;) in a filename will be expanded into the path to your mail-directory.</p>
<p>If the name of a mailbox given at the command-line contains a path-separator (&quot;/&quot;), it is assumed that the default mailbox path shall be ignored for that entry, unless it has a leading (&quot;=&quot;) or (&quot;+&quot;).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --continuous</b></dt> 
<dd>Update statistics continuously rather than just listing them once. Exit with `q' (waits for the next mailcheck to finish) or `&lt;ctrl&gt; + c' (aborts immediately). Note: this option is only available if the program has been compiled with curses support</dd> 
<dt><b>-i, --check-interval</b></dt> 
<dd>Interval in seconds between each update of the statistics. This option overrides the environment variable $MAILCHECK. Using a low interval will give you faster notification of newly arrived e-mail, but will put increased load on your system. Note: this option is only available if the program has been compiled with curses support</dd> 
<dt><b>-n, --new-only</b></dt> 
<dd>Only display mailboxes with new messages (and old unread, if the <b>mark_old</b> option has been unset)</dd> 
<dt><b>-o, --no-old</b></dt> 
<dd>Do not display the number of old messages each mailbox contains</dd> 
<dt><b>-p, --padding</b></dt> 
<dd>Width to use for the mailbox column; leave empty to use the smallest possible</dd> 
<dt><b>-s, --no-summary</b></dt> 
<dd>Do not display a summary of the statistics for all mailboxes</dd> 
<dt><b>-S, --short-names</b></dt> 
<dd>Only display the name of the mailbox rather than the full path</dd> 
<dt><b>-t, --no-total</b></dt> 
<dd>Do not display total number of messages each mailbox contains</dd> 
<dt><b>--help</b></dt> 
<dd>Display help for the command</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and author information  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MAILCHECK</b></dt> 
<dd>Interval in seconds between each update of the statistics.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To get information about your inbox:</p>
<p><b>	lsmbox !</b></p>
<p>To get information about the mailboxes <i>debian-devel</i>, <i>linux-kernel</i>, and <i>spam</i>:</p>
<p><b>	lsmbox debian-devel linux-kernel spam</b></p>
<p>To get information about the mailbox <i>test</i> which resides in your home directory:</p>
<p><b>	lsmbox ~/test</b></p>
<p>To use <b>lsmbox</b> to keep track of updates in all mailboxes listed in <i>$HOME/.lsmboxrc</i>:</p>
<p><b>	lsmbox -c</b></p>
 <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.lsmboxrc</i></dt> 
<dd>Personal preferences for lsmbox.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lsmboxrc</b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5)</p>
 <h2>HISTORY</h2>
<p>Apr 16 2006: Updated for v2.1.0 of lsmbox. <br/> Apr 16 2004: Updated for v2.0.0 of lsmbox. <br/> Mar 13 2004: Updated for v1.9.0 of lsmbox. <br/> Mar 15 2003: Updated for v1.7.0 of lsmbox. <br/> Jan 16 2003: Minor fixes. <br/> Jan 06 2003: Minor fixes. <br/> Dec 09 2002: Minor fixes. <br/> Nov 06 2002: Updated for v1.5.0 of lsmbox. <br/> Oct 30 2002: Updated for v1.4.2 of lsmbox. <br/> Oct 30 2002: Fixed a typo. <br/> Oct 30 2002: Updated for v1.4.0 of lsmbox. <br/> Oct 29 2002: Updated for v1.3.1 of lsmbox. <br/> Oct 29 2002: Updated for v1.3.0 of lsmbox. <br/> Oct 28 2002: Fixed a typo. <br/> Oct 26 2002: Updated for v1.1.0 of lsmbox. <br/> Oct 26 2002: Updated for v1.0.1 of lsmbox. <br/> Oct 21 2002: Initial release.</p>
 <h2>AUTHOR</h2>
<p>lsmbox and its manual-pages are written by David Weinehall &lt;<i>tao@acc.umu.se</i>&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>tao@acc.umu.se</i>&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2006 David Weinehall <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
