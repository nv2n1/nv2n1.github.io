---
title: "VistaIOInsertAttr(3)"
name: "vistaioinsertattr"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioinsertattr/"
description: "VistaIOInsertAttr, VistaIOAppendAttr, VistaIOPrependAttr – add an attribute to a list"
---

<p>VistaIOInsertAttr, VistaIOAppendAttr, VistaIOPrependAttr – add an attribute to a list</p> <h2>SYNOPSIS</h2>
<pre><code>void VistaIOInsertAttr (posn, after, name, dict, repn, value)
VistaIOAttrListPosn *posn;
VistaIOBoolean after;
VistaIOStringConst name;
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
void VistaIOAppendAttr (list, name, dict, repn, value)
VistaIOAttrList list;
VistaIOStringConst name;
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
void VistaIOPrependAttr (list, name, dict, repn, value)
VistaIOAttrList list;
VistaIOStringConst name;
VistaIODictEntry *dict;
VistaIORepnKind repn;
type value;
</code></pre><p>where type is VistaIOBit, VistaIOUByte, VistaIOSByte, VistaIOShort, VistaIOLong, VistaIOFloat, VistaIODouble, VistaIOAttrList, VistaIOBoolean, VistaIOBundle, VistaIOList, VistaIOPointer, VistaIOString, VistaIOEdges, VistaIOImage, etc.</p><h2>ARGUMENTS</h2>
<dl> 
<dt><i>posn</i></dt> 
<dd>Specifies the attribute list position at which a new attribute is to be inserted.</dd> 
<dt><i>after</i></dt> 
<dd>Specifies whether a new attribute is to be inserted before <i>posn</i> (<small><b>FALSE</b></small>) or after <i>posn</i> (<small><b>TRUE</b></small>).</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the attribute list to which a new attribute is to be appended or prepended.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies a name for the new attribute.</dd> 
<dt><i>dict</i></dt> 
<dd>May specify a dictionary to be used in translating the value supplied to a keyword that should be stored as the attribute's value, or it may be <small><b>NULL</b></small></dd> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation of the new attribute value.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the new attribute value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These routines provide three ways of adding a new attribute to an attribute list:</p> <ul> <li><b>VistaIOInsertAttr</b> inserts the new attribute immediately before or after the existing attribute specified by <i>posn</i>.</li> <li><b>VistaIOAppendAttr</b> places the new attribute at the end of <i>list</i>.</li> <li><b>VistaIOPrependAttr</b> places the new attribute at the beginning of <i>list</i>.</li>
</ul> <p>With the <i>dict</i> argument you can provide a dictionary for mapping <i>value</i> to a keyword that will be stored as the attribute's value (see <b>VistaIOdictionary</b>(3)). For example, if you pass an attribute value of 1 and a dictionary that associates the value 1 with the keyword <b>ubyte</b> (as the dictionary<b>VistaIORepnDict</b> does), then the string <b>ubyte</b> will be stored as the attribute's value. Dictionaries may be used to map both numeric values and strings to keywords. If you supply a dictionary but <i>value</i> is not mentioned in that dictionary, then <i>value</i> itself will be stored with the attribute.</p>
<p>If <i>value</i> is a number or a character string, the routine makes its own copy of the value as a character string for storing in the attribute. If, on the other hand, <i>value</i> is an attribute list, pointer, image, edge set, etc., then the routine stores a pointer in the attribute but it does not make a copy of the object pointed to.</p> <h2>RETURN VALUES</h2>
<p>As a side effect, these routines modify the attribute list referred to by <i>list</i> or <i>posn</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOSetAttr</b>(3), <b>VistaIOSetAttrValue</b>(3), <br/> <b>VistaIOattribute</b>(3), <b>VistaIOdictionary</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
