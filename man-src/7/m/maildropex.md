---
title: "maildropex(7)"
name: "maildropex"
section: "7"
letter: "m"
url: "/docs/linux/man/7-maildropex/"
description: "maildropex – maildrop filtering language examples"
---

<p>maildropex – maildrop filtering language examples</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.mailfilter, $HOME/.mailfilters/*</code></pre><h2>DESCRIPTION</h2>
<p>If $HOME/.mailfilter exists, filtering instructions in this file will be carried out prior to delivering the message. The filtering instructions may instruct <b>maildrop</b> to discard the message, save the message in a different mailbox, or forward the message to another address. If $HOME/.mailfilter does not exist, or does not provide explicit delivery instructions, <b>maildrop</b> delivers the message to the user's system mailbox.</p>
<p>The files in $HOME/.mailfilters are used when <b>maildrop</b> is invoked in embedded mode.</p> <h2>EXAMPLES</h2>
<p>Take all mail that's sent to the 'auto' mailing list, and save it in Mail/auto. The 'auto' mailing list software adds a &quot;Delivered-To: auto@domain.com&quot; header to all messages:</p>
 <pre>if (/^Delivered-To: *auto@domain\.com$/)
    to Mail/auto</pre> <p>After the <b>to</b> command delivers the message, <b>maildrop</b> automatically stops filtering and terminates without executing the subsequent instructions in the filter file.</p>
<p>Take all mail from &lt;boss@domain.com&gt; about the current project status, save it in Mail/project, then forward a copy to John:</p>
 <pre>if (/^From: *boss@domain\.com/ \
    &amp;&amp; /^Subject:.*[:wbreak:]project status[:wbreak:]/)
{
    cc &quot;!john&quot;
    to Mail/project
}</pre> <p>Note that it is necessary to use a backslash in order to continue the <b>if</b> statement on the next line.</p>
<p>Keep copies of the last 50 messages that you received in the maildir directory 'backup'. NOTE: 'backup' must be a maildir directory, not a mailbox. You can create a maildir using the <b>maildirmake</b> command.</p>
 <pre>cc backup
`cd backup/new &amp;&amp; rm -f dummy \`ls -t | sed -e 1,50d\``</pre> <p>Put this at the beginning of your filter file, before any other filtering instructions. This is a good idea to have when you are learning <b>maildrop</b>. If you make a mistake and accidentally delete a message, you can recover it from the backup/new subdirectory.</p>
<p>Save messages that are at least 100 lines long (approximately) into Mail/IN.Large::</p>
 <pre>     if ( $LINES &gt; 100 )
        to Mail/IN.Large</pre> <p>Send messages from the auto mailing list to the program 'archive', using a lock file to make sure that only one instance of the archive program will be running at the same time:</p>
 <pre>     if (/^Delivered-To: *auto@domain\.com$/)
        dotlock &quot;auto.lock&quot; {
               to &quot;|archive&quot;
        }</pre> <p>Check if the Message-ID: header in the message is identical to the same header that was recently seen. Discard the message if it is, otherwise continue to filter the message:</p>
 <pre>`reformail -D 8000 duplicate.cache`
if ( $RETURNCODE == 0 )
    exit</pre> <p>The <b>reformail</b>[1] command maintains a list of recently seen Message-IDs in the file duplicate.cache.</p>

<p><br/>
<b>Note</b>
</p><p>Unlike a similar feature in the <b>formail</b> command, <b>reformail</b>[1] takes care of locking the file, so it's not necessary to implement your own locking mechanism for this option.</p>
 <p>Here's a more complicated example. This fragment is intended to go right after the message has been filtered according to your regular rules, and just before the message should be saved in your mailbox:</p>
 <pre>cc $DEFAULT
xfilter &quot;reformail -r -t&quot;
/^To:.*/
getaddr($MATCH) =~ /^.*/;
MATCH=tolower($MATCH)
flock &quot;vacation.lock&quot; {
        `grep -F -iqx &quot;$MATCH&quot; vacation.lst 2&gt;/dev/null || { \
                  echo &quot;$MATCH&quot; &gt;&gt;vacation.lst ; \
                  exit 1 ; \
              } `
}
if ( $RETURNCODE == 0 )
   exit
to &quot;| ( cat - ; echo ''; cat vacation.msg) | $SENDMAIL&quot;</pre> <p>This code maintains a list of everyone who sent you mail in the file called vacation.lst. When a message is received from anyone that is not already on the list, the address is added to the list, and the contents of the file vacation.msg are mailed back to the sender. This is intended to reply notify people that you will not be answering mail for a short period of time.</p>
<p>The first statement saves the original message in your regular mailbox. Then, <b></b><b>xfilter</b>[2] is used to generate an autoreply header to the sender. The To: header in the autoreply - which was the sender of the original message - is extracted, and the <b></b><b>getaddr</b>[3] function is used to strip the person's name, leaving the address only. The file vacation.lst is checked, using a lock file to guarantee atomic access and update (overkill, probably). Note that the backslashes are required.</p>
<p>If the address is already in the file, <b>maildrop</b> exits, otherwise the contents of vacation.msg are appended to the autoreply header, and mailed out.</p>

<p><br/>
<b>Note</b>
</p><p>An easier to make a vacation script is with <b></b><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)[4].</p>
 <p>Here's a version of the vacation script that uses a GDBM database file instead. The difference between this script and the previous script is that the previous script will send a vacation message to a given E-mail address only once. The following script will store the time that the vacation message was sent in the GDBM file. If it's been at least a week since the vacation message has been sent to the given address, another vacation message will be sent.</p>
<p>Even though a GDBM database file is used, locking is still necessary because the GDBM library does not allow more than one process to open the same database file for writing:</p>
 <pre>cc $DEFAULT
xfilter &quot;reformail -r -t&quot;
/^To:.*/
getaddr($MATCH) =~ /^.*/;
MATCH=tolower($MATCH)
flock &quot;vacation.lock&quot; {
    current_time=time;
    if (gdbmopen(&quot;vacation.dat&quot;, &quot;C&quot;) == 0)
    {
       if ( (prev_time=gdbmfetch($MATCH)) ne &quot;&quot; &amp;&amp; \
             $prev_time &gt;= $current_time - 60 * 60 * 24 * 7)
       {
           exit
       }
       gdbmstore($MATCH, $current_time)
       gdbmclose
    }
}
to &quot;| ( cat - ; echo ''; cat vacation.msg) | $SENDMAIL&quot;</pre> <p>This script requires that <b>maildrop</b> must be compiled with GDBM support enabled, which is done by default if GDBM libraries are present.</p>
<p>After you return from vacation, you can use a simple Perl script to obtain a list of everyone who sent you mail (of course, that can also be determined by examining your mailbox).</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[5], <b></b><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)[6], <b></b><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)[1], <b></b><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)[4], <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b>sendmail</b>(8).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>reformail</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/reformail.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>xfilter</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#xfilter</p>
<dl> 
<dt> 3.</dt> 
<dd><b>getaddr</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#getaddr</p>
<dl> 
<dt> 4.</dt> 
<dd><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/mailbot.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html</p>
