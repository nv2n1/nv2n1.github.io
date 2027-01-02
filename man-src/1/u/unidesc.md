---
title: "unidesc(1)"
name: "unidesc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unidesc/"
description: "unidesc – Describe the contents of a Unicode text file"
---

<p>unidesc – Describe the contents of a Unicode text file</p> <h2>SYNOPSIS</h2>
<pre><code>unidesc ([option flags]) (&lt;file name&gt;)</code></pre><p>If no input file name is supplied, unidesc reads from the standard input.</p><h2>DESCRIPTION</h2>
<p><i>unidesc</i> describes the content of a Unicode text file by reporting the character ranges to which different portions of the text belong. The ranges reported include both official Unicode ranges and the constructed language ranges within the Private Use Areas registered with the Conscript Unicode Registry (http://www.evertype.com/standards/csur/). For each range of characters, <i>unidesc</i> prints the character or byte offset of the beginning of the range, the character or byte offset of the end of the range, and the name of the range. Offsets start from 0.</p>
<p>Since the ASCII digits, punctuation, and whitespace characters are frequently used by other writing systems, by default these characters are treated as neutral, that is, as not belonging exclusively to any particular character range. These characters are treated as belonging to the range of whatever characters precede them.</p>
<p>If the input begins with neutral characters, they are treated as belonging to the range of whatever characters follow them. If the file consists entirely of neutral characters, the range is identified as <i>Neutral</i> followed by <i>Basic Latin</i> in square brackets.</p>
<p>A magic number identifying the Unicode encoding is not part of the Unicode standard, so pure Unicode files do not contain a magic number. However, informal conventions have arisen for this purpose. If the command line flag <i>-m</i> is given, <i>unidesc</i> will attempt to identify the Unicode subtype by examining the first few bytes of the input. If the input is identified as one of the two acceptable types, UTF-8 or native order UTF-32, it will then proceed to describe the contents of the input. Otherwise, it will report what it has learned and exit. Note that if the file does contain a magic number, you must use the <i>-m</i> flag. Without this flag <i>unidesc</i> assumes that the input consists of pure Unicode with the character data beginning immediately. It will therefore be thrown off by the magic number.</p>
<p>By default, input is expected to be UTF-8. Native order UTF-32 is also acceptable. UTF-32 may be specified via the command line flag <i>-u</i> or, if the command line flag <i>-m</i> is given, via the magic number.</p>
 <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-b</dt> 
<dd>Give file offsets in bytes rather than characters.</dd> 
<dt>-d</dt> 
<dd>Treat the ASCII digits as belonging exclusively to the Basic Latin range.</dd> 
<dt>-h</dt> 
<dd>Print usage information.</dd> 
<dt>-L</dt> 
<dd>List the Unicode ranges alphabetically.</dd> 
<dt>-l</dt> 
<dd>List the Unicode ranges by codepoint.</dd> 
<dt>-m</dt> 
<dd>Check the file's magic number to determine the Unicode subtype.</dd> 
<dt>-p</dt> 
<dd>Treat ASCII punctuation as belonging exclusively to the Basic Latin range.</dd> 
<dt>-r</dt> 
<dd>Instead of listing ranges as they are encountered, just list the ranges detected after all input has been read.</dd> 
<dt>-u</dt> 
<dd>Input is native order UTF-32.</dd> 
<dt>-v</dt> 
<dd>Print version information.</dd> 
<dt>-w</dt> 
<dd>Treat ASCII whitespace as belonging exclusively to the Basic Latin range.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>uniname</p> <h2>REFERENCES</h2>
<p>Unicode Standard, version 5.0</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
