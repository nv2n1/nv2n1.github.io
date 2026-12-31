---
title: "tspi_hash_sign(3)"
name: "tspi_hash_sign"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_hash_sign/"
description: "Tspi_Hash_Sign – sign the hash data of an object with a signing key"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Hash_Sign - sign the hash data of an object with a signing key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Hash_Sign(TSS_HHASH hHash,              TSS_HKEY hKey,
                          UINT32    pulSignatureLength, BYTE**   prgbSignature);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Hash_Sign</b> signs the hash data of an object with a given signing key. The data must be set at the hash instance associated with <i>hHash</i> by calling <b>Tspi_Hash_SetHashValue</b> or <b>Tspi_Hash_UpdateHashValue</b>. The <b>Tspi_Hash_Sign</b> method allocates a memory block for the <i>prgbSignature</i> data. This memory must be released using <b>Tspi_Context_FreeMemory</b>.</p>
 <h2>PARAMETERS</h2> <h3>hHash</h3>
<p>The handle to the hash object instance whose hash value should be signed.</p> <h3>hKey</h3>
<p>Handle to the key object which should be used for the signature.</p> <h3>pulSignatureLength</h3>
<p>Receives the length of the signature data returned at the parameter <i>prgbSignature</i> on successful completion.</p> <h3>prgbSignature</h3>
<p>Receives a pointer to the signature data on successful completion.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Hash_Sign</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd> 
<dt><small>TSS_E_HASH_INVALID_LENGTH</small></dt> 
<dd>Hash length is inconsistent with hash algorithm.  </dd> 
<dt><small>TSS_E_HASH_NO_DATA</small></dt> 
<dd>Hash object has no internal hash value.  </dd> 
<dt><small>TSS_E_HASH_NO_IDENTIFIER</small></dt> 
<dd>The hash algorithm identifier is not set.   </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Hash_Sign</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_hash_updatehashvalue/">Tspi_Hash_UpdateHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sethashvalue/">Tspi_Hash_SetHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_verifysignature/">Tspi_Hash_VerifySignature</a></b>(3).</p>
