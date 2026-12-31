---
title: "cmpiargs(3)"
name: "cmpiargs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpiargs/"
description: "CMPIArgs – CMPIArgs class implementation"
---

<p>CMPIArgs – CMPIArgs class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>int void * hdl Opaque pointer to class instance data. CMPIArgsFT * ft Pointer to the Args Function Table.</p><h2>METHODS</h2><p><b>CMPIStatus</b> <b>release</b> (<b>CMPIArgs</b> *args) <br/> <b>CMPIArgs</b> * <b>clone</b> (<b>CMPIArgs</b> *args, <b>CMPIStatus</b> *rc) <br/> <b>CMPIStatus</b> <b>addArg</b> (<b>CMPIArgs</b> *args, char *name, <b>CMPIValue</b> *value, <b>CMPIType</b> type) <br/> <b>CMPIData</b> <b>getArg</b> (<b>CMPIArgs</b> *args, char *name, <b>CMPIStatus</b> *rc) <br/> <b>CMPIData</b> <b>getArgAt</b> (<b>CMPIArgs</b> *args, unsigned int index, <b>CMPIString</b> **name, <b>CMPIStatus</b> *rc) <br/> unsigned int <b>getArgCount</b> (<b>CMPIArgs</b> *args, <b>CMPIStatus</b> *rc) <br/> <br/>
</p> <h2>DESCRIPTION</h2>
<p>Native CMPIArgs implementation.</p>
<p>This is the native CMPIArgs implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIArgs object, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
