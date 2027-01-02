---
title: "Trf_IsInitialized(3)"
name: "trf_isinitialized"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_isinitialized/"
description: "Trf_IsInitialized – Check initialization state of specified interpreter."
---

<p>Trf_IsInitialized – Check initialization state of specified interpreter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_IsInitialized(Tcl_Interp *interp);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter to check for initialization.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check, wether this extension was initialized for the specified interpreter or not.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
