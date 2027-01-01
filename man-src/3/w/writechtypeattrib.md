---
title: "writeChtypeAttrib(3)"
name: "writechtypeattrib"
section: "3"
letter: "w"
url: "/docs/linux/man/3-writechtypeattrib/"
description: "cdk_draw – Cdk drawing functions"
---

<p>cdk_draw – <i>Cdk</i> drawing functions</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>void boxWindow (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>chtype </b><i>attr</i><b>);</b></pre> </dd> 
<dt><b>void attrbox (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>win</i><b>,</b>
<b>chtype </b><i>tlc</i><b>,</b>
<b>chtype </b><i>trc</i><b>,</b>
<b>chtype </b><i>blc</i><b>,</b>
<b>chtype </b><i>brc</i><b>,</b>
<b>chtype </b><i>horz</i><b>,</b>
<b>chtype </b><i>vert</i><b>,</b>
<b>chtype </b><i>attr</i><b>);</b></pre> </dd> 
<dt><b>void drawObjBox (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>win</i><b>,</b>
<b>CDKOBJS *</b><i>object</i><b>);</b></pre> </dd> 
<dt><b>void drawLine (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>startx</i><b>,</b>
<b>int </b><i>starty</i><b>,</b>
<b>int </b><i>endx</i><b>,</b>
<b>int </b><i>endy</i><b>,</b>
<b>chtype </b><i>line</i><b>);</b></pre> </dd> 
<dt><b>void drawShadow (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>shadowWin</i><b>);</b></pre> </dd> 
<dt><b>void writeBlanks (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>int </b><i>align</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>end</i><b>);</b></pre> </dd> 
<dt><b>void writeChar (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>char *</b><i>string</i><b>,</b>
<b>int </b><i>align</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>end</i><b>);</b></pre> </dd> 
<dt><b>void writeCharAttrib (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>char *</b><i>string</i><b>,</b>
<b>chtype </b><i>attr</i><b>,</b>
<b>int </b><i>align</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>end</i><b>);</b></pre> </dd> 
<dt><b>void writeChtype (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>chtype *</b><i>string</i><b>,</b>
<b>int </b><i>align</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>end</i><b>);</b></pre> </dd> 
<dt><b>void writeChtypeAttrib (</b></dt> 
<dd> <pre><b>WINDOW *</b><i>window</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>chtype *</b><i>string</i><b>,</b>
<b>chtype </b><i>attr</i><b>,</b>
<b>int </b><i>align</i><b>,</b>
<b>int </b><i>start</i><b>,</b>
<b>int </b><i>end</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions perform useful drawing and attribute operations.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>boxWindow</b></dt> 
<dd>draw a box with on the window <i>win</i>. Like <b>attrbox</b>, this function ORs <i>attr</i> with each character as it draws the box.</dd> 
<dt><b>attrbox</b></dt> 
<dd>draw a box with on the window <i>win</i> letting the caller define each element of the box.</dd>
<dd>The parameters <i>tlc</i>, <i>trc</i>, <i>blc</i>, <i>brc</i> are used for the top-left, top-right, bottom-left and bottom-right corners respectively. The parameters <i>horz</i> and <i>vert</i> are used for the horizontal and vertical sides of the box. Any of these parameters may be zero. In that case, the function skips the corresponding element of the box.</dd> 
 
<dd>The function ORs <i>attr</i> with each character as it draws the box.</dd></dl>
<dl> 
<dt><b>drawObjBox</b></dt> 
<dd>Draw a box around the given window <i>win</i> using the <i>object</i>'s defined line-drawing characters.</dd> 
<dt><b>drawLine</b></dt> 
<dd>draw a line on the given window.</dd>
<dd>The parameters <i>starty</i>, <i>startx</i> are the starting coordinates. The parameters <i>endy</i>, <i>endx</i> are the ending coordinates. The function writes the data in <i>line</i> to each coordinate in that range including the start/end coordinates.</dd> 
 
<dd>The function handles lines other than vertical or horizontal, but normally it is used for that, e.g., with <i>line</i> set to <b>ACS_HLINE</b> or <b>ACS_VLINE</b>.</dd></dl>
<dl> 
<dt><b>drawShadow</b></dt> 
<dd>draw a shadow on the right and bottom edges of a window.</dd> 
<dt><b>writeBlanks</b></dt> 
<dd>write a string of blanks, using <b>writeChar</b>. The parameters are passed to <b>writeChar</b> as is. There is no corresponding <b>writeBlanksAttrib</b> function.</dd> 
<dt><b>writeChar</b></dt> 
<dd>writes out a <b>char *</b> string without adding attributes. The parameters are passed to <b>writeCharAttrib</b> as is.</dd> 
<dt><b>writeCharAttrib</b></dt> 
<dd>writes out a <b>char *</b> string with the given attributes added. The string is written to the given <i>window</i>, using its relative screen coordinates <i>ypos</i> and <i>xpos</i>.</dd>
<dd>Compare with <b>writeChtypeAttrib</b>, which writes a <b>chtype *</b> string.</dd> 
 
<dd>The function ORs the attribute <i>attr</i> with each item from the string. For instance, it may be <b>A_BOLD</b>. The <i>align</i> parameter controls whether it is written horizontally (<b>HORIZONTAL</b>) or vertically (<b>VERTICAL</b>).</dd> 
 
<dd>Finally, only a subset of the string is written. The function starts with the data from the <i>start</i> item of <i>string</i>, and ends before the <i>end</i> item. If <i>start</i> is greater than, or equal to <i>end</i>, no data is written.</dd></dl>
<dl> 
<dt><b>writeChtype</b></dt> 
<dd>writes out a <b>chtype *</b> string without adding attributes. The parameters are passed to <b>writeChtypeAttrib</b> as is.</dd> 
<dt><b>writeChtypeAttrib</b></dt> 
<dd>writes out a <i>chtype *</i> string with the given attributes added. The string is written to the given <i>window</i>, using its relative screen coordinates <i>ypos</i> and <i>xpos</i>. You would normally construct the string from a <i>char *</i> string using <b>char2Chtype</b> (3).</dd>
<dd>The function ORs the attribute <i>attr</i> with each item from the string. For instance, it may be <b>A_BOLD</b>. The <i>align</i> parameter controls whether it is written horizontally (<b>HORIZONTAL</b>) or vertically (<b>VERTICAL</b>).</dd> 
 
<dd>Finally, only a subset of the string is written. The function starts with the data from the <i>start</i> item of <i>string</i>, and ends before the <i>end</i> item. If <i>start</i> is greater than, or equal to <i>end</i>, no data is written.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_util/">cdk_util</a></b>(3)</p>
