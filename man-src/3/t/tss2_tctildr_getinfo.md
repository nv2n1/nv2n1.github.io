---
title: "Tss2_TctiLdr_GetInfo(3)"
name: "tss2_tctildr_getinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tss2_tctildr_getinfo/"
description: "Tss2_TctiLdr_GetInfo – Query TctiLdr library for the TSS2_TCTI_INFO structure associated with a TCTI library."
---

<p>Tss2_TctiLdr_GetInfo – Query TctiLdr library for the TSS2_TCTI_INFO structure associated with a TCTI library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_RC Tss2_TctiLdr_GetInfo (constchar *name", TSS2_TCTI_INFO **info);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tss2_TctiLdr_GetInfo</b>() function attempts to instantiate a TSS2_TCTI_INFO structure appropriate for the TCTI library associated with the provided <i>name.</i> The TSS2_TCTI_INFO* reference returned by this function must be freed by the <i>Tss2_TctiLdr_FreeInfo ()</i> function.</p>
<p>The <i>name</i> parameter is a C string. If this string is <b>NULL</b> then the library will select a default TCTI for the caller. This is the same TCTI library that will be used to initialize the context returned by <b>Tss2_TctiLdr_Initialize</b> when passed a NULL <i>name.</i> If non-NULL, the <b>Tss2_TctiLdr_GetInfo ()</b> uses the same algorithm to map the string to the name of an installed TCTI library as the <b>Tss2_TctiLdr_Initialize ()</b> function.</p>
<p>The <i>info</i> parameter is a reference to a <i>TSS2_TCTI_INFO*.</i> The reference returned will be allocated by the function and must be freed by the caller.</p> <h2>RETURN VALUE</h2>
<p>A successful call to this function will return TSS2_RC_SUCCESS. An unsuccessful call to this function will return a response code described below in section <b>ERRORS.</b></p> <h2>ERRORS</h2>
<p><b>TSS2_TCTI_RC_MEMORY</b> is returned if memory allocation fails</p>
<p><b>TSS2_TCTI_RC_NOT_SUPPORTED</b> is returned when the loader is unable to locate a TCTI library with the provided <i>name</i></p>
<p><b>TSS2_TCTI_RC_IO_ERROR</b> is returned if a failure occurs in the underlying library loading mechanism</p>
<p><b>TSS2_TCTI_RC_BAD_REFERENCE</b> is returned if the <i>info</i> parameter is NULL</p>
 <h2>EXAMPLE</h2>
<p>Example code.</p>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tss2/tss2_tctildr.h&gt;
TSS2_TCTI_INFO *info = NULL;
TSS2_RC rc = Tss2_TctiLdr_GetInfo (NULL, &amp;info);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Initialization of default TCTI context failed with &quot;
             &quot;response code: 0x%&quot; PRIx32 &quot;0, rc);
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
