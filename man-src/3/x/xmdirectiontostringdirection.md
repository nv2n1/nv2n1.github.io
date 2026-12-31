---
title: "xmdirectiontostringdirection(3)"
name: "xmdirectiontostringdirection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdirectiontostringdirection/"
description: "XmDirectionToStringDirection – A function that converts an XmDirection value to an XmStringDirection value \"XmDirectionToStringDirection\""
---

<p><b>XmDirectionToStringDirection</b> – A function that converts an XmDirection value to an XmStringDirection value &quot;XmDirectionToStringDirection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringDirection XmDirectionToStringDirection (dir)
        XmDirection     dir;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDirectionToStringDirection</b> converts the specified <b>XmDirection</b> direction value to its equivalent <b>XmStringDirection</b> value. Basically, if the <b>XmDirection</b> value has a horizontal direction specification, that horizontal element is used; otherwise, the <b>XmStringDirection</b> value is interpreted as <b>XmSTRING_DIRECTION_L_TO_R</b>. This function provides backward compatibility with the <b>XmStringDirection</b> data type.</p>
<p>Note that the Motif toolkit also contains an <b>XmStringDirectionToDirection</b> routine to convert an <b>XmStringDirection</b> value to its <b>XmDirection</b> equivalent.</p>
<dl> 
<dt><i>dir</i></dt> 
<dd>Specifies the <b>XmDirection</b> value to be converted.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the following <b>XmStringDirection</b> values:</p>
<dl> 
<dt><b>XmSTRING_DIRECTION_R_TO_L</b></dt> 
<dd>If the <i>dir</i> argument has a right to left horizontal direction value in it, for example <b>XmRIGHT_TO_LEFT_TOP_TO_BOTTOM</b>.</dd> 
<dt><b>XmSTRING_DIRECTION_L_TO_R</b></dt> 
<dd>If the <i>dir</i> argument has a left to right horizontal direction in it, for example <b>XmLEFT_TO_RIGHT_TOP_TO_BOTTOM</b>, or if the horizontal direction value in the <i>dir</i> argument is ambiguous, such as in the <b>XmTOP_TO_BOTTOM</b> value.</dd> 
<dt><b>XmSTRING_DIRECTION_DEFAULT</b></dt> 
<dd>If there was no horizontal direction specified.</dd>
</dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectionmatch/">XmDirectionMatch</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectionmatchpartial/">XmDirectionMatchPartial</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectiontostringdirection/">XmDirectionToStringDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringdirectiontodirection/">XmStringDirectionToDirection</a></b>(3),</p>
