---
title: "TPMLIB_Terminate(3)"
name: "tpmlib_terminate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_terminate/"
description: "TPMLIB_MainInit – Initialize the TPM"
---

<p>TPMLIB_MainInit – Initialize the TPM</p>
<p>TPMLIB_Terminate - Terminate the TPM</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPMLIB_MainInit(void);
TPM_RESULT TPMLIB_Terminate(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_MainInit()</b> and <b>TPMLIB_Terminate()</b> functions are used to initialize and terminate the TPM respectively. The <b>TPMLIB_MainInit()</b> function must be called before the TPM processes any TPM command. The <b>TPMLIB_Terminate()</b> function is called to free all the internal resources (memory allocations) the TPM has used and must be called after the last TPM command was processed by the TPM. The <b>TPMLIB_MainInit()</b> function can then be called again.</p>
<p>Use <b>TPMLIB_RegisterCallbacks()</b> to set callback functions for initialization and writing and restoring the internal state in a portable format.</p> <h2>ERRORS</h2>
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
     [...]
     res = TPMLIB_Process(&amp;respbuffer, &amp;resp_size,
                          &amp;respbufsize,
                          command, command_size);
     [...]
     TPMLIB_Terminate();
     return 0;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>TPMLIB_Process</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_GetVersion</b>(3) <b>TPMLIB_GetTPMProperty</b>(3), <b>TPMLIB_DecodeBlob</b>(3)</p>
