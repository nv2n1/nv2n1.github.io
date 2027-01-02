---
title: "smiGetClassModule(3)"
name: "smigetclassmodule"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetclassmodule/"
description: "smiGetClass smiGetFirstClass, smiGetNextClass, smiGetClassModule, smiGetParentClass, smiIsClassScalar – SMI class information routines"
---

<p>smiGetClass smiGetFirstClass, smiGetNextClass, smiGetClassModule, smiGetParentClass, smiIsClassScalar – SMI class information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiClass *smiGetClass(SmiModule *smiModulePtr, char *name);
SmiClass *smiGetFirstClass(SmiModule *smiModulePtr);
SmiClass *smiGetNextClass(SmiClass *smiClassPtr);
SmiClass *smiGetParentClass(SmiClass *smiClassPtr);
SmiModule *smiGetClassModule(SmiClass *smiClassPtr);
int smiIsClassScalar(SmiClass *smiClassPtr);
typedef struct SmiClass {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiClass;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on a SMIng class definition (SMIng).</p>
<p><b>smiGetClass(SmiModule *smiModulePtr,char *name)</b> returns a pointer to <b>struct SmiClass</b> that represents the class with the given <i>name</i> in the given module(<i>smiModulePtr</i> ), or NULL if the class with the given name does not exist.</p>
<p><b>smiGetFirstClass(SmiModule *smiModulePtr)</b> and <b>smiGetNextClass(SmiClass *smiClassPtr)</b> are used to iterate through the classes of the module given by <i>smiModulePtr</i>. They return a pointer to <b>struct SmiClass</b> that represents a class or NULL if there are no classes left in the module, or error has occurred.</p>
<p><b>smiGetClassModule(SmiClass *smiClassPtr)</b> returns a pointer to <b>struct SmiModule</b>, of the module containing the given class.</p>
<p><b>smiGetParentClass(SmiClass *smiClassPtr)</b> returns a pointer to <b>struct SmiClass</b> pointing to the parent of the given <i>smiClassPtr</i>, or NULL if the class is not derived.</p>
<p><b>smiIsClassScalar(SmiClass *smiClassPtr)</b> returns <b>int</b> <i>1</i> if the class is scalar(its unique statement contains an empty list) or <i>0</i> otherwise. This method can be used in conjunction with <b>smiGetFirstUniqueAttribute()</b> to determine whether the class is meant to be instantiated separately (has unique statement with nonempty list), or if it is meant to be used as part of another class (has no unique statement).</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 2007 Kaloyan Kanev, Jacobs University, Germany &lt;k.kanev@jacobs-university.de&gt;</p>
