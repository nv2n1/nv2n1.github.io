---
title: "unicode(1)"
name: "unicode"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicode/"
description: "ascii, unicode – interpret ASCII, Unicode characters"
---

<p>ascii, unicode – interpret ASCII, Unicode characters</p> <h2>SYNOPSIS</h2>
<p>ascii [ -8 ] [ -oxdbn ] [ -nct ] [ text ]</p><p>unicode [ -nt ] hexmin-hexmax</p><p>unicode [ -t ] hex [ ... ]</p><p>unicode [ -n ] characters</p><p>look hex /lib/unicode</p><h2>DESCRIPTION</h2>
<p><i>Ascii</i> prints the <small>ASCII</small> values corresponding to characters and <i>vice</i> <i>versa</i>; under the <b>-8</b> option, the <small>ISO</small> Latin-1 extensions (codes 0200-0377) are included. The values are interpreted in a settable numeric base; <b>-o</b> specifies octal, <b>-d</b> decimal, <b>-x</b> hexadecimal (the default), and <b>-b</b><i>n</i> base <i>n</i>.</p>
<p>With no arguments, <i>ascii</i> prints a table of the character set in the specified base. Characters of <i>text</i> are converted to their <small>ASCII</small> values, one per line. If, however, the first <i>text</i> argument is a valid number in the specified base, conversion goes the opposite way. Control characters are printed as two- or three-character mnemonics. Other options are:</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>Force numeric output.</dd> 
<dt><b>-c</b></dt> 
<dd>Force character output.</dd> 
<dt><b>-t</b></dt> 
<dd>Convert from numbers to running text; do not interpret control characters or insert newlines.</dd>
</dl>
<p><i>Unicode</i> is similar; it converts between <small>UTF</small> and character values from the Unicode Standard (see <i>utf</i>(7)). If given a range of hexadecimal numbers, <i>unicode</i> prints a table of the specified Unicode characters — their values and <small>UTF</small> representations. Otherwise it translates from <small>UTF</small> to numeric value or vice versa, depending on the appearance of the supplied text; the <b>-n</b> option forces numeric output to avoid ambiguity with numeric characters. If converting to <small>UTF ,</small> the characters are printed one per line unless the <b>-t</b> flag is set, in which case the output is a single string containing only the specified characters. Unlike <i>ascii</i>, <i>unicode</i> treats no characters specially.</p>
<p>The output of <i>ascii</i> and <i>unicode</i> may be unhelpful if the characters printed are not available in the current font.</p>
<p>The file <b>/lib/unicode</b> contains a table of characters and descriptions, sorted in hexadecimal order, suitable for <i><a href="/docs/linux/man/1-look/">look</a></i>(1) on the lower case <i>hex</i> values of characters.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>ascii -d</b></dt> 
<dd>Print the <small>ASCII</small> table base 10.</dd> 
<dt><b>unicode p</b></dt> 
<dd>Print the hex value of `p'.</dd> 
<dt><b>unicode 2200-22f1</b></dt> 
<dd>Print a table of miscellaneous mathematical symbols.</dd> 
<dt><b>look 039 /lib/unicode</b></dt> 
<dd>See the start of the Greek alphabet's encoding in the Unicode Standard.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/lib/unicode</b></dt> 
<dd>table of characters and descriptions.</dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/ascii.c</b> <br/> <b>/src/cmd/unicode.c</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-look/">look</a></i>(1), <i>tcs</i>(1), <i>utf</i>(7), <i>font</i>(7)</p>
