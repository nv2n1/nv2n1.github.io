---
title: "Trf_SetObjOption(3)"
name: "trf_setobjoption"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_setobjoption/"
description: "Trf_SetObjOption – Interface to procedures to define the value of an option."
---

<p>Trf_SetObjOption – Interface to procedures to define the value of an option.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_SetObjOption
(
Trf_Options options,
Tcl_Interp *interp,
const char *optname,
const Tcl_Obj *optvalue,
ClientData clientData
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Trf_Options options</b></dt> 
<dd>Container to place the value into.</dd> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter for error messages (NULL possible).</dd> 
<dt><b>const char *optname</b></dt> 
<dd>Name of option to define.</dd> 
<dt><b>const Tcl_Obj *optvalue</b></dt> 
<dd>Value to set into the container.</dd> 
<dt><b>ClientData clientData</b></dt> 
<dd>Arbitrary information, as defined in Trf_TypeDefinition.clientData.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The procedure takes the specified optionname (rejecting illegal ones) and places the given optionvalue into the container. All necessary conversions from a Tcl_Obj to the required type should be done here. Return value is a standard tcl error code. In case of failure and interp not NULL an error message should be left in the result area of the specified interpreter. This procedure makes sense for tcl version 8 and above only.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
