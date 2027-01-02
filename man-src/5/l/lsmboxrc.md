---
title: "lsmboxrc(5)"
name: "lsmboxrc"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lsmboxrc/"
description: "lsmboxrc – configuration file for lsmbox"
---

<p>lsmboxrc – configuration file for lsmbox</p>
 <h2>DESCRIPTION</h2>
<p>A <b>lsmbox</b> configuration file consists of a list of configuration options and their setting. The hash mark (&quot;#&quot;) is used as a &quot;comment&quot; character. Every line beginning with a comment character is ignored. Whitespace is also ignored.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>set variable=value</b></dt> 
<dd>Set a configuration variable to the specified value.</dd> 
<dt><b>unset variable</b></dt> 
<dd>Unset a configuration variable. This implies that the built-in default will be used instead.</dd> 
<dt><b>mailboxes filename...</b></dt> 
<dd>Specifies what mailboxes to check. You can have one or several of these lines. Each line can contain the name of one or more mailboxes, each separated by a space. <p>A filename of <i>!</i> denotes your inbox. A leading (&quot;=&quot;) or (&quot;+&quot;) in a filename will be expanded into the path to your mail-directory.</p>  </dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>folder</b></dt> 
<dd>The path to your mail-directory; this is usually <i>$HOME/Mail/</i>.</dd> 
<dt><b>lsmbox_mail_command</b></dt> 
<dd>Specifies what command to execute when the user selects a mailbox in continuous mode.</dd> 
<dt><b>mark_old</b></dt> 
<dd>Specifies whether or not old unread messages and new messages should be accounted separately. If you explicitly unset this variable using the <b>unset</b> command, the number of new and old messages will be added together as unread messages, otherwise they will be accounted as new and old respectively.</dd> 
<dt><b>mh_seq_unseen</b></dt> 
<dd>Specifies the string used in the <i>.mh_sequences</i> file to list new/old unread messages. If this variable is not set, or explicitly unset, &quot;unseen&quot; will be used.</dd> 
<dt><b>spoolfile</b></dt> 
<dd>The path to where the system keeps your inbox; usually <i>/var/mail/USERNAME</i> or <i>/var/spool/mail/USERNAME</i>.</dd> 
<dt><b>lsmbox_padding</b></dt> 
<dd>The width of the mailbox column. To never add additional padding beyond what's needed to align all values, specify '0' here.  </dd>
</dl> <h2>COMMENTS</h2>
<p>You cannot specify a path or mailbox that contains whitespace characters (space, newline, etc.) Do not bug me about this. Having such filenames/pathnames is stupid anyway.</p>
<p>I've deliberately tried to use the same syntax as <b>mutt</b> uses for its configuration-file <i>muttrc</i> whenever possible, to facilitate sourcing of <i>$HOME/.lsmboxrc</i> from your <i>$HOME/.muttrc</i>. <b>lsmbox_mail_command</b> will, however, cause <b>mutt</b> to emit an error.</p>
 <h2>SEE ALSO</h2>
<p><b>lsmbox</b>(1), <b><a href="/docs/linux/man/5-muttrc/">muttrc</a></b>(5)</p>
 <h2>HISTORY</h2>
<p>Apr 16 2006: Updated for v2.1.0 of lsmbox. <br/> Apr 16 2004: Updated for v2.0.0 of lsmbox. <br/> Mar 13 2004: Updated for v1.9.0 of lsmbox. <br/> Jan 16 2003: Minor fixes. <br/> Jan 06 2003: Minor fixes. <br/> Dec 09 2002: Minor fixes. <br/> Nov 15 2002: Updated for v1.6.0 of lsmbox. <br/> Nov 13 2002: Add note about '+' and '='. <br/> Nov 06 2002: Minor changes. <br/> Nov 04 2002: Minor change. <br/> Oct 29 2002: Fixed a typo. <br/> Oct 28 2002: Fixed a typo. <br/> Oct 26 2002: Updated for v1.1.0 of lsmbox. <br/> Oct 26 2002: Updated for v1.0.1 of lsmbox. <br/> Oct 21 2002: Initial release.</p>
 <h2>AUTHOR</h2>
<p>lsmbox and its manual-pages are written by David Weinehall &lt;<i>tao@acc.umu.se</i>&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>tao@acc.umu.se</i>&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2006 David Weinehall <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
