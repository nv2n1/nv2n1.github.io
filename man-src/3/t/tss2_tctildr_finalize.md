---
title: "Tss2_TctiLdr_Finalize(3)"
name: "tss2_tctildr_finalize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tss2_tctildr_finalize/"
description: "Tss2_TctiLdr_Finalize – Function to finalize a TCTI context instantiated by the Tss2_TctiLdr_Initialize function."
---

<p>Tss2_TctiLdr_Finalize – Function to finalize a TCTI context instantiated by the Tss2_TctiLdr_Initialize function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_RC Tss2_TctiLdr_Finalize (TSS2_TCTI_CONTEXT **CONTEXT);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tss2_TctiLdr_Finalize</b>() function destroys an instance of a TCTI context instantiated by the <b>Tss2_TctLdr_Initialize</b>() function. It also frees any resources associated with loading the required TCTI library.</p>
<p>The <i>context</i> parameter is a double pointer to a TCTI context. When successfully finalized the provided reference will be set to NULL by the function.</p>

 <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>EXAMPLE</h2>
<p>Example code.</p>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_TCTI_CONTEXT *ctx = NULL;
TSS2_RC rc = Tss2_TctiLdr_Initialize (NULL, NULL, &amp;ctx);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Initialization of default TCTI context failed with &quot;
             &quot;response code: 0x%&quot; PRIx32 &quot;0, rc);
    exit (EXIT_FAILURE);
}
if (ctx != NULL)
    Tss2_TctiLdr_Finalize (&amp;ctx);
exit (EXIT_SUCCESS);</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
