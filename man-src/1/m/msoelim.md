---
title: "msoelim(1)"
name: "msoelim"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msoelim/"
description: "soelim – interpret .so requests in manpages"
---

<p><code>soelim</code> – interpret .so requests in manpages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>soelim</code></td> <td>[<code>-Crtv</code>] [<code>-I</code> <var>dir</var>] [<var>files ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>soelim</code> reads <var>files</var> lines by lines.</p>
<p>If a line starts by: “.so anotherfile” it replace the line by processing “anotherfile”. Otherwise the line is printed to stdout.</p>
<dl> 
<dt><code>-C</code></dt> 
<dd>Recognise <i>.so</i> when not followed by a space character.</dd> 
<dt><code>-r</code></dt> 
<dd>Compatibility with GNU groff's <code>soelim</code> (does nothing).</dd> 
<dt><code>-t</code></dt> 
<dd>Compatibility with GNU groff's <code>soelim</code> (does nothing).</dd> 
<dt><code>-v</code></dt> 
<dd>Compatibility with GNU groff's <code>soelim</code> (does nothing).</dd> 
<dt><code>-I</code> <var>dir</var></dt> 
<dd>This option specify directories where <code>soelim</code> searches for files (both those on the command line and those named in “.so” directive.) This options may be specified multiple times. The directories will be searched in the order specified.</dd>
</dl>
<p>The files are always searched first in the current directory.</p>
<p>A file specified with an absolute path will be opened directly without performing a search.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1)</p> <h2>AUTHORS</h2>
<p>This version of the <code>soelim</code> utility was written by Baptiste Daroussin &lt;<a href="mailto:bapt@freebsd.org">bapt@freebsd.org</a>&gt;.</p>
