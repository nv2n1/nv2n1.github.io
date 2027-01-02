---
title: "unihist(1)"
name: "unihist"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihist/"
description: "unihist – Generate a histogram of the characters in a Unicode file"
---

<p>unihist – Generate a histogram of the characters in a Unicode file</p> <h2>SYNOPSIS</h2>
<pre><code>unihist ([option flags])</code></pre><h2>DESCRIPTION</h2>
<p><i>unihist</i> generates a histogram of the characters in its input, which must be encoded in UTF-8 Unicode. By default, for each character it prints the frequency of the character as a percentage of the total, the absolute number of tokens in the input, the UTF-32 code in hexadecimal, and, if the character is displayable, the glyph itself as UTF-8 Unicode. Command line flags allow unwanted information to be suppressed. In particular, note that by suppressing the percentages and counts it is possible to generate a list of the unique characters in the input.</p>
<p>Output is produced ordered by character code. To sort it in descending order of frequency, pipe the output into the command:</p>

<p>sort -k1 -n -r</p>
<p>By default, <i>unihist</i> handles all of Unicode. To reduce memory usage and increase speed, it may be compiled so as to handle only the Basic Multilingual Plane (plane 0) by defining BMPONLY. <br/>
</p> <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-c</dt> 
<dd>Suppress printing of counts and percentages.</dd> 
<dt>-g</dt> 
<dd>Suppress printing of glyphs.</dd> 
<dt>-h</dt> 
<dd>Print usage information.</dd> 
<dt>-u</dt> 
<dd>Suppress printing of the Unicode code as text.</dd> 
<dt>-v</dt> 
<dd>Print version information.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>uniname (1)</p> <h2>REFERENCES</h2>
<p>Unicode Standard, version 5.0</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
