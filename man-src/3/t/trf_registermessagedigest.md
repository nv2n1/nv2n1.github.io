---
title: "Trf_RegisterMessageDigest(3)"
name: "trf_registermessagedigest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_registermessagedigest/"
description: "Trf_RegisterMessageDigest – Procedure to register a message digest algorithm in an interpreter."
---

<p>Trf_RegisterMessageDigest – Procedure to register a message digest algorithm in an interpreter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_RegisterMessageDigest
(
Tcl_Interp *interp,
const Trf_MessageDigestDescription *md_desc
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter to register the MD algorithm at.</dd> 
<dt><b>const Trf_MessageDigestDescription *md_desc</b></dt> 
<dd>Description of the MD algorithm.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The procedure registers the described MDA at the given interpreter. Return value is a standard tcl error code. In case of failure an error message should be left in the result area of the given interpreter.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
