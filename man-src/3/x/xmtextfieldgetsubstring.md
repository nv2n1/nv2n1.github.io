---
title: "xmtextfieldgetsubstring(3)"
name: "xmtextfieldgetsubstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetsubstring/"
description: "XmTextFieldGetSubstring – A TextField function that retrieves a copy of a portion of the internal text buffer \"XmTextFieldGetSubstring\" \"TextField functions\" \"XmTextFieldGetSubstring\""
---

<p><b>XmTextFieldGetSubstring</b> – A TextField function that retrieves a copy of a portion of the internal text buffer &quot;XmTextFieldGetSubstring&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetSubstring&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
int XmTextFieldGetSubstring(
Widget widget,
XmTextPosition start,
int num_chars,
int buffer_size,
char *buffer);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetSubstring</b> retrieves a copy of a portion of the internal text buffer of a TextField widget. The function copies a specified number of characters from a given start position in the internal text buffer into a buffer provided by the application. A NULL terminator is placed at the end of the copied data.</p>
<p>The size of the required buffer depends on the maximum number of bytes per character (<b>MB_CUR_MAX</b>) for the current locale. <b>MB_CUR_MAX</b> is a macro defined in <b>stdlib.h</b>. The buffer should be large enough to contain the substring to be copied and a NULL terminator. Use the following equation to calculate the size of buffer the application should provide:</p>

<pre><i>buffer_size</i> = (<i>num_chars</i>* MB_CUR_MAX) + 1
<b></b>(<b>void</b>)</pre>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID.</dd> 
<dt><i>start</i></dt> 
<dd>Specifies the beginning character position from which the data will be retrieved. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>num_chars</i></dt> 
<dd>Specifies the number of characters to be copied into the provided buffer.</dd> 
<dt><i>buffer_size</i></dt> 
<dd>Specifies the size of the supplied buffer in bytes. This size should account for a NULL terminator.</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the character buffer into which the internal text buffer will be copied.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<dl> 
<dt><b>XmCOPY_SUCCEEDED</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmCOPY_FAILED</b></dt> 
<dd>The function failed because it was unable to copy the specified number of characters into the buffer provided. The buffer size may be insufficient. The contents of <i>buffer</i> are undefined.</dd> 
<dt><b>XmCOPY_TRUNCATED</b></dt> 
<dd>The requested number of characters extended beyond the internal buffer. The function copied characters between <i>start</i> and the end of the widget's buffer and terminated the string with a NULL terminator; fewer than <i>num_chars</i> characters were copied.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldgetsubstringwcs/">XmTextFieldGetSubstringWcs</a></b>(3).</p>
