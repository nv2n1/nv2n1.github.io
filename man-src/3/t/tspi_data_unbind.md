---
title: "tspi_data_unbind(3)"
name: "tspi_data_unbind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_data_unbind/"
description: "Tspi_Data_Unbind – Decrypts data that has been bound to a key"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Data_Unbind - Decrypts data that has been bound to a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Data_Unbind(TSS_HENCDATA hEncData,             TSS_HKEY hEncKey,
                            UINT32*      pulUnboundDataLength, BYTE**   prgbUnboundData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Data_Unbind</b> decrypts the encrypted data blob exportedfrom the data object used in <b>Tspi_Data_Bind</b>. The encrypted data blob must be imported to the object addressed by <b>Tspi_SetAttribData</b> before calling this method.</p>
 <h2>PARAMETERS</h2> <h3>hEncData</h3>
<p>The handle of the data object which contains the encrypted data.</p> <h3>hEncKey</h3>
<p>Handle to the key object addressing the private key which is used to decrypt the data.</p> <h3>pulDataLength</h3>
<p>Receives the length of the data at the parameter <i>prgbUnboundData</i>.</p> <h3>prgbUnboundData</h3>
<p>Receives a pointer to a buffer containing the plaintext data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Data_Unbind</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hEncData</i> or <i>hEncKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd> 
<dt><small>TSS_E_INVALID_ENCSCHEME</small></dt> 
<dd>Invalid encryption scheme.  </dd> 
<dt><small>TSS_E_ENC_INVALID_LENGTH</small></dt> 
<dd>Invalid length of data to be encypted.  </dd> 
<dt><small>TSS_E_ENC_NO_DATA</small></dt> 
<dd>No data to encrypt.  </dd> 
<dt><small>TSS_E_ENC_INVALID_TYPE</small></dt> 
<dd>Invalid encryption type.   </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Data_Unbind</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_data_bind/">Tspi_Data_Bind</a></b>(3), <b><a href="/docs/linux/man/3-tspi_data_unseal/">Tspi_Data_Unseal</a></b>(3), <b><a href="/docs/linux/man/3-tspi_data_seal/">Tspi_Data_Seal</a></b>(3).</p>
