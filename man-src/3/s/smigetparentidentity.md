---
title: "smiGetParentIdentity(3)"
name: "smigetparentidentity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetparentidentity/"
description: "smiGetIdentity, smiGetFirstIdentity, smiGetNextIdentity, smiGetParentIdentity, smiGetIdentityModule – SMI identity information routines"
---

<p>smiGetIdentity, smiGetFirstIdentity, smiGetNextIdentity, smiGetParentIdentity, smiGetIdentityModule – SMI identity information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiIdentity *smiGetIdentity(SmiModule *smiModulePtr, char *name);
SmiIdentity *smiGetFirstIdentity(SmiModule *smiModulePtr);
SmiIdentity *smiGetNextIdentity(SmiIdentity *smiIdentityPtr);
SmiIdentity *smiGetParentIdentity(SmiIdentity *smiIdentityPtr);
SmiModule *smiGetIdentityModule(SmiType *smiIdentityPtr);
typedef struct SmiIdentity {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiIdentity;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on a SMIng identity definition (SMIng).</p>
<p><b>smiGetIdentity(SmiModule *smiModulePtr,char *name)</b> returns a pointer to <b>struct SmiIdentity</b> for the identity with the given <i>name</i> in the given module(<i>smiModulePtr</i>), or NULL if the idenity with the given name does not exist</p>
<p><b>smiGetFirstIdentity(SmiModule *smiModulePtr)</b> and <b>smiGetNextIdentity(SmiIdentity *smiIdentityPtr)</b> are used to iterate through the identities of the module given by <i>smiModulePtr</i>. They return a pointer to <b>struct SmiIdentity</b> hat represents an identity or NULL if there are no identities left in the module, or error has occurred.</p>
<p><b>smiGetIdentityModule(SmiIdentity *smiIdentityPtr)</b> returns a pointer to <b>struct SmiModule</b>, of the module containing the given identity.</p>
<p><b>smiGetParentIdentity(SmiIdentity *smiIdentityPtr)</b> returns a pointer to <b>struct SmiIdentity</b> pointing to the parent of the given <i>smiIdentityPtr</i>, or NULL if the Identity is not derived.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 2007 Kaloyan Kanev, Jacobs University, Germany &lt;k.kanev@jacobs-university.de&gt;</p>
