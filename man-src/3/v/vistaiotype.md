---
title: "VistaIOtype(3)"
name: "vistaiotype"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiotype/"
description: "VistaIOtype – registering Vista object types"
---

<p>VistaIOtype – registering Vista object types</p> <h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>An object such as an image or edge set is represented in a Vista data file by an attribute. That attribute's value includes a type name, an attribute list, and possibly some binary data. Although the object is easily stored and communicated in that form, some other representation is often more useful when working with the object in memory. An image, for example, is best represented in memory by a structure with fixed fields to record the properties of the image that are frequently accessed.</p>
<p>The Vista library allows you to define a type that has its own internal representation for objects. By registering your type with the library you can arrange to have objects of that type automatically translated to and from your internal representation whenever data files are read and written. And when you use attribute lists to organize your objects, the objects will be correctly copied and released by routines such as <b>VistaIOCopyAttrList</b>(3) and <b>VistaIODestroyAttrList</b>(3).</p>
<p>Since Vista allows you to invent your own types of objects and to store those objects in data files, it must provide some way for standard programs to gracefully handle objects that are unfamiliar to them. A program must at least be able to copy your custom objects intact, binary data and all, from input to output. Unfamiliar objects are represented internally by the Vista library using the <b>VistaIOBundle</b> data structure, which is described separately in <b>VistaIOBundle</b>(3). You should be read it before reading this.</p>
<p>This manual page explains how to register a type, what routines you must supply to support a type you are registering, and how to find out about a registered type.</p> <h3>Registering a Type</h3>
<pre>typedef struct {</pre> <pre>VistaIOCopyMethod *copy;	/* copy object's value */
VistaIODestroyMethod *destroy;	/* destroy object's value */
VistaIODecodeMethod *decode;	/* decode object's binary data */
VistaIOEncodeAttrMethod *encode_attr;	/* encode object's attr list */
VistaIOEncodeDataMethod *encode_data;	/* encode object's binary data */</pre> <pre>} VistaIOTypeMethods;
</pre>
<pre><b>VistaIORepnKind VistaIORegisterType (VistaIOStringConst *<i>name</i>, VistaIOTypeMethods *<i>methods</i>)</b></pre>
<p>Before registering a custom object type you will need to establish</p> <ul> <li>a unique name identifying the type. The name must match the regular expression [a-zA-Z0-9_.+-]+ (see <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)), and it must not be <b>bit</b>, <b>ubyte</b>, <b>sbyte</b>, <b>short</b>, <b>long</b>, <b>float</b>, <b>double</b>, <b>attr-list</b>, <b>boolean</b>, <b>bundle</b> <b>list</b>, <b>pointer</b>, <b>string</b>, <b>edges</b>, <b>image</b>, or any type name already registered.</li> <li>a data structure for representing instances of the type in memory. A single pointer must suffice for referring to an instance, and the memory for each instance must be dynamically allocated.</li> <li>a set of routines for copying, destroying, encoding, and decoding instances of the type. These routine are called <i>methods</i>. They're described in more detail below.</li> <li>any other routines or macros your programs will be using to access or manipulate instances of the type.</li>
</ul> <p>The type is registered with a call to <b>VistaIORegisterType</b> prior to any use of the type within a program. Pass to <b>VistaIORegisterType</b> the type's name and a pointer to a <b>VistaIOTypeMethods</b> structure listing the type's methods. <b>VistaIORegisterType</b> will return a unique code from the <b>VistaIORepnKind</b> series, which can subsequently be used to refer to the type whenever a <b>VistaIORepnKind</b> value is called for (e.g., in a call to <b>VistaIOSetAttr</b>(3)).</p> <h3>Methods</h3>
<p>The type you register must be accompanied by these five methods:</p>
<p><b>typedef VistaIOPointer VistaIOCopyMethod (VistaIOPointer <i>value</i>);</b></p>
<dl> 
 
<dd>The Copy method is passed an instance of your type; it returns a copy of that object made with newly-allocated storage.</dd>
</dl>
<p><b>typedef void VistaIODestroyMethod (VistaIOPointer <i>value</i>);</b></p>
<dl> 
 
<dd>The Destroy method releases all storage occupied by the object <i>value</i>.</dd>
</dl>
<p><b>typedef VistaIOPointer VistaIODecodeMethod</b> <b>(VistaIOStringConst <i>name</i>, VistaIOBundle <i>bundle</i>);</b></p>
<dl> 
 
