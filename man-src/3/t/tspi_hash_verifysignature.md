---
title: "tspi_hash_verifysignature(3)"
name: "tspi_hash_verifysignature"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_hash_verifysignature/"
description: "Tspi_Hash_VerifySignature – verify the hash value with a given signature"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Hash_VerifySignature - verify the hash value with a given signature</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Hash_VerifySignature(TSS_HHASH hHash,             TSS_HKEY hKey,
                                     UINT32    ulSignatureLength, BYTE*    rgbSignature);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Hash_VerifySignature</b> verifies the hash value of a given hash object with a given signature. In order to use this command, one must have a hash and a signature of the hash that one is trying to verify. The public key which corresponds to the private key used to sign the hash is also needed.</p>
 <h2>PARAMETERS</h2> <h3>hHash</h3>
<p>The handle to the hash object instance whose hash value should be signed.</p> <h3>hKey</h3>
<p>Handle to the key object which should be used for the signature verification.</p> <h3>ulSignatureLength</h3>
<p>The length of the signature data provided at the parameter <i>rgbSignature</i>.</p> <h3>rgbSignature</h3>
<p>A pointer to the signature data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Hash_VerifySignature</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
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
<dt><small>TSS_E_INVALID_SIGSCHEME</small></dt> 
<dd>Invalid signature scheme.   </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Hash_VerifySignature</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_hash_updatehashvalue/">Tspi_Hash_UpdateHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sethashvalue/">Tspi_Hash_SetHashValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_hash_sign/">Tspi_Hash_Sign</a></b>(3), <a href="/docs/linux/man/3-tspi_hash_gethashvalue/">Tspi_Hash_GetHashValue</a>(3).</p>
