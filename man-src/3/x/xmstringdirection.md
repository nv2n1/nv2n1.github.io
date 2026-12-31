---
title: "xmstringdirection(3)"
name: "xmstringdirection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringdirection/"
description: "XmStringDirection – Data type for the direction of display in a string \"XmStringDirection\" \"data types\" \"XmStringDirection\""
---

<p><b>XmStringDirection</b> – Data type for the direction of display in a string &quot;XmStringDirection&quot; &quot;data types&quot; &quot;XmStringDirection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringDirection</b> is the data type for specifying the direction in which the system displays characters of a string, or characters of a segment of a compound string. This is an enumeration with three possible values:</p>
<dl> 
<dt><b>XmSTRING_DIRECTION_L_TO_R</b></dt> 
<dd>Specifies left to right display</dd> 
<dt><b>XmSTRING_DIRECTION_R_TO_L</b></dt> 
<dd>Specifies right to left display</dd> 
<dt><b>XmSTRING_DIRECTION_DEFAULT</b></dt> 
<dd>Specifies that the display direction will be set by the widget in which the compound string is to be displayed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
