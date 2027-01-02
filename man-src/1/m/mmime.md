---
title: "mmime(1)"
name: "mmime"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmime/"
description: "mmime – create MIME messages"
---

<p><code>mmime</code> – create MIME messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mmime</code></td> <td>[<code>-c</code> | <code>-r</code>] [<code>-t</code> <var>content-type</var>] &lt; <var>message</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mmime</code> generates a ‘<code>multipart/mixed</code>’ message from the standard input, extending, wrapping, and encoding the header as necessary, and replacing lines in the message body of the form</p>

<p><code>#</code><var>content</var><code>/</code><var>type</var>[<code>#</code><var>content-disposition</var>] path[<code>&gt;</code><var>filename</var>]</p>
<p>with a MIME part having Content-Type <var>content/type</var>, consisting of the contents of the file found at path. <var>content-disposition</var> is optional and defaults to ‘attachment’. <var>filename</var> is optional and defaults to the basename of <var>path</var>.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Check mode: don't output anything, exit with status 1 if MIME-encoding the message is required, or else exit with status 0.</dd> 
<dt><code>-r</code></dt> 
<dd>Raw mode: don't expand MIME parts in the body, generate a ‘<code>text/plain</code>’ message.</dd> 
<dt><code>-t</code> <var>content-type</var></dt> 
<dd>Override Content-Type for the toplevel part. Defaults to ‘<code>multipart/mixed</code>’.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mmime</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-makemime/">makemime</a>(1), <a href="/docs/linux/man/1-mhbuild/">mhbuild</a>(1)</p>
<p><cite>N. Freed and N. Borenstein, Multipurpose Internet Mail Extensions (MIME) Part One: Format of Internet Message Bodies, RFC 2045, November 1996.</cite></p>
<p><cite>N. Freed and N. Borenstein, Multipurpose Internet Mail Extensions (MIME) Part Two: Media Types, RFC 2046, November 1996.</cite></p>
<p><cite>K. Moore, MIME (Multipurpose Internet Mail Extensions) Part Three: Message Header Extensions for Non-ASCII Text, RFC 2047, November 1996.</cite></p>
<p><cite>N. Freed and K. Moore, MIME Parameter Value and Encoded Word Extensions: Character Sets, Languages, and Continuations, RFC 2231, November 1997.</cite></p>
<p><cite>P. Resnick (ed.), Internet Message Format, RFC 5322, October 2008.</cite></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mmime</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
