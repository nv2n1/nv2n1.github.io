---
title: "mw-mailsync(1)"
name: "mw-mailsync"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mw-mailsync/"
description: "mw-mailsync – sync mail accounts set up with mw."
---

<p>mw-mailsync – sync mail accounts set up with <b>mw.</b></p> <h2>SYNOPSIS</h2>
<pre><code>mw-mailsync [ OPTIONS ]... [ ACCOUNTS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mw-mailsync</b> syncs the mail of all accounts set up with <b>mw,</b> or if account names are given, syncs only those accounts.</p>
<p><b>mw-mailsync</b> can also pass on options to <b>mbsync,</b> which it uses to sync mail. <b>mw-mailsync</b> is a wrapper for <b>mbsync,</b> but also automatically reindexes new mail with <b>notmuch,</b> gives notifications if new mail is found and can also be set as a cronjob to sync and index mail quietly in the background.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>mw-mailsync</b></dt> 
<dd>sync all mail accounts and notify user if there is new mail</dd> 
<dt><b>mw-mailsync account@example.org</b></dt> 
<dd>only sync the <b>account@example.org</b> account.</dd> 
<dt><b>-*</b></dt> 
<dd>See the <b>mbsync</b> manual for additional options that can be used.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Luke Smith &lt;luke@lukesmith.xyz&gt; originally in 2018.</p> <h2>LICENSE</h2>
<p>GPLv3</p> <h2>SEE ALSO</h2>
<p><b>mw</b>(1), <b><a href="/docs/linux/man/1-neomutt/">neomutt</a></b>(1), <b>neomuttrc</b>(1) <b><a href="/docs/linux/man/1-mbsync/">mbsync</a></b>(1), <b><a href="/docs/linux/man/1-mpop/">mpop</a></b>(1), <b><a href="/docs/linux/man/1-msmtp/">msmtp</a></b>(1), <b>notmuch</b>(1), <b><a href="/docs/linux/man/1-abook/">abook</a></b>(1)</p>
