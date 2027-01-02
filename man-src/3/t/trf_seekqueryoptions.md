---
title: "Trf_SeekQueryOptions(3)"
name: "trf_seekqueryoptions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_seekqueryoptions/"
description: "Trf_SeekQueryOptions – Interface to procedures to query an option container."
---

<p>Trf_SeekQueryOptions – Interface to procedures to query an option container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
void Trf_SeekQueryOptions
(
Tcl_Interp *interp,
Trf_Options options,
Trf_SeekInformation *seekInfo,
ClientData clientData
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter to use for reflecting the query up into tcl, if necessary.</dd> 
<dt><b>Trf_Options options</b></dt> 
<dd>Option container to query.</dd> 
<dt><b>Trf_SeekInformation *seekInfo</b></dt> 
<dd>The policy to modify.</dd> 
<dt><b>ClientData clientData</b></dt> 
<dd>Arbitrary information, as defined in Trf_TypeDefinition.clientData.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The procedure is allowed to change the natural seek policy defined for the transformation according to the current configuration.</p> <h2>RETURNS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
