---
title: "xmdatafieldxytopos(3)"
name: "xmdatafieldxytopos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldxytopos/"
description: "XmDataFieldXYToPos – A DataField function that accesses the character position nearest an x and y position \"XmDataFieldXYToPos\" \"DataField functions\" \"XmDataFieldXYToPos\""
---

<p><b>XmDataFieldXYToPos</b> – A DataField function that accesses the character position nearest an x and y position &quot;XmDataFieldXYToPos&quot; &quot;DataField functions&quot; &quot;XmDataFieldXYToPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
XmTextPosition XmDataFieldXYToPos(
Widget widget,
Position x,
Position y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldXYToPos</b> accesses the character position nearest to the specified <i>x</i> and <i>y</i> position, relative to the upper left corner of the DataField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the <i>x</i> position, relative to the upper left corner of the widget.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the <i>y</i> position, relative to the upper left corner of the widget.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the character position in the text nearest the <i>x</i> and <i>y</i> position specified. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>