<dd>The Decode method creates an instance of your type. Data for the object is supplied via <i>bundle</i> in the form of an attribute list and an optional block of binary data, both of which may be modified by the method. An attribute name, <i>name</i>, is supplied for use in any error messages produced by <i>decode</i> (e.g., ``The <i>name</i> attribute has the wrong amount of binary data''). The method returns the newly-created object, or <small><b>NULL</b></small> if an error is encountered.</dd> 
 
<dd>Storage for the new object can be freshly allocated, or it can be taken from <i>bundle</i> provided <i>bundle</i> itself is left in a state such that it can be destroyed without releasing storage used by the new object. For example, the new object can incorporate the attribute list <i>bundle</i><b>-&gt;list</b> provided <i>bundle</i>-&gt;<b>list</b> is then set to a new, empty attribute list. It can incorporate the data block <i>bundle</i><b>-&gt;data</b> provided <i>bundle</i><b>-&gt;length</b> is then set to zero.</dd>
</dl>
<p><b>typedef VistaIOAttrList VistaIOEncodeAttrMethod</b> <b>(VistaIOPointer <i>value</i>, size_t *<i>length</i>);</b></p>
<p><b>typedef VistaIOPointer VistaIOEncodeDataMethod</b> <b>(VistaIOPointer <i>value</i>, VistaIOAttrList <i>list</i>,</b> <b>size_t <i>length</i>, VistaIOBoolean *<i>free_it</i>);</b></p>
<dl> 
 
<dd>These two methods produce an attribute list value and a block of binary data from an instance of your type. For any particular object the two methods are always called in sequence. First the EncodeAttr method is called with <i>value</i> identifying the object. It returns the attribute list value while setting <i>length</i> to the number of bytes required for the block of binary data. Later, the EncodeData method is called with <i>value</i> identifying the same object, and <i>list</i> and <i>length</i> supplying the values returned by the EncodeAttr method. It returns a pointer to memory containing the block of binary data while setting <i>free_it</i> to <small><b>TRUE</b></small> if the memory should be released once the binary data has been recorded. Setting <i>free_it</i> to <small><b>FALSE</b></small> indicates that the memory may be part of the object, <i>value</i>, and the memory contents should be recorded before taking any action that might modify the object.</dd> 
 
<dd>The attribute list returned by the EncodeAttr method can be assumed to exist only until the subsequent call to the EncodeData method. If this list is created by the EncodeAttr method, then the EncodeData method is responsible for destroying it. A practice adopted for the <b>image</b> and <b>edges</b> types is for the EncodeAttr method to return a list that belongs to the object being encoded, but with some standard attributes prepended to it; the EncodeData method then removes the prepended attributes so that the object is left in the correct form.</dd> 
 
<dd>If either method encounters an error, it signals the error by returning <small><b>NULL</b></small>. Note that both methods are called even if the first indicates, by setting <i>length</i> to zero, that there is no binary data associated with <i>value</i>. When there is no binary data to return, the EncodeData method should return a non-<small><b>NULL</b></small> pointer and set <i>free_it</i> to <small><b>FALSE</b></small> to avoid signalling an error.</dd>
</dl> <h3>Querying Registered Types</h3>
<p>The following routine and macro provide information about registered types:</p>
<p><b>VistaIORepnKind VistaIOLookupType (VistaIOStringConst <i>name</i>)</b></p>
<dl> 
 
<dd><b>VistaIOLookupType</b> returns the representation code associated with the type named <i>name</i>. (This will be the same as that returned by <b>VistaIORegisterObjectType</b> when the type was registered.) If <i>name</i> is not the name of a known type, <b>VistaIOLookupType</b> returns <b>VistaIOUnknownRepn</b>.</dd>
</dl>
<p><b>VistaIOTypeMethods *VistaIORepnMethods (VistaIORepnKind <i>repn</i>)</b></p>
<dl> 
 
<dd>The macro <b>VistaIORepnMethods</b> provides a handle to the methods for the registered type identified by <i>repn</i>.</dd>
</dl> <h3>Standard Object Types</h3>
<p>The library implements some standard object types using the mechanism described by this manual page. Currently, these standard object types are:</p> <dl> 
<dt><b>edges</b></dt> 
<dd>Set of edges. See <b>VistaIOEdges</b>(3).</dd> 
<dt><b>image</b></dt> 
<dd>Multi-band two-dimensional array of pixels. See <b>VistaIOImage</b>(3).</dd>
</dl> <p>If you are developing your own custom type, you're encouraged to first consult these as examples; their methods are implemented in the files <b>/usr/src/vista/EdgesType.c</b> and <b>/usr/src/vista/ImageType.c</b>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOBundle</b>(3), <b>VistaIOattribute</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
