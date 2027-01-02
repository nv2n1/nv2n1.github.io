---
title: "VistaIOExtractAttr(3)"
name: "vistaioextractattr"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioextractattr/"
description: "VistaIOExtractAttr – fetch and delete an attribute"
---

<p>VistaIOExtractAttr – fetch and delete an attribute</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOBoolean VistaIOExtractAttr (list, name, dict, repn, value, required)
VistaIOAttrList list;
VistaIOStringConst name;
VistaIODictEntry *dict;
VistaIORepnKind repn;
VistaIOPointer value;
VistaIOBoolean required;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>list</i></dt> 
<dd>Specifies the list of attributes to be searched by name for the desired attribute.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the desired attribute.</dd> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in recognizing a keyword stored as the attribute's value, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation in which the attribute value is to be returned.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies a location at which the attribute value is be returned.</dd> 
<dt><i>required</i></dt> 
<dd>Is <small><b>TRUE</b></small> if failure to find the attribute should be considered an error.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOExtractAttr</b> locates the first attribute named <i>name</i> in <i>list</i>, removing it if found and returning its value.</p>
<p>If a dictionary, <i>dict</i>, has been provided and the attribute's value is stored as a character string, the routine determines whether the string is a keyword defined in the dictionary. If so, it uses the value associated with that keyword rather than the attribute's original value. (See the <b>VistaIOdictionary</b>(3) manual page.)</p>
<p>The value obtained directly from the attribute, or indirectly via the dictionary, is converted to the representation <i>repn</i> and then stored at the location pointed to by <i>value</i>. The <i>repn</i> argument may have any <b>VistaIORepnKind</b> value or any of the values returned by <b>VistaIORegisterType</b>(3). However, an attribute value that is a string can only be returned as a string or a number, and other attribute values can only be returned in the representation with which they are stored. (The <b>VistaIOGetAttrRepn</b>(3) macro can be used to determine an attribute value's representation.)</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOExtractAttr</b> returns <small><b>FALSE</b></small> if <i>required</i> is <small><b>TRUE</b></small> and no attribute named <i>name</i> is found. If also returns <small><b>FALSE</b></small> if an attribute is found but its value cannot be converted to the desired representation. Otherwise, <b>VistaIOExtractAttr</b> returns <small><b>TRUE</b></small> while perhaps modifying the list <i>list</i> and storing a value at <i>value</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOGetAttr</b>(3), <b>VistaIOGetAttrValue</b>(3), <b>VistaIOLookupAttr</b>(3), <b>VistaIODeleteAttr</b>(3), <b>VistaIOInsertAttr</b>(3), <br/> <b>VistaIOattribute</b>(3), <b>VistaIOdictionary</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOExtractAttr</b> is meant for use with attribute lists representing sets, in which each attribute name occurs at most once. If <i>list</i> contains multiple attributes named <i>name</i>, only the first is located.</p>
<p>The <i>value</i> argument must point to sufficient storage to contain a value of the representation requested. Neither the routine nor the C compiler can automatically check that this is so.</p>
<p>If a string value is returned, it will be in newly-allocated storage. Release the storage with <b>VistaIOFree</b>(3) when done with the string.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``<i>name</i> attribute missing.''</dt> 
<dd>No attribute named <i>name</i> could be found, and <i>required</i> is <small><b>TRUE</b></small></dd> 
<dt>``<i>name</i> attribute has bad value.''</dt> 
<dd>The attribute was found, but its value cannot be converted to the desired representation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
