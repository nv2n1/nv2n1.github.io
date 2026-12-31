---
title: "xmdirectionmatchpartial(3)"
name: "xmdirectionmatchpartial"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdirectionmatchpartial/"
description: "XmDirectionMatchPartial – A function that checks for a specified direction component \"XmDirectionMatchPartial\""
---

<p><b>XmDirectionMatchPartial</b> – A function that checks for a specified direction component &quot;XmDirectionMatchPartial&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmDirectionMatchPartial (d1, d2, dmask)
        XmDirection     d1;
        XmDirection     d2;
        XmDirection     dmask;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDirectionMatchPartial</b> compares <i>d1</i> and <i>d2</i> along the direction component specified by <i>dmask</i>. For example, if <i>dmask</i> equals <b>XmVERTICAL_MASK</b>, then the function will compare only the vertical components of <i>d1</i> and <i>d2</i>.</p>
<dl> 
<dt><i>d1</i></dt> 
<dd>Specifies an <b>XmDirection</b> value to check.</dd> 
<dt><i>d2</i></dt> 
<dd>Specifies an <b>XmDirection</b> value to check.</dd> 
<dt><i>dmask</i></dt> 
<dd>Specifies the direction component along which <i>d1</i> and <i>d2</i> are to be checked. Appropriate values for <i>dmask</i> are <b>XmHORIZONTAL_MASK</b>, <b>XmVERTICAL_MASK</b>, and <b>XmPRECEDENCE_MASK</b>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns True if the <i>d1</i> and <i>d2</i> match in the component specified by <i>dmask</i>; otherwise, returns False.</p> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectionmatch/">XmDirectionMatch</a></b>(3), <b><a href="/docs/linux/man/3-xmdirectiontostringdirection/">XmDirectionToStringDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstringdirection/">XmStringDirection</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringdirectiontodirection/">XmStringDirectionToDirection</a></b>(3).</p>
