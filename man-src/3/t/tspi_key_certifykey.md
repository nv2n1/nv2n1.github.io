---
title: "tspi_key_certifykey(3)"
name: "tspi_key_certifykey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_certifykey/"
description: "Tspi_Key_CertifyKey – sign a public key."
---

<p>Tspi_Key_CertifyKey – sign a public key.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_CertifyKey(TSS_HKEY        hKey, TSS_HKEY hCertifyingKey,
                               TSS_VALIDATION* pValidationData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Key_CertifyKey</b> signs a public key.</p> <h2>PARAMETERS</h2> <h3>hKey</h3>
<p>Handle of the key object to be loaded.</p> <h3>hCertifyingKey</h3>
<p>Handle to the certifying key used to sign the addressed by hKey.</p> <h3>pValidationData</h3>
<p>Pointer to a structure of the type TSS_VALIDATION. After successful completion of the call the member rgbValidationData of this structure contains the signature data of the command. The member prgbData of the structure points to a buffer containing a TCPA_CERTIFY_INFO data stream as specified within the TCPA 1.1b Main Specification.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Key_CertifyKey</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hKey</i> or <i>hCertifyingKey</i> are invalid handles.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_CertifyKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_createkey/">Tspi_Key_CreateKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_wrapkey/">Tspi_Key_WrapKey</a></b>(3).</p>
