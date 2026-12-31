---
title: "cmpivalue(3)"
name: "cmpivalue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpivalue/"
description: "CMPIValue – CMPIValue class implementation"
---

<p>CMPIValue – CMPIValue class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>CMPIUint64 uint64 CMPIUint32 uint32 CMPIUint16 uint16 CMPIUint8 uint8 CMPISint64 sint64 CMPISint32 sint32 CMPISint16 sint16 CMPISint8 sint8 CMPIReal64 real64 CMPIReal32 real32 CMPIBoolean boolean CMPIChar16 char16 CMPIInstance * inst CMPIObjectPath * ref CMPIArgs * args CMPIEnumeration * Enum CMPIArray * array CMPIString * string char * chars CMPIDateTime * dateTime CMPIValuePtr dataPtr CMPISint8 Byte CMPISint16 Short CMPISint32 Int CMPISint64 Long CMPIReal32 Float CMPIReal64 Double</p><h2>METHODS</h2><p>void <b>native_release_CMPIValue</b> (<b>CMPIType</b> type, <b>CMPIValue</b> *val) <br/> <b>CMPIValue</b> <b>native_clone_CMPIValue</b> (<b>CMPIType</b> type, <b>CMPIValue</b> *val, <b>CMPIStatus</b> *rc) <br/> char * <b>pathToChars</b> (<b>CMPIObjectPath</b> *cop, <b>CMPIStatus</b> *rc, char *str, int uri) <br/> char * <b>value2CharsUri</b> (<b>CMPIType</b> type, <b>CMPIValue</b> *value, int uri) <br/> char * <b>value2Chars</b> (<b>CMPIType</b> type, <b>CMPIValue</b> *value) <br/> char * <b>keytype2Chars</b> (<b>CMPIType</b> type) <br/> <b>CMPIValue</b> * <b>getKeyValueTypePtr</b> (char *type, char *value, <b>XtokValueReference</b> *ref, <b>CMPIValue</b> *val, <b>CMPIType</b> *typ) <br/> <b>CMPIType</b> <b>guessType</b> (char *val) <br/> <b>CMPIValue</b> <b>str2CMPIValue</b> (<b>CMPIType</b> type, char *val, <b>XtokValueReference</b> *ref) <br/> <br/>
</p> <h2>DESCRIPTION</h2>
<p>CMPIValue class implementation, representing the Encapsulated value objects.</p>
<p>This is the native CMPIValue implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIValue, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
