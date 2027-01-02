---
title: "dirconv(1)"
name: "dirconv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirconv/"
description: "dirconv – locate and transcode mixed-encoding file names"
---

<p><code>dirconv</code> – locate and transcode mixed-encoding file names</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dirconv</code></td> <td>[<code>-078dFhnpruvw</code>] [<code>-f</code> <var>charset</var>] [<code>-x</code> <var>regex</var>] [<var>path ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>dirconv</code> utility recursively scans the specified path(s) and classifies files and directories according to whether their names are pure 7-bit ASCII, non-ASCII but valid UTF-8, double-UTF-8 (WTF-8), or neither.</p>
<p>Names in the latter category are assumed to be Latin-1, unless a different encoding is specified with the <code>-f</code> option.</p>
<p>By default, the <code>dirconv</code> utility then prints the names that are neither pure 7-bit ASCII nor valid UTF-8.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-0</code></dt> 
<dd>Print a NUL character rather than a newline after each path. This option has no effect if the <code>-n</code> option was also specified.</dd> 
<dt><code>-7</code></dt> 
<dd>Select names that are pure 7-bit ASCII.</dd> 
<dt><code>-8</code></dt> 
<dd>Select names that contain non-ASCII characters but are not valid UTF-8. This is the default unless the <code>-7</code>, <code>-u</code> and / or <code>-w</code> options are specified.</dd> 
<dt><code>-d</code></dt> 
<dd>Show debugging information. This option can be specified multiple times to increase the level of detail.</dd> 
<dt><code>-F</code></dt> 
<dd>In conjunction with the <code>-r</code> option, force renaming a file when the target already exists.</dd> 
<dt><code>-f</code> <var>charset</var></dt> 
<dd>Specify the assumed character set for non-ASCII, non-UTF-8 names. The default is “iso8859-1”.</dd> 
<dt><code>-h</code></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><code>-n</code></dt> 
<dd>In conjunction with the <code>-r</code> option, show what would have happened, but do not actually rename any files.</dd> 
<dt><code>-p</code></dt> 
<dd>Print the selected names.</dd> 
<dt><code>-r</code></dt> 
<dd>Attempt to convert the selected names to UTF-8 and rename the files and directories.</dd> 
<dt><code>-u</code></dt> 
<dd>Select names which contain non-ASCII characters and are valid UTF-8 but not WTF-8.</dd> 
<dt><code>-v</code></dt> 
<dd>Print the source reversion number and exit.</dd> 
<dt><code>-w</code></dt> 
<dd>Select names which seem to be WTF-8-encoded.</dd> 
<dt><code>-x</code> <var>regex</var></dt> 
<dd>Do not inspect files and directories whose unconverted names match the specified POSIX extended regular expression.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iconv/">iconv</a>(1), <a href="/docs/linux/man/3-regex/">regex</a>(3).</p> <h2>AUTHORS</h2>
<p>The <code>dirconv</code> utility and this manual page were written by Dag-Erling Smørgrav ⟨des@des.no⟩ for the University of Oslo.</p> <h2>NOTES</h2>
<p>The <code>dirconv</code> utility works by attempting to decode each name as if it were a sequence of UTF-8 characters. It is possible, but highly unlikely, that a random string of characters in a non-UTF single-byte encoding would look like a valid UTF-8 sequence.</p>
<p>Reliable detection of WTF-8 is only possible if the original 8-bit encoding is known.</p>
<p>The exclusion filter is applied <i>before</i> name conversion. Character classes are unlikely to work as expected on unconverted names.</p>
