---
title: "VistaIOGetAttr(3)"
name: "vistaiogetattr"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiogetattr/"
description: "VistaIOGetAttr, VistaIOGetAttrValue – fetch an attribute's value"
---

<p>VistaIOGetAttr, VistaIOGetAttrValue – fetch an attribute's value</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOGetAttrResult VistaIOGetAttr (list, name, dict, repn, value)
VistaIOAttrList list;
VistaIOStringConst name;
VistaIODictEntry *dict;
VistaIORepnKind repn;
VistaIOPointer value;
typedef enum { VistaIOAttrFound, VistaIOAttrMissing, VistaIOAttrBadValue } VistaIOGetAttrResult;
VistaIOBoolean VistaIOGetAttrValue (posn, dict, repn, value)
VistaIOAttrListPosn *posn;
VistaIODictEntry *dict;
VistaIORepnKind repn;
VistaIOPointer value;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>list</i></dt> 
<dd>Specifies the list of attributes to be searched by name for the desired attribute.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the desired attribute.</dd> 
<dt><i>posn</i></dt> 
<dd>Specifies the position of the desired attribute within its attribute list.</dd> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in recognizing a keyword stored as the attribute's value, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation in which the attribute value is to be returned.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies a location at which the attribute value is be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These routines both return an attribute's value, but they differ in how the attribute is identified:</p> <ul> <li><b>VistaIOGetAttr</b> fetches the value of the first attribute with the name <i>name</i> in the list <i>list</i>.</li> <li><b>VistaIOGetAttrValue</b> fetches the value of the attribute whose position within an attribute list is <i>posn</i>.</li>
</ul> <p>If a dictionary, <i>dict</i>, has been provided and the attribute's value is stored as a character string, the routine determines whether the string is a keyword defined in the dictionary. If so, it uses the value associated with that keyword rather than the attribute's original value. (See the <b>VistaIOdictionary</b>(3) manual page.)</p>
<p>The value obtained directly from the attribute, or indirectly via the dictionary, is converted to the representation <i>repn</i> and then stored at the location pointed to by <i>value</i>. The <i>repn</i> argument may have any <b>VistaIORepnKind</b> value (any of the values returned by <b>VistaIORegisterType</b>(3). However, an attribute value that is a string can only be returned as a string or a number, and other attribute values can only be returned in the representation with which they are stored. (The <b>VistaIOGetAttrRepn</b>(3) macro can be used to determine an attribute value's representation.)</p>
<p>If <i>repn</i> calls for a number to be returned, the caller receives a copy of the value stored with the attribute. If, on the other hand, it calls for a string, attribute list, pointer, image, edge set, etc. to be returned, the caller receives a pointer to the same value as that stored with the attribute.</p> <h2>RETURN VALUES</h2>
<p>If the specified attribute is not found, <b>VistaIOGetAttr</b> returns <b>VistaIOAttrMissing</b>. If it is found but its value cannot be converted to the desired representation, <b>VistaIOGetAttr</b> returns <b>VistaIOAttrBadValue</b>. Otherwise, <b>VistaIOGetAttr</b> is successful and it returns <b>VistaIOAttrFound</b>, having stored the attribute's value at *<i>value</i>.</p>
<p><b>VistaIOGetAttrValue</b> returns <small><b>TRUE</b></small> if it is successfully returning the attribute's value at *<i>value</i>, and <small><b>FALSE</b></small> if the value cannot be converted to the desired representation.</p> <h2>EXAMPLES</h2>
<p>The following code fragment prints the name of an image:</p>
 <pre><b>VistaIOImage image;</b>
<b>VistaIOStringConst name;</b></pre>
<pre><b>if (VistaIOGetAttr (VistaIOImageAttrList (image), VistaIONameAttr, NULL, </b></pre> <pre>VistaIOStringRepn, (VistaIOPointer) &amp; name) == VistaIOAttrFound)
printf (&quot;Name: %s\n&quot;, name);</pre>  <h2>SEE ALSO</h2>
<p><b>VistaIOExtractAttr</b>(3), <b>VistaIOSetAttr</b>(3), <b>VistaIOSetAttrValue</b>(3), <br/> <b>VistaIOattribute</b>(3), <b>VistaIOdictionary</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOGetAttr</b> is meant for use with attribute lists representing sets, in which each attribute name occurs at most once. If <i>list</i> contains multiple attributes named <i>name</i>, only the first is located and returned.</p>
<p>The <i>value</i> argument must point to sufficient storage to contain a value of the representation requested. Neither the routine nor the C compiler can automatically check that this is so.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
