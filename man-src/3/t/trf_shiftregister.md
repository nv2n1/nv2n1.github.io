---
title: "Trf_ShiftRegister(3)"
name: "trf_shiftregister"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_shiftregister/"
description: "Trf_ShiftRegister – Shift the register."
---

<p>Trf_ShiftRegister – Shift the register.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
void Trf_ShiftRegister
(
void *buffer,
void *in,
int shift,
int buffer_length
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>void *buffer</b></dt> 
<dd>Data shifted to the left.</dd> 
<dt><b>void *in</b></dt> 
<dd>2nd register shifted into the buffer.</dd> 
<dt><b>int shift</b></dt> 
<dd>Number of bytes to shift out (and in).</dd> 
<dt><b>int buffer_length</b></dt> 
<dd>Length of buffer and in (in byte).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The register is shifted 'shift' bytes to the left. The same number of bytes from the left of the 2nd register ('in') is inserted at the right of 'buffer' to replace the lost bytes.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_WriteProc(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
