---
title: "Trf_MDStart(3)"
name: "trf_mdstart"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_mdstart/"
description: "Trf_MDStart – Interface to procedures for initialization of a MD context."
---

<p>Trf_MDStart – Interface to procedures for initialization of a MD context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
void Trf_MDStart(void *context);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>void *context</b></dt> 
<dd>State to initialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A procedure of this type is called to initialize the structure containing the state of a special message digest algorithm. The memory block was allocated by the caller, with the size as specified in the 'Trf_MessageDigestDescription' structure of the algorithm.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
