---
title: "tspi_context_loadkeybyblob(3)"
name: "tspi_context_loadkeybyblob"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_loadkeybyblob/"
description: "Tspi_Context_LoadKeyByBlob – load a key into the TPM using the key's blob."
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_Context_LoadKeyByBlob - load a key into the TPM using the key's blob.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_LoadKeyByBlob(TSS_HCONTEXT hContext,     TSS_HKEY hUnwrappingKey,
                                      UINT32       ulBlobLength, BYTE*    rgbBlobData,
                                      TSS_HKEY*    phKey); </code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_LoadKeyByBlob</b> creates a key based on the information gotten by the key blob. It then loads the key into the TPM, which unwraps the key blob by using the key associated with <i>hUnwrappingKey</i>. The key blob addressed by hUnwrappingKey must have been already loaded into the TPM. This function returns a handle to the created key object.</p>
 <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The <i>hContext</i> parameter is the handle of the context object.</p> <h3>hUnwrappingKey</h3>
<p>The <i>hUnwrappingKey</i> parameter is the handle of the key object which should be used to unwrap the key information associated with <i>rgbBlobData</i>.</p> <h3>rgbBlobData</h3>
<p>The <i>rgbBlobData</i> parameter is the wrapped key to load.</p> <h3>phKey</h3>
<p>The <i>phKey</i> parameter receives the handle of the key object representing the loaded key.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_LoadKeyByBlob</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hContext</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_LoadKeyByBlob</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3), <b><a href="/docs/linux/man/3-tspi_policy_setsecret/">Tspi_Policy_SetSecret</a></b>(3), <b><a href="/docs/linux/man/3-tspi_getpolicyobject/">Tspi_GetPolicyObject</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_createkey/">Tspi_Key_CreateKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_getattribuint32/">Tspi_GetAttribUint32</a></b>(3).</p>
