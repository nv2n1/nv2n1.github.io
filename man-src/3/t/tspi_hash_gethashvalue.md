---
title: "tspi_hash_gethashvalue(3)"
name: "tspi_hash_gethashvalue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_hash_gethashvalue/"
description: "Tspi_Hash_GetHashValue – get the current hash value of a hash object"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Hash_GetHashValue - get the current hash value of a hash object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Hash_GetHashValue(TSS_HHASH hHash, UINT32* pulHashValueLength, BYTE** prgbHashValue);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Hash_GetHashValue</b> gets the hash value of a hash object. <b>Tspi_Context_FreeMemory</b> must be used to clean up after this function, as memory is allocated for the <i>prgbHashValue</i> data.</p>
 <h2>PARAMETERS</h2> <h3>hHash</h3>
<p>The handle to the hash object instance whose hash value should be signed.</p> <h3>pulHashValueLength</h3>
<p>Receives the length of the hash value data returned at the parameter <i>prgbHashValue</i>.</p> <h3>prgbHashValue</h3>
<p>Receives a pointer to the hash value data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Hash_GetHashValue</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hHash</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd> 
<dt><small>TSS_E_HASH_INVALID_LENGTH</small></dt> 
<dd>Hash length is inconsistent with hash algorithm.  </dd> 
<dt><small>TSS_E_HASH_NO_DATA</small></dt> 
<dd>Hash object has no internal hash value.   </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Hash_GetHashValue</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_hash_updatehashvalue/">Tspi_Hash_UpdateHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sign/">Tspi_Hash_Sign</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_verifysignature/">Tspi_Hash_VerifySignature</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sethashvalue/">Tspi_Hash_SetHashValue</a></b>(3).</p>
