---
title: "tss2-tcti-spidev(7)"
name: "tss2-tcti-spidev"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tss2-tcti-spidev/"
description: "tcti-spidev – TCTI library for accessing TPMs via spidev"
---

<p>tcti-spidev – TCTI library for accessing TPMs via spidev</p> <h2>SYNOPSIS</h2>
<pre><code>A TPM Command Transmission Interface (TCTI) module for interaction with a TPM that is attached to an spidev device node.</code></pre><h2>DESCRIPTION</h2>
<p>tcti-spidev is a library that abstracts the details of communication with a TPM that is attached to an spidev device node.. The interface exposed by this library is defined in the “TSS System Level API and TPM Command Transmission Interface Specification” specification. The configuration of this TCTI takes the filepath to the device node (Default: /dev/spidev0.1).</p> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
