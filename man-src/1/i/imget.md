---
title: "imget(1)"
name: "imget"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imget/"
description: "imget – get mail/news messages"
---

<p>imget – get mail/news messages</p> <h2>SYNOPSIS</h2>
<pre><code>imget [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imget</i> command incorporates messages from mail/news servers.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=STRING</i></dt> 
<dd>Message source: 'local[:path_of_mailbox]', 'pop[/APOP|/RPOP|/POP][:user][@host]', 'imap[[/AUTH|/LOGIN]|%folder[//AUTH|//LOGIN]][:user][@host]', 'nntp:group[@host]', or 'stdin'.</dd> 
<dt><i>-d, --dst=STRING</i></dt> 
<dd>Message destination: &quot;+folder&quot; or &quot;=locally.saved.news&quot;.</dd> 
<dt><i>-n, --noscan={on,off}</i></dt> 
<dd>No scan listings.</dd> 
<dt><i>-o, --scaninboxonly={on,off}</i></dt> 
<dd>Do not show scanned-lines if InboxFolder != dst.</dd> 
<dt><i>-f, --form=STRING</i></dt> 
<dd>Scan format. Default value is &quot;%+5n %m%d %-14A %S || %b&quot;.</dd> 
<dt><i>-b, --buffer={on,off}</i></dt> 
<dd>Make output data buffered.</dd> 
<dt><i>-j, --jissafe={on,off}</i></dt> 
<dd>Safe manner for JIS. Default value is &quot;on&quot;.</dd> 
<dt><i>-w, --width=NUM</i></dt> 
<dd>Width of result for scan listings. Default value is 80.</dd> 
<dt><i>-l, --lock=STRING</i></dt> 
<dd>Local mailbox locking style (none, flock, file). Default value is &quot;flock&quot;.</dd> 
<dt><i>-r, --rpath=STRING</i></dt> 
<dd>Conversion of UNIX From line into Return-Path: (append, ignore, replace). Default value is &quot;append&quot;.</dd> 
<dt><i>-k, --keep=NUM</i></dt> 
<dd>Preserve messages. Default value is 0. <p>(POP: in days; 0=delete immediately, -1=preserve forever)</p> <p>(otherwise: 0=delete immediately, non0=preserve forever)</p> </dd> 
<dt><i>-p, --protokeep=STRING</i></dt> 
<dd>Protocol type to use for keeping messages on POP (UIDL, LAST, STATUS, MSGID). Timed out deletion is not supported with LAST. Default value is &quot;UIDL&quot;.</dd> 
<dt><i>-u, --usecl={on,off}</i></dt> 
<dd>Use value of Content-Length header for delimitation. (effective only if source of messages is local).</dd> 
<dt><i>-c, --count=NUM</i></dt> 
<dd>Number of messages to be gotten in a process (NNTP).</dd> 
<dt><i>-m, --mode=STRING</i></dt> 
<dd>Processing mode: &quot;get&quot;, &quot;from&quot; or &quot;check&quot;. Default value is &quot;get&quot;.</dd> 
<dt><i>-a, --assoc=STRING</i></dt> 
<dd>Association list: dst1=src1;dst2=src2;... This overrides --dst and --src options.</dd> 
<dt><i>-x, --mimedecodequoted={on,off}</i></dt> 
<dd>Decode broken mime-encoded strings.</dd> 
<dt><i>-S, --sshserver=SERVER</i></dt> 
<dd>SSH port relay server.</dd> 
<dt><i>-q, --quiet={on,off}</i></dt> 
<dd>Do not show any messages.</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--debug=DEBUG_OPTION</i></dt> 
<dd>Print debug messages when running.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
