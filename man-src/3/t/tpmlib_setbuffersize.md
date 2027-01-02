---
title: "TPMLIB_SetBufferSize(3)"
name: "tpmlib_setbuffersize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_setbuffersize/"
description: "TPMLIB_SetBufferSize – Set the TPM's I/O buffer size"
---

<p>TPMLIB_SetBufferSize – Set the TPM's I/O buffer size</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
uint32_t TPMLIB_SetBufferSize(uint32_t, uint32_t *, uint32_t *);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_SetBufferSize()</b> function sets the size of the buffer the TPM can use for input and output and that it advertises to users. It also allows to get the minimum and maximum supported buffer size.</p>
<p>If 0 is given on input, the currently used buffer size is returned. Any other number will try to change the buffer size. The returned size may be smaller than the requested one, if the requested one was above a maximum. The returned size may be larger than the requested one, if the requested one was below a minimum.</p>
<p>This function must be called after <b>TPMLIB_ChooseTPMVersion()</b> has been called. It should not be called after <b>TPMLIB_MainInit()</b> has been called but can again be called once <b>TPMLIB_Terminate()</b> has been called.</p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_ChooseTPMVersion</b>(3), <b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3)</p>
