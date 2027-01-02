---
title: "isbg(1)"
name: "isbg"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isbg/"
description: "isbg – scans an IMAP Inbox and runs every entry against SpamAssassin."
---

<p>isbg – scans an IMAP Inbox and runs every entry against SpamAssassin.</p> <h2>SYNOPSIS</h2>
<p>isbg --imaphost &lt;hostname&gt; --imapuser &lt;username&gt; [options]</p><p>isbg --imaphost &lt;hostname&gt; --imapuser &lt;username&gt; --imaplist [options]</p><pre><code>isbg (-h | --help)</code></pre><p>isbg --usage</p><p>isbg --version</p><h2>DESCRIPTION</h2>
<p>isbg scans an IMAP Inbox and runs every entry against SpamAssassin. For any entries that match, the message is copied to another folder, and the original marked or deleted.</p>
<p>Works with all common IMAP servers, can do IMAP over SSL, can remember your password, will work painlessly against multiple IMAP accounts and servers, is not involved in the mail delivery process, and so can run on any machine that can contact your IMAP server and has the possibility to skip spam detection to stick only to the teach feature.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--imaphost</b> <i>hostname</i></dt> 
<dd>IMAP server name</dd> 
<dt><b>--imapuser</b> <i>username</i></dt> 
<dd>Who you login as</dd> 
<dt><b>--imaplist</b></dt> 
<dd>List imap directories</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help screen</dd> 
<dt><b>--usage</b></dt> 
<dd>Show usage information</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Do not actually make any changes</dd> 
<dt><b>--delete</b></dt> 
<dd>The spams will be marked for deletion from your inbox</dd> 
<dt><b>--deletehigherthan</b> <i>#</i></dt> 
<dd>Delete any spam with a score higher than <i>#</i></dd> 
<dt><b>--exitcodes</b></dt> 
<dd>Use exitcodes to detail what happened</dd> 
<dt><b>--expunge</b></dt> 
<dd>Cause marked for deletion messages to also be deleted (only useful if <b>--delete</b> is specified)</dd> 
<dt><b>--flag</b></dt> 
<dd>The spams will be flagged in your inbox</dd> 
<dt><b>--gmail</b></dt> 
<dd>Delete by copying to '<i>[Gmail]/Trash</i>' folder</dd> 
<dt><b>--ignorelockfile</b></dt> 
<dd>Don't stop if lock file is present</dd> 
<dt><b>--imappasswd</b> <i>passwd</i></dt> 
<dd>IMAP account password. This however is a really bad idea since any user on the system can run <b>ps</b> and see the command line arguments</dd> 
<dt><b>--imapport</b> <i>port</i></dt> 
<dd>Use a custom port</dd> 
<dt><b>--imapinbox</b> <i>mbox</i></dt> 
<dd>Name of your inbox folder [Default: <i>INBOX</i>]</dd> 
<dt><b>--learnspambox</b> <i>mbox</i></dt> 
<dd>Name of your learn spam folder</dd> 
<dt><b>--learnhambox</b> <i>mbox</i></dt> 
<dd>Name of your learn ham folder</dd> 
<dt><b>--learnthendestroy</b></dt> 
<dd>Mark learnt messages for deletion</dd> 
<dt><b>--learnthenflag</b></dt> 
<dd>Flag learnt messages</dd> 
<dt><b>--learnunflagfed</b></dt> 
<dd>Only learn if unflagged (for <b>--learnthenflag</b>)</dd> 
<dt><b>--lockfilegrace</b>=&lt;min&gt;</dt> 
<dd>Set the lifetime of the lock file to [Default: <i>240.0</i>]</dd> 
<dt><b>--lockfilename</b> <i>file</i></dt> 
<dd>Override the lock file name</dd> 
<dt><b>--maxsize</b> <i>numbytes</i></dt> 
<dd>Messages larger than this will be ignored as they are unlikely to be spam</dd> 
<dt><b>--movehamto</b> <i>mbox</i></dt> 
<dd>Move ham to folder</dd> 
<dt><b>--noninteractive</b></dt> 
<dd>Prevent interactive requests</dd> 
<dt><b>--noreport</b></dt> 
<dd>Don't include the SpamAssassin report in the message copied to your spam folder</dd> 
<dt><b>--nostats</b></dt> 
<dd>Don't print stats</dd> 
<dt><b>--partialrun</b> <i>num</i></dt> 
<dd>Stop operation after scanning '<i>num</i>' unseen emails [Default: <i>50</i>]. You can run <b>isbg</b> without <b>--partialrun</b> with <i>--partialrun=0</i></dd> 
<dt><b>--passwdfilename</b> <i>file</i></dt> 
<dd>Use a file to supply the password</dd> 
<dt><b>--savepw</b></dt> 
<dd>Store the password to be used in future runs. This will save the password in a file in your home directory. The file is named <i>.isbg-XXXX</i> where XXXX is a 16 byte identifier based on the IMAP host, username and port number (the same as for the multiple accounts description above). You can override the filename with <b>--passwdfilename</b>. The password is obfuscated, so anyone just looking at the contents won't be able to see what it is. However, if they study the code to isbg then they will be able to figure out how to de-obfuscate it, and recover the original password. (isbg needs the original password each time it is run as well). Consequently you should regard this as providing minimal protection if someone can read the file.</dd> 
<dt><b>--spamc</b></dt> 
<dd>Use spamc instead of standalone SpamAssassin binary</dd> 
<dt><b>--spaminbox</b> <i>mbox</i></dt> 
<dd>Name of your spam folder [Default: <i>INBOX.Spam</i>]</dd> 
<dt><b>--nossl</b></dt> 
<dd>Don't use SSL to connect to the IMAP server</dd> 
<dt><b>--teachonly</b></dt> 
<dd>Don't search spam, just learn from folders</dd> 
<dt><b>--trackfile</b> <i>file</i></dt> 
<dd>Override the trackfile name</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show IMAP stuff happening</dd> 
<dt><b>--verbose-mails</b></dt> 
<dd>Show mail bodies (extra-verbose)</dd>
</dl><p>(Your inbox will remain untouched unless you specify <b>--flag</b> or <b>--delete</b>)</p> <h2>EXAMPLES</h2> <h3>Do your first run</h3> <p><b>$ isbg --imaphost  mail.foo.com --imapuser rogerb@mail.foo.com --imaplist</b> <b>--savepw</b></p><p><b>IMAP password for rogerb@mail.foo.org@mail.foo.org:</b></p>
<p>Will request the password for your user account and store it obfuscated for future use, after login, it will show the IMAP folder list:</p> <p><i>[u' INBOX&quot;', u' INBOX.Esborranys&quot;', u' INBOX.Spam&quot;', u' INBOX.Sent&quot;',</i> <i>u' INBOX.NOSPAM&quot;', u' INBOX.Archive&quot;', u' INBOX.Drafts&quot;',</i> <i>u' INBOX.Trash&quot;', u' INBOX.Paperera&quot;']</i></p><h3>Scan your account for spam</h3>
<p>In future uses you can scan for spam with:</p> <p><b>isbg --imaphost  mail.foo.com --imapuser rogerb@mail.foo.com</b></p><p>After some time, it will return the stats:</p> <p>0 spams found in 0 messages</p><p>0/0 was automatically deleted</p>
<h2>OVERVIEW</h2>
<p>The amount of time it takes will be proportional to the size of your inbox and the amount of mails specified with <b>--partialrun</b>. You can specify <b>--verbose</b> if you want to see the gory details of what is going on.</p>
<p>You can now examine your spam folder and will see what spam was detected. You can change the SpamAssassin threshold in your <i>user_prefs</i> file it created earlier.</p>
<p>isbg remembers which messages it has already seen, so that it doesn't process them again every time it is run. If you are testing and do want it to run again, then remove the trackfile (default <i>$HOME/.cache/isbg/track*</i>).</p>
<p>If you specified <b>--savepw</b> then isbg will remember your password the next time you run against the same server with the same username. You should not specify <b>--savepw</b> in future runs unless you want to change the saved password.</p>
<p>You'll probably want something to actually be done with the original spams in your inbox. By default nothing happens to them, but you have two options available. If you specify <b>--flag</b> then spams will be flagged.</p>
<p>You can get the messages marked for deletion by specifying <b>--delete</b>. If you never want to see them in your inbox, also specify the <b>--expunge</b> option after <b>--delete</b> and they will be removed when isbg logs out of the IMAP server.</p> <h3>SpamAssassin</h3>
<p>If you have never used SpamAssassin before, you'll probably be quite nervous about it being too good and taking out legitimate email, or not taking out enough spam. It has an easily adustable threshold to change how aggressive it is. Run the following command to create your preferences file (<i>$HOME/.spamassassin/user_prefs</i>):</p> 
<pre>$ spamassassin &lt;/dev/null &gt;/dev/null
</pre>
<h3>Your Folder Names</h3>
<p>Each IMAP implementation names their folders differently, and most IMAP clients manage to hide most of this from you. If your IMAP server is <i>Courier</i>, then your folders are all below INBOX, and use dots to separate the components.</p>
<p>The <i>UWash</i> server typically has the folders below Mail and uses slash (<i>/</i>) to separate components.</p>
<p>If you don't know how your IMAP folders are implemented, you can always use the <b>--imaplist</b> option to find out.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-spamassassin/">spamassassin</a>(1)</i>, <i>Mail::SpamAssassin::Conf(3)</i>.</p>
<p>The full documentation for isbg is maintained in &lt;https://isbg.gitlab.io/isbg&gt;</p> <h2>EXIT CODES</h2> <dl> 
<dt><b><i>0</i></b></dt> 
<dd>All went well.</dd> 
<dt><b><i>10</i></b></dt> 
<dd>There were errors in the command line arguments.</dd> 
<dt><b><i>11</i></b></dt> 
<dd>The IMAP server reported an error or error with the IMAP connection.</dd> 
<dt><b><i>12</i></b></dt> 
<dd>There was an error of communication between <i>spamc</i> or <i>SpamAssassin</i>.</dd> 
<dt><b><i>20</i></b></dt> 
<dd>The program was not launched in an interactive terminal.</dd> 
<dt><b><i>30</i></b></dt> 
<dd>Error with the <i>lock</i> file, is another instance of <b>isbg</b> must be running.</dd> 
<dt><b><i>-1</i></b></dt> 
<dd>Other errors.</dd>
</dl><p>With <b>--exitcodes</b> there are also:</p> <dl> 
<dt><b><i>1</i></b></dt> 
<dd>There was at least one new message, and none of them were spam.</dd> 
<dt><b><i>2</i></b></dt> 
<dd>There was at least one new message, and all them were spam.</dd> 
<dt><b><i>3</i></b></dt> 
<dd>There were new messages, with at least one spam and one non-spam.</dd>
</dl><h2>BUGS</h2>
<p>You can report bugs on &lt;https://gitlab.com/isbg/isbg/issues&gt;</p> <h2>Author</h2>
<p>See the CONTRIBUTORS file in the git repository for more information on who wrote and maintains this software</p> <h2>Copyright</h2>
<p>License GPLv3: GNU GPL version 3 https://gnu.org/licenses/gpl.html</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
