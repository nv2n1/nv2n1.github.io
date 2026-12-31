---
title: "xmstringdirectioncreate(3)"
name: "xmstringdirectioncreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringdirectioncreate/"
description: "XmStringDirectionCreate – A compound string function that creates a compound string \"XmStringDirectionCreate\" \"compound string functions\" \"XmStringDirectionCreate\""
---

<p><b>XmStringDirectionCreate</b> – A compound string function that creates a compound string &quot;XmStringDirectionCreate&quot; &quot;compound string functions&quot; &quot;XmStringDirectionCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringDirectionCreate(
XmStringDirection direction);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringDirectionCreate</b> creates a compound string with a single component, a direction with the given value. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p>
<dl> 
<dt><i>direction</i></dt> 
<dd>Specifies the value of the direction component. The possible values are:</dd>
</dl> <dl> 
<dt><b>XmSTRING_DIRECTION_L_TO_R</b></dt> 
<dd>Specifies left to right display.</dd> 
<dt><b>XmSTRING_DIRECTION_R_TO_L</b></dt> 
<dd>Specifies right to left display.</dd> 
<dt><b>XmSTRING_DIRECTION_DEFAULT</b></dt> 
<dd>Specifies that the display direction will be set by the widget in which the compound string is to be displayed.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
