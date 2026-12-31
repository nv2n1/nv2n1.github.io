---
title: "cmpienumeration(3)"
name: "cmpienumeration"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpienumeration/"
description: "CMPIEnumeration – CMPIEnumeration class implementation"
---

<p>CMPIEnumeration – CMPIEnumeration class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>int void * hdl Opaque pointer to class instance data. CMPIEnumerationFT * ft Pointer to the Args Function Table.</p><h2>METHODS</h2>
<p><b>CMPIStatus</b>(* <b>release</b> )(<b>CMPIEnumeration</b> *en) <br/> <i>The Enumeration object will not be used any further and may be freed by CMPI run time system. </i> <b>CMPIEnumeration</b> *(* <b>clone</b> )(<b>CMPIEnumeration</b> *en, <b>CMPIStatus</b> *rc) <br/> <i>Create an independent copy of this Enumeration object. </i> <b>CMPIData</b>(* <b>getNext</b> )(<b>CMPIEnumeration</b> *en, <b>CMPIStatus</b> *rc) <br/> <i>Get the next element of this Enumeration. </i> <b>CMPIBoolean</b>(* <b>hasNext</b> )(<b>CMPIEnumeration</b> *en, <b>CMPIStatus</b> *rc) <br/> <i>Test for any elements left in this Enumeration. </i> <b>CMPIArray</b> *(* <b>toArray</b> )(<b>CMPIEnumeration</b> *en, <b>CMPIStatus</b> *rc) <br/> <i>Convert this Enumeration into an Array. </i> <br/>
</p> <h2>DESCRIPTION</h2>
<p>Native CMPIEnumeration implementation.</p>
<p>This is the native CMPIEnumeration implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIEnumeration, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
