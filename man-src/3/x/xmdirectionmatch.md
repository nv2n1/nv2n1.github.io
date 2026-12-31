---
title: "xmdirectionmatch(3)"
name: "xmdirectionmatch"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdirectionmatch/"
description: "XmDirectionMatch – A function that checks for a specified direction component \"XmDirectionMatch\""
---

<p><b>XmDirectionMatch</b> – A function that checks for a specified direction component &quot;XmDirectionMatch&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmDirectionMatch (d1, d2)
        XmDirection     d1;
        XmDirection     d2;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDirectionMatch</b> compares two <b>XmDirection</b> values. The function returns a Boolean value depending on whether or not the two input values &quot;match.&quot; The simplest match is when <i>d1</i> and <i>d2</i> are identical. However, other matches are possible. <b>XmDirectionMatch</b> attempts to compare specified bits only; nonspecified bits automatically match.</p>
<p>For example, suppose that <i>d1</i> equals <b>XmTOP_TO_BOTTOM_RIGHT_TO_LEFT</b>. In this case, the function will return True if <i>d2</i> equals either <b>XmRIGHT_TO_LEFT</b> or <b>XmTOP_TO_BOTTOM</b>. However, the function will return False if <i>d2</i> equals <b>XmTOP_TO_BOTTOM_LEFT_TO_RIGHT</b>, <b>XmBOTTOM_TO_TOP_RIGHT_TO_LEFT</b>, or <b>XmBOTTOM_TO_TOP_LEFT_TO_RIGHT</b>.</p>
<p>Note that direction can be thought of as having three components, a horizontal component, a vertical component, and the precedence among them. This means that in addition to the previously mentioned directions, the function will still return False if <i>d1</i> equals <b>XmTOP_TO_BOTTOM_RIGHT_TO_LEFT</b> and <i>d2</i> equals <b>XmRIGHT_TO_LEFT_TOP_TO_BOTTOM</b>.</p>
<dl> 
<dt><i>d1</i></dt> 
<dd>Specifies an <b>XmDirection</b> value.</dd> 
<dt><i>d2</i></dt> 
<dd>Specifies an <b>XmDirection</b> value.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns True if <i>d1</i> &quot;matches&quot; <i>d2</i>; otherwise, returns False.</p> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectionmatchpartial/">XmDirectionMatchPartial</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectiontostringdirection/">XmDirectionToStringDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringdirectiontodirection/">XmStringDirectionToDirection</a></b>(3).</p>
