---
title: "TPMLIB_ChooseTPMVersion(3)"
name: "tpmlib_choosetpmversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_choosetpmversion/"
description: "TPMLIB_ChooseTPMVersion – Choose the version of the TPM"
---

<p>TPMLIB_ChooseTPMVersion – Choose the version of the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
TPM_RESULT TPMLIB_ChooseTPMVersion(TPMLIB_TPMVersion ver);
 typedef enum TPMLIB_TPMVersion {
    TPMLIB_TPM_VERSION_1_2,
    TPMLIB_TPM_VERSION_2,
 } TPMLIB_TPMVersion;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_ChooseTPMVersion()</b> function is used to choose the version of the TPM, either a TPM 1.2 or TPM 2.</p>
<p>This function must be called before <b>TPMLIB_MainInit()</b> is called and will otherwise return an error. This function may be called again once <b>TPMLIB_Terminate()</b> has been called.</p>
<p>If this function is not called, the last chosen TPM version will be started with <b>TPMLIB_MainInit()</b>. If this function is not called, a TPM 1.2 will be used.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The version of the TPM was chosen successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>The choice of the TPM was wrong, or <b>TPMLIB_MainInit()</b> has already been called.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3)</p>
