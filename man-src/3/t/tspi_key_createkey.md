---
title: "tspi_key_createkey(3)"
name: "tspi_key_createkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_createkey/"
description: "Tspi_Key_CreateKey – create a key pair within the TPM, wrapping it with the key addressed by hWrappingKey."
---

<p>Tspi_Key_CreateKey – create a key pair within the TPM, wrapping it with the key addressed by hWrappingKey.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_CreateKey(TSS_HKEY hKey, TSS_HKEY hWrappingKey, TSS_HPCRS hPcrComposite);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Key_CreateKey</b> calls the TPM command TPM_CreateWrapKey. If hPcrComposite is not set to NULL, the created key blob is bound to this PCR values. The key object addressed by hKey must contain the key information needed for the creation.</p> <h2>PARAMETERS</h2> <h3>hKey</h3>
<p>The handle of the key object to create.</p> <h3>hWrappingKey</h3>
<p>The handle to the key used to wrap the newly created key.</p> <h3>hPcrComposite</h3>
<p>The handle to an object, if the value of the handle doesn't equal NULL, the newly create key will be bound ot the PCR values described with this object.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Key_CreateKey</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hKey</i>, <i>hWrappingKey</i> or <i>hPcrComposite</i> are invalid parameters.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_CreateKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_wrapkey/">Tspi_Key_WrapKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_certifykey/">Tspi_Key_CertifyKey</a></b>(3), <b>Tspi_Key_RegisterKey</b>(3).</p>
