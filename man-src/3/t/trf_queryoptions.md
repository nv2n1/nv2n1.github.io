---
title: "Trf_QueryOptions(3)"
name: "trf_queryoptions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_queryoptions/"
description: "Trf_QueryOptions – Interface to procedures to query an option container."
---

<p>Trf_QueryOptions – Interface to procedures to query an option container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_QueryOptions
(
Trf_Options options,
ClientData clientData
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Trf_Options options</b></dt> 
<dd>Option container to query.</dd> 
<dt><b>ClientData clientData</b></dt> 
<dd>Arbitrary information, as defined in Trf_TypeDefinition.clientData.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The result value decides wether the encoder- or decoder-set of vectors must be used during immediate execution of the transformer configured with the container contents.</p> <h2>RETURNS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Use decoder.</dd> 
<dt><b>1</b></dt> 
<dd>Use encoder.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
