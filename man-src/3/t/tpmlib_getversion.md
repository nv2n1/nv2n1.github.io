---
title: "TPMLIB_GetVersion(3)"
name: "tpmlib_getversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_getversion/"
description: "TPMLIB_GetVersion – Get the version of the TPM library"
---

<p>TPMLIB_GetVersion – Get the version of the TPM library</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
uint32_t TPMLIB_GetVersion(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_GetVersion()</b> function returns the libtpms library version. The TPM library version is formatted as follows:</p>

<pre>        Bits 0 - 7  : revision of the library
        Bits 8 -15  : minor version number of the library
        Bits 16-23  : major version number of the library
</pre>
<p>V0.5.1 is therefore represented as 0x00000501.</p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3)</p>
