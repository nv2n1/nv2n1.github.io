---
title: "smiGetMacroModule(3)"
name: "smigetmacromodule"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetmacromodule/"
description: "smiGetMacro, smiGetFirstMacro, smiGetNextMacro, smiGetMacroModule – SMI macro and extension information routines"
---

<p>smiGetMacro, smiGetFirstMacro, smiGetNextMacro, smiGetMacroModule – SMI macro and extension information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiMacro *smiGetMacro(SmiModule *smiModulePtr, char *macro);
SmiMacro *smiGetFirstMacro(SmiModule *smiModulePtr);
SmiMacro *smiGetNextMacro(SmiMacro *smiMacroPtr);
SmiModule *smiGetMacroModule(SmiMacro *smiMacroPtr);
typedef struct SmiMacro {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiMacro;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on an extension statement definition (SMIng) or a macro (SMIv1/v2).</p>
<p>The <b>smiGetMacro()</b> function retrieves a <b>struct SmiMacro</b> that represents an extension or macro definition. <i>Macro</i> may be either a fully qualified descriptor or a simple macro or extension name. If <i>smiModulePtr</i> is not NULL it used to limit the search to the given module. If the macro is not found, <b>smiGetMacro()</b> returns NULL.</p>
<p>The <b>smiGetFirstMacro()</b> and <b>smiGetNextMacro()</b> functions are used to iteratively retrieve <b>struct SmiMacro</b>s. <b>smiGetFirstMacro()</b> returns the first one defined in the module specified by <i>smiModulePtr</i>. Subsequent calls to <b>smiGetNextMacro()</b> return the following ones. If there are no more extension or macro definitions in the module, NULL is returned.</p>
<p>The <b>smiGetMacroModule()</b> function returns the module that defines the macro or extension given by <i>struct SmiMacroPtr</i>.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 1999-2001 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
