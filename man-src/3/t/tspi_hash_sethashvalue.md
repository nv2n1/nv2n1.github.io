---
title: "tspi_hash_sethashvalue(3)"
name: "tspi_hash_sethashvalue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_hash_sethashvalue/"
description: "Tspi_Hash_SetHashValue – Sets the hash value of a hash object for non-SHA1 hash objects."
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Hash_SetHashValue - Sets the hash value of a hash object for non-SHA1 hash objects.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Hash_SetHashValue(TSS_HHASH hHash, UINT32 ulHashValueLength, BYTE* rgbHashValue);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Hash_SetHashValue</b> sets the hash value of a hash object. If the object was created with the flag TSS_HASH_OTHER, then the hash identifier has to be set by calling <b>Tspi_SetAttribData</b> to perform the sign operation.</p>
 <h2>PARAMETERS</h2> <h3>hHash</h3>
<p>The handle to the hash object instance whose hash value should be signed.</p> <h3>ulHashValueLength</h3>
<p>Indicates the length of the hash value data provided at the parameter <i>rgbHashValue</i>.</p> <h3>rgbHashValue</h3>
<p>A pointer to the hash value data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Hash_SetHashValue</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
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
<p><b>Tspi_Hash_SetHashValue</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_hash_updatehashvalue/">Tspi_Hash_UpdateHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sign/">Tspi_Hash_Sign</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_gethashvalue/">Tspi_Hash_GetHashValue</a></b>(3).</p>
