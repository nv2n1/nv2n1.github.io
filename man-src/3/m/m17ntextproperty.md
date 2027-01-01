---
title: "m17nTextProperty(3)"
name: "m17ntextproperty"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ntextproperty/"
description: "m17nTextProperty_-_Text_Prop – – Function to handle text properties."
---

<p>m17nTextProperty_-_Text_Prop – - Function to handle text properties.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef MPlist *(* MTextPropSerializeFunc) (void *val)
Type of serializer functions. typedef void *(* MTextPropDeserializeFunc) (MPlist *plist)
Type of deserializer functions.</code></pre><h3>Enumerations</h3><p>enum MTextPropertyControl { MTEXTPROP_FRONT_STICKY = 0x01, MTEXTPROP_REAR_STICKY = 0x02, MTEXTPROP_VOLATILE_WEAK = 0x04, MTEXTPROP_VOLATILE_STRONG = 0x08, MTEXTPROP_NO_MERGE = 0x10, MTEXTPROP_CONTROL_MAX = 0x1F } Flag bits to control text property.</p><h3>Functions</h3><pre><code>void * mtext_get_prop (MText *mt, int pos, MSymbol key)
Get the value of the topmost text property. int mtext_get_prop_values (MText *mt, int pos, MSymbol key, void **values, int num)
Get multiple values of a text property. int mtext_get_prop_keys (MText *mt, int pos, MSymbol **keys)
Get a list of text property keys at a position of an M-text. int mtext_put_prop (MText *mt, int from, int to, MSymbol key, void *val)
int mtext_put_prop_values (MText *mt, int from, int to, MSymbol key, void **values, int num)
Set multiple text properties with the same key. int mtext_push_prop (MText *mt, int from, int to, MSymbol key, void *val)
int mtext_pop_prop (MText *mt, int from, int to, MSymbol key)
int mtext_prop_range (MText *mt, MSymbol key, int pos, int *from, int *to, int deeper)
Find the range where the value of a text property is the same. MTextProperty * mtext_property (MSymbol key, void *val, int control_bits)
Create a text property. MText * mtext_property_mtext (MTextProperty *prop)
Return the M-text of a text property. MSymbol mtext_property_key (MTextProperty *prop)
Return the key of a text property. void * mtext_property_value (MTextProperty *prop)
Return the value of a text property. int mtext_property_start (MTextProperty *prop)
Return the start position of a text property. int mtext_property_end (MTextProperty *prop)
Return the end position of a text property. MTextProperty * mtext_get_property (MText *mt, int pos, MSymbol key)
Get the topmost text property. int mtext_get_properties (MText *mt, int pos, MSymbol key, MTextProperty **props, int num)
Get multiple text properties. int mtext_attach_property (MText *mt, int from, int to, MTextProperty *prop)
Attach a text property to an M-text. int mtext_detach_property (MTextProperty *prop)
Detach a text property from an M-text. int mtext_push_property (MText *mt, int from, int to, MTextProperty *prop)
Push a text property onto an M-text. MText * mtext_serialize (MText *mt, int from, int to, MPlist *property_list)
MText * mtext_deserialize (MText *mt)</code></pre><h3>Variables</h3><p>MSymbol Mtext_prop_serializer Symbol for specifying serializer functions. MSymbol Mtext_prop_deserializer Symbol for specifying deserializer functions.</p><h2>Detailed Description</h2>
<p>Function to handle text properties.</p>
<p>Each character in an M-text can have properties called <i>text</i> <i>properties</i>. Text properties store various kinds of information attached to parts of an M-text to provide application programs with a unified view of those information. As rich information can be stored in M-texts in the form of text properties, functions in application programs can be simple.</p>
<p>A text property consists of a <i>key</i> and <i>values</i>, where key is a symbol and values are anything that can be cast to (void *) <i>. Unlike other types of properties, a text property can have multiple values. 'The text property whose key is K' may be shortened to 'K property'.</i></p>
 <h2>Typedef Documentation</h2> <h3>typedef <b>MPlist</b>*(* MTextPropSerializeFunc) (void *val)</h3>
<p>Type of serializer functions. This is the type of serializer functions. If the key of a symbol property is <b>Mtext_prop_serializer</b>, the value must be of this type.</p>
<p><b>SEE ALSO</b></p>

<p><b>mtext_serialize()</b>, <b>Mtext_prop_serializer</b></p> <h3>typedef void*(* MTextPropDeserializeFunc) (<b>MPlist</b> *plist)</h3>
<p>Type of deserializer functions. This is the type of deserializer functions. If the key of a symbol property is <b>Mtext_prop_deserializer</b>, the value must be of this type.</p>
<p><b>SEE ALSO</b></p>

<p><b>mtext_deserialize()</b>, <b>Mtext_prop_deserializer</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>MTextPropertyControl</b></h3>
<p>Flag bits to control text property. The <b>mtext_property()</b> function accepts logical OR of these flag bits as an argument. They control the behaviour of the created text property as described in the documentation of each flag bit.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MTEXTPROP_FRONT_STICKY </i><b></b><i></i></dt> 
<dd>If this flag bit is on, an M-text inserted at the start position or at the middle of the text property inherits the text property.  </dd> 
<dt><b></b><i>MTEXTPROP_REAR_STICKY </i><b></b><i></i></dt> 
<dd>If this flag bit is on, an M-text inserted at the end position or at the middle of the text property inherits the text property.  </dd> 
<dt><b></b><i>MTEXTPROP_VOLATILE_WEAK </i><b></b><i></i></dt> 
<dd>If this flag bit is on, the text property is removed if a text in its region is modified.  </dd> 
<dt><b></b><i>MTEXTPROP_VOLATILE_STRONG </i><b></b><i></i></dt> 
<dd>If this flag bit is on, the text property is removed if a text or the other text property in its region is modified.  </dd> 
<dt><b></b><i>MTEXTPROP_NO_MERGE </i><b></b><i></i></dt> 
<dd>If this flag bit is on, the text property is not automatically merged with the others.  </dd> 
<dt><b></b><i>MTEXTPROP_CONTROL_MAX </i><b></b><i></i></dt> 

</dl> <h2>Variable Documentation</h2> <h3>MSymbol Mtext_prop_serializer</h3>
<p>Symbol for specifying serializer functions. To serialize a text property, the user must supply a serializer function for that text property. This is done by giving a symbol property whose key is <b>Mtext_prop_serializer</b> and value is a pointer to an appropriate serializer function.</p>
<p><b>SEE ALSO</b></p>

<p><b>mtext_serialize()</b>, <b>MTextPropSerializeFunc</b></p> <h3>MSymbol Mtext_prop_deserializer</h3>
<p>Symbol for specifying deserializer functions. To deserialize a text property, the user must supply a deserializer function for that text property. This is done by giving a symbol property whose key is <b>Mtext_prop_deserializer</b> and value is a pointer to an appropriate deserializer function.</p>
<p><b>SEE ALSO</b></p>

<p><b>mtext_deserialize()</b>, <b>MTextPropSerializeFunc</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
