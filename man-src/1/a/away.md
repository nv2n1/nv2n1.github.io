---
title: "away(1)"
name: "away"
section: "1"
letter: "a"
url: "/docs/linux/man/1-away/"
description: "away – terminal locking program"
---

<p>away – terminal locking program</p> <h2>SYNOPSIS</h2>
<pre><code>away [OPTIONS] message [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>away</b> is a simple program that locks your terminal, checks for new mail in any given number of mailboxes, and lets other users know why you are inactive.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --mail</dt> 
<dd>Enable checking of mail.</dd> 
<dt>-C, --nomail</dt> 
<dd>Disable checking of mail.</dd> 
<dt>-f, --rcfile=FILE</dt> 
<dd>Specify an alternative configuration file instead of the default ~/.awayrc file.</dd> 
<dt>-F, --norcfile</dt> 
<dd>Ignore user configuration file.</dd> 
<dt>-h, --help</dt> 
<dd>Display help.</dd> 
<dt>-m, --message</dt> 
<dd>Execute as the remainder of the command line, effectively stripping off the executable name and additional switches.</dd> 
<dt>-p, --persist</dt> 
<dd>Continue checking for new mail as long as there is at least one mailbox that has not received new mail.</dd> 
<dt>-P, --nopersist</dt> 
<dd>Stop checking mail if any mailbox is found to have new mail.</dd> 
<dt>-t, --time=SECONDS</dt> 
<dd>Set the number of second that away sleeps before performing its background tasks. Presently, the only background task that away will perform is the checking of mailboxes.</dd> 
<dt>-T, --notime</dt> 
<dd>Ignore any options to set the time interval and use the default number of seconds.</dd> 
<dt>-v, --version</dt> 
<dd>Display version information.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.awayrc</i></p>
<p>Per user configuration file. See <b>awayrc</b>(5) for further details.</p>
<p><i>/etc/pam.d/away</i></p>
<p>The <b>Linux-PAM</b> configuration file.</p> <h2>BUGS</h2>
<p>Bug reports should be sent to the away mailing list &lt;away@unbeatenpath.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>awayrc</b>(5)</p> <h2>AUTHORS</h2>
<p>Cameron Moore &lt;cameron@unbeatenpath.net&gt;, and others.</p>
