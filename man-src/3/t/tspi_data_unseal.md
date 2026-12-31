---
title: "tspi_data_unseal(3)"
name: "tspi_data_unseal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_data_unseal/"
description: "Tspi_Data_Unseal – dencrypt data encrypted by Tspi_Data_Seal() only if it was encrypted on the same platform and under the current configuration."
---

<p>Tspi_Data_Unseal – dencrypt data encrypted by Tspi_Data_Seal() only if it was encrypted on the same platform and under the current configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Data_Unseal(TSS_HENCDATA hEncData,              TSS_HKEY hKey,
                            UINT32       pulUnsealedDataLength, BYTE**   prgbUnsealedData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Data_Unseal</b> reveals data encrypted by the Tspi_Data_Seal only if it was encrypted on the same platform and the current configuration. This is internally proofed and guaranteed by the TPM.</p> <h2>PARAMETERS</h2> <h3>hEncData</h3>
<p>Handle of the data object which contains the sealed data.</p> <h3>hKey</h3>
<p>Handle to the key object addressing the nonmigratable key which is used to decrypt the data.</p> <h3>pulUnsealedDataLength</h3>
<p>The length (in bytes) of the prgbUnsealedData parameter.</p> <h3>prgbUnsealedData</h3>
<p>On successful completion of the command, this parameter points to a buffer containing the plaintext data.</p> <h3>hPcrComposite</h3>
<p>Handle of the PCR Composite object specifying the PCRs which are part of the sealed data blob. Set to NULL, if the encrypted data should only be bound to the system and PCRs are not of interest.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Data_Unseal</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <b>hEncData</b> or <b>hKey</b> is not a valid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Data_Unseal</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_data_seal/">Tspi_Data_Seal</a></b>(3).</p>
