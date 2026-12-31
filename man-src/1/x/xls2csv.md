---

title: "xls2csv(1)"
name: "xls2csv"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xls2csv/"
description: "xls2csv – reads MS-Excel file and puts its content as comma-separated data on standard output"
---

<p>xls2csv – reads MS-Excel file and puts its content as comma-separated data on standard output</p> <h2>SYNOPSIS</h2>
<pre><code>xls2csv [-xlV] [-f format ] [-b string ] [-s charset ] [-d charset ] [-q number ] [-c char] files</code></pre><h2>DESCRIPTION</h2>
<p><b>xls2csv</b> reads MS-Excel spreadsheet and dumps its content as comma-separated values to stdout. Numbers are printed without delimiters, strings are enclosed in the double quotes. Double-quotes inside string are doubled.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b></dt> 
<dd>print unknown Unicode chars as \xNNNN, rather than as question marks</dd> 
<dt><b>-l</b></dt> 
<dd>list known charsets and exit successfully</dd> 
<dt><b>-c</b><i>char</i></dt> 
<dd>cell separator char. By default - comma.</dd> 
<dt><b>-b</b><i>string</i></dt> 
<dd>sheet break string. This string (by default - formfeed) would be output at the end of each workbook page. This string is printed after page starting at start of line, but no linefeed would be automatically added at the end of string. Include newline at the ent of sheet separator if you want it to appear on separate line by itself</dd> 
<dt><b>-g</b><i>number</i></dt> 
<dd>number of decimal digits in the numbers. By default maximal double precision (system-dependent macro DBL_DIG) is used.</dd> 
<dt><b>-q</b><i>number</i></dt> 
<dd>set quote mode. In quote mode 0 cell contents is never quoted. In quote mode 1 only strings which contain spaces, double quotes or commas are quoted. In quote mode 2 (default) all cells with type string are quoted. In quote mode 3 all cells are quoted.  </dd> 
<dt><b>-d</b><i>charset`</i></dt> 
<dd>- specifies destination charset name. Charset file has format described in CHARACTER SETS section of <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1) manual page. By default, current locale charset would be used if langinfo support was enabled at the compile time.  </dd> 
<dt><b>-s</b><i>charset</i></dt> 
<dd>- specifies source charset. Typically, Excel files have CODE PAGE record, which denotes input charset, but for some reason you may wish to override it.</dd> 
<dt><b>-f</b><i>format</i></dt> 
<dd>- specifies date/time format to use for output of all Excel date and time values. If this option is not specified, format, specified in the spreadsheet is used. On POSIX system any format, allowed by <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) can be used as value of this option. Under MS-DOS <b>xls2csv</b> implements limited set of <b>strftime</b> formats, namely <b>m</b>, <b>d</b>, <b>y</b>, <b>Y</b>, <b>b</b>, <b>l</b>, <b>p</b>, <b>H</b>, <b>M</b>, <b>S</b>.  </dd> 
<dt><b>-V</b></dt> 
<dd>outputs version number  </dd>
</dl> <h2>FILES</h2>
<p>${HOME}/.catdocrc, catdoc charset files and substitution map files (see <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1) manual page for details,</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1), <b><a href="/docs/linux/man/1-catppt/">catppt</a></b>(1), <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1), <b>utf</b>(4), <b>unicode</b>(4)</p>
 <h2>AUTHOR</h2>
<p>V.B.Wagner &lt;vitus@45.free.net&gt;, based on biffview by David Rysdam</p>
