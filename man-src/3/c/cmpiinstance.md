---
title: "cmpiinstance(3)"
name: "cmpiinstance"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmpiinstance/"
description: "CMPIInstance – CMPIInstance class implementation"
---

<p>CMPIInstance – CMPIInstance class implementation</p> <h2>SYNOPSIS</h2>
<h3>Public Attributes</h3><p>int void * hdl Opaque pointer to class instance data. CMPIInstanceFT * ft Pointer to the Args Function Table.</p><h2>METHODS</h2>
<p><b>CMPIStatus</b>(* <b>release</b> )(<b>CMPIInstance</b> *inst) <br/> <i>The Instance object will not be used any further and may be freed by CMPI run time system. </i> <b>CMPIInstance</b> *(* <b>clone</b> )(<b>CMPIInstance</b> *inst, <b>CMPIStatus</b> *rc) <br/> <i>Create an independent copy of this Instance object. </i> <b>CMPIData</b>(* <b>getProperty</b> )(<b>CMPIInstance</b> *inst, const char *name, <b>CMPIStatus</b> *rc) <br/> <i>Gets a named property value. </i> <b>CMPIData</b>(* <b>getPropertyAt</b> )(<b>CMPIInstance</b> *inst, unsigned int index, <b>CMPIString</b> **name, <b>CMPIStatus</b> *rc) <br/> <i>Gets a Property value defined by its index. </i> unsigned int(* <b>getPropertyCount</b> )(<b>CMPIInstance</b> *inst, <b>CMPIStatus</b> *rc) <br/> <i>Gets the number of properties contained in this Instance. </i> <b>CMPIStatus</b>(* <b>setProperty</b> )(<b>CMPIInstance</b> *inst, const char *name, <b>CMPIValue</b> *value, <b>CMPIType</b> type) <br/> <i>Adds/replaces a named Property. </i> <b>CMPIObjectPath</b> *(* <b>getObjectPath</b> )(<b>CMPIInstance</b> *inst, <b>CMPIStatus</b> *rc) <br/> <i>Generates an ObjectPath out of the namespace, classname and key propeties of this Instance. </i> <b>CMPIStatus</b>(* <b>setPropertyFilter</b> )(<b>CMPIInstance</b> *inst, char **propertyList, char **keys) <br/> <i>Directs CMPI to ignore any setProperty operations for this instance for any properties not in this list. </i> <br/>
</p> <h2>DESCRIPTION</h2>
<p>Native CMPIInstance implementation.</p>
<p>This is the native CMPIInstance implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIInstance, however, it works independently from the management broker.</p>
<p>It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.</p> <h2>SEE ALSO</h2>
<p>Common Manageability Programming Interface (CMPI) - OpenGroup</p>
