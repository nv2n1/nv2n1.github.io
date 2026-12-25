---
title: "tcl_createensemble(3)"
name: "tcl_createensemble"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createensemble/"
description: "Tcl_CreateEnsemble, Tcl_FindEnsemble, Tcl_GetEnsembleFlags, Tcl_GetEnsembleMappingDict, Tcl_GetEnsembleNamespace, Tcl_GetEnsembleParameterList, Tcl_GetEnsembleUnknownHandler, Tcl_GetEnsembleSubcommandList, Tcl_IsEnsemble, Tcl_SetEnsembleFlags, Tcl_SetEnsembleMappingDict, Tcl_SetEnsembleParameterList, Tcl_SetEnsembleSubcommandList, Tcl_SetEnsembleUnknownHandler – manipulate ensemble commands"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateEnsemble, Tcl_FindEnsemble, Tcl_GetEnsembleFlags, Tcl_GetEnsembleMappingDict, Tcl_GetEnsembleNamespace, Tcl_GetEnsembleParameterList, Tcl_GetEnsembleUnknownHandler, Tcl_GetEnsembleSubcommandList, Tcl_IsEnsemble, Tcl_SetEnsembleFlags, Tcl_SetEnsembleMappingDict, Tcl_SetEnsembleParameterList, Tcl_SetEnsembleSubcommandList, Tcl_SetEnsembleUnknownHandler - manipulate ensemble commands</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Command
Tcl_CreateEnsemble(interp, name, namespacePtr, ensFlags)
Tcl_Command
Tcl_FindEnsemble(interp, cmdNameObj, flags)
int
Tcl_IsEnsemble(token)
int
Tcl_GetEnsembleFlags(interp, token, ensFlagsPtr)
int
Tcl_SetEnsembleFlags(interp, token, ensFlags)
int
Tcl_GetEnsembleMappingDict(interp, token, dictObjPtr)
int
Tcl_SetEnsembleMappingDict(interp, token, dictObj)
int
Tcl_GetEnsembleParameterList(interp, token, listObjPtr)
int
Tcl_SetEnsembleParameterList(interp, token, listObj)
int
Tcl_GetEnsembleSubcommandList(interp, token, listObjPtr)
int
Tcl_SetEnsembleSubcommandList(interp, token, listObj)
int
Tcl_GetEnsembleUnknownHandler(interp, token, listObjPtr)
int
Tcl_SetEnsembleUnknownHandler(interp, token, listObj)
int
Tcl_GetEnsembleNamespace(interp, token, namespacePtrPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>The interpreter in which the ensemble is to be created or found. Also where error result messages are written. The functions whose names start with <b>Tcl_GetEnsemble</b> may have a NULL for the <i>interp</i>, but all other functions must not.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>The name of the ensemble command to be created.</dd> 
<dt>Tcl_Namespace <i>*namespacePtr</i> (in)</dt> 
<dd>The namespace to which the ensemble command is to be bound, or NULL for the current namespace.</dd> 
<dt>int <i>ensFlags</i> (in)</dt> 
<dd>An OR'ed set of flag bits describing the basic configuration of the ensemble. Currently only one bit has meaning, <b>TCL_ENSEMBLE_PREFIX</b>, which is present when the ensemble command should also match unambiguous prefixes of subcommands.</dd> 
<dt>Tcl_Obj <i>*cmdNameObj</i> (in)</dt> 
<dd>A value holding the name of the ensemble command to look up.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>An OR'ed set of flag bits controlling the behavior of <b>Tcl_FindEnsemble</b>. Currently only <b>TCL_LEAVE_ERR_MSG</b> is supported.</dd> 
<dt>Tcl_Command <i>token</i> (in)</dt> 
<dd>A normal command token that refers to an ensemble command, or which you wish to use for testing as an ensemble command in <b>Tcl_IsEnsemble</b>.</dd> 
<dt>int <i>*ensFlagsPtr</i> (out)</dt> 
<dd>Pointer to a variable into which to write the current ensemble flag bits; currently only the bit <b>TCL_ENSEMBLE_PREFIX</b> is defined.</dd> 
<dt>Tcl_Obj <i>*dictObj</i> (in)</dt> 
<dd>A dictionary value to use for the subcommand to implementation command prefix mapping dictionary in the ensemble. May be NULL if the mapping dictionary is to be removed.</dd> 
<dt>Tcl_Obj <i>**dictObjPtr</i> (out)</dt> 
<dd>Pointer to a variable into which to write the current ensemble mapping dictionary.</dd> 
<dt>Tcl_Obj <i>*listObj</i> (in)</dt> 
<dd>A list value to use for the list of formal pre-subcommand parameters, the defined list of subcommands in the dictionary or the unknown subcommand handler command prefix. May be NULL if the subcommand list or unknown handler are to be removed.</dd> 
<dt>Tcl_Obj <i>**listObjPtr</i> (out)</dt> 
<dd>Pointer to a variable into which to write the current list of formal pre-subcommand parameters, the defined list of subcommands or the current unknown handler prefix.</dd> 
<dt>Tcl_Namespace <i>**namespacePtrPtr</i> (out)</dt> 
<dd>Pointer to a variable into which to write the handle of the namespace to which the ensemble is bound. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>An ensemble is a command, bound to some namespace, which consists of a collection of subcommands implemented by other Tcl commands. The first argument to the ensemble command is always interpreted as a selector that states what subcommand to execute.</p>
<p>Ensembles are created using <b>Tcl_CreateEnsemble</b>, which takes four arguments: the interpreter to work within, the name of the ensemble to create, the namespace within the interpreter to bind the ensemble to, and the default set of ensemble flags. The result of the function is the command token for the ensemble, which may be used to further configure the ensemble using the API described below in <b>ENSEMBLE PROPERTIES</b>.</p>
<p>Given the name of an ensemble command, the token for that command may be retrieved using <b>Tcl_FindEnsemble</b>. If the given command name (in <i>cmdNameObj</i>) does not refer to an ensemble command, the result of the function is NULL and (if the <b>TCL_LEAVE_ERR_MSG</b> bit is set in <i>flags</i>) an error message is left in the interpreter result.</p>
<p>A command token may be checked to see if it refers to an ensemble using <b>Tcl_IsEnsemble</b>. This returns 1 if the token refers to an ensemble, or 0 otherwise.</p> <h3>ENSEMBLE PROPERTIES</h3>
<p>Every ensemble has four read-write properties and a read-only property. The properties are:</p>
<dl> 
<dt><b>flags</b> (read-write)</dt> 
<dd>The set of flags for the ensemble, expressed as a bit-field. Currently, the only public flag is <b>TCL_ENSEMBLE_PREFIX</b> which is set when unambiguous prefixes of subcommands are permitted to be resolved to implementations as well as exact matches. The flags may be read and written using <b>Tcl_GetEnsembleFlags</b> and <b>Tcl_SetEnsembleFlags</b> respectively. The result of both of those functions is a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble).</dd> 
<dt><b>mapping dictionary</b> (read-write)</dt> 
<dd>A dictionary containing a mapping from subcommand names to lists of words to use as a command prefix (replacing the first two words of the command which are the ensemble command itself and the subcommand name), or NULL if every subcommand is to be mapped to the command with the same unqualified name in the ensemble's bound namespace. Defaults to NULL. May be read and written using <b>Tcl_GetEnsembleMappingDict</b> and <b>Tcl_SetEnsembleMappingDict</b> respectively. The result of both of those functions is a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble) and the dictionary obtained from <b>Tcl_GetEnsembleMappingDict</b> should always be treated as immutable even if it is unshared. All command names in prefixes set via <b>Tcl_SetEnsembleMappingDict</b> must be fully qualified.</dd> 
<dt><b>formal pre-subcommand parameter list</b> (read-write)</dt> 
<dd>A list of formal parameter names (the names only being used when generating error messages) that come at invocation of the ensemble between the name of the ensemble and the subcommand argument. NULL (the default) is equivalent to the empty list. May be read and written using <b>Tcl_GetEnsembleParameterList</b> and <b>Tcl_SetEnsembleParameterList</b> respectively. The result of both of those functions is a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble) and the dictionary obtained from <b>Tcl_GetEnsembleParameterList</b> should always be treated as immutable even if it is unshared.</dd> 
<dt><b>subcommand list</b> (read-write)</dt> 
<dd>A list of all the subcommand names for the ensemble, or NULL if this is to be derived from either the keys of the mapping dictionary (see above) or (if that is also NULL) from the set of commands exported by the bound namespace. May be read and written using <b>Tcl_GetEnsembleSubcommandList</b> and <b>Tcl_SetEnsembleSubcommandList</b> respectively. The result of both of those functions is a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble) and the list obtained from <b>Tcl_GetEnsembleSubcommandList</b> should always be treated as immutable even if it is unshared.</dd> 
<dt><b>unknown subcommand handler command prefix</b> (read-write)</dt> 
<dd>A list of words to prepend on the front of any subcommand when the subcommand is unknown to the ensemble (according to the current prefix handling rule); see the <b>namespace ensemble</b> command for more details. If NULL, the default behavior - generate a suitable error message - will be used when an unknown subcommand is encountered. May be read and written using <b>Tcl_GetEnsembleUnknownHandler</b> and <b>Tcl_SetEnsembleUnknownHandler</b> respectively. The result of both functions is a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble) and the list obtained from <b>Tcl_GetEnsembleUnknownHandler</b> should always be treated as immutable even if it is unshared.</dd> 
<dt><b>bound namespace</b> (read-only)</dt> 
<dd>The namespace to which the ensemble is bound; when the namespace is deleted, so too will the ensemble, and this namespace is also the namespace whose list of exported commands is used if both the mapping dictionary and the subcommand list properties are NULL. May be read using <b>Tcl_GetEnsembleNamespace</b> which returns a Tcl result code (<b>TCL_OK</b>, or <b>TCL_ERROR</b> if the token does not refer to an ensemble).</dd>
</dl> <h2>SEE ALSO</h2>
<p>namespace(3tcl), <a href="/docs/linux/man/3-tcl_deletecommandfromtoken/">Tcl_DeleteCommandFromToken</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>command, ensemble</p>
