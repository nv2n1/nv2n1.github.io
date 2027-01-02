---
title: "Tss2_TctiLdr_FreeInfo(3)"
name: "tss2_tctildr_freeinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tss2_tctildr_freeinfo/"
description: "Tss2_TctiLdr_FreeInfo – Function to free a TSS2_TCTI_INFO structure allocated by Tss2_TctiLdr_Initialize()."
---

<p>Tss2_TctiLdr_FreeInfo – Function to free a TSS2_TCTI_INFO structure allocated by <b>Tss2_TctiLdr_Initialize</b>().</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss2/tss2_tctildr.h&gt;
void Tss2_TctiLdr_FreeInfo (TSS2_TCTI_INFO*info);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tss2_TctiLdr_FreeInfo</b>() function destroys an instance of the TSS2_TCTI_INFO structure created by the <b>Tss2_TctiLdr_GetInfo</b>() function.</p>
<p>The <i>info</i> parameter is a reference to the TSS2_TCTI_INFO structure to be freed.</p>

 <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>EXAMPLE</h2>
<p>Example code.</p>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_TCTI_INFO *info = NULL;
TSS2_RC rc = Tss2_TctiLdr_GetInfo (NULL, &amp;info);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Failed to get TSS2_TCTI_INFO structure for default &quot;
             &quot;TCTI with response code: 0x%&quot; PRIx32 &quot;0, rc);
    exit (EXIT_FAILURE);
}
if (info != NULL) {
    Tss2_TctiLdr_FreeInfo (info);
    info = NULL;
}
exit (EXIT_SUCCESS);</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
