---
title: "Trf_SafeInit(3)"
name: "trf_safeinit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_safeinit/"
description: "Trf_SafeInit – Initialize extension in SAFE interpreter."
---

<p>Trf_SafeInit – Initialize extension in SAFE interpreter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_SafeInit(Tcl_Interp *interp);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter to initialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Same as --&gt; Trf_Init. The only security relevant operations are reading from and writing to a file. As Tcl-Handles are given to these commands it is assumed that they were checked and cleared beforehand.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
