---

title: "pamslice(1)"
name: "pamslice"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamslice/"
description: "pamslice – extract one line of values out of a Netpbm image"
---

<p> pamslice &#8211; extract one line of values out of a Netpbm image</p>
<h2>SYNOPSIS</h2>
<p> <code>pamslice</code> {<code>-row=</code><i>rownumber</i> | <code>-column=</code><i>columnnumber</i>} [<code>-plane=</code><i>planenumber</i>] [<i>imagefile</i>] </p>
<h2>OPTION USAGE</h2>
<p> All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one. You may separate an option name and its value with white space instead of an equals sign. </p>
<h2>DESCRIPTION</h2>
<p> This program is part of <code><a href="/docs/linux/man/1-netpbm/">Netpbm</a></code>(1) </p>
<p> <code>pamslice</code> extracts one line of tuples (pixels) out of a Netpbm image and prints their values in a table. A line means a row or column. It shows you a one-dimensional cross section of a two-dimensional image. (With the <code>-plane</code> option, it can be thought of as a one-dimensional cross-section of a three-dimensional image). </p>
<p> The table has one line per tuple, consisting of blank-separated ASCII decimal numbers. The first number is the column number if you specified a row slice or the row number if you specified a column slice. The rest of the numbers are the sample values in plane number order. For a PBM or PGM input, there is only one plane. For a PPM input, Plane 0 is red, Plane 1 is green, and Plane 2 is blue. See the specifications of the image formats for details on exactly what these numbers mean. </p>
<p> If you want to see all the pixels in a PPM, PGM, or PBM image in ASCII decimal, <code>pnmtopnm -plain</code> is a good way to do that. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-row=</code><i>rownumber</i></dt>
<dd>
&nbsp;&nbsp;This indicates that the slice is to be horizontal &#8212; i.e. one row of the<br/>
&nbsp;&nbsp;image &#8212; and indicates which row.&nbsp;&nbsp;Rows are numbered from the top<br/>
&nbsp;&nbsp;starting with 0. </dd>
<p> You cannot specify both <code>-row</code> and <code>-column</code>. </p>
<dt><code>-column=</code><i>colnumber</i></dt>
<dd>
&nbsp;&nbsp;This indicates that the slice is to be vertical &#8212; i.e. one column of the<br/>
&nbsp;&nbsp;image &#8212; and indicates which column.&nbsp;&nbsp;Columns are numbered from the left<br/>
&nbsp;&nbsp;starting with 0. </dd>
<p> You cannot specify both <code>-row</code> and <code>-column</code>. </p>
<dt><code>-plane=</code><i>planenumber</i></dt>
<dd>
&nbsp;&nbsp;This specifies that you are interested in only one plane of the image<br/>
&nbsp;&nbsp;and which one.&nbsp;&nbsp;Planes are numbered from 0 and have meanings that vary<br/>
&nbsp;&nbsp;on the type of image.&nbsp;&nbsp;In a PPM image, Plane 0 is red, Plane 1 is<br/>
&nbsp;&nbsp;green, and Plane 2 is blue. </dd>
<p> If you don&#8217;t specify <code>-plane</code>, you get all the planes &#8212; each<br/>
&nbsp;&nbsp;line of output has multiple numbers in addition to the sequence number.<br/>
&nbsp;&nbsp;If you do specify&nbsp;<code>-plane</code>, each line of output contains one<br/>
&nbsp;&nbsp;number in addition to the sequence number. </p>
<dt><code>-xmgr</code></dt>
<dd>
&nbsp;&nbsp;This option causes&nbsp;<code>pamslice</code>&nbsp;to format the output as input for a<br/>
&nbsp;&nbsp;<code>xmgr</code>&nbsp;so you can plot it.&nbsp;&nbsp;The only difference this option makes<br/>
&nbsp;&nbsp;is that it adds header information to the beginning of the output. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-pamcut/">pamcut</a></code>(1) </p>
<p> <code><a href="/docs/linux/man/1-pnmtopnm/">pnmtopnm</a></code>(1) </p>
<p> <code><a href="/docs/linux/man/1-pnmtoplainpnm/">pnmtoplainpnm</a></code>(1) </p>
<p> <code>pnm</code>(1) </p>
<h2>HISTORY</h2>
<p> <code>pamslice</code> replaced <code>pgmslice</code> in Netpbm 10.3 (June 2002). It was backward compatible, but worked on Netpbm images other than PGM and PBM and added the <code>-plane</code> and <code>-xmgr</code> options. </p>
<h2>AUTHOR</h2>
<p> Jos Dingjan &lt;<i>jos [at] tuatha.org</i>&gt; wrote <code>pgmslice</code> after being unable to find the source code to Marco Beijersbergen&#8217;s program with the same name. Bryan Henderson converted it to <code>pamslice</code>. </p>
