---
title: "VistaIODecodeAttrValue(3)"
name: "vistaiodecodeattrvalue"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiodecodeattrvalue/"
description: "VistaIODecodeAttrValue – decode an attribute value"
---

<p>VistaIODecodeAttrValue – decode an attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOBoolean VistaIODecodeAttrValue (str, dict, repn, value)
VistaIOStringConst str;
VistaIODictEntry *dict;
VistaIORepnKind repn;
VistaIOPointer value;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>Specifies the attribute value to be decoded.</dd> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in recognizing the value supplied as a keyword, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation in which the value is to be returned. It must be one of <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, <b>VistaIOSByteRepn</b>, <b>VistaIOShortRepn</b>, <b>VistaIOLongRepn</b>, <b>VistaIOFloatRepn</b>, <b>VistaIODoubleRepn</b>, <b>VistaIOBooleanRepn</b>, or <b>VistaIOStringRepn</b>.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies a location at which the value is be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIODecodeAttrValue</b> decodes the string <i>str</i>, returning its value in the form specified by <i>repn</i>.</p>
<p>If a dictionary, <i>dict</i>, has been provided, the routine determines whether <i>str</i> is a keyword defined in the dictionary. If so, it uses the value associated with that keyword rather than the attribute's original value. (See the <b>VistaIOdictionary</b>(3) manual page.)</p>
<p>The value obtained directly from <i>str</i>, or indirectly via the dictionary, is converted to the representation <i>repn</i> and then stored at the location pointed to by <i>value</i>.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIODecodeAttrValue</b> returns <small><b>TRUE</b></small> if successful and <small><b>FALSE</b></small> otherwise. It will fail if <i>repn</i> is invalid, or if the <i>str</i> cannot be interpreted as a value of the type indicated by <i>repn</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOEncodeAttrValue</b>(3), <b>VistaIOGetAttr</b>(3), <b>VistaIOattribute</b>(3),</p>
 <h2>NOTES</h2>
<p>The <i>value</i> argument must point to sufficient storage to contain a value of the representation requested. Neither <b>VistaIODecodeAttrValue</b> nor the C compiler can automatically check that this is so.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Can't decode to <i>repn</i>.''</dt> 
<dd>The <i>repn</i> argument is not one of <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, ..., <b>VistaIOBooleanRepn</b>, or <b>VistaIOStringRepn</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
