---
title: "smiGetAttributeFirstNamedNumber(3)"
name: "smigetattributefirstnamednumber"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetattributefirstnamednumber/"
description: "smiGetAttributeFirstNamedNumber – SMI Attribute information routines"
---

<p>smiGetAttribute, smiGetFirstAttribute, smiGetNextAttribute, smiGetAttributeParentClass, smiGetAttributeParentType, smiGetFirstUniqueAttribute, smiGetNextUniqueAttribute, smiGetEvent, smiGetFirstEvent, smiGetNextEvent, smiGetAttributeFirstRange, smiGetAttributeNextRange, smiGetAttributeFirstNamedNumber, smiGetAttributeNextNamedNumber - SMI Attribute information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiAttribute *smiGetAttribute(SmiClass *smiClassPtr, char *name);
SmiAttribute *smiGetFirstAttribute(SmiClass *smiClassPtr);
SmiAttribute *smiGetNextAttribute(SmiAttribute *smiAttributePtr);
SmiType *smiGetAttributeParentType(SmiType *smiAttributePtr);
SmiClass *smiGetAttributeParentClass(SmiType *smiAttributePtr);
SmiAttribute *smiGetFirstUniqueAttribute(SmiClass *smiClassPtr);
SmiAttribute *smiGetNextUniqueAttribute(SmiAttribute *smiAttributePtr);
SmiRange *smiGetAttributeFirstRange(SmiAttribute *smiAttributePtr);
SmiRange *smiGetAttributeNextRange(SmiRange *smiRangePtr);
SmiNamedNumber *smiGetAttributeFirstNamedNumber(SmiAttribute *smiAttributePtr);
SmiNamedNumber *smiGetAttributeNextNamedNumber(SmiNamedNumber *smiNamedNumberPtr);
typedef struct SmiAttribute {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiAttribute;
typedef struct SmiRange {
    SmiValue            minValue;
    SmiValue            maxValue;
} SmiRange;
typedef struct SmiNamedNumber {
    SmiIdentifier       name;
    SmiValue            value;
} SmiNamedNumber;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on a SMIng Attribute definition (SMIng).</p>
<p><b>smiGetAttribute(SmiClass *smiClassPtr, char *name)</b> returns a pointer to <b>struct SmiAttribute</b> for the Attribute with the given <i>name</i> in the given class(<i>smiClassPtr</i>), or NULL if the attribute with the given name does not exist.</p>
<p><b>smiGetFirstAttribute(SmiClass *smiClassPtr)</b> and <b>smiGetNextAttribute(SmiAttribute *smiAttributePtr)</b> are used to iterate through the attributes of the class given by <i>smiClassPtr</i>. They return a pointer to <b>struct SmiAttribute</b> that represents an attribute or NULL if there are no attributes left in the class, or error has occurred.</p>
<p><b>smiGetAttributeParentClass(SmiAttribute *smiAttributePtr)</b> returns a pointer to a <b>struct SmiClass</b>, pointing to the parent class of the given <i>smiAttributePtr</i>, or NULL if the attribute does not reference class. Note that attributes always have either parent type or parent class.</p>
<p><b>smiGetAttributeParentType(SmiType *smiAttributePtr)</b> returns a pointer to a <b>struct SmiType</b>, pointing to the parent type of the given <i>smiAttributePtr</i>, or NULL if the attribute does not reference type. Note that attributes always have either parent type or parent class.</p>
<p><b>smiGetFirstUniqueAttribute(SmiClass *smiClassPtr)</b> and <b>smiGetNextUniqueAttribute(SmiType *smiAttributePtr)</b> are used to iterate through the unique attributes of the class given by <i>smiClassPtr</i>. They return a pointer to <b>struct SmiAttribute</b> that represents a unique attribute or NULL if there are no unique attributes left in the class, or error has occurred. This function <b>MUST NOT</b> be used for scalar classes, so it should only be called after <b>isClassScalar()</b> has returned 0.</p>
<p><b>smiGetAttributeFirstRange(SmiAttribute *smiAttributePtr)</b>, and <b>smiGetAttributeNextRange(SmiRange *smiRangePtr)</b> are used to iterate through ranges that restrict number or octet string types. Both functions return a pointer to the <b>struct SmiRange</b> representing the range, or NULL if there are no more ranges, or error has occurred.</p>
<p><b>smiGetAttributeFirstNamedNumber(SmiAttribute *smiAttributePtr)</b> and <b>smiGetAttributeNextNamedNumber(SmiNamedNumber</b> <b>*smiNamedNumberPtr)</b> are used to iterate through named numbers of bits or enumerations for attributes, which reference types, and to retrieve the reference restriction of a pointer. Both functions return a pointer to the struct SmiNamedNumber representing the named number, or NULL if there are no named numbers left, or error has occurred. <b>smiGetFirstNamedNumber()</b> can be used to retrieve the name of the identity that is restricting Pointer type, as it is stored as the name of the first named number.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 2007 Kaloyan Kanev, Jacobs University, Germany &lt;k.kanev@jacobs-university.de&gt;</p>
