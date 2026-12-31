---
title: "cmpistring(3)"
name: "cmpistring"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpistring/"
description: "CMPIString – CMPIString class implementation"
---

<p>CMPIString – CMPIString class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>int void * hdl; Opaque pointer to class instance data. CMPIStringFT * ft; Pointer to the Args Function Table.</p><h2>METHODS</h2><p><b>CMPIStatus</b> <b>release</b> (<b>CMPIString</b> *string) <br/> <b>CMPIString</b> * <b>clone</b> (<b>CMPIString</b> *string, <b>CMPIStatus</b> *rc) <br/> char * <b>getCharPtr</b> (<b>CMPIString</b> *string, <b>CMPIStatus</b> *rc) <br/> <br/>
</p> <h2>DESCRIPTION</h2>
<p>CMPIString class implementation, representing the Encapsulated String object.</p>
<p>This is the native CMPIString implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIString, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
