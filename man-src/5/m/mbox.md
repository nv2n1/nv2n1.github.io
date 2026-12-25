---
title: "mbox(5)"
name: "mbox"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mbox/"
description: "mbox – Format for mail message storage."
---

<p>mbox – Format for mail message storage.</p> <h2>DESCRIPTION</h2>
<p>This document describes the format traditionally used by Unix hosts to store mail messages locally. <b>mbox</b> files typically reside in the system's mail spool, under various names in users' Mail directories, and under the name <b>mbox</b> in users' home directories.</p>
<p>An <b>mbox</b> is a text file containing an arbitrary number of e-mail messages. Each message consists of a postmark, followed by an e-mail message formatted according to <b>RFC822</b>, <b>RFC2822</b>. The file format is line-oriented. Lines are separated by line feed characters (ASCII 10).</p>
<p>A postmark line consists of the four characters &quot;From&quot;, followed by a space character, followed by the message's envelope sender address, followed by whitespace, and followed by a time stamp. This line is often called From_ line.</p>
<p>The sender address is expected to be <b>addr-spec</b> as defined in <b>RFC2822</b> 3.4.1. The date is expected to be <b>date-time</b> as output by <b><a href="/docs/linux/man/3-asctime/">asctime</a></b>(3). For compatibility reasons with legacy software, two-digit years greater than or equal to 70 should be interpreted as the years 1970+, while two-digit years less than 70 should be interpreted as the years 2000-2069. Software reading files in this format should also be prepared to accept non-numeric timezone information such as &quot;CET DST&quot; for Central European Time, daylight saving time.</p>
<p>Example:</p>
<dl> 
 
<dd>&gt;From example@example.com Fri Jun 23 02:56:55 2000</dd>
</dl>
<p>In order to avoid misinterpretation of lines in message bodies which begin with the four characters &quot;From&quot;, followed by a space character, the mail delivery agent must quote any occurrence of &quot;From &quot; at the start of a body line.</p>
<p>There are two different quoting schemes, the first (<b>MBOXO</b>) only quotes plain &quot;From &quot; lines in the body by prepending a '&gt;' to the line; the second (<b>MBOXRD</b>) also quotes already quoted &quot;From &quot; lines by prepending a '&gt;' (i.e. &quot;&gt;From &quot;, &quot;&gt;&gt;From &quot;, ...). The later has the advantage that lines like</p>
<dl> 
 
<dd>&gt;From the command line you can use the '-p' option</dd>
</dl>
<p>aren't dequoted wrongly as a <b>MBOXRD</b>-MDA would turn the line into</p>
<dl> 
 
<dd>&gt;&gt;From the command line you can use the '-p' option</dd>
</dl>
<p>before storing it. Besides <b>MBOXO</b> and <b>MBOXRD</b> there is also <b>MBOXCL</b> which is <b>MBOXO</b> with a &quot;Content-Length:&quot;-field with the number of bytes in the message body; some MUAs (like <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1)) do automatically transform <b>MBOXO</b> mailboxes into <b>MBOXCL</b> ones when ever they write them back as <b>MBOXCL</b> can be read by any <b>MBOXO</b>-MUA without any problems.</p>
<p>If the modification-time (usually determined via <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)) of a nonempty <b>mbox</b> file is greater than the access-time the file has new mail. Many MUAs place a Status: header in each message to indicate which messages have already been read.</p> <h2>LOCKING</h2>
<p>Since <b>mbox</b> files are frequently accessed by multiple programs in parallel, <b>mbox</b> files should generally not be accessed without locking.</p>
<p>Three different locking mechanisms (and combinations thereof) are in general use:</p>
<ul> <li><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locking is mostly used on recent, POSIX-compliant systems. Use of this locking method is, in particular, advisable if <b>mbox</b> files are accessed through the Network File System (NFS), since it seems the only way to reliably invalidate NFS clients' caches.</li> <li><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking is mostly used on BSD-based systems.</li> <li>Dotlocking is used on all kinds of systems. In order to lock an <b>mbox</b> file named <i>folder</i>, an application first creates a temporary file with a unique name in the directory in which the <i>folder</i> resides. The application then tries to use the <b><a href="/docs/linux/man/2-link/">link</a></b>(2) system call to create a hard link named <i>folder.lock</i> to the temporary file. The success of the <b><a href="/docs/linux/man/2-link/">link</a></b>(2) system call should be additionally verified using <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) calls. If the link has succeeded, the mail folder is considered dotlocked. The temporary file can then safely be unlinked.</li>
</ul>
<dl> 
 
<dd>In order to release the lock, an application just unlinks the <i>folder.lock</i> file.</dd>
</dl>
<p>If multiple methods are combined, implementors should make sure to use the non-blocking variants of the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) system calls in order to avoid deadlocks.</p>
<p>If multiple methods are combined, an <b>mbox</b> file must not be considered to have been successfully locked before all individual locks were obtained. When one of the individual locking methods fails, an application should release all locks it acquired successfully, and restart the entire locking procedure from the beginning, after a suitable delay.</p>
<p>The locking mechanism used on a particular system is a matter of local policy, and should be consistently used by all applications installed on the system which access <b>mbox</b> files. Failure to do so may result in loss of e-mail data, and in corrupted <b>mbox</b> files.</p> <h2>FILES</h2>
<p><i>/var/spool/mail/$LOGNAME</i></p>
<p><b>$LOGNAME</b>'s incoming mail folder.</p>
<p><i>$HOME/mbox</i></p>
<p>user's archived mail messages, in his <b>$HOME</b> directory.</p>
<p><i>$HOME/Mail/</i></p>
<p>A directory in user's <b>$HOME</b> directory which is commonly used to hold <b>mbox</b> format folders.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-asctime/">asctime</a></b>(3), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5), <b>RFC822</b>, <b>RFC976</b>, <b>RFC2822</b></p> <h2>AUTHOR</h2>
<p>Thomas Roessler &lt;roessler@does-not-exist.org&gt;, Urs Janssen &lt;urs@tin.org&gt;</p> <h2>HISTORY</h2>
<p>The <b>mbox</b> format occurred in Version 6 AT&amp;T Unix. <br/> A variant of this format was documented in <b>RFC976</b>.</p>
