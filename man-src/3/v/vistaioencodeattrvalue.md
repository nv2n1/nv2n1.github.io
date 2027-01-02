---
title: "VistaIOEncodeAttrValue(3)"
name: "vistaioencodeattrvalue"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioencodeattrvalue/"
description: "VistaIOEncodeAttrValue – encode an attribute value"
---

<p>VistaIOEncodeAttrValue – encode an attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOStringConst VistaIOEncodeAttrValue (dict, repn, value)
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
</code></pre><p>where type, according to repn, is VistaIOBit, VistaIOUByte, VistaIOSByte, VistaIOShort, VistaIOLong, VistaIOFloat, VistaIODouble, VistaIOBoolean, or VistaIOString.</p><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in translating the value supplied to a keyword that should be returned as the encoded value, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation of the value to be encoded.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the value to be encoded.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOEncodeAttrValue</b> takes a value and an optional dictionary, and encodes the value as a character string suitable for storage in an attribute list or output to a data file.</p>
<p>With the <i>dict</i> argument you can provide a dictionary for mapping <i>value</i> to a keyword that will be returned as the encoded value (see <b>VistaIOdictionary</b>(3)). For example, if you pass a value of 1 and a dictionary that associates the value 1 with the keyword <b>ubyte</b> (as the dictionary<b>VistaIORepnDict</b> does), then the string <b>ubyte</b> will be returned. Dictionaries may be used to map both numeric values and strings to keywords. If you supply a dictionary but <i>value</i> is not mentioned in that dictionary, then <i>value</i> itself will be encoded as a string and returned.</p> <h2>RETURN VALUES</h2>
<p>If successful, <b>VistaIOEncodeAttrValue</b> returns a string that is valid until the next <b>VistaIOEncodeAttrValue</b>, <b>VistaIOSetAttr</b>, or <b>VistaIOSetAttrValue</b> call. If, on the other hand, it fails because <i>repn</i> is not one of the representations supported, it returns <small><b>NULL</b></small></p> <h2>SEE ALSO</h2>
<p><b>VistaIODecodeAttrValue</b>(3), <b>VistaIOSetAttr</b>(3), <b>VistaIOattribute</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Can't encode from <i>repn</i>.''</dt> 
<dd>The <i>repn</i> argument is not one of <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, ..., <b>VistaIOBooleanRepn</b>, or <b>VistaIOStringRepn</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
