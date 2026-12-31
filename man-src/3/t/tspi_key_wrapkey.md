---
title: "tspi_key_wrapkey(3)"
name: "tspi_key_wrapkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_wrapkey/"
description: "Tspi_Key_WrapKey – wrap a key with the key addressed by hWrappingKey."
---

<p>Tspi_Key_WrapKey – wrap a key with the key addressed by hWrappingKey.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_WrapKey(TSS_HKEY  hKey, TSS_HKEY hWrappingKey,
                            TSS_HPCRS hPcrComposite);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Key_WrapKey</b> wraps the private key <i>hKey</i> using the public key addressed by <i>hWrappingKey</i>. If hPcrComposite is not set to NULL (0), the created key blob is bound to its PCR values. The key object addressed by <i>hKey</i> must contain the key information needed for the creation. On successful return from this call, <i>hKey</i> can be loaded into a TPM. <i>hKey</i> must have been created as a migratable key and should have its usage and migrations secrets set using <b><a href="/docs/linux/man/3-tspi_policy_setsecret/">Tspi_Policy_SetSecret</a>(3)</b>. Also, <i>hKey</i> should have had its private key set to either RSA private component, p or q.</p> <h2>PARAMETERS</h2> <h3>hKey</h3>
<p>The handle of the key object that is wrapped.</p> <h3>hWrappingKey</h3>
<p>The handle to the key used to wrap the newly created key.</p> <h3>hPcrComposite</h3>
<p>The handle to an object, if the value of the handle doesn't equal NULL, the newly create key will be bound ot the PCR values described with this object.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Key_WrapKey</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hKey</i>, <i>hWrappingKey</i> or <i>hPcrComposite</i> are invalid handles.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_WrapKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_createkey/">Tspi_Key_CreateKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_certifykey/">Tspi_Key_CertifyKey</a></b>(3), <b>Tspi_Key_RegisterKey</b>(3).</p>
