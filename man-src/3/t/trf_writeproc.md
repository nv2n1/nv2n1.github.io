---
title: "Trf_WriteProc(3)"
name: "trf_writeproc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf_writeproc/"
description: "Trf_WriteProc – Interface to procedures used by an encoder/decoder to write its transformation results."
---

<p>Trf_WriteProc – Interface to procedures used by an encoder/decoder to write its transformation results.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;transform.h&gt;
int Trf_WriteProc
(
ClientData clientData,
unsigned char *outString,
int outLen,
Tcl_Interp *interp
);</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>ClientData clientData</b></dt> 
<dd>Arbitrary information, defined during controlblock creation.</dd> 
<dt><b>unsigned char *outString</b></dt> 
<dd>Buffer with characters to write.</dd> 
<dt><b>int outLen</b></dt> 
<dd>Number of characters in buffer.</dd> 
<dt><b>Tcl_Interp *interp</b></dt> 
<dd>Interpreter for error messages (NULL possible).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Procedures of this type are called by an encoder/decoder to write (partial) transformation results, decoupling the final destination from result generation. Return value is a standard tcl error code. In case of failure and interp not NULL an error message should be left in the result area of the specified interpreter.</p> <h2>SEE ALSO</h2>
<p>Trf_Init(3), Trf_SafeInit(3), Trf_IsInitialized(3), Trf_CreateOptions(3), Trf_DeleteOptions(3), Trf_CheckOptions(3), Trf_SetOption(3), Trf_SetObjOption(3), Trf_QueryOptions(3), Trf_SeekQueryOptions(3), Trf_CreateCtrlBlock(3), Trf_DeleteCtrlBlock(3), Trf_TransformCharacter(3), Trf_TransformBuffer(3), Trf_FlushTransformation(3), Trf_ClearCtrlBlock(3), Trf_QueryMaxRead(3), Trf_Register(3), Trf_ConverterOptions(3), Trf_MDStart(3), Trf_MDUpdate(3), Trf_MDUpdateBuf(3), Trf_MDFinal(3), Trf_MDCheck(3), Trf_RegisterMessageDigest(3), Trf_LoadLibrary(3), Trf_XorBuffer(3), Trf_ShiftRegister(3), Trf_FlipRegisterShort(3), Trf_FlipRegisterLong(3), Trf_InitStubs(3)</p>
