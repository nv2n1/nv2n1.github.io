---
title: "tcl_appendexportlist(3)"
name: "tcl_appendexportlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_appendexportlist/"
description: "Tcl_AppendExportList, Tcl_CreateNamespace, Tcl_DeleteNamespace, Tcl_Export, Tcl_FindCommand, Tcl_FindNamespace, Tcl_ForgetImport, Tcl_GetCurrentNamespace, Tcl_GetGlobalNamespace, Tcl_GetNamespaceUnknownHandler, Tcl_Import, Tcl_SetNamespaceUnknownHandler – manipulate namespaces"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_AppendExportList, Tcl_CreateNamespace, Tcl_DeleteNamespace, Tcl_Export, Tcl_FindCommand, Tcl_FindNamespace, Tcl_ForgetImport, Tcl_GetCurrentNamespace, Tcl_GetGlobalNamespace, Tcl_GetNamespaceUnknownHandler, Tcl_Import, Tcl_SetNamespaceUnknownHandler - manipulate namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Namespace *
Tcl_CreateNamespace(interp, name, clientData, deleteProc)
Tcl_DeleteNamespace(nsPtr)
int
Tcl_AppendExportList(interp, nsPtr, objPtr)
int
Tcl_Export(interp, nsPtr, pattern, resetListFirst)
int
Tcl_Import(interp, nsPtr, pattern, allowOverwrite)
int
Tcl_ForgetImport(interp, nsPtr, pattern)
Tcl_Namespace *
Tcl_GetCurrentNamespace(interp)
Tcl_Namespace *
Tcl_GetGlobalNamespace(interp)
Tcl_Namespace *
Tcl_FindNamespace(interp, name, contextNsPtr, flags)
Tcl_Command
Tcl_FindCommand(interp, name, contextNsPtr, flags)
Tcl_Obj *
Tcl_GetNamespaceUnknownHandler(interp, nsPtr)
int
Tcl_SetNamespaceUnknownHandler(interp, nsPtr, handlerPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>The interpreter in which the namespace exists and where name lookups are performed. Also where error result messages are written.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>The name of the namespace or command to be created or accessed.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>A context pointer by the creator of the namespace. Not interpreted by Tcl at all.</dd> 
<dt>Tcl_NamespaceDeleteProc <i>*deleteProc</i> (in)</dt> 
<dd>A pointer to function to call when the namespace is deleted, or NULL if no such callback is to be performed.</dd> 
<dt>Tcl_Namespace <i>*nsPtr</i> (in)</dt> 
<dd>The namespace to be manipulated, or NULL (for other than <b>Tcl_DeleteNamespace</b>) to manipulate the current namespace.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (out)</dt> 
<dd>A reference to an unshared value to which the function output will be written.</dd> 
<dt>const char <i>*pattern</i> (in)</dt> 
<dd>The glob-style pattern (see <b>Tcl_StringMatch</b>) that describes the commands to be imported or exported.</dd> 
<dt>int <i>resetListFirst</i> (in)</dt> 
<dd>Whether the list of export patterns should be reset before adding the current pattern to it.</dd> 
<dt>int <i>allowOverwrite</i> (in)</dt> 
<dd>Whether new commands created by this import action can overwrite existing commands.</dd> 
<dt>Tcl_Namespace <i>*contextNsPtr</i> (in)</dt> 
<dd>The location in the namespace hierarchy where the search for a namespace or command should be conducted relative to when the search term is not rooted at the global namespace. NULL indicates the current namespace.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>OR-ed combination of bits controlling how the search is to be performed. The following flags are supported: <b>TCL_GLOBAL_ONLY</b> (indicates that the search is always to be conducted relative to the global namespace), <b>TCL_NAMESPACE_ONLY</b> (just for <b>Tcl_FindCommand</b>; indicates that the search is always to be conducted relative to the context namespace), and <b>TCL_LEAVE_ERR_MSG</b> (indicates that an error message should be left in the interpreter if the search fails.)</dd> 
<dt>Tcl_Obj <i>*handlerPtr</i> (in)</dt> 
<dd>A script fragment to be installed as the unknown command handler for the namespace, or NULL to reset the handler to its default. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Namespaces are hierarchic naming contexts that can contain commands and variables. They also maintain a list of patterns that describes what commands are exported, and can import commands that have been exported by other namespaces. Namespaces can also be manipulated through the Tcl command <b>namespace</b>.</p>
<p>The <i>Tcl_Namespace</i> structure encapsulates a namespace, and is guaranteed to have the following fields in it: <i>name</i> (the local name of the namespace, with no namespace separator characters in it, with empty denoting the global namespace), <i>fullName</i> (the fully specified name of the namespace), <i>clientData</i>, <i>deleteProc</i> (the values specified in the call to <b>Tcl_CreateNamespace</b>), and <i>parentPtr</i> (a pointer to the containing namespace, or NULL for the global namespace.)</p>
<p><b>Tcl_CreateNamespace</b> creates a new namespace. The <i>deleteProc</i> will have the following type signature:</p>
 <pre>typedef void <b>Tcl_NamespaceDeleteProc</b>(
        ClientData <i>clientData</i>);</pre> <p><b>Tcl_DeleteNamespace</b> deletes a namespace, calling the <i>deleteProc</i> defined for the namespace (if any).</p>
<p><b>Tcl_AppendExportList</b> retrieves the export patterns for a namespace given namespace and appends them (as list items) to <i>objPtr</i>.</p>
<p><b>Tcl_Export</b> sets and appends to the export patterns for a namespace. Patterns are appended unless the <i>resetListFirst</i> flag is true.</p>
<p><b>Tcl_Import</b> imports commands matching a pattern into a namespace. Note that the pattern must include the name of the namespace to import from. This function returns TCL_ERROR if an attempt to import a command over an existing command is made, unless the <i>allowOverwrite</i> flag has been set.</p>
<p><b>Tcl_ForgetImport</b> removes imports matching a pattern.</p>
<p><b>Tcl_GetCurrentNamespace</b> returns the current namespace for an interpreter.</p>
<p><b>Tcl_GetGlobalNamespace</b> returns the global namespace for an interpreter.</p>
<p><b>Tcl_FindNamespace</b> searches for a namespace named <i>name</i> within the context of the namespace <i>contextNsPtr</i>. If the namespace cannot be found, NULL is returned.</p>
<p><b>Tcl_FindCommand</b> searches for a command named <i>name</i> within the context of the namespace <i>contextNsPtr</i>. If the command cannot be found, NULL is returned.</p>
<p><b>Tcl_GetNamespaceUnknownHandler</b> returns the unknown command handler for the namespace, or NULL if none is set.</p>
<p><b>Tcl_SetNamespaceUnknownHandler</b> sets the unknown command handler for the namespace. If <i>handlerPtr</i> is NULL, then the handler is reset to its default.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_createcommand/">Tcl_CreateCommand</a>(3tcl), <a href="/docs/linux/man/3-tcl_listobjappendlist/">Tcl_ListObjAppendList</a>(3tcl), <a href="/docs/linux/man/3-tcl_setvar/">Tcl_SetVar</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>namespace, command</p>
