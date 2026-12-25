---
title: "mmdf(5)"
name: "mmdf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mmdf/"
description: "mmdf – Multi-channel Memorandum Distribution Facility mailbox format"
---

<p>MMDF – Multi-channel Memorandum Distribution Facility mailbox format</p> <h2>DESCRIPTION</h2>
<p>This document describes the <b>MMDF</b> mailbox format used by some MTAs and MUAs (i.e. <b>scomail</b>(1)) to store mail messages locally.</p>
<p>An <b>MMDF</b> mailbox is a text file containing an arbitrary number of e-mail messages. Each message consists of a postmark, followed by an e-mail message formatted according to <b>RFC822</b> / <b>RFC2822</b>, followed by a postmark. The file format is line-oriented. Lines are separated by line feed characters (ASCII 10). A postmark line consists of the four characters &quot;^A^A^A^A&quot; (Control-A; ASCII 1).</p>
<dl> 
<dt>Example of a <b>MMDF</b> mailbox holding two mails:</dt> 

</dl> <pre>^A^A^A^A
From: example@example.com
To: example@example.org
Subject: test

&gt;From what I learned about the MMDF-format:
^A^A^A^A
^A^A^A^A
From: example@example.com
To: example@example.org
Subject: test 2

bar
^A^A^A^A</pre> <p>In contrast to most other single file mailbox formats like MBOXO and MBOXRD (see <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5)) there is no need to quote/dequote &quot;From &quot;-lines in <b>MMDF</b> mailboxes as such lines have no special meaning in this format.</p>
<p>If the modification-time (usually determined via <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)) of a nonempty mailbox file is greater than the access-time the file has new mail. Many MUAs place a Status: header in each message to indicate which messages have already been read.</p> <h2>LOCKING</h2>
<p>Since <b>MMDF</b> files are frequently accessed by multiple programs in parallel, <b>MMDF</b> files should generally not be accessed without locking.</p>
<p>Three different locking mechanisms (and combinations thereof) are in general use:</p>
<ul> <li><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) locking is mostly used on recent, POSIX-compliant systems. Use of this locking method is, in particular, advisable if <b>MMDF</b> files are accessed through the Network File System (NFS), since it seems the only way to reliably invalidate NFS clients' caches.</li> <li><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking is mostly used on BSD-based systems.</li> <li>Dotlocking is used on all kinds of systems. In order to lock an <b>MMDF</b> file named <i>folder</i>, an application first creates a temporary file with a unique name in the directory in which the <i>folder</i> resides. The application then tries to use the <b><a href="/docs/linux/man/2-link/">link</a></b>(2) system call to create a hard link named <i>folder.lock</i> to the temporary file. The success of the <b><a href="/docs/linux/man/2-link/">link</a></b>(2) system call should be additionally verified using <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) calls. If the link has succeeded, the mail folder is considered dotlocked. The temporary file can then safely be unlinked.</li>
</ul>
<dl> 
 
<dd>In order to release the lock, an application just unlinks the <i>folder.lock</i> file.</dd>
</dl>
<p>If multiple methods are combined, implementors should make sure to use the non-blocking variants of the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) system calls in order to avoid deadlocks.</p>
<p>If multiple methods are combined, an <b>MMDF</b> file must not be considered to have been successfully locked before all individual locks were obtained. When one of the individual locking methods fails, an application should release all locks it acquired successfully, and restart the entire locking procedure from the beginning, after a suitable delay.</p>
<p>The locking mechanism used on a particular system is a matter of local policy, and should be consistently used by all applications installed on the system which access <b>MMDF</b> files. Failure to do so may result in loss of e-mail data, and in corrupted <b>MMDF</b> files.</p> <h2>CONFORMING TO</h2>
<p><b>MMDF</b> is not part of any currently supported standard.</p> <h2>HISTORY</h2>
<p><b>MMDF</b> was developed at the University of Delaware by Dave Crocker.</p> <h2>SEE ALSO</h2>
<p><b>scomail</b>(1), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b>RFC822</b>, <b>RFC2822</b></p>
 <h2>AUTHOR</h2>
<p>Urs Janssen &lt;urs@tin.org&gt;</p>
