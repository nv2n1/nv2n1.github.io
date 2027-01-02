---
title: "smiGetModuleIdentityNode(3)"
name: "smigetmoduleidentitynode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetmoduleidentitynode/"
description: "smiGetModule, smiGetFirstModule, smiGetNextModule, smiGetModuleIdentityNode, smiGetFirstImport, smiGetNextImport, smiIsImported, smiGetFirstRevision, smiGetNextRevision – SMI module information routines"
---

<p>smiGetModule, smiGetFirstModule, smiGetNextModule, smiGetModuleIdentityNode, smiGetFirstImport, smiGetNextImport, smiIsImported, smiGetFirstRevision, smiGetNextRevision – SMI module information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
#include &lt;smi.h&gt;
SmiModule *smiGetModule(char *module);
SmiModule *smiGetFirstModule();
SmiModule *smiGetNextModule(SmiModule *smiModulePtr);
SmiNode *smiGetModuleIdentityNode(SmiModule *smiModulePtr);
SmiImport *smiGetFirstImport(SmiModule *smiModulePtr);
SmiImport *smiGetNextImport(SmiImport *smiImportPtr);
int smiIsImported(SmiModule *smiModulePtr, SmiModule *importedModulePtr, char *importedName);
SmiRevision *smiGetFirstRevision(SmiModule *smiModulePtr);
SmiRevision *smiGetNextRevision(SmiRevision *smiRevisionPtr);
typedef struct SmiModule {
    SmiIdentifier       name;
    char                *path;
    char                *organization;
    char                *contactinfo;
    char                *description;
    char                *reference;
    SmiLanguage         language;
    int                 conformance;
} SmiModule;
typedef struct SmiRevision {
    time_t              date;
    char                *description;
} SmiRevision;
typedef struct SmiImport {
    SmiIdentifier       module;
    SmiIdentifier       name;
} SmiImport;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve various meta information on MIB modules. Other functions to retrieve the definitions within a module are documented in <b>smi_type</b>(3), <b>smi_node</b>(3), and <b>smi_macro</b>(3).</p>
<p>The <b>smiGetModule()</b> function retrieves a <b>struct SmiModule</b> that represents the SMI module named <b>module</b>. Elements not available or not present for this module contain NULL. If the module is not found, <b>smiGetModule()</b> returns NULL.</p>
<p>The <b>smiGetFirstModule()</b> and <b>smiGetNextModule()</b> functions are used to iteratively retrieve <b>struct SmiModule</b>s of all known modules. <b>smiGetFirstModule()</b> returns the first known module. Subsequent calls to <b>smiGetNextModule()</b> return the following ones. If there are no more modules NULL is returned.</p>
<p>The <b>smiGetModuleIdentityNode()</b> function retrieves a <b>struct SmiNode</b> that represents the node that is used to identify the containing MIB module specified by <i>smiModulePtr</i>. If there is no such identity node, i.e. if this is not an SMIv2 or SMIng module converted from SMIv2, <b>smiGetModuleIdentityNode()</b> returns NULL.</p>
<p>The <b>smiGetFirstImport()</b> and <b>smiGetNextImport()</b> functions are used to iteratively retrieve <b>struct SmiImport</b>s of a given module. <b>smiGetFirstImport()</b> returns the first identifier imported by the module specified by <i>smiModulePtr</i>. Subsequent calls to <b>smiGetNextImport()</b> return the following ones. If there are no more imported identifiers NULL is returned.</p>
<p>The <b>smiIsImported()</b> function returns a positive value if the identifier <i>importedName</i> defined in the module specified by <i>importedModulePtr</i> is imported in the module specified by <i>smiModulePtr</i>, or zero otherwise.</p>
<p>The <b>smiGetFirstRevision()</b> and <b>smiGetNextRevision()</b> functions are used to iteratively retrieve <b>struct SmiRevision</b>s of a given module. <b>smiGetFirstRevision()</b> returns the first (that is most recent) revision information of the module specified by <i>smiModulePtr</i>. Subsequent calls to <b>smiGetNextRevision()</b> return the revision after (timely before) that one. If there are no more revisions NULL is returned.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_config</b>(3), <b>smi_node</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 1999-2001 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
