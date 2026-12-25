---
title: "tcl_createaliasobj(3)"
name: "tcl_createaliasobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createaliasobj/"
description: "Tcl_IsSafe, Tcl_MakeSafe, Tcl_CreateChild, Tcl_CreateSlave, Tcl_GetChild, Tcl_GetSlave, Tcl_GetParent, Tcl_GetMaster, Tcl_GetInterpPath, Tcl_CreateAlias, Tcl_CreateAliasObj, Tcl_GetAlias, Tcl_GetAliasObj, Tcl_ExposeCommand, Tcl_HideCommand – manage multiple Tcl interpreters, aliases and hidden commands"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_IsSafe, Tcl_MakeSafe, Tcl_CreateChild, Tcl_CreateSlave, Tcl_GetChild, Tcl_GetSlave, Tcl_GetParent, Tcl_GetMaster, Tcl_GetInterpPath, Tcl_CreateAlias, Tcl_CreateAliasObj, Tcl_GetAlias, Tcl_GetAliasObj, Tcl_ExposeCommand, Tcl_HideCommand - manage multiple Tcl interpreters, aliases and hidden commands</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_IsSafe(interp)
int
Tcl_MakeSafe(interp)
Tcl_Interp *
Tcl_CreateChild(interp, name, isSafe)
Tcl_Interp *
Tcl_CreateSlave(interp, name, isSafe)
Tcl_Interp *
Tcl_GetChild(interp, name)
Tcl_Interp *
Tcl_GetSlave(interp, name)
Tcl_Interp *
Tcl_GetParent(interp)
Tcl_Interp *
Tcl_GetMaster(interp)
int
Tcl_GetInterpPath(interp, childInterp)
int
Tcl_CreateAlias(childInterp, childCmd, targetInterp, targetCmd,
                argc, argv)
int
Tcl_CreateAliasObj(childInterp, childCmd, targetInterp, targetCmd,
                   objc, objv)
int
Tcl_GetAlias(interp, childCmd, targetInterpPtr, targetCmdPtr,
             argcPtr, argvPtr)
int
Tcl_GetAliasObj(interp, childCmd, targetInterpPtr, targetCmdPtr,
                objcPtr, objvPtr)
