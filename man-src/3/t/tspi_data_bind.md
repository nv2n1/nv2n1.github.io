---
title: "tspi_data_bind(3)"
name: "tspi_data_bind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_data_bind/"
description: "Tspi_Data_Bind – Encrypts a data blob"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Data_Bind - Encrypts a data blob</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Data_Bind(TSS_HENCDATA hEncData,     TSS_HKEY hEncKey,
                          UINT32       ulDataLength, BYTE*    rgbDataToBind);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Data_Bind</b> encrypts a data blob in a manner that is decryptable by <b>Tspi_Data_Unbind</b>. The data blob is encrypted using a public key operation with the key addressed by the given encryption key object. To bind data that is larger than the RSA public key modulus is the responsibility of the caller to perform the blocking and subsequent combination of data. The bound data blob is stored in the data object addressed by <i>hEncData</i> and can be exported from the object by <b>Tspi_GetAttribData</b>. The caller of this function should perform validations that the public key presented to it is from a valid TPM.</p>
 <h2>PARAMETERS</h2> <h3>hEncData</h3>
<p>The handle of the data object which contains the encrypted data on successful completion of the command.</p> <h3>hEncKey</h3>
<p>Handle to the key object addressing the public key which is used to encrypt the data.</p> <h3>ulDataLength</h3>
<p>Indicates the length of the data provided at the parameter <i>rgbDataToBind</i>.</p> <h3>rgbDataToBind</h3>
<p>A pointer to the data to be encrypted.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Data_Bind</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hHash</i> is not a valid handle.  </dd> 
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
<p><b>Tspi_Data_Bind</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_data_unbind/">Tspi_Data_Unbind</a></b>(3), <b><a href="/docs/linux/man/3-tspi_data_unseal/">Tspi_Data_Unseal</a></b>(3), <b><a href="/docs/linux/man/3-tspi_data_seal/">Tspi_Data_Seal</a></b>(3).</p>
