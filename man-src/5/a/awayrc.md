---
title: "awayrc(5)"
name: "awayrc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-awayrc/"
description: "awayrc – configuration file for Away"
---

<p>awayrc – configuration file for Away</p> <h2>DESCRIPTION</h2>
<p>An away configuration file consists of a series of commands. Each line of the file may contain only one command. Command names are case-insensitive. Commands and arguments are separated by spaces.</p>
<p>The hash mark, or pound sign (&quot;#&quot;), is used as a comment character. You can use it to annotate your configuration file. All text after the comment character to the end of the line is ignored.</p>
<p>Take note that if any mailboxes are configured in the rc file, they will be the only mailboxes checked, which means that you must add your inbox--the <b>$MAIL</b> environment variable will be ignored.</p> <h2>COMMANDS</h2>
<dl> 
<dt>mail VALUE</dt> 
<dd>This command allows the user to disable or enable the checking of the user's mailboxes. If mail checking is disabled, all <i>mailbox</i> and <i>maildir</i> commands are ignored. VALUE can be 0, 1, no, or yes. The default value is 'yes'.</dd> 
<dt>mailbox FILENAME</dt> 
<dd>A file that should be checked for &quot;new mail.&quot; The filename will be appended to the previous <b>maildir</b> declaration. An optional description of the mailbox may be supplied. If the description contains a space, the entire description must be enclosed in braces, &quot;{&quot; and &quot;}&quot;.</dd> 
<dt>maildir DIRECTORY</dt> 
<dd>A path where subsequent <b>mailbox</b> declarations will be located. The only argument is the path itself.</dd> 
<dt>persist VALUE</dt> 
<dd>This command will set whether to do persistent mail checking. VALUE can be 0, 1, no, or yes. The default value is 'yes'.</dd> 
<dt>time SECONDS</dt> 
<dd>This command will set the number of seconds that away sleeps before performing its background tasks. Presently, the only background task that away will perform is the checking of mailboxes. The SECONDS value must be more than the minimum, which set at compile time. The only argument is the number of seconds. The default value is 300.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># check mailboxes
mail yes
# check mail every 60 seconds
time 60
# do not do persistent checking
persist no
# inbox
maildir /var/spool/mail
    mailbox johndoe                {your Inbox}
# procmail folders
maildir /home/johndoe/mail
    mailbox linux-security         {Linux Security}
    mailbox mutt-announce          {Mutt Announce}</pre> <h2>FILES</h2>
<p><i>~/.awayrc</i></p>
<p>Per user configuration file.</p> <h2>BUGS</h2>
<p>Bug reports should be sent to the away mailing list &lt;away@unbeatenpath.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>away</b>(1)</p> <h2>AUTHORS</h2>
<p>Cameron Moore &lt;cameron@unbeatenpath.net&gt;, and others.</p>
