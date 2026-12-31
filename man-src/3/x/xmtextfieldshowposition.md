---
title: "xmtextfieldshowposition(3)"
name: "xmtextfieldshowposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldshowposition/"
description: "XmTextFieldShowPosition – A TextField function that forces text at a given position to be displayed \"XmTextFieldShowPosition\" \"TextField functions\" \"XmTextFieldShowPosition\""
---

<p><b>XmTextFieldShowPosition</b> – A TextField function that forces text at a given position to be displayed &quot;XmTextFieldShowPosition&quot; &quot;TextField functions&quot; &quot;XmTextFieldShowPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldShowPosition(
Widget widget,
XmTextPosition position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldShowPosition</b> forces text at the specified position to be displayed. The cursor position is not updated nor is the cursor shown at this position.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the character position to be displayed. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero). See <b><a href="/docs/linux/man/3-xmtextposition/">XmTextPosition</a></b>(3) for details on the <b>XmTextPosition</b> data type.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextposition/">XmTextPosition</a></b>(3).</p>
