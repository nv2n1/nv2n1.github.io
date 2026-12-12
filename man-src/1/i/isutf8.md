---

title: "isutf8(1)"
name: "isutf8"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isutf8/"
description: "isutf8 – check whether files are valid UTF-8"
---

<p> isutf8 &#8211; check whether files are valid UTF-8 </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>isutf8</code> [<code>-hqliv</code>] [<code>--help</code>] [<code>--quiet</code>] [<code>--list</code>] [<code>--invert</code>] [<code>--verbose</code>] [[<i>file</i>&#8230;]]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>isutf8</code></p>
<dd>checks whether files are syntactically valid UTF-8. Input is either files named on the command line, or the standard input. Notices about files with invalid UTF-8 are printed to standard output.</dd>
<h2>OPTIONS</h2>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Print out a help summary.</dd></dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> Don&#8217;t print messages telling which files are invalid UTF-8, merely indicate it with the exit status.</dd></dl>
<p> <code>-l</code>, <code>--list</code></p>
<dl>
<dd> Print only the names of files containing invalid UTF-8.</dd></dl>
<p> <code>-i</code>, <code>--invert</code></p>
<dl>
<dd> Invert the selection: list UTF-8 compatible files.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Also print an hexdump-like view of the error and some context.</dd></dl>
<h2>EXIT STATUS</h2>
<p> If the file is valid UTF-8, the exit status is zero. If the file is not valid UTF-8, or there is some error, the exit status is non-zero.</p>
<h2>AUTHOR</h2>
<p> Lars Wirzenius, Julien Palard</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/7-utf8/">utf8</a></code>(7) </p>
