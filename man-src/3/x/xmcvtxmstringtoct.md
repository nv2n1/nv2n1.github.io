---
title: "xmcvtxmstringtoct(3)"
name: "xmcvtxmstringtoct"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvtxmstringtoct/"
description: "XmCvtXmStringToCT – A compound string function that converts a compound string to compound text \"XmCvtXmStringToCT\" \"compound string functions\" \"XmCvtXmStringToCT\""
---

<p><b>XmCvtXmStringToCT</b> – A compound string function that converts a compound string to compound text &quot;XmCvtXmStringToCT&quot; &quot;compound string functions&quot; &quot;XmCvtXmStringToCT&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
char * XmCvtXmStringToCT(
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtXmStringToCT</b> converts a compound string to a (<b>char *</b>) string in compound text format. The application must call <b>XtAppInitialize</b> before calling this function. The converter uses the font list tag associated with a given compound string segment to select a compound text format for that segment. A registry defines a mapping between font list tags and compound text encoding formats. The converter uses the following algorithm for each compound string segment:</p>
<dl> 
<dt> 1.</dt> 
<dd>If the compound string segment tag is mapped to <b>XmFONTLIST_DEFAULT_TAG</b> in the registry, the converter passes the text of the compound string segment to <b>XmbTextListToTextProperty</b> with an encoding style of <b>XCompoundTextStyle</b> and uses the resulting compound text for that segment.</dd> 
<dt> 2.</dt> 
<dd>If the compound string segment tag is mapped to an MIT registered charset in the registry, the converter creates the compound text for that segment using the charset (from the registry) and the text of the compound string segment as defined in the X Consortium Standard <i>Compound Text Encoding</i>.</dd> 
<dt> 3.</dt> 
<dd>If the compound string segment tag is mapped to a charset in the registry that is neither <b>XmFONTLIST_DEFAULT_TAG</b> nor an MIT registered charset, the converter creates the compound text for that segment using the charset (from the registry) and the text of the compound string segment as an &quot;extended segment&quot; with a variable number of octets per character.</dd> 
<dt> 4.</dt> 
<dd>If the compound string segment tag is not mapped in the registry, the result is implementation dependent.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies a compound string to be converted to compound text.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a (<b>char *</b>) string in compound text format. This format is described in the X Consortium Standard <i>Compound Text</i> <i>Encoding</i>. The function allocates space to hold the returned string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcvtcttoxmstring/">XmCvtCTToXmString</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmmapsegmentencoding/">XmMapSegmentEncoding</a></b>(3), <b><a href="/docs/linux/man/3-xmregistersegmentencoding/">XmRegisterSegmentEncoding</a></b>(3), and <b>XmString</b>.</p>
