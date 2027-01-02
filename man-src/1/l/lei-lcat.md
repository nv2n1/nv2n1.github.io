---
title: "lei-lcat(1)"
name: "lei-lcat"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-lcat/"
description: "lei-lcat – display local copy of messages(s)"
---

<p>lei-lcat – display local copy of messages(s)</p> <h2>SYNOPSIS</h2>
<p>lei lcat [OPTIONS] MSGID_OR_URL [MSGID_OR_URL...]</p><pre><code>lei lcat [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>lcat (local cat) is a wrapper around <b>lei-q</b>(1) that displays local messages by Message-ID. It is able to extract Message-IDs from URLs as well as from common formats such as &quot;&lt;$MSGID&gt;&quot; and &quot;id:$MSGID&quot;. When reading from stdin, input that isn't understood is discarded, so the caller doesn't have to bother extracting the Message-ID or link from surrounding text (e.g., a &quot;Link: $URL&quot; line).</p> <h2>OPTIONS</h2>
<p>The following options, described in <b>lei-q</b>(1), are supported. One deviation from <b>lei-q</b>(1) is the default output format is &quot;-f text&quot; when writing to stdout.</p>
<dl> 
<dt>--format=FORMAT</dt> 
 
<dt>-f FORMAT</dt> 
<dd>Most commonly &quot;text&quot; (the default) or &quot;reply&quot; to display the message(s) in a format suitable for trimming and sending as a email reply.</dd> 
<dt>--stdin</dt> 

</dl>
<dl> 
<dt>-</dt> 
<dd>&quot;lei lcat&quot; implicitly reads from stdin if it is a <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7) or regular file. This is handy for invoking &quot;lei lcat&quot; from inside an $EDITOR session (assuming you use an $EDITOR which lets you pipe arbitrary lines to arbitrary commands).</dd>
</dl>
<dl> 
<dt>--[no-]remote</dt> 
 
<dt>--no-local</dt> 
 
<dt>--no-external</dt> 
 
<dt>--no-import-remote</dt> 
 
<dt>--torsocks=auto|no|yes, --no-torsocks</dt> 
 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 
 
<dt>-o MFOLDER, --output=MFOLDER</dt> 
 
<dt>-d STRATEGY, --dedupe=STRATEGY</dt> 
 
<dt>-t, --threads</dt> 
 
<dt>-s KEY, --sort=KEY</dt> 
 
<dt>-r, --reverse</dt> 
 
<dt>--offset=NUMBER</dt> 
 
<dt>-g, --globoff</dt> 
 
<dt>-a, --augment</dt> 
 
<dt>--lock=METHOD</dt> 
 
<dt>--alert=COMMAND</dt> 
 
<dt>--mua=COMMAND</dt> 
 
<dt>--no-color</dt> 

</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-q</b>(1), <b>lei-blob</b>(1)</p>
