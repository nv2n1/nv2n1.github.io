---
title: "tss2-tcti-cmd(7)"
name: "tss2-tcti-cmd"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tss2-tcti-cmd/"
description: "tcti-cmd – TPM2 Sub-process Command TCTI library"
---

<p>tcti-cmd – TPM2 Sub-process Command TCTI library</p> <h2>SYNOPSIS</h2>
<pre><code>A TPM Command Transmission Interface (TCTI) module for interaction with a sub-process.</code></pre><h2>DESCRIPTION</h2>
<p>tcti-cmd is a library that abstracts the details of direct communication with the interface and protocol exposed by a sub-process that can receive and transmit raw TPM2 command and response buffers. The interface exposed by this library is defined in the “TSS System Level API and TPM Command Transmission Interface Specification” specification.</p> <h2>EXAMPLES</h2>
<p>For example, if you wanted to use the tpm2_send(1) command as the sub-process to send data to and from the TPM, one could do so like this:</p>
<pre>tpm2_getrandom -T &quot;cmd:tpm2_send -s&quot; --hex 4</pre>
<p>A more useful example would be connecting to a remote machine using ssh and interacting with the remote machine's TPM as if it were local. This uses tpm2_send(1) on a remote machine and uses ssh as the sub-process to create the tunnel to the remote machine. If encrypted sessions are used, the remote machine is blinded to the TPM data and cannot interpose on that traffic.</p>
<pre>tpm2_getrandom -T &quot;cmd:ssh remotehost tpm2_send&quot; -s --hex 4</pre> <h2>AUTHOR</h2>
<p>TPM2 Software Project &lt;https://github.com/tpm2-software/tpm2-tss&gt;</p> <h2>SEE ALSO</h2>
<p><b>Tss2_Tcti_Device_Init</b>(3), <b>Tss2_Tcti_Socket_Init</b>(3), <b>Tss2_TctiLdr_Initialize</b>(3), <b>Tss2_TctiLdr_Finalize</b>(3), <b>tcti-device</b>(7), <b>tcti-socket</b>(7), <b>tcti-tabrmd</b>(7), <b>tpm2-abrmd</b>(8)</p> <h2>COLOPHON</h2>
<p>This page is part of release 4.1.3 of Open Source implementation of the TCG TPM2 Software Stack (TSS2). A description of the project, information about reporting bugs, and the latest version of this page can be found at https://github.com/tpm2-software/tpm2-tss/.</p>
