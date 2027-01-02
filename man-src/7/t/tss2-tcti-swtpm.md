---
title: "tss2-tcti-swtpm(7)"
name: "tss2-tcti-swtpm"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tss2-tcti-swtpm/"
description: "tcti-swtpm – TPM simulator TCTI library"
---

<p>tcti-swtpm – TPM simulator TCTI library</p> <h2>SYNOPSIS</h2>
<pre><code>A TPM Command Transmission Interface (TCTI) module for interaction with the TPM2 software simulator.</code></pre><h2>DESCRIPTION</h2>
<p>tcti-swtpm is a library that abstracts the details of direct communication with the interface and protocol exposed by the daemon hosting the TPM2 reference implementation. The interface exposed by this library is defined in the “TSS System Level API and TPM Command Transmission Interface Specification” specification.</p> <h2>NOTES</h2>
<p>It is best not to use the CUSE interface when setting up swtpm, but rather to use the vtpm module proxy:</p>
<pre>modprobe tpm_vtpm_proxy
swtpm chardev --vtpm-proxy --tpmstate dir=... --tpm2 ...
</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
