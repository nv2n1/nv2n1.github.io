---
title: "TPMLIB_Process(3)"
name: "tpmlib_process"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_process/"
description: "TPMLIB_Process – process a TPM command"
---

<p>TPMLIB_Process – process a TPM command</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPMLIB_Process(unsigned char **respbuffer,
uint32_t *resp_size,
uint32_t *respbufsize,
unsigned char *command,
uint32_t command_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_Process()</b> function is used to send TPM commands to the TPM and receive the results.</p>
<p>The <i>command</i> parameter provides the buffer for the TPM command and the <i>command_size</i> the number of valid TPM command bytes within that buffer.</p>
<p>The <i>respbuffer</i> is a pointer to a buffer where the TPM will return its result. If no buffer is given (<i>respbuffer</i> is NULL), the TPM will allocate a buffer. The parameter <i>resp_size</i> returns the number of valid TPM response bytes in the buffer. The number of valid bytes in the response is guaranteed to not exceed the maximum I/O buffer size. Use the <b><i>TPMLIB_GetTPMProperty()</i></b><i></i> API and parameter <i>TPMPROP_TPM_BUFFER_MAX</i> for getting the maximum size. The user must indicate the size of a provided buffer with the <i>respbufsize</i> parameter. If the buffer is not big enough for the response, the TPM will free the provided buffer and allocate one of sufficient size and adapt <i>respbufsize</i>. The returned buffer is only subject to size restrictions as explained for <i></i><b><i>TPM_Malloc()</i></b><i></i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>General failure.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>EXAMPLE</h2>
<pre> #include &lt;stdio.h&gt;
 #include &lt;libtpms/tpm_types.h&gt;
 #include &lt;libtpms/tpm_library.h&gt;
 #include &lt;libtpms/tpm_error.h&gt;
 static unsigned char TPM_Startup_ST_CLEAR[] = {
     0x00, 0xC1, 0x00, 0x00, 0x00, 0x0C, 0x00, 0x00, 0x00, 0x99,
     0x00, TPM_ST_CLEAR
 };
 int main(void) {
     TPM_RESULT res;
     unsigned char *respbuffer = NULL;
     uint32_t resp_size = 0;
     uint32_t respbufsize = 0;
     unsigned char *command;
     uint32_t command_size;
     [...]
     if (TPMLIB_MainInit() != TPM_SUCCESS) {
          fprintf(stderr, &quot;Could not start the TPM.\n&quot;);
          return 1;
     }
     [...]
     /* build TPM command */
     command = TPM_Startup_ST_CLEAR;
     command_size = sizeof(TPM_Startup_ST_CLEAR);
     [...]
     res = TPMLIB_Process(&amp;respbuffer, &amp;resp_size,
                          &amp;respbufsize,
                          command, command_size);
     [...]
     TPMLIB_Terminate();
     return 0;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3) <b>TPMLIB_GetTPMProperty</b>(3), <b>TPMLIB_Malloc</b>(3), <b>TPMLIB_Realloc</b>(3)</p>
