---

title: "magic(5)"
name: "magic"
section: "5"
letter: "m"
url: "/docs/linux/man/5-magic/"
description: "magic – file command's magic pattern file"
---

<p><code>magic</code> – file command's magic pattern file</p> <h2>DESCRIPTION</h2>
<p>This manual page documents the format of magic files as used by the <a href="/docs/linux/man/1-file/">file</a>(1) command, version 5.47. The <a href="/docs/linux/man/1-file/">file</a>(1) command identifies the type of a file using, among other tests, a test for whether the file contains certain “magic patterns”. The database of these “magic patterns” is usually located in a binary file in /usr/share/misc/magic.mgc or a directory of source text magic pattern fragment files in /usr/share/misc/magic. The database specifies what patterns are to be tested for, what message or MIME type to print if a particular pattern is found, and additional information to extract from the file.</p>
<p>The format of the source fragment files that are used to build this database is as follows: Each line of a fragment file specifies a test to be performed. A test compares the data starting at a particular offset in the file with a byte value, a string or a numeric value. If the test succeeds, a message is printed. The line consists of the following fields:</p>
<dl> 
<dt><code>offset</code></dt> 
<dd>A number specifying the offset (in bytes) into the file of the data which is to be tested. This offset can be a negative number if it is: <ul> <li>The first direct offset of the magic entry (at continuation level 0), in which case it is interpreted an offset from end end of the file going backwards. This works only when a file descriptor to the file is available and it is a regular file.</li> <li>A continuation offset relative to the end of the last up-level field (<code>&amp;</code>).</li> </ul> If the offset starts with the symbol “+”, then all offsets are interpreted as from the beginning of the file (the default).</dd> 
<dt><code>type</code></dt> 
<dd>The type of the data to be tested. The possible values are: <dl> 
<dt><code>byte</code></dt> 
<dd>A one-byte value.</dd> 
<dt><code>short</code></dt> 
<dd>A two-byte value in this machine's native byte order.</dd> 
<dt><code>long</code></dt> 
<dd>A four-byte value in this machine's native byte order.</dd> 
<dt><code>quad</code></dt> 
<dd>An eight-byte value in this machine's native byte order.</dd> 
<dt><code>float</code></dt> 
<dd>A 32-bit single precision IEEE floating point number in this machine's native byte order.</dd> 
<dt><code>double</code></dt> 
<dd>A 64-bit double precision IEEE floating point number in this machine's native byte order.</dd> 
<dt><code>string</code></dt> 
<dd>A string of bytes. The string type specification can be optionally followed by a /&lt;width&gt; option and optionally followed by a set of flags [bCcftTtWw]*. Slash characters can be used to separate options for readability. The width limits the number of characters to be copied. Zero means all characters. The following flags are supported: <dl> 
<dt>b</dt> 
<dd>Force binary file test.</dd> 
<dt>C</dt> 
<dd>Use upper case insensitive matching: upper case characters in the magic match both lower and upper case characters in the target, whereas lower case characters in the magic only match upper case characters in the target. (not valid for regex)</dd> 
<dt>c</dt> 
<dd>Use lower case insensitive matching: lower case characters in the magic match both lower and upper case characters in the target, whereas upper case characters in the magic only match upper case characters in the target. (not valid for regex) To do a complete case insensitive match, specify both “c” and “C”.</dd> 
<dt>f</dt> 
<dd>Require that the matched string is a full word, not a partial word match.</dd> 
<dt>s</dt> 
<dd>Don't include the match length in the offset computation. (only valid for search and regex)</dd> 
<dt>T</dt> 
<dd>Trim the string, i.e. leading and trailing whitespace is deleted before the string is printed.</dd> 
<dt>t</dt> 
<dd>Force text file test.</dd> 
<dt>W</dt> 
<dd>Compact whitespace in the target, which must contain at least one whitespace character. (not valid for regex) If the magic has <code>n</code> consecutive blanks, the target needs at least <code>n</code> consecutive blanks to match.</dd> 
<dt>w</dt> 
<dd>Treat every blank in the magic as an optional blank. (not valid for regex)</dd> </dl> </dd> 
<dt><code>pstring</code></dt> 
<dd>A Pascal-style string where the first byte/short/int is interpreted as the unsigned length. The length defaults to byte and can be specified as a modifier. The following modifiers are supported: <dl> 
<dt>B</dt> 
<dd>A byte length (default).</dd> 
<dt>H</dt> 
<dd>A 2 byte big endian length.</dd> 
<dt>h</dt> 
<dd>A 2 byte little endian length.</dd> 
<dt>L</dt> 
<dd>A 4 byte big endian length.</dd> 
<dt>l</dt> 
<dd>A 4 byte little endian length.</dd> 
<dt>J</dt> 
<dd>The length includes itself in its count.</dd> </dl> The string is not NUL terminated. “J” is used rather than the more valuable “I” because this type of length is a feature of the JPEG format.</dd> 
<dt><code>date</code></dt> 
<dd>A four-byte value interpreted as a UNIX date.</dd> 
<dt><code>qdate</code></dt> 
<dd>An eight-byte value interpreted as a UNIX date.</dd> 
<dt><code>ldate</code></dt> 
<dd>A four-byte value interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>qldate</code></dt> 
<dd>An eight-byte value interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>qwdate</code></dt> 
<dd>An eight-byte value interpreted as a Windows-style date.</dd> 
<dt><code>msdosdate</code></dt> 
<dd>A two-byte value interpreted as FAT/DOS-style date.</dd> 
<dt><code>msdostime</code></dt> 
<dd>A two-byte value interpreted as FAT/DOS-style time.</dd> 
<dt><code>beid3</code></dt> 
<dd>A 32-bit ID3 length in big-endian byte order.</dd> 
<dt><code>beshort</code></dt> 
<dd>A two-byte value in big-endian byte order.</dd> 
<dt><code>belong</code></dt> 
<dd>A four-byte value in big-endian byte order.</dd> 
<dt><code>bequad</code></dt> 
<dd>An eight-byte value in big-endian byte order.</dd> 
<dt><code>befloat</code></dt> 
<dd>A 32-bit single precision IEEE floating point number in big-endian byte order.</dd> 
<dt><code>bedouble</code></dt> 
<dd>A 64-bit double precision IEEE floating point number in big-endian byte order.</dd> 
<dt><code>bedate</code></dt> 
<dd>A four-byte value in big-endian byte order, interpreted as a Unix date.</dd> 
<dt><code>beqdate</code></dt> 
<dd>An eight-byte value in big-endian byte order, interpreted as a Unix date.</dd> 
<dt><code>beldate</code></dt> 
<dd>A four-byte value in big-endian byte order, interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>beqldate</code></dt> 
<dd>An eight-byte value in big-endian byte order, interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>beqwdate</code></dt> 
<dd>An eight-byte value in big-endian byte order, interpreted as a Windows-style date.</dd> 
<dt><code>bemsdosdate</code></dt> 
<dd>A two-byte value in big-endian byte order, interpreted as FAT/DOS-style date.</dd> 
<dt><code>bemsdostime</code></dt> 
<dd>A two-byte value in big-endian byte order, interpreted as FAT/DOS-style time.</dd> 
<dt><code>bestring16</code></dt> 
<dd>A two-byte unicode (UCS16) string in big-endian byte order.</dd> 
<dt><code>leid3</code></dt> 
<dd>A 32-bit ID3 length in little-endian byte order.</dd> 
<dt><code>leshort</code></dt> 
<dd>A two-byte value in little-endian byte order.</dd> 
<dt><code>lelong</code></dt> 
<dd>A four-byte value in little-endian byte order.</dd> 
<dt><code>lequad</code></dt> 
<dd>An eight-byte value in little-endian byte order.</dd> 
<dt><code>lefloat</code></dt> 
<dd>A 32-bit single precision IEEE floating point number in little-endian byte order.</dd> 
<dt><code>ledouble</code></dt> 
<dd>A 64-bit double precision IEEE floating point number in little-endian byte order.</dd> 
<dt><code>ledate</code></dt> 
<dd>A four-byte value in little-endian byte order, interpreted as a UNIX date.</dd> 
<dt><code>leqdate</code></dt> 
<dd>An eight-byte value in little-endian byte order, interpreted as a UNIX date.</dd> 
<dt><code>leldate</code></dt> 
<dd>A four-byte value in little-endian byte order, interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>leqldate</code></dt> 
<dd>An eight-byte value in little-endian byte order, interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>leqwdate</code></dt> 
<dd>An eight-byte value in little-endian byte order, interpreted as a Windows-style date.</dd> 
<dt><code>lemsdosdate</code></dt> 
<dd>A two-byte value in little-endian byte order, interpreted as FAT/DOS-style date.</dd> 
<dt><code>lemsdostime</code></dt> 
<dd>A two-byte value in little-endian byte order, interpreted as FAT/DOS-style time.</dd> 
<dt><code>lestring16</code></dt> 
<dd>A two-byte unicode (UCS16) string in little-endian byte order.</dd> 
<dt><code>melong</code></dt> 
<dd>A four-byte value in middle-endian (PDP-11) byte order.</dd> 
<dt><code>medate</code></dt> 
<dd>A four-byte value in middle-endian (PDP-11) byte order, interpreted as a UNIX date.</dd> 
<dt><code>meldate</code></dt> 
<dd>A four-byte value in middle-endian (PDP-11) byte order, interpreted as a UNIX-style date, but interpreted as local time rather than UTC.</dd> 
<dt><code>indirect</code></dt> 
<dd>Starting at the given offset, consult the magic database again. The offset of the <code>indirect</code> magic is by default absolute in the file, but one can specify <code>/r</code> to indicate that the offset is relative from the beginning of the entry.</dd> 
<dt><code>name</code></dt> 
<dd>Define a “named” magic instance that can be called from another <code>use</code> magic entry, like a subroutine call. Named instance direct magic offsets are relative to the offset of the previous matched entry, but indirect offsets are relative to the beginning of the file as usual. Named magic entries return true if there was a match in the evaluation of the entry, or if there was a previous existing match.</dd> 
<dt><code>use</code></dt> 
<dd>Recursively call the named magic starting from the current offset. If the name of the referenced begins with a <code>^</code> then the endianness of the magic is switched; if the magic mentioned <code>leshort</code> for example, it is treated as <code>beshort</code> and vice versa. This is useful to avoid duplicating the rules for different endianness.</dd> 
<dt><code>regex</code></dt> 
<dd>A regular expression match in extended POSIX regular expression syntax (like egrep). Regular expressions can take exponential time to process, and their performance is hard to predict, so their use is discouraged. When used in production environments, their performance should be carefully checked. The size of the string to search should also be limited by specifying <code>/&lt;length&gt;</code>, to avoid performance issues scanning long files. The type specification can also be optionally followed by <code>/[c][s][l]</code>. The “c” flag makes the match case insensitive, while the “s” flag update the offset to the start offset of the match, rather than the end. The “l” modifier, changes the limit of length to mean number of lines instead of a byte count. Lines are delimited by the platforms native line delimiter. When a line count is specified, an implicit byte count also computed assuming each line is 80 characters long. If neither a byte or line count is specified, the search is limited automatically to 8KiB. <code>^</code> and <code>$</code> match the beginning and end of individual lines, respectively, not beginning and end of file.</dd> 
<dt><code>search</code></dt> 
<dd>A literal string search starting at the given offset. The same modifier flags can be used as for string patterns. The search expression must contain the range in the form <code>/number,</code> that is the number of positions at which the match will be attempted, starting from the start offset. This is suitable for searching larger binary expressions with variable offsets, using <code>\</code> escapes for special characters. The order of modifier and number is not relevant.</dd> 
<dt><code>default</code></dt> 
<dd>This is intended to be used with the test <i>x</i> (which is always true) and it has no type. It matches when no other test at that continuation level has matched before. Clearing that matched tests for a continuation level, can be done using the <code>clear</code> test.</dd> 
<dt><code>clear</code></dt> 
<dd>This test is always true and clears the match flag for that continuation level. It is intended to be used with the <code>default</code> test.</dd> 
<dt><code>der</code></dt> 
<dd>Parse the file as a DER Certificate file. The test field is used as a der type that needs to be matched. The DER types are: <code>eoc</code>, <code>bool</code>, <code>int</code>, <code>bit_str</code>, <code>octet_str</code>, <code>null</code>, <code>obj_id</code>, <code>obj_desc</code>, <code>ext</code>, <code>real</code>, <code>enum</code>, <code>embed</code>, <code>utf8_str</code>, <code>rel_oid</code>, <code>time</code>, <code>res2</code>, <code>seq</code>, <code>set</code>, <code>num_str</code>, <code>prt_str</code>, <code>t61_str</code>, <code>vid_str</code>, <code>ia5_str</code>, <code>utc_time</code>, <code>gen_time</code>, <code>gr_str</code>, <code>vis_str</code>, <code>gen_str</code>, <code>univ_str</code>, <code>char_str</code>, <code>bmp_str</code>, <code>date</code>, <code>tod</code>, <code>datetime</code>, <code>duration</code>, <code>oid-iri</code>, <code>rel-oid-iri</code>. These types can be followed by an optional numeric size, which indicates the field width in bytes.</dd> 
<dt><code>guid</code>,</dt> <dd style="width: auto;"> </dd> 
<dt><code>leguid</code>,</dt> <dd style="width: auto;"> </dd> 
<dt><code>beguid</code></dt> 
<dd>A Globally Unique Identifier, parsed and printed as XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX. It's format is a string.</dd> 
<dt><code>offset</code></dt> 
<dd>This is a quad value indicating the current offset of the file. It can be used to determine the size of the file or the magic buffer. For example the magic entries: <pre>-0	offset	x	this file is %lld bytes
-0	offset	&lt;=100	must be more than 100 \
    bytes and is only %lld</pre> </dd> 
