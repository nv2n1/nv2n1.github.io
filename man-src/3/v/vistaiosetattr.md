---
title: "VistaIOSetAttr(3)"
name: "vistaiosetattr"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiosetattr/"
description: "VistaIOSetAttr – set an attribute's value"
---

<p>VistaIOSetAttr – set an attribute's value</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOSetAttr (list, name, dict, repn, value)
VistaIOAttrList list;
VistaIOStringConst type;
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
void VistaIOSetAttrValue (posn, dict, repn, value)
VistaIOAttrListPosn posn;
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
</code></pre><p>where type, according to repn, is VistaIOBit, VistaIOUByte, VistaIOSByte, VistaIOShort, VistaIOLong, VistaIOFloat, VistaIODouble, VistaIOAttrList, VistaIOBoolean, VistaIOBundle, VistaIOList, VistaIOPointer, VistaIOString, VistaIOEdges, VistaIOImage, etc.</p><h2>ARGUMENTS</h2>
<dl> 
<dt><i>list</i></dt> 
<dd>Specifies and returns the attribute list in which an attribute is to be set.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies by name of the attribute to be set.</dd> 
<dt><i>posn</i></dt> 
<dd>Specifies by position the attribute to be set.</dd> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in translating the value supplied to a keyword that should be stored as the attribute's value, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation of the new attribute value.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the new attribute value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These routines both set an attribute's value, but they differ in how the attribute is identified:</p> <ul> <li><b>VistaIOSetAttr</b> sets the value of an attribute named <i>name</i> in the attribute list <i>list</i>. If <i>list</i> does not already contain an attribute named <i>name</i> then a new attribute with that name is appended to it. Otherwise, only the first attribute named <i>name</i> is located and changed.</li> <li><b>VistaIOSetAttrValue</b> sets the value of the attribute whose position within an attribute list is <i>posn</i>.</li>
</ul> <p>With the <i>dict</i> argument you can provide a dictionary for mapping <i>value</i> to a keyword that will be stored as the attribute's value (see <b>VistaIOdictionary</b>(3)). For example, if you pass an attribute value of 1 and a dictionary that associates the value 1 with the keyword <b>ubyte</b> (as the dictionary<b>VistaIORepnDict</b> does), then the string <b>ubyte</b> will be stored as the attribute's value. Dictionaries may be used to map both numeric values and strings to keywords. If you supply a dictionary but <i>value</i> is not mentioned in that dictionary, then <i>value</i> itself will be stored with the attribute.</p>
<p>If <i>value</i> is a number or character string, the routine makes its own copy of the value as a character string for storing in the attribute. If, on the other hand, <i>value</i> is an attribute list, pointer, image, edge set, etc., then the routine stores a pointer in the attribute but it does not make a copy of the object pointed to.</p> <h2>RETURN VALUES</h2>
<p>As a side effect, these routines modify the attribute list referred to by <i>list</i> or <i>posn</i>.</p> <h2>EXAMPLES</h2>
<p>The following code fragment sets an image's name:</p>
 <pre><b>VistaIOImage image;</b></pre>
<pre><b>VistaIOSetAttr (VistaIOImageAttrList (image), VistaIONameAttr, NULL,</b></pre> <pre>VistaIOStringRepn, &quot;Mona Lisa&quot;);</pre>  <h2>SEE ALSO</h2>
<p><b>VistaIOGetAttr</b>(3), <b>VistaIOGetAttrValue</b>(3), <br/> <b>VistaIOattribute</b>(3), <b>VistaIOdictionary</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
