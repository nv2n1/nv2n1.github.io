---
title: "TPMLIB_CancelCommand(3)"
name: "tpmlib_cancelcommand"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_cancelcommand/"
description: "TPMLIB_CancelCommand – Cancel a TPM command"
---

<p>TPMLIB_CancelCommand – Cancel a TPM command</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
uint32_t TPMLIB_CancelCommand(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_CancelCommand()</b> function indicates that the ongoing processing of a TPM command is to be cancelled. The cancellation will only be effective for certain time consuming operations, such as the creation of keys.</p>
<p>Note that an implementation that wants to support cancellation of commands needs to process TPM commands in one thread and cancel them in another.</p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_Process</b>(3)</p>
