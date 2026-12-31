---
title: "tspi_hash_updatehashvalue(3)"
name: "tspi_hash_updatehashvalue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_hash_updatehashvalue/"
description: "Tspi_Hash_UpdateHashValue – update the hash value of a hash object"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Hash_UpdateHashValue - update the hash value of a hash object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Hash_UpdateHashValue(TSS_HHASH hHash, UINT32 ulDataLength, BYTE* rgbData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Hash_UpdateHashValue</b> updates the hash value of a hash object with new information. If the object was created with the flag TSS_HASH_OTHER, then this method will return an error. <b>The</b> <b>object can't be modified after Tspi_Hash_SetHashValue,</b> <b>Tspi_Hash_GetHashValue, Tspi_Hash_Sign, or Tspi_Hash_VerifySignature</b> <b>have been called on it.</b></p>
 <h2>PARAMETERS</h2> <h3>hHash</h3>
<p>The handle to the hash object instance whose hash value should be signed.</p> <h3>ulDataLength</h3>
<p>Indicates the length of the data provided at the parameter <i>rgbData</i>.</p> <h3>rgbData</h3>
<p>A pointer to the data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Hash_UpdateHashValue</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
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
<p><b>Tspi_Hash_UpdateHashValue</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_hash_gethashvalue/">Tspi_Hash_GetHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sign/">Tspi_Hash_Sign</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sethashvalue/">Tspi_Hash_SetHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_verifysignature/">Tspi_Hash_VerifySignature</a></b>(3).</p>
