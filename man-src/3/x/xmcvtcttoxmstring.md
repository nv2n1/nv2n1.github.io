---
title: "xmcvtcttoxmstring(3)"
name: "xmcvtcttoxmstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvtcttoxmstring/"
description: "XmCvtCTToXmString – A compound string function that converts compound text to a compound string \"XmCvtCTToXmString\" \"compound string functions\" \"XmCvtCTToXmString\""
---

<p><b>XmCvtCTToXmString</b> – A compound string function that converts compound text to a compound string &quot;XmCvtCTToXmString&quot; &quot;compound string functions&quot; &quot;XmCvtCTToXmString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmCvtCTToXmString(
char * text);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtCTToXmString</b> converts a (<b>char *</b>) string in compound text format to a compound string. The application must call <b>XtAppInitialize</b> before calling this function. Conversion of compound text to compound strings is implementation dependent.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a string in compound text format to be converted to a compound string.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a compound string derived from the compound text. The function allocates space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>. The compound text is assumed to be NULL-terminated; NULLs within the compound text are handled correctly. The handling of HORIZONTAL TABULATION (HT) control characters within the compound text is undefined. The compound text format is described in the X Consortium Standard <i>Compound Text Encoding</i>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcvtxmstringtoct/">XmCvtXmStringToCT</a></b>(3).</p>
