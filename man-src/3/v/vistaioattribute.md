---
title: "VistaIOattribute(3)"
name: "vistaioattribute"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioattribute/"
description: "VistaIOattribute – representation of a list of name/value pairs"
---

<p>VistaIOattribute – representation of a list of name/value pairs</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOAttrList list;
VistaIOAttrListPosn posn;</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>An attribute associates a value with a name. Generally, various properties of an object such as an image are described by attributes, each naming one property and specifying that property's associated value. Attributes are collected into lists, and Vista library routines are available for accessing and manipulating these lists. A list is referred to by a pointer of type <b>VistaIOAttrList</b>.</p>
<p>The attribute list representation is closely related to the Vista data file format. Among other things, attribute lists can represent in memory the contents of Vista data files.</p>
<p>An attribute's name is an alphanumeric string — specifically, a sequence of characters matching the regular expression [a-zA-Z0-9_.+-]+. (Regular expressions are described in <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).) Attribute names are represented in memory as null-terminated character strings. They may be 50 character in length.</p>
<p>An attribute's value may be a character string, a (nested) attribute list, or a pointer to data of a specified type.</p> <dl> 
<dt>•</dt> 
<dd>If it's a character string, the string may optionally be interpreted as an number whenever it is accessed. Library routines exist, for example, that can return a string's value as a <b>VistaIOShort</b>, or set it with a <b>VistaIOFloat</b> value. The following representations can be used when accessing character-string attribute values: <b>VistaIOBit</b>, <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, <b>VistaIODouble</b>, <b>VistaIOBoolean</b>, or <b>VistaIOString</b>. An error will be signalled if an attempt is made to obtain an attribute's value in a representation to which it cannot be converted.</dd>
<dd>A character-string attribute value can also be interpreted as a keyword. Again, conversion between keywords and any desired representation occurs when the attribute value is accessed. The routines you use to access attribute values allow you to specify an optional dictionary that describes a mapping between keywords and values. The form of this dictionary is described by the <b>VistaIOdictionary</b>(3) manual page. Using a dictionary, for example, you can fetch an attribute's value as a <b>VistaIOBoolean</b> while converting the keywords <b>false</b> and <b>true</b> to the values 0 and 1.</dd></dl>
<ul> <li>An attribute's value may be another attribute list. However, circular references, as when an attribute list is the value of one of its attributes, are not allowed.</li> <li>An attribute's value may be an object with any of the standard object types (e.g., an image or edge set); or it may be an object of a type that has been registered by the programmer using the mechanism described in <b>VistaIOtype</b>(3). Because they are registered, such types are automatically read from data files and written to data files by library routines such as <b>VistaIOReadFile</b>(3) and <b>VistaIOWriteFile</b>(3).</li> <li>An attribute's value may be of type <b>VistaIOBundle</b>, described in <b>VistaIOBundle</b>(3). A <b>VistaIOBundle</b> can represent an object whose type has not been registered with the <b>VistaIOtype</b>(3) mechanism, in a way that allows the object to be copied unchanged from an input data file to an output data file. It's used to represent objects of unknown type encountered in input data files.</li> <li>An attribute's value may be a pointer to an opaque data structure. Such a pointer is of type <b>VistaIOPointer</b>. Library routines only allow for getting and setting a <b>VistaIOPointer</b> attribute value; they cannot read <b>VistaIOPointer</b> values from data files, or write them to data files.</li>
</ul> <p>The elements of an attribute list may be accessed by attribute name, in which case each element should have a unique name and the order of attributes within the list is not significant. In this form of access the attribute list is treated as a set. Alternatively, the elements of an attribute list may be accessed by their position within the list, in which case attribute names needn't be unique and the ordering of list elements is significant. In this form of access the attribute list is treated as a sequence. The library provides support for both forms of access.</p>
<p>A position within an attribute list is identified by a structure of type <b>VistaIOAttrListPosn</b>. Its value can denote a particular attribute within a list, or no attribute (analogous to <small><b>NULL</b></small></p> <h3>Creating, Copying, and Destroying Attribute Lists</h3>
<p>The following routines will create, copy, and destroy attribute lists.</p>
<p><b>VistaIOAttrList VistaIOCreateAttrList (void)</b></p>
<dl> 
 
<dd><b>VistaIOCreateAttrList</b> creates and returns an empty attribute list.</dd>
</dl>
<p><b>VistaIOAttrList VistaIOCopyAttrList (VistaIOAttrList <i>list</i>)</b></p>
<dl> 
 
<dd><b>VistaIOCopyAttrList</b> generates a complete copy of <i>list</i> using newly-allocated storage for each list element. The new list contains its own copy of each attribute value — except that for a <b>VistaIOPointer</b> value, the pointer is copied but not the (opaque) data structure to which it points.</dd>
</dl>
<p><b>void VistaIODestroyAttrList (VistaIOAttrList <i>list</i>)</b></p>
<dl> 
 
<dd><b>VistaIODestroyAttrList</b> releases the storage occupied by <i>list</i>. Also released is storage occupied by attribute values — except that for a <b>VistaIOPointer</b> value, the pointer is released but not the (opaque) data structure to which it points.</dd>
</dl> <h3>Traversing an Attribute List</h3>
<p>The following macros are used to sequence through an attribute list in either direction. They are appropriate when accessing an attribute list representing a sequence (as opposed to a set) of attributes.</p>
<p><b>void VistaIOFirstAttr (VistaIOAttrList <i>list</i>, VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOFirstAttr</b> sets <i>posn</i> to point to the first attribute in <i>list</i>. If the list is empty, <i>posn</i> is set to point to nothing (a condition that can be tested using the <b>VistaIOAttrExists</b> macro).</dd>
</dl>
<p><b>void VistaIOLastAttr (VistaIOAttrList <i>list</i>, VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOLastAttr</b> sets <i>posn</i> to point to the last attribute in <i>list</i>. If the list is empty, <i>posn</i> is set to point to nothing (a condition that can be tested using the <b>VistaIOAttrExists</b> macro).</dd>
</dl>
<p><b>void VistaIONextAttr (VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIONextAttr</b> sets <i>posn</i> to point to the next attribute in its list. If <i>posn</i> already points to the list's last attribute, <i>posn</i> is set to point to nothing (a condition that can be detected by the <b>VistaIOAttrExists</b> macro).</dd>
</dl>
<p><b>void VistaIOPrevAttr (VistaIOAttrList <i>list</i>, VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPrevAttr</b> sets <i>posn</i> to point to the previous attribute in its list. If <i>posn</i> already points to the list's first attribute, <i>posn</i> is set to point to nothing (a condition that can be detected by the <b>VistaIOAttrExists</b> macro).</dd>
</dl>
<p><b>VistaIOBoolean VistaIOAttrExists (VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOAttrExists</b> returns <small><b>TRUE</b></small> if <i>posn</i> points to an attribute, and <small><b>FALSE</b></small> if it points to nothing. This macro is used, for example, to test for the end of an attribute list while sequencing through it.</dd>
</dl>
<p><b>VistaIOBoolean VistaIOAttrListEmpty (VistaIOAttrList *<i>list</i>)</b></p>
<dl> 
 
<dd><b>VistaIOAttrListEmpty</b> returns <small><b>TRUE</b></small> if <i>list</i> is empty.</dd>
</dl> <h3>Accessing Attributes by Position</h3>
<p>The following macros and routines access the attribute at a specified position within an attribute list.</p>
<p><b>VistaIOStringConst VistaIOGetAttrName (VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd>The <b>VistaIOGetAttrName</b> macro returns the name of the attribute at <i>posn</i>.</dd>
</dl>
<p><b>VistaIORepnKind VistaIOGetAttrRepn (VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd>The <b>VistaIOGetAttrRepn</b> macro returns the type of representation of the attribute value at <i>posn</i>.</dd>
</dl>
<p><b>VistaIOBoolean VistaIOGetAttrValue (VistaIOAttrListPosn *<i>posn</i>,</b> <b>VistaIODictEntry *<i>dict</i>, VistaIORepnKind <i>repn</i>, VistaIOPointer <i>value</i>)</b></p>
<dl> 
 
<dd>This routine gets the value of the attribute at <i>posn</i>. (See <b>VistaIOGetAttrValue</b>(3) for details.)</dd>
</dl>
<p><b>void VistaIOSetAttrValue (VistaIOAttrListPosn *<i>posn</i>,</b> <b>VistaIODictEntry *<i>dict</i>, VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd>This routine sets the value of the attribute at <i>posn</i>. (See <b>VistaIOSetAttrValue</b>(3) for details.)</dd>
</dl> <h3>Accessing Attributes by Name</h3>
<p>The following routines access attributes by name. They are appropriate when accessing an attribute list representing a set of attributes, in which each attribute name is present at most once.</p>
<p><b>VistaIOBoolean VistaIOLookupAttr (VistaIOAttrList <i>list</i>, VistaIOStringConst <i>name</i>,</b> <b>VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOLookupAttr</b> locates the first attribute named <i>name</i> in the list <i>list</i>. If the attribute is found, <small><b>TRUE</b></small> is returned along with the attribute's position in <i>posn</i>. Otherwise <small><b>FALSE</b></small> is returned.</dd>
</dl>
<p><b>VistaIOGetAttrResult VistaIOGetAttr (VistaIOAttrList *<i>list</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, VistaIOPointer <i>value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOGetAttr</b> gets the value of the named attribute. (See <b>VistaIOGetAttr</b>(3) for details.)</dd>
</dl>
<p><b>void VistaIOSetAttr (VistaIOAttrList *<i>list</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOSetAttr</b> sets the value of the named attribute, creating an attribute if the list doesn't already contain one with that name. (See <b>VistaIOSetAttr</b>(3) for details.)</dd>
</dl> <h3>Inserting and Deleting Attributes</h3>
<p>The following routines add attributes to lists and remove them.</p>
<p><b>void VistaIOInsertAttr (VistaIOAttrListPosn *<i>posn</i>, VistaIOBoolean <i>after</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOInsertAttr</b> inserts an attribute before or after a specified position within an attribute list. (See <b>VistaIOInsertAttr</b>(3) for details.)</dd>
</dl>
<p><b>void VistaIODeleteAttr (VistaIOAttrListPosn *<i>posn</i>)</b></p>
<dl> 
 
<dd><b>VistaIODeleteAttr</b> deletes the attribute at <i>posn</i>. It leaves <i>posn</i> pointing to the following attribute if their is one, or nothing if the attribute deleted was the last on its list.</dd>
</dl>
<p><b>void VistaIOAppendAttr (VistaIOAttrList *<i>list</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOAppendAttr</b> appends an attribute to the back of <i>list</i>. (See <b>VistaIOAppendAttr</b>(3) for details.)</dd>
</dl>
<p><b>void VistaIOPrependAttr (VistaIOAttrList *<i>list</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPrependAttr</b> prepends an attribute to the front of <i>list</i>. (See <b>VistaIOPrependAttr</b>(3) for details.)</dd>
</dl>
<p><b>VistaIOBoolean VistaIOExtractAttr (VistaIOAttrList *<i>list</i>,</b> <b>VistaIOStringConst <i>name</i>, VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, VistaIOPointer <i>value</i>,</b> <b>VistaIOBoolean <i>required</i>)</b></p>
<dl> 
 
<dd><b>VistaIOExtractAttr</b> locates an attribute named <i>name</i> in <i>list</i>, removing it if found and returning its value. (See <b>VistaIOExtractAttr</b>(3) for details.)</dd>
</dl> <h3>Encoding and Decoding Attribute VistaIOalues</h3>
<p>The following routines translate character-string attribute values to and from other representations.</p>
<p><b>VistaIOStringConst VistaIOEncodeAttrValue (VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, <i>type value</i>)</b></p>
<dl> 
 
<dd><b>VistaIOEncodeAttrValue</b> takes a value and an optional dictionary, and encodes the value as a character string suitable for storage in an attribute list or output to a data file. (See <b>VistaIOEncodeAttrValue</b>(3) for details.)</dd>
</dl>
<p><b>VistaIOBoolean VistaIODecodeAttrValue (VistaIOStringConst <i>str</i>,</b> <b>VistaIODictEntry *<i>dict</i>,</b> <b>VistaIORepnKind <i>repn</i>, VistaIOPointer <i>value</i>)</b></p>
<dl> 
 
<dd><b>VistaIODecodeAttrValue</b> performs the inverse operation, taking a string and returning a value in the requested representation. (See <b>VistaIODecodeAttrValue</b>(3) for details.)</dd>
</dl> <h3>Inputting and Outputting Attribute Lists</h3>
<p>The following routines read and write attribute lists.</p>
<p><b>VistaIOAttrList VistaIOReadFile (FILE *<i>file</i>, VistaIOBoolean (*<i>filter</i>) ())</b></p>
<dl> 
 
<dd><b>VistaIOReadFile</b> reads an entire data file, returning it as an attribute list. (See <b>VistaIOReadFile</b>(3) for details.)</dd>
</dl>
<p><b>VistaIOBoolean VistaIOWriteFile (FILE *<i>file</i>, VistaIOAttrList <i>list</i>)</b></p>
<dl> 
 
<dd><b>VistaIOWriteFile</b> writes an entire data file with the contents of an attribute list. (See <b>VistaIOWriteFile</b>(3) for details.)</dd>
</dl> <h3>Storage Management</h3>
<p>To program with attribute lists it is necessary to know something about how storage is managed for attribute values. The general rule is that when individual attributes are accessed, values aren't created, copied, or destroyed — only references to them are manipulated. On the other hand when an entire attribute list is create, copied, or destroyed, then all the values will be created, copied, or destroyed along with it. Unfortunately, the exact behavior must depend on both the type of value an attribute has, and the type of operation being performed with the attribute. The following table summarizes the various cases.</p> <p>For an attribute whose value is a character string:</p> <ul> <li>The value is stored in an attribute list as a string.</li> <li><b>VistaIOCopyAttrList</b> creates a new copy of the string for the list it creates.</li> <li><b>VistaIODestroyAttrList</b> releases storage occupied by the string when it destroys the list containing the attribute.</li> <li><b>VistaIOGetAttr</b> and <b>VistaIOGetAttrValue</b> return a pointer to a shared copy of the string. This pointer is valid until the attribute is modified.</li> <li>When <b>VistaIOSetAttr</b>, <b>VistaIOSetAttrValue</b>, <b>VistaIODeleteAttr</b>, or <b>VistaIOExtractAttr</b> modifies or deletes an attribute with a string value, it releases the storage occupied by that value.</li> <li>When <b>VistaIOSetAttr</b> or <b>VistaIOSetAttrValue</b> sets an attribute to a new string value, it stores its own copy of the string in the attribute list.</li>
</ul> <p>For an attribute whose value is an attribute list, object, or <b>VistaIOBundle</b>:</p> <ul> <li>The value is stored in an attribute list as a pointer.</li> <li><b>VistaIOCopyAttrList</b> creates a new copy of the value for the list it creates. (If the value is an attribute list, for example, it calls itself recursively to clone the value.)</li> <li><b>VistaIODestroyAttrList</b> releases storage occupied by the value when it destroys the list containing the attribute.</li> <li><b>VistaIOGetAttr</b> and <b>VistaIOGetAttrValue</b> return a pointer to a shared copy of the value (they don't make a new copy to return). This pointer is valid until the value is explicitly destroyed, or indirectly destroyed by destroying the list containing the attribute.</li> <li>When <b>VistaIOSetAttr</b>, <b>VistaIOSetAttrValue</b>, <b>VistaIODeleteAttr</b>, or <b>VistaIOExtractAttr</b> modifies or deletes an attribute with one of these values, it discards the pointer to the value but not the value itself.</li> <li>When <b>VistaIOSetAttr</b> or <b>VistaIOSetAttrValue</b> sets an attribute to one of these values, it stores a copy of a pointer to the value, but it doesn't copy the value itself.</li>
</ul> <p>For an attribute whose value is a <b>VistaIOPointer</b>:</p> <ul> <li>The value is stored in an attribute list as a pointer.</li> <li><b>VistaIOCopyAttrList</b> creates a new copy of the pointer for the list it creates, but it doesn't copy the (opaque) data structure pointed to.</li> <li><b>VistaIODestroyAttrList</b> doesn't release the (opaque) data structure pointed to when it destroys the list containing the attribute.</li> <li><b>VistaIOGetAttr</b> and <b>VistaIOGetAttrValue</b> simply return the pointer.</li> <li>When <b>VistaIOSetAttr</b>, <b>VistaIOSetAttrValue</b>, <b>VistaIODeleteAttr</b>, or <b>VistaIOExtractAttr</b> modifies or deletes an attribute with one of these values, it discards the old pointer value but doesn't release the (opaque) data structure it points to.</li> <li>When <b>VistaIOSetAttr</b> or <b>VistaIOSetAttrValue</b> sets an attribute to one of these values, it records the new pointer value, but it doesn't copy the (opaque) data structure it points to.</li>
</ul> <h3>Data Structures</h3>
<pre><b>typedef struct _VAttrRec {</b></pre> <pre><b>VistaIOAttrRec *next;	/* next in list */</b>
<b>VistaIOAttrRec *prev;	/* previous in list */</b>
<b>VistaIORepnKind repn;	/* rep'n of attribute value */</b>
<b>VistaIOPointer value;	/* pointer to attribute value */</b>
<b>char name[1];	/* beginning of name string */</b>
</pre> <pre><b>} VistaIOAttrRec, *VistaIOAttrList;</b>
</pre>

<pre><b>typedef struct {</b></pre> <pre><b>VistaIOAttrList list;	/* the list */</b>
<b>VistaIOAttrRec *ptr;	/* position within the list */</b>
</pre> <pre><b>} VistaIOAttrListPosn;</b></pre>
<p>Programmers using attribute lists will usually not need to access components of the attribute list data structure directly from their code since there are library routines and macros available for most purposes. However, when debugging, one may occasionally need to examine an attribute list directly.</p>
<p>In a list of attributes, each attribute is represented by a <b>VistaIOAttrRec</b> record. Records are allocated with a variable size sufficient to contain the attribute name and, if the attribute value is stored as a character string, the attribute value also.</p>
<p>The record's <b>name</b> field is a variable-length character array containing the attribute's name terminated by a <small><b>NULL</b></small> character. The <b>repn</b> field specifies whether the attribute's value is stored as a character string (<b>VistaIOStringRepn</b>), an attribute list (<b>VistaIOAttrListRepn</b>), a pointer to an opaque data structure (<b>VistaIOPointerRepn</b>), or some other object type (<b>VistaIOBundle</b>, <b>VistaIOImage</b>, <b>VistaIOEdges</b>, etc.). Accordingly, the <b>value</b> field will point to a null-terminated character string, an attribute list, an opaque data structure, a <b>VistaIOBundleRec</b> structure, etc. If the value is a string, that string immediately follows the name string in the variable length record. The <b>next</b> and <b>prev</b> fields form a doubly-linked list, with <small><b>NULL</b></small> pointers marking the list's ends.</p>
<p>An attribute list contains, in addition to a <b>VistaIOAttrRec</b> record for each of its attributes, one <b>VistaIOAttrRec</b> record serving as a list header. The only significant fields of this header record are the <b>next</b> and <b>prev</b> fields, which point to the first and last attributes of the list. An attribute list is of type <b>VistaIOAttrList</b>, which is a pointer to the list's header record.</p>
<p>The library includes routines and macros that allow one to step through an attribute list, and to access an attribute by its position in a list. These employ the <b>VistaIOAttrListPosn</b> type, which acts as a pointer to a particular attribute within a list. The <b>VistaIOAttrListPosn</b>'s <b>list</b> field identifies an entire list, and its <b>ptr</b> field refers to a specific attribute within that list.</p> <h2>EXAMPLES</h2>
<p>The examples in this section assume the following variables:</p>
 <pre><b>VistaIOAttrList list;</b>
<b>VistaIOAttrListPosn posn;</b>
<b>VistaIOImage image, result;</b>
</pre> <p>This code fragment creates an attribute list, sets some attributes in it, writes the list to the standard output stream, and finally destroys the list.</p>
 <pre><b>list = VistaIOCreateAttrList ();</b>
<b>VistaIOSetAttr (list, &quot;name&quot;, NULL, VistaIOStringRepn, &quot;Socrates&quot;);</b>
<b>VistaIOSetAttr (list, &quot;comment&quot;, NULL, VistaIOStringRepn, &quot;Greek philosopher&quot;);</b>
<b>VistaIOSetAttr (list, &quot;age&quot;, NULL, VistaIOShortRepn, (VistaIOShort) 37);</b>
<b>VistaIOWriteFile (stdout, list);</b>
<b>VistaIODestroyAttrList (list);</b></pre> <p>This reads an attribute list from the standard input stream and prints the name of each of its attributes in sequence:</p>
 <pre><b>list = VistaIOReadFile (stdin, NULL);</b>
<b>for (VistaIOFirstAttr (list, &amp; posn); VistaIOAttrExists (&amp; posn); VistaIONextAttr (&amp; posn))</b>
<b>	printf (&quot;%s\n&quot;, VistaIOGetAttrName (&amp; posn));</b></pre> <p>To add a series of images to an attribute list:</p>
 <pre><b>while (...) {</b>
<b>	image = VistaIOCreateImage (...);</b>
<b>	VistaIOAppendAttr (list, ..., VistaIOImageRepn, image);</b>
<b>	/* Note: don't discard image. */</b>
<b>}</b></pre> <p>To modify each image in an attribute list without replacing it:</p>
 <pre><b>for (VistaIOFirstAttr (list, &amp; posn); VistaIOAttrExists (&amp; posn); VistaIONextAttr (&amp; posn)) {</b>
<b>	if (VistaIOGetAttrRepn (&amp; posn) != VistaIOImageRepn)</b>
<b>		continue;</b>
<b>	VistaIOGetAttrValue (&amp; posn, NULL, VistaIOImageRepn, &amp; image);</b>
<b>	ProcessImage (image, image, ...);</b>
<b>	/* Note: modifications to image are inherited by the attribute. */</b>
<b>}</b></pre> <p>To replace each image in an attribute list:</p>
 <pre><b>for (VistaIOFirstAttr (list, &amp; posn); VistaIOAttrExists (&amp; posn); VistaIONextAttr (&amp; posn)) {</b>
<b>	if (VistaIOGetAttrRepn (&amp; posn) != VistaIOImageRepn)</b>
<b>		continue;</b>
<b>	VistaIOGetAttrValue (&amp; posn, NULL, VistaIOImageRepn, &amp; image);</b>
<b>	result = ProcessImage (image, NULL, ...);</b>
<b>	VistaIOSetAttrValue (&amp; posn, NULL, VistaIOImageRepn, result);</b>
<b>	/* Note: the attribute now refers to result, not image. */</b>
<b>	VistaIODestroyImage (image);</b>
<b>}</b></pre> <p>To delete a named image from an attribute list:</p>
 <pre><b>if (VistaIOLookupAttr (list, &quot;...&quot;, &amp; posn)) {</b>
<b>	VistaIOGetAttrValue (&amp; posn, NULL, VistaIOImageRepn, &amp; image);</b>
<b>	VistaIODeleteAttr (&amp; posn);</b>
<b>	VistaIODestroyImage (image);</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOBundle</b>(3), <b>VistaIOdictionary</b>(3), <b>VistaIOtype</b>(3), , <br/> <b>VistaIOGetAttrValue</b>(3), <b>VistaIOSetAttrValue</b>(3), <b>VistaIOGetAttr</b>(3), <b>VistaIOSetAttr</b>(3), <br/> <b>VistaIOInsertAttr</b>(3), <b>VistaIOAppendAttr</b>(3), <b>VistaIOPrependAttr</b>(3), <b>VistaIOExtractAttr</b>(3), <br/> <b>VistaIOEncodeAttrValue</b>(3), <b>VistaIODecodeAttrValue</b>(3), <br/> <b>VistaIOReadFile</b>(3), <b>VistaIOWriteFile</b>(3)</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