int
Tcl_ExposeCommand(interp, hiddenCmdName, cmdName)
int
Tcl_HideCommand(interp, cmdName, hiddenCmdName)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to execute the specified command.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name of child interpreter to create or manipulate.</dd> 
<dt>int <i>isSafe</i> (in)</dt> 
<dd>If non-zero, a “safe” child that is suitable for running untrusted code is created, otherwise a trusted child is created.</dd> 
<dt>Tcl_Interp <i>*childInterp</i> (in)</dt> 
<dd>Interpreter to use for creating the source command for an alias (see below).</dd> 
<dt>const char <i>*childCmd</i> (in)</dt> 
<dd>Name of source command for alias.</dd> 
<dt>Tcl_Interp <i>*targetInterp</i> (in)</dt> 
<dd>Interpreter that contains the target command for an alias.</dd> 
<dt>const char <i>*targetCmd</i> (in)</dt> 
<dd>Name of target command for alias in <i>targetInterp</i>.</dd> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Count of additional arguments to pass to the alias command.</dd> 
<dt>const char *const <i>*argv</i> (in)</dt> 
<dd>Vector of strings, the additional arguments to pass to the alias command. This storage is owned by the caller.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>Count of additional value arguments to pass to the aliased command.</dd> 
<dt>Tcl_Obj <i>**objv</i> (in)</dt> 
<dd>Vector of Tcl_Obj structures, the additional value arguments to pass to the aliased command. This storage is owned by the caller.</dd> 
<dt>Tcl_Interp <i>**targetInterpPtr</i> (in)</dt> 
<dd>Pointer to location to store the address of the interpreter where a target command is defined for an alias.</dd> 
<dt>const char <i>**targetCmdPtr</i> (out)</dt> 
<dd>Pointer to location to store the address of the name of the target command for an alias.</dd> 
<dt>int <i>*argcPtr</i> (out)</dt> 
<dd>Pointer to location to store count of additional arguments to be passed to the alias. The location is in storage owned by the caller.</dd> 
<dt>const char <i>***argvPtr</i> (out)</dt> 
<dd>Pointer to location to store a vector of strings, the additional arguments to pass to an alias. The location is in storage owned by the caller, the vector of strings is owned by the called function.</dd> 
<dt>int <i>*objcPtr</i> (out)</dt> 
<dd>Pointer to location to store count of additional value arguments to be passed to the alias. The location is in storage owned by the caller.</dd> 
<dt>Tcl_Obj <i>***objvPtr</i> (out)</dt> 
<dd>Pointer to location to store a vector of Tcl_Obj structures, the additional arguments to pass to an alias command. The location is in storage owned by the caller, the vector of Tcl_Obj structures is owned by the called function.</dd> 
<dt>const char <i>*cmdName</i> (in)</dt> 
<dd>Name of an exposed command to hide or create.</dd> 
<dt>const char <i>*hiddenCmdName</i> (in)</dt> 
<dd>Name under which a hidden command is stored and with which it can be exposed or invoked. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are intended for access to the multiple interpreter facility from inside C programs. They enable managing multiple interpreters in a hierarchical relationship, and the management of aliases, commands that when invoked in one interpreter execute a command in another interpreter. The return value for those procedures that return an <b>int</b> is either <b>TCL_OK</b> or <b>TCL_ERROR</b>. If <b>TCL_ERROR</b> is returned then the interpreter's result contains an error message.</p>
<p><b>Tcl_CreateSlave</b> creates a new interpreter as a child of <i>interp</i>. It also creates a child command named <i>childName</i> in <i>interp</i> which allows <i>interp</i> to manipulate the new child. If <i>isSafe</i> is zero, the command creates a trusted child in which Tcl code has access to all the Tcl commands. If it is <b>1</b>, the command creates a “safe” child in which Tcl code has access only to set of Tcl commands defined as “Safe Tcl”; see the manual entry for the Tcl <b>interp</b> command for details. If the creation of the new child interpreter failed, <b>NULL</b> is returned.</p>
<p><b>Tcl_CreateChild</b> is a synonym for <b>Tcl_CreateSlave</b>.</p>
<p><b>Tcl_IsSafe</b> returns <b>1</b> if <i>interp</i> is “safe” (was created with the <b>TCL_SAFE_INTERPRETER</b> flag specified), <b>0</b> otherwise.</p>
<p><b>Tcl_MakeSafe</b> marks <i>interp</i> as “safe”, so that future calls to <b>Tcl_IsSafe</b> will return 1. It also removes all known potentially-unsafe core functionality (both commands and variables) from <i>interp</i>. However, it cannot know what parts of an extension or application are safe and does not make any attempt to remove those parts, so safety is not guaranteed after calling <b>Tcl_MakeSafe</b>. Callers will want to take care with their use of <b>Tcl_MakeSafe</b> to avoid false claims of safety. For many situations, <b>Tcl_CreateSlave</b> may be a better choice, since it creates interpreters in a known-safe state.</p>
<p><b>Tcl_GetSlave</b> returns a pointer to a child interpreter of <i>interp</i>. The child interpreter is identified by <i>childName</i>. If no such child interpreter exists, <b>NULL</b> is returned.</p>
<p><b>Tcl_GetChild</b> is a synonym for <b>Tcl_GetSlave</b>.</p>
<p><b>Tcl_GetMaster</b> returns a pointer to the master interpreter of <i>interp</i>. If <i>interp</i> has no master (it is a top-level interpreter) then <b>NULL</b> is returned.</p>
<p><b>Tcl_GetParent</b> is a synonym for <b>Tcl_GetMaster</b>.</p>
<p><b>Tcl_GetInterpPath</b> stores in the result of <i>interp</i> the relative path between <i>interp</i> and <i>childInterp</i>; <i>childInterp</i> must be a child of <i>interp</i>. If the computation of the relative path succeeds, <b>TCL_OK</b> is returned, else <b>TCL_ERROR</b> is returned and an error message is stored as the result of <i>interp</i>.</p>
<p><b>Tcl_CreateAlias</b> creates a command named <i>childCmd</i> in <i>childInterp</i> that when invoked, will cause the command <i>targetCmd</i> to be invoked in <i>targetInterp</i>. The arguments specified by the strings contained in <i>argv</i> are always prepended to any arguments supplied in the invocation of <i>childCmd</i> and passed to <i>targetCmd</i>. This operation returns <b>TCL_OK</b> if it succeeds, or <b>TCL_ERROR</b> if it fails; in that case, an error message is left in the value result of <i>childInterp</i>. Note that there are no restrictions on the ancestry relationship (as created by <b>Tcl_CreateSlave</b>) between <i>childInterp</i> and <i>targetInterp</i>. Any two interpreters can be used, without any restrictions on how they are related.</p>
<p><b>Tcl_CreateAliasObj</b> is similar to <b>Tcl_CreateAlias</b> except that it takes a vector of values to pass as additional arguments instead of a vector of strings.</p>
<p><b>Tcl_GetAliasObj</b> returns information in the form of a pointer to a vector of Tcl_Obj structures about an alias <i>aliasName</i> in <i>interp</i>. Any of the result fields can be <b>NULL</b>, in which case the corresponding datum is not returned. If a result field is non-<b>NULL</b>, the address indicated is set to the corresponding datum. For example, if <i>targetCmdPtr</i> is non-<b>NULL</b> it is set to a pointer to the string containing the name of the target command.</p>
<p><b>Tcl_GetAlias</b> is similar to <b>Tcl_GetAliasObj</b> except that it returns a pointer to a vector of string instead of a vector of Tcl_Obj structures. <b>Tcl_GetAlias</b> is deprecated.</p>
<p><b>Tcl_ExposeCommand</b> moves the command named <i>hiddenCmdName</i> from the set of hidden commands to the set of exposed commands, putting it under the name <i>cmdName</i>. <i>HiddenCmdName</i> must be the name of an existing hidden command, or the operation will return <b>TCL_ERROR</b> and leave an error message as the result of <i>interp</i>. If an exposed command named <i>cmdName</i> already exists, the operation returns <b>TCL_ERROR</b> and leaves an error message as the result of <i>interp</i>. If the operation succeeds, it returns <b>TCL_OK</b>. After executing this command, attempts to use <i>cmdName</i> in any script evaluation mechanism will again succeed.</p>
<p><b>Tcl_HideCommand</b> moves the command named <i>cmdName</i> from the set of exposed commands to the set of hidden commands, under the name <i>hiddenCmdName</i>. <i>CmdName</i> must be the name of an existing exposed command, or the operation will return <b>TCL_ERROR</b> and leave an error message as the result of <i>interp</i>. Currently both <i>cmdName</i> and <i>hiddenCmdName</i> must not contain namespace qualifiers, or the operation will return <b>TCL_ERROR</b> and leave an error message as the result of <i>interp</i>. The <i>CmdName</i> will be looked up in the global namespace, and not relative to the current namespace, even if the current namespace is not the global one. If a hidden command whose name is <i>hiddenCmdName</i> already exists, the operation also returns <b>TCL_ERROR</b> and an error message is left as the result of <i>interp</i>. If the operation succeeds, it returns <b>TCL_OK</b>. After executing this command, attempts to use <i>cmdName</i> in any script evaluation mechanism will fail.</p>
<p>For a description of the Tcl interface to multiple interpreters, see <i>interp(3tcl)</i>.</p> <h2>SEE ALSO</h2>
<p>interp</p>
 <h2>KEYWORDS</h2>
<p>alias, command, exposed commands, hidden commands, interpreter, invoke, parent, child</p>