<dt><code>octal</code></dt> 
<dd>A string representing an octal number.</dd> </dl> <p>For compatibility with the Single UNIX Standard, the type specifiers <code>dC</code> and <code>d1</code> are equivalent to <code>byte</code>, the type specifiers <code>uC</code> and <code>u1</code> are equivalent to <code>ubyte</code>, the type specifiers <code>dS</code> and <code>d2</code> are equivalent to <code>short</code>, the type specifiers <code>uS</code> and <code>u2</code> are equivalent to <code>ushort</code>, the type specifiers <code>dI</code>, <code>dL</code>, and <code>d4</code> are equivalent to <code>long</code>, the type specifiers <code>uI</code>, <code>uL</code>, and <code>u4</code> are equivalent to <code>ulong</code>, the type specifier <code>d8</code> is equivalent to <code>quad</code>, the type specifier <code>u8</code> is equivalent to <code>uquad</code>, and the type specifier <code>s</code> is equivalent to <code>string</code>. In addition, the type specifier <code>dQ</code> is equivalent to <code>quad</code> and the type specifier <code>uQ</code> is equivalent to <code>uquad</code>.</p> <p>Each top-level magic pattern (see below for an explanation of levels) is classified as text or binary according to the types used. Types “regex” and “search” are classified as text tests, unless non-printable characters are used in the pattern. All other tests are classified as binary. A top-level pattern is considered to be a test text when all its patterns are text patterns; otherwise, it is considered to be a binary pattern. When matching a file, binary patterns are tried first; if no match is found, and the file looks like text, then its encoding is determined and the text patterns are tried.</p> <p>The numeric types may optionally be followed by an operand and a numeric value, to specify that the value is to be modified according to the operand and the numeric value before any comparisons are done. The following operands are supported: <code>&amp;, |, ↑, +, -, *, /, %.</code> Prepending a <code>u</code> to the type indicates that ordered comparisons should be unsigned.</p> </dd> 
<dt><code>test</code></dt> 
<dd>The value to be compared with the value from the file. If the type is numeric, this value is specified in C form; if it is a string, it is specified as a C string with the usual escapes permitted (e.g. \n for new-line). <p>Numeric values may be preceded by a character indicating the operation to be performed. It may be <code>=</code>, to specify that the value from the file must equal the specified value, <code>&lt;</code>, to specify that the value from the file must be less than the specified value, <code>&gt;</code>, to specify that the value from the file must be greater than the specified value, <code>&amp;</code>, to specify that the value from the file must have set all of the bits that are set in the specified value, <code>^</code>, to specify that the value from the file must have clear any of the bits that are set in the specified value, or <code>~</code>, the value specified after is negated before tested. <code>x</code>, to specify that any value will match. If the character is omitted, it is assumed to be <code>=</code>. Operators <code>&amp;</code>, <code>^</code>, and <code>~</code> don't work with floats and doubles. The operator <code>!</code> specifies that the line matches if the test does <i>not</i> succeed.</p> <p>Numeric values are specified in C form; e.g. <code>13</code> is decimal, <code>013</code> is octal, and <code>0x13</code> is hexadecimal.</p> <p>Numeric operations are not performed on date types, instead the numeric value is interpreted as an offset.</p> <p>For string values, the string from the file must match the specified string. The operators <code>=</code>, <code>&lt;</code> and <code>&gt;</code> (but not <code>&amp;</code>) can be applied to strings. The length used for matching is that of the string argument in the magic file. This means that a line can match any non-empty string (usually used to then print the string), with <i>&gt;\0</i> (because all non-empty strings are greater than the empty string).</p> <p>Dates are treated as numerical values in the respective internal representation.</p> <p>The special test <i>x</i> always evaluates to true.</p> </dd> 
<dt><code>message</code></dt> 
<dd>The message to be printed if the comparison succeeds. If the string contains a <a href="/docs/linux/man/3-printf/">printf</a>(3) format specification, the value from the file (with any specified masking performed) is printed using the message as the format string. If the string begins with “\b”, the message printed is the remainder of the string with no whitespace added before it: multiple matches are normally separated by a single space.</dd>
</dl>
<p>An APPLE 4+4 character APPLE creator and type can be specified as:</p> <pre>!:apple	CREATYPE</pre> <p>A slash-separated list of commonly found filename extensions can be specified as:</p> <pre>!:ext	ext[/ext...]</pre> <p>i.e. the literal string “!:ext” followed by a slash-separated list of commonly found extensions; for example for JPEG images:</p> <pre>!:ext jpeg/jpg/jpe/jfif</pre> <p>A MIME type is given on a separate line, which must be the next non-blank or comment line after the magic line that identifies the file type, and has the following format:</p> <pre>!:mime	MIMETYPE</pre> <p>i.e. the literal string “!:mime” followed by the MIME type.</p>
<p>An optional strength can be supplied on a separate line which refers to the current magic description using the following format:</p> <pre>!:strength OP VALUE</pre> <p>The operand <code>OP</code> can be: <code>+</code>, <code>-</code>, <code>*</code>, or <code>/</code> and <code>VALUE</code> is a constant between 0 and 255. This constant is applied using the specified operand to the currently computed default magic strength.</p>
<p>Some file formats contain additional information which is to be printed along with the file type or need additional tests to determine the true file type. These additional tests are introduced by one or more <i>&gt;</i> characters preceding the offset. The number of <i>&gt;</i> on the line indicates the level of the test; a line with no <i>&gt;</i> at the beginning is considered to be at level 0. Tests are arranged in a tree-like hierarchy: if the test on a line at level <i>n</i> succeeds, all following tests at level <i>n+1</i> are performed, and the messages printed if the tests succeed, until a line with level <i>n</i> (or less) appears. For more complex files, one can use empty messages to get just the &quot;if/then&quot; effect, in the following way:</p> <pre>0      string    MZ
&gt;0x18  uleshort  &lt;0x40   MS-DOS executable
&gt;0x18  uleshort  &gt;0x3f   extended PC executable (e.g., MS Windows)</pre> <p>Offsets do not need to be constant, but can also be read from the file being examined. If the first character following the last <i>&gt;</i> is a <i>(</i> then the string after the parenthesis is interpreted as an indirect offset. That means that the number after the parenthesis is used as an offset in the file. The value at that offset is read, and is used again as an offset in the file. Indirect offsets are of the form: (<i>x [[.,][bBcCeEfFgGhHiIlmosSqQ]][+-][ y ])</i>. The value of <i>x</i> is used as an offset in the file. A byte, id3 length, short or long is read at that offset depending on the <i>[bBcCeEfFgGhHiIlLmsSqQ]</i> type specifier. The value is treated as signed if “,” is specified or unsigned if “.” is specified. The capitalized types interpret the number as a big endian value, whereas the small letter versions interpret the number as a little endian value; the <i>m</i> type interprets the number as a middle endian (PDP-11) value. To that number the value of <i>y</i> is added and the result is used as an offset in the file. The default type if one is not specified is long. The following types are recognized:</p>
<table> <tr> <td><b>Type</b></td> <td>Sy Mnemonic</td> <td>Sy Endian</td> <td>Sy Size</td> </tr> <tr> <td>bcBC</td> <td>Byte/Char</td> <td>N/A</td> <td>1</td> </tr> <tr> <td>efg</td> <td>Double</td> <td>Little</td> <td>8</td> </tr> <tr> <td>EFG</td> <td>Double</td> <td>Big</td> <td>8</td> </tr> <tr> <td>hs</td> <td>Half/Short</td> <td>Little</td> <td>2</td> </tr> <tr> <td>HS</td> <td>Half/Short</td> <td>Big</td> <td>2</td> </tr> <tr> <td>i</td> <td>ID3</td> <td>Little</td> <td>4</td> </tr> <tr> <td>I</td> <td>ID3</td> <td>Big</td> <td>4</td> </tr> <tr> <td>l</td> <td>Long</td> <td>Little</td> <td>4</td> </tr> <tr> <td>L</td> <td>Long</td> <td>Big</td> <td>4</td> </tr> <tr> <td>m</td> <td>Middle</td> <td>Middle</td> <td>4</td> </tr> <tr> <td>o</td> <td>Octal</td> <td>Textual</td> <td>Variable</td> </tr> <tr> <td>q</td> <td>Quad</td> <td>Little</td> <td>8</td> </tr> <tr> <td>Q</td> <td>Quad</td> <td>Big</td> <td>8</td> </tr>
</table>
<p>That way variable length structures can be examined:</p> <pre># MS Windows executables are also valid MS-DOS executables
0           string   MZ
&gt;0x18       uleshort &lt;0x40  MZ executable (MS-DOS)
# skip the whole block below if it is not an extended executable
&gt;0x18       uleshort &gt;0x3f
&gt;&gt;(0x3c.l)  string   PE\0\0 PE executable (MS-Windows)
&gt;&gt;(0x3c.l)  string   LX\0\0 LX executable (OS/2)</pre> <p>This strategy of examining has a drawback: you must make sure that you eventually print something, or users may get empty output (such as when there is neither PE\0\0 nor LE\0\0 in the above example).</p>
<p>If this indirect offset cannot be used directly, simple calculations are possible: appending <i>[+-*/%&amp;|^]number</i> inside parentheses allows one to modify the value read from the file before it is used as an offset:</p> <pre># MS Windows executables are also valid MS-DOS executables
0           string   MZ
# sometimes, the value at 0x18 is less that 0x40 but there's still an
# extended executable, simply appended to the file
&gt;0x18       uleshort &lt;0x40
&gt;&gt;(4.s*512) leshort  0x014c  COFF executable (MS-DOS, DJGPP)
&gt;&gt;(4.s*512) leshort  !0x014c MZ executable (MS-DOS)</pre> <p>Sometimes you do not know the exact offset as this depends on the length or position (when indirection was used before) of preceding fields. You can specify an offset relative to the end of the last up-level field using ‘&amp;’ as a prefix to the offset:</p> <pre>0           string   MZ
&gt;0x18       uleshort &gt;0x3f
&gt;&gt;(0x3c.l)  string   PE\0\0    PE executable (MS-Windows)
# immediately following the PE signature is the CPU type
&gt;&gt;&gt;&amp;0       leshort  0x14c     for Intel 80386
&gt;&gt;&gt;&amp;0       leshort  0x8664    for x86-64
&gt;&gt;&gt;&amp;0       leshort  0x184     for DEC Alpha</pre> <p>Indirect and relative offsets can be combined:</p> <pre>0             string   MZ
&gt;0x18         uleshort &lt;0x40
&gt;&gt;(4.s*512)   leshort  !0x014c MZ executable (MS-DOS)
# if it's not COFF, go back 512 bytes and add the offset taken
# from byte 2/3, which is yet another way of finding the start
# of the extended executable
&gt;&gt;&gt;&amp;(2.s-514) string   LE      LE executable (MS Windows VxD driver)</pre> <p>Or the other way around:</p> <pre>0                 string   MZ
&gt;0x18             uleshort &gt;0x3f
&gt;&gt;(0x3c.l)        string   LE\0\0  LE executable (MS-Windows)
# at offset 0x80 (-4, since relative offsets start at the end
# of the up-level match) inside the LE header, we find the absolute
# offset to the code area, where we look for a specific signature
&gt;&gt;&gt;(&amp;0x7c.l+0x26) string   UPX     \b, UPX compressed</pre> <p>Or even both!</p> <pre>0                string   MZ
&gt;0x18            uleshort &gt;0x3f
&gt;&gt;(0x3c.l)       string   LE\0\0 LE executable (MS-Windows)
# at offset 0x58 inside the LE header, we find the relative offset
# to a data area where we look for a specific signature
&gt;&gt;&gt;&amp;(&amp;0x54.l-3)  string   UNACE  \b, ACE self-extracting archive</pre> <p>If you have to deal with offset/length pairs in your file, even the second value in a parenthesized expression can be taken from the file itself, using another set of parentheses. Note that this additional indirect offset is always relative to the start of the main indirect offset.</p> <pre>0                 string       MZ
&gt;0x18             uleshort     &gt;0x3f
&gt;&gt;(0x3c.l)        string       PE\0\0 PE executable (MS-Windows)
# search for the PE section called &quot;.idata&quot;...
&gt;&gt;&gt;&amp;0xf4          search/0x140 .idata
# ...and go to the end of it, calculated from start+length;
# these are located 14 and 10 bytes after the section name
&gt;&gt;&gt;&gt;(&amp;0xe.l+(-4)) string       PK\3\4 \b, ZIP self-extracting archive</pre> <p>If you have a list of known values at a particular continuation level, and you want to provide a switch-like default case:</p> <pre># clear that continuation level match
&gt;18	clear	x
&gt;18	lelong	1	one
&gt;18	lelong	2	two
&gt;18	default	x
# print default match
&gt;&gt;18	lelong	x	unmatched 0x%x</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-file/">file</a>(1) - the command that reads this file.</p> <h2>BUGS</h2>
<p>The formats <code>long</code>, <code>belong</code>, <code>lelong</code>, <code>melong</code>, <code>short</code>, <code>beshort</code>, and <code>leshort</code> do not depend on the length of the C data types <code>short</code> and <code>long</code> on the platform, even though the Single UNIX Specification implies that they do. However, as OS X Mountain Lion has passed the Single UNIX Specification validation suite, and supplies a version of <a href="/docs/linux/man/1-file/">file</a>(1) in which they do not depend on the sizes of the C data types and that is built for a 64-bit environment in which <code>long</code> is 8 bytes rather than 4 bytes, presumably the validation suite does not test whether, for example <code>long</code> refers to an item with the same size as the C data type <code>long</code>. There should probably be <code>type</code> names <code>int8</code>, <code>uint8</code>, <code>int16</code>, <code>uint16</code>, <code>int32</code>, <code>uint32</code>, <code>int64</code>, and <code>uint64</code>, and specified-byte-order variants of them, to make it clearer that those types have specified widths.</p>
