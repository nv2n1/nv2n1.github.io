---
title: "smiGetFirstNamedNumber(3)"
name: "smigetfirstnamednumber"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetfirstnamednumber/"
description: "smiGetType, smiGetFirstType, smiGetNextType, smiGetParentType, smiGetTypeLine, smiGetFirstRange, smiGetNextRange, smiGetFirstNamedNumber, smiGetNextNamedNumber, smiGetTypeModule – SMI type information routines"
---

<p>smiGetType, smiGetFirstType, smiGetNextType, smiGetParentType, smiGetTypeLine, smiGetFirstRange, smiGetNextRange, smiGetFirstNamedNumber, smiGetNextNamedNumber, smiGetTypeModule – SMI type information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiType *smiGetType(SmiModule *smiModulePtr, char *type);
SmiType *smiGetFirstType(SmiModule *smiModulePtr);
SmiType *smiGetNextType(SmiType *smiTypePtr);
SmiType *smiGetParentType(SmiType *smiTypePtr);
int smiGetTypeLine(SmiType *smiTypePtr);
SmiRange *smiGetFirstRange(SmiType *smiTypePtr);
SmiRange *smiGetNextRange(SmiRange *smiRangePtr);
SmiNamedNumber *smiGetFirstNamedNumber(SmiType *smiTypePtr);
SmiNamedNumber *smiGetNextNamedNumber(SmiNamedNumber *smiNamedNumberPtr);
SmiModule *smiGetTypeModule(SmiType *smiTypePtr);
typedef struct SmiType {
    SmiIdentifier       name;
    SmiBasetype         basetype;
    SmiDecl             decl;
    char                *format;
    SmiValue            value;
    char                *units;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiType;
typedef struct SmiNamedNumber {
    SmiIdentifier       name;
    SmiValue            value;
} SmiNamedNumber;
typedef struct SmiRange {
    SmiValue            minValue;
    SmiValue            maxValue;
} SmiRange;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on a type definition (SMIng) or a simple ASN.1 type definition (SMIv1/v2) or a TEXTUAL-CONVENTION definition (SMIv2). Base types may also be retrieved by these functions.</p>
<p>The <b>smiGetType()</b> function retrieves a <b>struct SmiType</b> that represents a type. <i>Type</i> may be either a fully qualified descriptor or a simple type name. If <i>smiModulePtr</i> is not NULL it used to limit the search to the given module. If the type is not found, <b>smiGetType()</b> returns NULL.</p>
<p>The <b>smiGetFirstType()</b> and <b>smiGetNextType()</b> functions are used to iteratively retrieve <b>struct SmiType</b>s. <b>smiGetFirstType()</b> returns the first one defined in the module specified by <i>smiModulePtr</i>. Subsequent calls to <b>smiGetNextType()</b> return the following ones. If there are no more type definitions in the module NULL is returned.</p>
<p>The <b>smiGetParentType()</b> function retrieves a <b>struct SmiType</b> of the type from which the type specified by <i>smiTypePtr</i> is derived. If there is no parent type (i.e. the type specified by <i>smiTypePtr</i> is a base type), <b>smiGetParentType()</b> returns NULL.</p>
<p>Similarly, the <b>smiGetFirstRange()</b> and <b>smiGetNextRange()</b> functions are used to iteratively retrieve <b>struct SmiRange</b>s that represent range restrictions of the type specified by <i>smiTypePtr</i>, either size ranges of an octet string type or value ranges in case of a numeric type.</p>
<p>Similarly, the <b>smiGetFirstNamedNumber()</b> and <b>smiGetNextNamedNumber()</b> functions are used to iteratively retrieve <b>struct SmiNamedNumber</b>s that represent named numbers of the type specified by <i>smiTypePtr</i>, which has to be either a bit set or an enumeration type.</p>
<p>The <b>smiGetTypeModule()</b> function returns the module that defines the type given by <i>struct SmiTypePtr</i>.</p>
<p>The <b>smiGetTypeLine()</b> function returns the line number within the module where the type specified by <i>smiTypePtr</i> is defined.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 1999-2001 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
