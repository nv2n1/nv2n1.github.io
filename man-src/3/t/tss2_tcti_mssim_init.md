---
title: "Tss2_Tcti_Mssim_Init(3)"
name: "tss2_tcti_mssim_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tss2_tcti_mssim_init/"
description: "Tss2_Tcti_Mssim_Init – Initialization function for the Microsoft TPM simulator TCTI library."
---

<p>Tss2_Tcti_Mssim_Init – Initialization function for the Microsoft TPM simulator TCTI library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcti/tcti_mssim.h&gt;
TSS2_RC Tss2_Tcti_Mssim_Init (TSS2_TCTI_CONTEXT *tctiContext, size_t *contextSize, const char *conf);</code></pre><p>The Tss2_Tcti_Mssim_Init() function initializes a TCTI context used to communicate with the Microsoft TPM2 simulator.</p><h2>DESCRIPTION</h2>
<p><b>Tss2_Tcti_Mssim_Init</b>() attempts to initialize a caller allocated <i>tcti_context</i> of size <i>size</i> using caller provided configuration string <i>conf</i> . Since the <i>tcti_context</i> must be a caller allocated buffer, the caller needs to know the buffer size required by the TCTI library. The minimum size of this context can be discovered by providing <b>NULL</b> for the <i>tcti_context</i> and a non- <b>NULL</b> <i>size</i> parameter. The initialization function will then populate the <i>size</i> parameter with the minimum size of the <i>tcti_context</i> buffer. The caller must then allocate a buffer of this size (or larger) and call <b>Tss2_Tcti_Mssim_Init ()</b> again providing the newly allocated <i>tcti_context</i> and the size of this context in the <i>size</i> parameter. This pattern is common to all TCTI initialization functions. We provide an example of this pattern using the <b>Tss2_Tcti_Mssim_Init</b>() function in the section titled <b>EXAMPLE.</b></p>
<p>The <i>conf</i> parameter is a C string used to configure the TCTI context. This configuration string is a series of key / value pairs that specify the host and port used to connect to an instance of the Microsoft TPM2 simulator. The keys and values are separated by the '=' character, while each key / value pair is separated by the ',' character.</p>
<p>The only keys supported in the <i>conf</i> string are <b>host</b> and <b>port.</b> The host may be an IPv4 address, an IPv6 address, or a host name. The port must be a valid uint16_t in string form. If a NULL <i>conf</i> string is provided by the caller then the default of &quot;host=localhost,port=2321&quot; is used. If either <b>host</b> or <b>port</b> are omitted then their respective default value will be used.</p>
<p>Once initialized, the TCTI context returned exposes the Trusted Computing Group (TCG) defined API for the lowest level communication with the TPM. Using this API the caller can exchange (send / receive) TPM2 command and response buffers with the Microsoft TPM simulator. In nearly all cases however, the caller will initialize a context using this function before passing the context to a higher level API like the System API (SAPI), and then never touch it again.</p>
<p>For a more thorough discussion of the TCTI API see the “TSS System Level API and TPM Command Transmission Interface Specification” as published by the TCG: https://trustedcomputinggroup.org/tss-system-level-api-tpm-command-transmission-interface-specification/</p> <h2>RETURN VALUE</h2>
<p>A successful call to <b>Tss2_Tcti_Mssim_Init</b>() will return <b>TSS2_RC_SUCCESS.</b> An unsuccessful call will produce a response code described in section <b>ERRORS.</b></p> <h2>ERRORS</h2>
<p><b>TSS2_TCTI_RC_BAD_VALUE</b> is returned if both the <i>tcti_context</i> and the <i>size</i> parameters are NULL, or if the <i>config</i> parameter is NULL.</p> <h2>EXAMPLE</h2>
<p>TCTI initialization fragment:</p>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;tcti/tcti_mssim.h&gt;
TSS2_RC rc;
TSS2_TCTI_CONTEXT *tcti_context;
size_t size;
const char *conf = &quot;host=localhost,port=2321&quot;
rc = Tss2_Tcti_Mssim_Init (NULL, &amp;size, NULL);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Failed to get allocation size for mssim TCTI &quot;
             &quot; context: 0x%&quot; PRIx32 &quot;0, rc);
    exit (EXIT_FAILURE);
}
tcti_context = calloc (1, size);
if (tcti_context == NULL) {
    fprintf (stderr, &quot;Allocation for TCTI context failed: %s0,
             strerror (errno));
    exit (EXIT_FAILURE);
}
rc = Tss2_Tcti_Mssim_Init (&amp;tcti_context, &amp;size, conf);
if (rc != TSS2_RC_SUCCESS) {
    fprintf (stderr, &quot;Failed to initialize mssim TCTI context: &quot;
             &quot;0x%&quot; PRIx32 &quot;0, rc);
    free (tcti_context);
    exit (EXIT_FAILURE);
}</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
