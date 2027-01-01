---
title: "psc(1)"
name: "psc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psc/"
description: "psc – prepare sc files"
---

<p>psc – prepare sc files</p> <h2>SYNOPSIS</h2>
<pre><code>psc [-fLkrSPv] [-s cell] [-R n] [-C n] [-n n] [-d c]</code></pre><h2>DESCRIPTION</h2>
<p><i>Psc</i> is used to prepare data for input to the spreadsheet calculator <i><a href="/docs/linux/man/1-sc/">sc</a>(1).</i> It accepts normal ascii data on standard input. Standard output is a <i>sc</i> file. With no options, <i>psc</i> starts the spreadsheet in cell A0. Strings are right justified. All data on a line is entered on the same row; new input lines cause the output row number to increment by one. The default delimiters are tab and space. The column formats are set to one larger than the number of columns required to hold the largest value in the column.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Omit column width calculations. This option is for preparing data to be merged with an existing spreadsheet. If the option is not specified, the column widths calculated for the data read by <i>psc</i> will override those already set in the existing spreadsheet.</dd> 
<dt><b>-L</b></dt> 
<dd>Left justify strings.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep all delimiters. This option causes the output cell to change on each new delimiter encountered in the input stream. The default action is to condense multiple delimiters to one, so that the cell only changes once per input data item.</dd> 
<dt><b>-r</b></dt> 
<dd>Output the data by row first then column. For input consisting of a single column, this option will result in output of one row with multiple columns instead of a single column spreadsheet.</dd> 
<dt><b>-s</b><i> cell</i></dt> 
<dd>Start the top left corner of the spreadsheet in <i>cell.</i> For example, <i>-s B33</i> will arrange the output data so that the spreadsheet starts in column B, row 33.</dd> 
<dt><b>-R</b><i> n</i></dt> 
<dd>Increment by <i>n</i> on each new output row.</dd> 
<dt><b>-C</b><i> n</i></dt> 
<dd>Increment by <i>n</i> on each new output column.</dd> 
<dt><b>-n</b><i> n</i></dt> 
<dd>Output <i>n</i> rows before advancing to the next column. This option is used when the input is arranged in a single column and the spreadsheet is to have multiple columns, each of which is to be length <i>n.</i></dd> 
<dt><b>-d</b><i> c</i></dt> 
<dd>Use the single character <i>c</i> as the delimiter between input fields.</dd> 
<dt><b>-P</b></dt> 
<dd>Plain numbers only. A field is a number only when there is no imbedded [-+eE].</dd> 
<dt><b>-S</b></dt> 
<dd>All numbers are strings.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version of psc</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sc/">sc</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Robert Bond</p>
