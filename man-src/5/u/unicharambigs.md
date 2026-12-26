---
title: "unicharambigs(5)"
name: "unicharambigs"
section: "5"
letter: "u"
url: "/docs/linux/man/5-unicharambigs/"
description: "unicharambigs – Tesseract unicharset ambiguities"
---

<p>unicharambigs – Tesseract unicharset ambiguities</p> <h2>DESCRIPTION</h2>
<p>The unicharambigs file (a component of traineddata, see <a href="/docs/linux/man/1-combine_tessdata/">combine_tessdata</a>(1) ) is used by Tesseract to represent possible ambiguities between characters, or groups of characters.</p>
<p>The file contains a number of lines, laid out as follow:</p>
 <pre>[num] &lt;TAB&gt; [char(s)] &lt;TAB&gt; [num] &lt;TAB&gt; [char(s)] &lt;TAB&gt; [num]</pre> 
<table> <tr> <td style="vertical-align: top;">Field one</td> <td style="vertical-align: top;">the number of characters contained in field two</td> </tr> <tr> <td style="vertical-align: top;">Field two</td> <td style="vertical-align: top;">the character sequence to be replaced</td> </tr> <tr> <td style="vertical-align: top;">Field three</td> <td style="vertical-align: top;">the number of characters contained in field four</td> </tr> <tr> <td style="vertical-align: top;">Field four</td> <td style="vertical-align: top;">the character sequence used to replace field two</td> </tr> <tr> <td style="vertical-align: top;">Field five</td> <td style="vertical-align: top;">contains either 1 or 0. 1 denotes a mandatory replacement, 0 denotes an optional replacement.</td> </tr>
</table>

<p>Characters appearing in fields two and four should appear in unicharset. The numbers in fields one and three refer to the number of unichars (not bytes).</p> <h2>EXAMPLE</h2> <pre>v1
2       ' '     1       &quot;     1
1       m       2       r n   0
3       i i i   1       m     0</pre> <p>The first line is a version identifier. In this example, all instances of the <i>2</i> character sequence <i>'</i>' will <b>always</b> be replaced by the <i>1</i> character sequence <i>&quot;</i>; a <i>1</i> character sequence <i>m</i> <b>may</b> be replaced by the <i>2</i> character sequence <i>rn</i>, and the <i>3</i> character sequence <b>may</b> be replaced by the <i>1</i> character sequence <i>m</i>.</p>
<p>Version 3.03 and on supports a new, simpler format for the unicharambigs file:</p>
 <pre>v2
'' &quot; 1
m rn 0
iii m 0</pre> <p>In this format, the &quot;error&quot; and &quot;correction&quot; are simple UTF-8 strings separated by a space, and, after another space, the same type specifier as v1 (0 for optional and 1 for mandatory substitution). Note the downside of this simpler format is that Tesseract has to encode the UTF-8 strings into the components of the unicharset. In complex scripts, this encoding may be ambiguous. In this case, the encoding is chosen such as to use the least UTF-8 characters for each component, ie the shortest unicharset components will make up the encoding.</p> <h2>HISTORY</h2>
<p>The unicharambigs file first appeared in Tesseract 3.00; prior to that, a similar format, called DangAmbigs (<i>dangerous ambiguities</i>) was used: the format was almost identical, except only mandatory replacements could be specified, and field 5 was absent.</p> <h2>BUGS</h2>
<p>This is a documentation &quot;bug&quot;: it’s not currently clear what should be done in the case of ligatures (such as <i>fi</i>) which may also appear as regular letters in the unicharset.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1), <a href="/docs/linux/man/5-unicharset/">unicharset</a>(5) <b>https://tesseract-ocr.github.io/tessdoc/Training-Tesseract-3.03%E2%80%933.05.html#the-unicharambigs-file</b></p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
