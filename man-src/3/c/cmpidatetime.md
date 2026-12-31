---
title: "cmpidatetime(3)"
name: "cmpidatetime"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpidatetime/"
description: "CMPIDateTime – CMPIDateTime class implementation"
---

<p>CMPIDateTime – CMPIDateTime class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><h2>METHODS</h2><p>int <b>void * hdl;</b> <br/> <i>Opaque pointer to class instance data. </i> <b>CMPIDateTimeFT</b> * <b>ft;</b> <br/> <i>Pointer to the Function Table. </i> <br/>
</p> <h2>Methods</h2><p>void fP (<b>CMPIType</b> type, <b>CMPIDateTime</b> *val) <br/> <b>CMPIDateTime</b> <b>native_clone_CMPIDateTime</b> (<b>CMPIType</b> type, <b>CMPIDateTime</b> *val, <b>CMPIStatus</b> *rc) <br/> char * <b>pathToChars</b> (<b>CMPIObjectPath</b> *cop, <b>CMPIStatus</b> *rc, char *str, int uri) <br/> char * <b>value2CharsUri</b> (<b>CMPIType</b> type, <b>CMPIDateTime</b> *value, int uri) <br/> char * <b>value2Chars</b> (<b>CMPIType</b> type, <b>CMPIDateTime</b> *value) <br/> char * <b>keytype2Chars</b> (<b>CMPIType</b> type) <br/> <b>CMPIDateTime</b> * <b>getKeyValueTypePtr</b> (char *type, char *value, <b>XtokValueReference</b> *ref, <b>CMPIDateTime</b> *val, <b>CMPIType</b> *typ) <br/> <b>CMPIType</b> <b>guessType</b> (char *val) <br/> <b>CMPIDateTime</b> <b>str2CMPIDateTime</b> (<b>CMPIType</b> type, char *val, <b>XtokValueReference</b> *ref) <br/> <br/>
</p> <h2>DESCRIPTION</h2>
<p>CMPIDateTime class implementation, representing the Encapsulated value objects.</p>
<p>This is the native CMPIDateTime implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIDateTime, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
