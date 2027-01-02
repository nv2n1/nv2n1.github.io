---
title: "VistaIOBundle(3)"
name: "vistaiobundle"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiobundle/"
description: "VistaIOBundle – representation for Vista object with binary data"
---

<p>VistaIOBundle – representation for Vista object with binary data</p> <h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>Since Vista allows you to invent your own types of objects and to store those objects in data files, it must provide some way for standard programs to gracefully handle objects that are unfamiliar to them. A program must at least be able to copy your custom objects intact, binary data and all, from input to output. Unfamiliar objects are represented internally by the Vista library using the <b>VistaIOBundle</b> data structure, which is described here.</p> <h3>The VistaIOBundle Representation</h3>
<pre>typedef struct {</pre> <pre>VistaIOAttrList list;	/* object's attribute list value */
size_t length;	/* length of binary data */
VistaIOPointer data;	/* pointer to binary data */
char type_name[1];	/* beginning of object's type's name */</pre> <pre>} VistaIOBundleRec, *VistaIOBundle;
</pre>
<p>An arbitrary object, possessing a type name, an attribute list, and possibly some binary data, can be completely represented in memory by a <b>VistaIOBundle</b>, which is a pointer to a variable-length structure. The structure has four fields. In <b>type_name</b> is the name of the object's type as a null-terminated string. In <b>list</b> is a handle to its attribute list. If the object includes binary data, <b>length</b> is the data's length in bytes and <b>data</b> points to storage obtained from <b>VistaIOMalloc</b>(3) containing the data. If, on the other hand, the object include no binary data, <b>length</b> is zero.</p>
<p>Any attribute list member can have a <b>VistaIOBundle</b> as its value. The attribute's value representation is denoted by the <b>VistaIORepnKind</b> constant <b>VistaIOBundleRepn</b>. Such attributes can be created, copied, deleted, and accessed much like any other.</p>
<p><b>VistaIOReadFile</b>(3) reads a data file and returns its contents as an attribute list while recording objects with unfamiliar types as <b>VistaIOBundle</b> attributes. <b>VistaIOWriteFile</b>(3) writes a data file from the contents of an attribute list while interpreting <b>VistaIOBundle</b> attributes. When the two are used together, an object with any type and any binary data will be passed unchanged from input to output while being stored in memory as a <b>VistaIOBundle</b>.</p> <h3>Routines</h3>
<p>The following routines create and destroy a <b>VistaIOBundle</b>:</p>
<p><b>VistaIOBundle VistaIOCreateBundle (VistaIOStringConst </b><i>type_name</i><b>,</b> <b>VistaIOAttrList </b><i>list</i><b>, size_t </b><i>length</i><b>, VistaIOPointer </b><i>data</i><b>)</b></p>
<dl> 
 
<dd><b>VistaIOCreateBundle</b> allocates a <b>VistaIOBundleRec</b> structure of the appropriate size and fills in its fields. In particular, the <i>list</i> and <i>data</i> arguments are simply stored in the new <b>VistaIOBundleRec</b> (i.e., the structures they point to are not copied).</dd>
</dl>
<p><b>void VistaIODestroyBundle (VistaIOBundle <i>bundle</i>)</b></p>
<dl> 
 
<dd><b>VistaIODestroyBundle</b> releases all storage occupied by a <b>VistaIOBundle</b>, including its attribute list and any binary data block.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>VistaIOattribute</b>(3), <b>VistaIOtype</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
