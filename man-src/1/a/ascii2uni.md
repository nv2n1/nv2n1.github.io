---
title: "ascii2uni(1)"
name: "ascii2uni"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii2uni/"
description: "ascii2uni – convert 7-bit ASCII representations to UTF-8 Unicode"
---

<p>ascii2uni – convert 7-bit ASCII representations to UTF-8 Unicode</p> <h2>SYNOPSIS</h2>
<pre><code>ascii2uni [options] (&lt;input file name&gt;)</code></pre><h2>DESCRIPTION</h2>
<p><i>ascii2uni</i> converts various 7-bit ASCII representations to UTF-8. It reads from the standard input and writes to the standard output. The representations understood are listed below under the command line options. If no format is specified, standard hexadecimal format (e.g. 0x00e9) is assumed.</p> <h2>COMMAND LINE OPTIONS</h2>
<p><b>-a &lt;format&gt;</b> Convert from the specified format. Formats may be specified by means of the following arbitrary single character codes, by means of names such as &quot;SGML_decimal&quot;, and by examples of the desired format.</p>
<dl> 
 
<dd><b>A</b> Convert hexadecimal numbers with prefix U in angle-brackets (&lt;U00E9&gt;).</dd> 
 
<dd><b>B</b> Convert \x-escaped hex (e.g. \x00E9)</dd> 
 
<dd><b>C</b> Convert \x escaped hexadecimal numbers in braces (e.g. \x{00E9}).</dd> 
 
<dd><b>D</b> Convert decimal HTML numeric character references (e.g. &amp;#0233;)</dd> 
 
<dd><b>E</b> Convert hexadecimal with prefix U (U00E9).</dd> 
 
<dd><b>F</b> Convert hexadecimal with prefix u (u00E9).</dd> 
 
<dd><b>G</b> Convert hexadecimal in single quotes with prefix X (e.g. X'00E9').</dd> 
 
<dd><b>H</b> Convert hexadecimal HTML numeric character references (e.g. &amp;#x00E9;)</dd> 
 
<dd><b>I</b> Convert hexadecimal UTF-8 with each byte's hex preceded by an =-sign (e.g. =C3=A9) . This is the Quoted Printable format defined by RFC 2045.</dd> 
 
<dd><b>J</b> Convert hexadecimal UTF-8 with each byte's hex preceded by a %-sign (e.g. %C3%A9). This is the URIescape format defined by RFC 2396.</dd> 
 
<dd><b>K</b> Convert octal UTF-8 with each byte escaped by a backslash (e.g. \303\251)</dd> 
 
<dd><b>L</b> Convert \U followed by eight hex digits or \u followed by four hex digits. \UXXXXXXXX encoding a character within the BMP (U+0000-U+FFFF) is converted but a warning is issued since this violates the WWW specification.</dd> 
 
<dd><b>M</b> Convert hexadecimal SGML numeric character references (e.g. \#xE9;)</dd> 
 
<dd><b>N</b> Convert decimal SGML numeric character references (e.g. \#233;)</dd> 
 
<dd><b>O</b> Convert octal escapes for the three low bytes in big-endian order(e.g. \000\000\351))</dd> 
 
<dd><b>P</b> Convert hexadecimal numbers with prefix U+ (e.g. U+00E9)</dd> 
 
<dd><b>Q</b> Convert HTML character entities (e.g. &amp;eacute;).</dd> 
 
<dd><b>R</b> Convert raw hexadecimal numbers (e.g. 00E9). Requires the -p flag.</dd> 
 
<dd><b>S</b> Convert hexadecimal escapes for the three low bytes in big-endian order (e.g. \x00\x00\xE9)</dd> 
 
<dd><b>T</b> Convert decimal escapes for the three low bytes in big-endian order (e.g. \d000\d000\d233)</dd> 
 
<dd><b>U</b> Convert \u-escaped hexadecimal numbers (e.g. \u00E9).</dd> 
 
<dd><b>V</b> Convert \u-escaped decimal numbers (e.g. \u00233).</dd> 
 
<dd><b>X</b> Convert standard hexadecimal numbers (e.g. 0x00E9).</dd> 
 
<dd><b>Y</b> Convert all three types of HTML escape: hexadecimal and decimal character references and character entities.</dd> 
 
<dd><b>0</b> Convert hexadecimal UTF-8 with each byte's hex enclosed within angle brackets (e.g. &lt;C3&gt;&lt;A9&gt;).</dd> 
 
<dd><b>1</b> Convert Common Lisp format hexadecimal numbers (e.g. #x00E9).</dd> 
 
<dd><b>2</b> Convert Perl format decimal numbers with prefix v (e.g. v233).</dd> 
 
<dd><b>3</b> Convert hexadecimal numbers with prefix $ (e.g. $00E9).</dd> 
 
<dd><b>4</b> Convert Postscript format hexadecimal numbers with prefix 16# (e.g. 16#00E9).</dd> 
 
<dd><b>5</b> Convert Common Lisp format hexadecimal numbers with prefix #16r (e.g. #16r00E9).</dd> 
 
<dd><b>6</b> Convert ADA format hexadecimal numbers with prefix 16# and suffix # (e.g. 16#00E9#).</dd> 
 
<dd><b>7</b> Convert Apache log format hexadecimal UTF-8 with each byte's hex preceded by a backslash-x (e.g. \xC3\xA9).</dd> 
 
<dd><b>8</b> Convert Microsoft OOXML format hexadecimal numbers with prefix _x and suffix _ (e.g. _x00E9_).</dd> 
 
<dd><b>9</b> Convert %\u-escaped hexadecimal numbers (e.g. %\u00E9).</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help. Print the usage message and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print program version information and exit.</dd> 
<dt><b>-m</b></dt> 
<dd>Accept deprecated HTML entities lacking final semicolon, e.g. &quot;&amp;#x00E9&quot; in place of &quot;&amp;#x00E9;&quot;.</dd> 
<dt><b>-p</b></dt> 
<dd>Pure. Assume that the input consists entirely of escapes except for arbitrary (but non-null) amounts of separating whitespace.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet. Do not chat unnecessarily.  </dd> 
<dt><b>-Z &lt;format&gt;</b></dt> 
<dd>Convert input using the supplied format. The format specified will be used as the format string in a call to <a href="/docs/linux/man/3-sscanf/">sscanf</a>(3) with a single argument consisting of a pointer to an unsigned long integer. For example, to obtain the same results as with the -U flag, the format would be: \u%04X.</dd>
</dl>
<p>If the format is Quoted-Printable, although it is not strictly speaking conversion of an ASCII escape to Unicode, in accordance with RFC 2045, if an equal-sign occurs at the end of an input line, both the equal-sign and the immediately following newline are skipped.</p>
<p>All options that accept hexadecimal input recognize both upper- and lower-case hexadecimal digits.</p>
 <h2>EXIT STATUS</h2>
<p>The following values are returned on exit:</p>

<dl> 
<dt>0 SUCCESS</dt> 
<dd>The input was successfully converted.  </dd> 
<dt>3 INFO</dt> 
<dd>The user requested information such as the version number or usage synopsis and this has been provided.  </dd> 
<dt>5 BAD OPTION</dt> 
<dd>An incorrect option flag was given on the command line.  </dd> 
<dt>7 OUT OF MEMORY</dt> 
<dd>Additional memory was unsuccessfully requested.  </dd> 
<dt>8 BAD RECORD</dt> 
<dd>An ill-formed record was detected in the input.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>uni2ascii(1)</p>
 <h2>AUTHOR</h2>
<p>Bill Poser &lt;billposer@alum.mit.edu&gt;</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
