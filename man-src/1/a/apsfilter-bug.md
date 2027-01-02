---
title: "apsfilter-bug(1)"
name: "apsfilter-bug"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apsfilter-bug/"
description: "apsfilter-bug – create a half-automatic bug report for apsfilter"
---

<p><code>apsfilter-bug</code> – create a half-automatic bug report for apsfilter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apsfilter-bug</code></td> <td></td> </tr>
</table><h2>OPTIONS</h2>
<p>none</p> <h2>DESCRIPTION</h2>
<p>With the <code>apsfilter-bug</code> script you can automatically create a bug report for apsfilter(1). A template report file is created which you can edit with your favourite editor ( <a href="/docs/linux/man/1-emacs/">emacs</a>(1) by default, or whatever is entered in the environment variable <code>EDITOR ).</code></p>
<p>You will see a couple of lines starting with '#'; these lines will be removed before the report is sent. So if you want to use the '#' character at the beginning of a line, just indent it with a space.</p>
<p>A very important piece of the bug report is the debugging log created by aps2file(1), probably with a command like</p>
<p><code>aps2file -D -o /dev/null [-P...] [-Z...] [input] 2&gt; log.txt</code></p><p>Unless you don't even have a chance to create a debugging log, it is crucial for serious bug hunting.</p><p>After you have filled in as much (useful) information as possible, you must save the file under its original name, then exit your editor.</p>
<p>If you invoked <code>apsfilter-bug</code> by accident, or if you need some additional system information to include into the bug report, just exit your editor without saving the file.</p> <h2>NOTES</h2>
<p>In addition to the stuff you've edited, some more information is appended to the bug report automatically:</p>

<dl> 
<dt>apsfilter version</dt> 
<dd>7.2.6-stable</dd> 
<dt>ghostscript version</dt> 
<dd>(from 'gs --version')</dd> 
<dt>system id</dt> 
<dd>(from 'uname -a')</dd> 
<dt>configure options</dt> 
<dd>--prefix=/usr --sysconfdir=/etc --mandir=/usr/share/man --with-awk=/usr/bin/awk --with-sendmail=/usr/sbin/sendmail --with-shell=/bin/bash</dd> 
<dt>shell executable</dt> 
<dd>/bin/bash</dd> 
<dt>awk executable</dt> 
<dd>/usr/bin/awk</dd> 
<dt>sendmail executable</dt> 
<dd>/usr/sbin/sendmail</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/bin/aps2file</dt> 
<dd>script to create debugging output</dd>
</dl> <h2>SEE ALSO</h2>
<p>apsfilter(1), aps2file(1)</p> <h2>BUGS</h2>
<p>See apsfilter software center - <code>http://www.apsfilter.org/</code> - for new versions, bugfixes and known bugs.</p>
<p>Please use the new tool apsfilter-bug(1) to release bug- or problem reports. It automatically presents you a <code>form</code> in an editor window which asks you some standard questions. If you save and quit the editor session, then this report is sent automatically via <code>e-mail</code> to the proper apsfilter mailinglist.</p>
<p>If apsfilter fails to print something or prints it in a way you wouldn't expect and you want to report an apsfilter error then please save the debugging output of one print session using the new aps2file(1) utility by typing <code>aps2file -D -Z options file &gt; /dev/null 2&gt; file.debug</code> and including the debugging output in the file <code>file.debug</code> into the edit session of the <code>apsfilter-bug</code> utility, so that it is included into the mail to the apsfilter mailinglist.</p>
<p>Please note that you need to run /bin/sh (Bourne Shell), bash or a compatible shell, so that the above mentioned output redirection works. Under C-shell (/bin/csh) or tcsh it would't work. If you don't know, then simply make sure you use the Bournce shell by typing <code>/bin/sh</code> or <code>bash</code>, then you should have no problems with redirection of <code>stdout</code> and <code>stderr</code> (&gt; /dev/null 2&gt; file.debug).</p> <h2>DOCUMENTATION</h2>
<p>See official apsfilter homepage</p>
<dl> 
<dt>http://www.apsfilter.org/handbook.html</dt> 
<dd>Apsfilter Handbook including the Frequently Asked Questions (FAQ)</dd>
</dl> <h2>USER FORUM</h2>
<p>Please send questions to the official apsfilter help channel <code>apsfilter-help@apsfilter.org</code>. The above section <code>BUGS</code> and the file <code>HOWTO-BUGREPORTS</code> tells you how to report bugs. If you want to know how to troubleshoot your apsfilter installation, please read the manpage aps2file(1) and apsfilter-bug(1) as well as the <code>Apsfilter Handbook</code> carefully.</p> <h2>HISTORY</h2>
<p>The <code>apsfilter-bug</code> manpage has been written by Michael Loßin &lt;phallobst@web.de&gt; and first appeared in apsfilter V 7.1.0.</p>
