---
title: "tss2-tctildr(7)"
name: "tss2-tctildr"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tss2-tctildr/"
description: "tss2-tctildr – Simplifiy management of TCTI instance lifecycle."
---

<p>tss2-tctildr – Simplifiy management of TCTI instance lifecycle.</p> <h2>SYNOPSIS</h2>
<pre><code>This library simplifies the instantiation and finalization of TCTI instances.</code></pre><h2>DESCRIPTION</h2>
<p>The TCTI dynamic loading and initialization protocol requires a lot of boilerplate code. To reduce duplication the tss2-tctildr library adds the <b>Tss2_TctiLdr_Initialize</b>(), <b>Tss2_TctiLdr_Initialize_Ex</b>(), and <b>Tss2_TctiLdr_Finalize</b>() functions to abstract away the machinery required to load, initialize, and finalize a TCTI context.</p>
<p>To assist in the discovery of TCTIs this library provides the <b>Tss2_TctiLdr_GetInfo</b>() function. This function, paired with a ‘free’ function to free the memory allocated by ‘GetInfo’, provides a simple query interface for discovery of the available and default TCTIs available to the tss2-tctildr implementation</p>
<p>The interface exposed by this library is defined in the “TSS System Level API and TPM Command Transmission Interface Specification”.</p> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
