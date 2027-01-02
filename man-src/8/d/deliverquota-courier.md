---
title: "deliverquota.courier(8)"
name: "deliverquota-courier"
section: "8"
letter: "d"
url: "/docs/linux/man/8-deliverquota-courier/"
description: "deliverquota – deliver to a maildir with a quota"
---

<p>deliverquota – deliver to a maildir with a quota</p> <h2>SYNOPSIS</h2>
<pre><code>deliverquota [-c] [-w percent] [-W filename] {maildir} {quota}</code></pre><h2>DESCRIPTION</h2>
<p><b>deliverquota</b> delivers mail to a <i>maildir</i> taking into account any software-imposed quota on the maildir. This manually-enforced quota mechanism is described in the <b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[1] and <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[2] manual pages. Instead of setting up your mail server to deliver the message directly to a maildir, configure the mail server to run the <b>deliverquota</b> program in order to deliver the message, and specify the location of the maildir as the argument to <b>deliverquota</b>.</p>
<p>The second argument to <b>deliverquota</b> is optional. If present, <i>quota</i> specifies a new quota setting for this maildir. Specifying <i>quota</i> is equivalent to running <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[2] with the <b>-q</b> option. The second argument to <b>deliverquota</b> is considered obsolete, and may be removed in the future.</p>
<p><b>deliverquota</b> reads the message from standard input and delivers it to <i>maildir</i>. <i>maildir</i> may specify a path directly to a maildir folder, not the main <i>maildir</i> (as long as the folder was created by the <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[2] command.</p>
<p>The <b>-c</b> option automatically creates the maildir, and all missing parent subdirectories (as '<b>mkdir -p</b>'). This option should be used with caution.</p>
<p>The <b>-w N</b> option places a warning message into the maildir if the maildir has a quota setting, and after the message was successfully delivered the maildir was at least <i>N</i> percent full. The warning message is copied from the file specified by the <b>-W</b> option, or from /etc/courier/quotawarnmsg if <b>-W</b> was not specified. The &quot;Date:&quot; and &quot;Message-Id:&quot; headers are added to the message. The warning is repeated every 24 hours (at least), until the maildir drops below <i>N</i> percent full.</p> <h2>RETURN CODE</h2>
<p><b>deliverquota</b> delivers the message to the maildir and terminates with exit code 0 if the message can be delivered without going over quota.</p>
<p>If the maildir is over its specified quota: the maildrop version of <b>deliverquota</b> terminates with an exit code 77 (EX_NOPERM); the Courier version of <b>deliverquota</b> terminates with an exit code 75 (EX_TEMPFAIL).</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[1], <b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[2].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildirquota.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirmake.html</p>
