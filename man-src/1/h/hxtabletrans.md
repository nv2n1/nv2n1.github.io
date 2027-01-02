---
title: "hxtabletrans(1)"
name: "hxtabletrans"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxtabletrans/"
description: "hxtabletrans – transpose an HTML or XHTML table"
---

<p>hxtabletrans – transpose an HTML or XHTML table</p> <h2>SYNOPSIS</h2>
<pre><code>hxtabletrans [ -c ] [ -x ] [ -v ] [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxtabletrans</b> reads an HTML or XHTML file (or fragment), finds the first &lt;table&gt; element and outputs that element with the rows and columns transposed. I.e., rows become columns and columns become rows.</p>
<p>Any grouping of rows with &lt;thead&gt;, &lt;tbody&gt; or &lt;tfoot&gt; is lost. Also, any comments outside the cells are lost.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Also try to transpose the contents of cells. If a cell consists only of horizontal or vertical arrows and ellipses (apart from mark-up and whitespace), then those arrows and ellipses are replaced by their transposed counterparts. E.g., a right arrow becomes a down arrow.</dd> 
<dt><b>-x</b></dt> 
<dd>Use XML syntax. Empty elements are written with a slash (/) at the end, e.g.: &lt;br/&gt;</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>BUGS</h2>
<p><b>hxtabletrans</b> should check for rows that have fewer cells than the longest row (taking into account the effect of the colspan and rowspan attributes) and create the omitted cells, but it currently doesn't. Tables with rows of unequal length may thus not be transposed correctly.</p>
<p>Nested tables are not transposed.</p>
