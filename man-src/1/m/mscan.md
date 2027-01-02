---
title: "mscan(1)"
name: "mscan"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mscan/"
description: "mscan – generate one-line message summaries"
---

<p><code>mscan</code> – generate one-line message summaries</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mscan</code></td> <td>[<code>-I</code>] [<code>-n</code>] [<code>-v</code>] [<code>-f</code> <var>format</var>] <var>msgs ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mscan</code> prints a one line summary for each message. (See mmsg(7) for the message argument syntax.)</p>
<p>If no <var>msgs</var> are specified, <code>mscan</code> reads filenames from the standard input, or scans the mails in the current sequence if used interactively.</p>
<p>By default, <code>mscan</code> will spawn a pager on its output when used interactively. See ENVIRONMENT for details on how to control this behaviour.</p>
<p>The default <var>format</var> is</p>

<p><code>%c%u%r %-3n %10d %17f %t %2i%s</code></p>
<p>that is, for each message, <code>mscan</code> prints relevant flags, the sequence number (if applicable), the date, the originator, and the subject of the message (possibly indented). A default <code>mscan</code> format may be specified in the user's mblaze-profile(5).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-I</code></dt> 
<dd>Force ISO date output, even for ‘<code>%d</code>’.</dd> 
<dt><code>-n</code></dt> 
<dd>Only print message numbers (or filenames, if the message is not in the current sequence).</dd> 
<dt><code>-v</code></dt> 
<dd>Print how many messages were scanned to standard error.</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>Format according to the string <var>format</var>, inspired by <a href="/docs/linux/man/3-printf/">printf</a>(3). <p>The following formatting codes may be used (<var>wd</var> overrides the default width):</p> <dl> 
<dt><code>\n</code></dt> 
<dd>Newline.</dd> 
<dt><code>\t</code></dt> 
<dd>Tab.</dd> 
<dt><code>%%</code></dt> 
<dd>A plain ‘<code>%</code>’.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>b</code></dt> 
<dd>Human-readable size of the message (in kilobytes).</dd> 
<dt><code>%c</code></dt> 
<dd>A ‘<code>&gt;</code>’ on the current message, otherwise a blank.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>d</code></dt> 
<dd>Adaptive date of the message. When <var>wd</var> is greater or equal to 19, the timestamp is shown in dottime format (<a href="https://dotti.me/">https://dotti.me/</a>).</dd> 
<dt><code>%</code>[<var>wd</var>]<code>D</code></dt> 
<dd>ISO date of the message (year, month, day). When <var>wd</var> is greater or equal to 16, the hour-minute timestamp will also be shown. When <var>wd</var> is greater or equal to 19, seconds will also be shown.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>f</code></dt> 
<dd>The ‘<code>From:</code>’ (or ‘<code>To:</code>’, if the message is from us).</dd> 
<dt><code>%</code>[<var>wd</var>]<code>F</code></dt> 
<dd>The maildir folder the message resides in.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>i</code></dt> 
<dd><var>wd</var> (default: 1) spaces per indentation depth in the thread tree.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>I</code></dt> 
<dd>The ‘<code>Message-ID:</code>’ of the message.</dd> 
<dt><code>%M</code></dt> 
<dd>The raw maildir flags of the message.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>n</code></dt> 
<dd>The number of the message in the current sequence.</dd> 
<dt><code>%r</code></dt> 
<dd>A ‘<code>-</code>’ on a replied-to message, or a ‘<code>:</code>’ on a forwarded message, or a blank.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>R</code></dt> 
<dd>The filename of the message.</dd> 
<dt><code>%</code>[<var>wd</var>]<code>s</code></dt> 
<dd>The subject of the message (defaults to remaining width).</dd> 
<dt><code>%</code>[<var>wd</var>]<code>S</code></dt> 
<dd>The subject of the message (defaults to remaining width), with leading ‘<code>Re:</code>’, ‘<code>Fwd:</code>’ etc. stripped.</dd> 
<dt><code>%t</code></dt> 
<dd>A ‘<code>&gt;</code>’ if you are in ‘<code>To:</code>’, a ‘<code>+</code>’ if you are in ‘<code>Cc:</code>’, a ‘<code>:</code>’ if you are in ‘<code>Resent-To:</code>’, or a blank.</dd> 
<dt><code>%u</code></dt> 
<dd>An ‘<code>*</code>’ on a flagged message, a ‘<code>.</code>’ on an unseen message, an ‘<code>x</code>’ on a trashed message, or a blank.</dd> </dl> </dd>
</dl> <h2>MESSAGE FLAGS</h2>
<dl> 
<dt><code>&gt;</code></dt> 
<dd>The current message</dd> 
<dt><code>.</code></dt> 
<dd>An unseen message</dd> 
<dt><code>x</code></dt> 
<dd>A trashed message</dd> 
<dt><code>*</code></dt> 
<dd>A flagged message</dd> 
<dt><code>-</code></dt> 
<dd>A replied-to message</dd>
</dl> <h2>SUBJECT FLAGS</h2>
<dl> 
<dt><code>&gt;</code></dt> 
<dd>You are in ‘<code>To:</code>’</dd> 
<dt><code>+</code></dt> 
<dd>You are in ‘<code>Cc:</code>’</dd> 
<dt><code>:</code></dt> 
<dd>You are in ‘<code>Resent-To:</code>’</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MBLAZE_PAGER</code></dt> 
<dd>Any non-empty value of the environment variable <code>MBLAZE_PAGER</code> is used instead of the standard pagination program, specified in <code>PAGER</code>. When empty, or set to ‘<code>cat</code>’, no pager is spawned.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mscan</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mblaze-profile(5), mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mscan</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
