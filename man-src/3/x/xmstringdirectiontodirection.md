---
title: "xmstringdirectiontodirection(3)"
name: "xmstringdirectiontodirection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringdirectiontodirection/"
description: "XmStringDirectionToDirection – A function that converts from XmStringDirection to XmDirection \"XmStringDirectionToDirection\""
---

<p><b>XmStringDirectionToDirection</b> – A function that converts from XmStringDirection to XmDirection &quot;XmStringDirectionToDirection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmDirection XmStringDirectionToDirection(
XmStringDirection direction);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringDirectionToDirection</b> converts the specified <b>XmStringDirection</b> direction value to its equivalent <b>XmDirection</b> value. This function provides backward compatibility with the <b>XmStringDirection</b> data type.</p>
<dl> 
<dt><i>direction</i></dt> 
<dd>Specifies the <b>XmStringDirection</b> value to be converted.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the following <b>XmDirection</b> values:</p>
<dl> 
<dt><b>XmLEFT_TO_RIGHT</b></dt> 
<dd>If the <i>direction</i> argument is <b>XmSTRING_DIRECTION_L_TO_R</b>.</dd> 
<dt><b>XmRIGHT_TO_LEFT</b></dt> 
<dd>If the <i>direction</i> argument is <b>XmSTRING_DIRECTION_R_TO_L</b>.</dd> 
<dt><b>XmDEFAULT_DIRECTION</b></dt> 
<dd>If the <i>direction</i> argument was not either of the above.</dd>
</dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3) and <b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3).</p>
