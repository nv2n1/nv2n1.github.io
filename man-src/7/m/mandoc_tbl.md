---
title: "mandoc_tbl(7)"
name: "mandoc_tbl"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mandoc_tbl/"
description: "tbl – tbl language reference for mandoc"
---

<p><code>tbl</code> – tbl language reference for mandoc</p> <h2>DESCRIPTION</h2>
<p>The <code>tbl</code> language formats tables. It is used within <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) pages. This manual describes the subset of the <code>tbl</code> language accepted by the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility.</p>
<p>Each table is started with a <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>TS</code> macro, consist of at most one line of Options, one or more Layout lines, one or more Data lines, and ends with a <code>TE</code> macro. All input must be 7-bit ASCII.</p> <h3>Options</h3>
<p>If the first input line of a table ends with a semicolon, it contains case-insensitive options separated by spaces, tabs, or commas. Otherwise, it is interpreted as the first Layout line.</p>
<p>The following options are available. Some of them require arguments enclosed in parentheses:</p>
<dl> 
<dt><code>allbox</code></dt> 
<dd>Draw a single-line box around each table cell.</dd> 
<dt><code>box</code></dt> 
<dd>Draw a single-line box around the table. For GNU compatibility, this may also be invoked with <code>frame</code>.</dd> 
<dt><code>center</code></dt> 
<dd>Center the table instead of left-adjusting it. For GNU compatibility, this may also be invoked with <code>centre</code>.</dd> 
<dt><code>decimalpoint</code></dt> 
<dd>Use the single-character argument as the decimal point with the <code>n</code> layout key. This is a GNU extension.</dd> 
<dt><code>delim</code></dt> 
<dd>Use the two characters of the argument as eqn(7) delimiters. Currently unsupported.</dd> 
<dt><code>doublebox</code></dt> 
<dd>Draw a double-line box around the table. For GNU compatibility, this may also be invoked with <code>doubleframe</code>.</dd> 
<dt><code>expand</code></dt> 
<dd>Increase the width of the table to the current line length. Currently ignored.</dd> 
<dt><code>linesize</code></dt> 
<dd>Draw lines with the point size given by the unsigned integer argument. Currently ignored.</dd> 
<dt><code>nokeep</code></dt> 
<dd>Allow page breaks within the table. This is a GNU extension and currently ignored.</dd> 
<dt><code>nospaces</code></dt> 
<dd>Ignore leading and trailing spaces in data cells. This is a GNU extension.</dd> 
<dt><code>nowarn</code></dt> 
<dd>Suppress warnings about tables exceeding the current line length. This is a GNU extension and currently ignored.</dd> 
<dt><code>tab</code></dt> 
<dd>Use the single-character argument as a delimiter between data cells. By default, the horizontal tabulator character is used.</dd>
</dl> <h3>Layout</h3>
<p>The table layout follows an Options line or a <a href="/docs/linux/man/7-roff/">roff</a>(7) <code>TS</code> or <code>T&amp;</code> macro. Each layout line specifies how one line of Data is formatted. The last layout line ends with a full stop. It also applies to all remaining data lines. Multiple layout lines can be joined by commas on a single physical input line.</p>
<p>Each layout line consists of one or more layout cell specifications, optionally separated by whitespace. The following case-insensitive key characters start a new cell specification:</p>
<dl> 
<dt><code>c</code></dt> 
<dd>Center the string in this cell.</dd> 
<dt><code>r</code></dt> 
<dd>Right-justify the string in this cell.</dd> 
<dt><code>l</code></dt> 
<dd>Left-justify the string in this cell.</dd> 
<dt><code>n</code></dt> 
<dd>Justify a number around its last decimal point. If no decimal point is found in the number, it is assumed to trail the number.</dd> 
<dt><code>s</code></dt> 
<dd>Horizontally span columns from the last non-<code>s</code> layout cell. It is an error if a column span follows a <code>_</code> or <code>=</code> cell, or comes first on a layout line. The combined cell as a whole consumes only one cell of the corresponding data line.</dd> 
<dt><code>a</code></dt> 
<dd>Left-justify a string and pad with one space.</dd> 
<dt><code>^</code></dt> 
<dd>Vertically span rows from the last non-<code>^</code> layout cell. It is an error to invoke a vertical span on the first layout line. Unlike a horizontal span, a vertical span consumes a data cell and discards the content.</dd> 
<dt><code>_</code></dt> 
<dd>Draw a single horizontal line in this cell. This consumes a data cell and discards the content. It may also be invoked with <code>-</code>.</dd> 
<dt><code>=</code></dt> 
<dd>Draw a double horizontal line in this cell. This consumes a data cell and discards the content.</dd>
</dl>
<p>Each cell key may be followed by zero or more of the following case-insensitive modifiers:</p>
<dl> 
<dt><code>b</code></dt> 
<dd>Use a bold font for the contents of this cell.</dd> 
<dt><code>d</code></dt> 
<dd>Move content down to the last row of this vertical span. Currently ignored.</dd> 
<dt><code>e</code></dt> 
<dd>Make this column wider to match the maximum width of any other column also having the <code>e</code> modifier.</dd> 
<dt><code>f</code></dt> 
<dd>The next one or two characters select the font to use for this cell. One-character font names must be followed by a blank or period. See the <a href="/docs/linux/man/7-roff/">roff</a>(7) manual for supported font names.</dd> 
<dt><code>i</code></dt> 
<dd>Use an italic font for the contents of this cell.</dd> 
<dt><code>m</code></dt> 
<dd>Specify a cell start macro. This is a GNU extension and currently unsupported.</dd> 
<dt><code>p</code></dt> 
<dd>Set the point size to the following unsigned argument, or change it by the following signed argument. Currently ignored.</dd> 
<dt><code>v</code></dt> 
<dd>Set the vertical line spacing to the following unsigned argument, or change it by the following signed argument. Currently ignored.</dd> 
<dt><code>t</code></dt> 
<dd>Do not vertically center content in this vertical span, leave it in the top row. Currently ignored.</dd> 
<dt><code>u</code></dt> 
<dd>Move cell content up by half a table row. Currently ignored.</dd> 
<dt><code>w</code></dt> 
<dd>Specify a minimum column width.</dd> 
<dt><code>x</code></dt> 
<dd>After determining the width of all other columns, distribute the rest of the line length among all columns having the <code>x</code> modifier.</dd> 
<dt><code>z</code></dt> 
<dd>Do not use this cell for determining the width of this column.</dd> 
<dt><code>|</code></dt> 
<dd>Draw a single vertical line to the right of this cell.</dd> 
<dt><code>||</code></dt> 
<dd>Draw a double vertical line to the right of this cell.</dd>
</dl>
<p>If a modifier consists of decimal digits, it specifies a minimum spacing in units of <code>n</code> between this column and the next column to the right. The default is 3. If there is a vertical line, it is drawn inside the spacing.</p> <h3>Data</h3>
<p>The data section follows the last Layout line. Each data line consists of one or more data cells, delimited by <code>tab</code> characters.</p>
<p>If a data cell contains only the two bytes ‘<code>\^</code>’, the cell above spans to this row, as if the layout specification of this cell were <code>^</code>.</p>
<p>If a data cell contains only the single character ‘<code>_</code>’ or ‘<code>=</code>’, a single or double horizontal line is drawn across the cell, joining its neighbours. If a data cell contains only the two character sequence ‘<code>\_</code>’ or ‘<code>\=</code>’, a single or double horizontal line is drawn inside the cell, not joining its neighbours. If a data line contains nothing but the single character ‘<code>_</code>’ or ‘<code>=</code>’, a horizontal line across the whole table is inserted without consuming a layout row.</p>
<p>In place of any data cell, a text block can be used. It starts with <code>T{</code> at the end of a physical input line. Input line breaks inside the text block neither end the text block nor its data cell. It only ends if <code>T}</code> occurs at the beginning of a physical input line and is followed by an end-of-cell indicator. If the <code>T}</code> is followed by the end of the physical input line, the text block, the data cell, and the data line ends at this point. If the <code>T}</code> is followed by the <code>tab</code> character, only the text block and the data cell end, but the data line continues with the data cell following the <code>tab</code> character. If <code>T}</code> is followed by any other character, it does not end the text block, which instead continues to the following physical input line.</p> <h2>EXAMPLES</h2>
<p>String justification and font selection:</p> <pre>.TS
rb c  lb
r  ci l.
r	center	l
ri	ce	le
right	c	left
.TE</pre> <table> <tr> <td style="text-align: right;"><b>r</b></td> <td style="text-align: center;">center</td> <td><b>l</b></td> </tr> <tr> <td style="text-align: right;">ri</td> <td style="text-align: center;"><i>ce</i></td> <td>le</td> </tr> <tr> <td style="text-align: right;">right</td> <td style="text-align: center;"><i>c</i></td> <td>left</td> </tr>
</table> <p>Some ports in OpenBSD 6.1 to show number alignment and line drawing:</p> <pre>.TS
box tab(:);
r| l
r  n.
software:version
_
AFL:2.39b
Mutt:1.8.0
Ruby:1.8.7.374
TeX Live:2015
.TE</pre> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: right; border-right-style: solid;">software</td> <td>version</td> </tr> <tr> <td style="text-align: right;">AFL</td> <td style="text-align: right;">2.39b</td> </tr> <tr> <td style="text-align: right;">Mutt</td> <td style="text-align: right;">1.8.0  </td> </tr> <tr> <td style="text-align: right;">Ruby</td> <td style="text-align: right;">1.8.7.374</td> </tr> <tr> <td style="text-align: right;">TeX Live</td> <td style="text-align: right;">2015    </td> </tr>
</table> <p>Spans and skipping width calculations:</p> <pre>.TS
box tab(:);
lz  s | rt
lt| cb| ^
^ | rz  s.
left:r
l:center:
:right
.TE</pre> <table style="border-style: solid;"> <tr> <td colspan="2" style="border-right-style: solid;">left</td> <td style="vertical-align: top; text-align: right;">r</td> </tr> <tr> <td rowspan="2" style="vertical-align: top; border-right-style: solid;">l</td> <td style="text-align: center; border-right-style: solid;"><b>center</b></td> </tr> <tr> <td colspan="2" style="text-align: right;">right</td> </tr>
</table> <p>Text blocks, specifying spacings and specifying and equalizing column widths, putting lines into individual cells, and overriding <code>allbox</code>:</p> <pre>.TS
allbox tab(:);
le le||7 lw10.
The fourth line:_:line 1
of this column:=:line 2
determines:_:line 3
the column width.:T{
This text is too wide to fit into a column of width 17.
T}:line 4
T{
No break here.
T}::line 5
.TE</pre> <table border="1" style="border-style: solid;"> <tr> <td>The fourth line</td> <td style="border-right-style: double;"></td> <td>line 1</td> </tr> <tr> <td>of this column</td> <td style="border-right-style: double;"></td> <td>line 2</td> </tr> <tr> <td>determines</td> <td style="border-right-style: double;">_</td> <td>line 3</td> </tr> <tr> <td>the column width.</td> <td style="border-right-style: double;">This text is too wide to fit into a column of width 17.</td> <td>line 4</td> </tr> <tr> <td>No break here.</td> <td style="border-right-style: double;"></td> <td>line 5</td> </tr>
</table> <p>These examples were constructed to demonstrate many <code>tbl</code> features in a compact way. In real manual pages, keep tables as simple as possible. They usually look better, are less fragile, and are more portable.</p> <h2>COMPATIBILITY</h2>
<p>The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) implementation of <code>tbl</code> doesn't support <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) macros and eqn(7) equations inside tables.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), <a href="/docs/linux/man/7-man/">man</a>(7), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7)</p>
<p><cite>M. E. Lesk, Tbl — A Program to Format Tables, June 11, 1976.</cite></p> <h2>HISTORY</h2>
<p>The tbl utility, a preprocessor for troff, was originally written by M. E. Lesk at Bell Labs in 1975. The GNU reimplementation of tbl, part of the groff package, was released in 1990 by James Clark. A standalone tbl implementation was written by Kristaps Dzonsons in 2010. This formed the basis of the implementation that first appeared in OpenBSD 4.9 as a part of the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility.</p> <h2>AUTHORS</h2>
<p>This <code>tbl</code> reference was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; and <br/> Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p> <h2>BUGS</h2>
<p>In <code>-T</code> <code>utf8</code> output mode, heavy lines are drawn instead of double lines. This cannot be improved because the Unicode standard only provides an incomplete set of box drawing characters with double lines, whereas it provides a full set of box drawing characters with heavy lines. It is unlikely this can be improved in the future because the box drawing characters are already marked in Unicode as characters intended only for backward compatibility with legacy systems, and their use is not encouraged. So it seems unlikely that the missing ones might get added in the future.</p>
