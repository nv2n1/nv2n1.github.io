---
title: "TPMLIB_WasManufactured(3)"
name: "tpmlib_wasmanufactured"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_wasmanufactured/"
description: "TPMLIB_WasManufactured – Check whether a new instance was created"
---

<p>TPMLIB_WasManufactured – Check whether a new instance was created</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_BOOL TPMLIB_WasManufactured(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>TPMLIB_WasManufactured()</b> is used to check whether a new TPM instance was created using <b>TPMLIB_MainInit()</b> rather than an already existing one was restarted. This function will only return a valid result if it is called after <b>TPMLIB_MainInit()</b>.</p>
<p>This function only applies to a TPM 2 and for a TPM 1.2 it will always return <i>FALSE</i>.</p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_ChooseTPMVersion</b>, <b>TPMLIB_MainInit</b>(3)</p>
