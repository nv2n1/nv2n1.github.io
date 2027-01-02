---
title: "msed(1)"
name: "msed"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msed/"
description: "msed – manipulate message headers"
---

<p><code>msed</code> – manipulate message headers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>msed</code></td> <td><var>script</var> [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>msed</code> prints the messages <var>msgs</var> with message headers transformed by the commands in <var>script</var>. (See mmsg(7) for the message argument syntax.) If no <var>msgs</var> are passed, <code>msed</code> will default to the current message.</p>
<p><code>msed</code> scripts are akin to a subset of <a href="/docs/linux/man/1-sed/">sed</a>(1) scripts, but optimized for modifying messages. Note that <code>msed</code> unfolds and normalizes message headers, so they may need to be passed through mmime(7) to ensure RFC 5322 conformance. The message body is not affected.</p>
<p><code>msed</code> supports the following commands. The separators <i>after</i> the command letter may be substituted with an arbitrary symbol, just as in <a href="/docs/linux/man/1-sed/">sed</a>(1). Multiple commands can be separated by ‘<code>;</code>’.</p>
<dl> 
<dt><code>/</code><var>header</var><code>/</code><code>a</code><code>/</code><var>value</var><code>/</code></dt> 
<dd>If the header ‘<var>header</var><code>:</code>’ is not set in the message, add it with the given <var>value</var>.</dd> 
<dt><code>/</code><var>headers</var><code>/</code><code>c</code><code>/</code><var>value</var><code>/</code></dt> 
<dd>Change colon-separated headers matching the regular expression <var>headers</var>, with implicit anchoring to the header name, to the value given in <var>value</var>.</dd> 
<dt><code>/</code><var>headers</var><code>/</code><code>d</code></dt> 
<dd>Delete colon-separated headers matching the regular expression <var>headers</var>, with implicit anchoring to the header name. Use explicit ‘<code>.*</code>’ to match arbitrary strings at the beginning or end of the headers. <p>For example, ‘<code>/x-.*/d</code>’ will delete all headers starting with ‘<code>X-</code>’ (always case insensitive), and ‘<code>/from:to:cc/d</code>’ will delete the headers ‘<code>From:</code>’, ‘<code>To:</code>’, and ‘<code>Cc:</code>’.</p> </dd> 
<dt>[<code>/</code><var>headers</var><code>/</code>]<code>s</code><code>/</code><var>regex</var><code>/</code><var>replacement</var><code>/</code>[<var>flags</var>]</dt> 
<dd>Substitute matches of the POSIX Basic Regular Expression <var>regex</var> in headers matching the POSIX Basic Regular Expression <var>headers</var>, with implicit anchoring to the header name (or all headers, if omitted), with the string <var>replacement</var>, expanding ‘<code>&amp;</code>’ to the matched string, and ‘<code>\</code><var>N</var>’ to the <var>N</var>th sub-expression, where <var>N</var> is between 1 and 9. <p>If <var>flags</var> contains the letter ‘<code>d</code>’, the header is removed if <var>regex</var> matched.</p> <p>By default, only the first match is replaced, unless <var>flags</var> contains the letter ‘<code>g</code>’.</p> <p>By default, <var>regex</var> is matched case sensitively, unless <var>flags</var> contains the letter ‘<code>i</code>’.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>msed</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sed/">sed</a>(1), <a href="/docs/linux/man/1-mhdr/">mhdr</a>(1), mmsg(7), <a href="/docs/linux/man/7-regex/">regex</a>(7) / <a href="/docs/linux/man/7-re_format/">re_format</a>(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>msed</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
