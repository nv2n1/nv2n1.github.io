---
title: "uniname(1)"
name: "uniname"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uniname/"
description: "uniname – Name the characters in a Unicode text file"
---

<p>uniname – Name the characters in a Unicode text file</p> <h2>SYNOPSIS</h2>
<pre><code>uniname ([option flags]) (&lt;file name&gt;)</code></pre><p>If no input file name is supplied, uniname reads from the standard input.</p><h2>DESCRIPTION</h2>
<p><i>uniname</i> names the characters in a Unicode text file. For each character, <i>uniname</i> defaults to printing the character offset, the byte offset, the hexadecimal UTF-32 character code, the encoding as a sequence of hex byte values, the glyph, and the character's Unicode name. Command line flags allow undesired information to be suppressed. Glyphs that do not display nicely, such as control characters and spaces, are not displayed. For the Latin-1 control characters, whose official Unicode name is &quot;control&quot;, the real name is given. Character and byte offsets both start from 0.</p>
<p>Where a character does not have a unique Unicode name, as is the case with Chinese characters, the character is identified as &quot;character in such-and-such a range&quot;. However, if the character is a Chinese character listed in Nelson's dictionary, the Nelson number is supplied.</p>
<p>By default, input is expected to be UTF-8. Native order UTF-32 may be specified via the command line flag If invalid UTF8 is encountered, an explanation is printed as to why it is invalid. Except when in validation mode, surrogate codepoints are reported like proper characters although UTF-8 containing surrogates is technically invalid. <i>-q.</i></p> <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-A</dt> 
<dd>Skip ASCII whitespace characters.</dd> 
<dt>-a</dt> 
<dd>Skip ASCII characters.</dd> 
<dt>-B</dt> 
<dd>Skip characters within the Basic Multilingual Plane.</dd> 
<dt>-b</dt> 
<dd>Suppress printing of byte offset.</dd> 
<dt>-c</dt> 
<dd>Suppress printing of character offset.</dd> 
<dt>-e</dt> 
<dd>Suppress printing of encoding.</dd> 
<dt>-g</dt> 
<dd>Suppress printing of glyph.</dd> 
<dt>-h</dt> 
<dd>Print usage information.</dd> 
<dt>-l</dt> 
<dd>Print line number.</dd> 
<dt>-n</dt> 
<dd>Suppress printing of Unicode name.</dd> 
<dt>-p</dt> 
<dd>Suppress printing of headers every screenfull.</dd> 
<dt>-q</dt> 
<dd>Input is native order UTF-32.</dd> 
<dt>-r</dt> 
<dd>Print Unicode range. The ranges reported include both official Unicode ranges and the constructed language ranges within the Private Use Areas registered with the Conscript Unicode Registry (http://www.evertype.com/standards/csur/).</dd> 
<dt>-s &lt;character offset&gt;</dt> 
<dd>Skip to specified character offset.</dd> 
<dt>-S &lt;byte offset&gt;</dt> 
<dd>Skip to specified byte offset. Note that even if the file consists of well-formed Unicode there is no guarantee that the byte sequence beginning at an arbitrary byte will be valid Unicode. This option is provided for use where other programs generate only byte offsets or where it is necessary to skip over damaged Unicode. In most circumstances use of a character offset will be more appropriate. If a byte offset is used, the character offsets shown are with respect to the beginning of the section of the file examined rather than the beginning of the file.</dd> 
<dt>-u</dt> 
<dd>Suppress printing of UTF32 code.</dd> 
<dt>-V</dt> 
<dd>Validate the input. In this case, nothing is done other than determine whether the input is valid UTF-8 Unicode. If it is, no output is produced and the program exits with status 0. If invalid UTF-8 is encountered, the program reports the location of the first invalid UTF-8 encountered, explains why it is invalid, and exits with status 1. For purposes of validation, surrogate codepoints are considered invalid as per the Unicode standard.</dd> 
<dt>-v</dt> 
<dd>Print version information.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>unidesc</p> <h2>REFERENCES</h2>
<p>Unicode Standard, version 5.1</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
