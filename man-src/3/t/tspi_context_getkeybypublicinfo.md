---
title: "tspi_context_getkeybypublicinfo(3)"
name: "tspi_context_getkeybypublicinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_getkeybypublicinfo/"
description: "Tspi_Context_GetKeyByPublicInfo – search the persistent storage for a registered key using the provided public key information"
---

<p>Tspi_Context_GetKeyByPublicInfo – search the persistent storage for a registered key using the provided public key information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_GetKeyByPublicInfo(TSS_HCONTEXT     hContext,      TSS_FLAG  persistentStorageType,
                                           TSS_ALGORITHM_ID algID,         UINT32    ulPublicInfoLength,
                                           BYTE*            rgbPublicInfo, TSS_HKEY* phKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_GetKeyByPublicInfo</b> searches the persistent storage for a registered key using the provided public key information and creates a key object initalized according to the found data. On successful completion of the method a handle to the created new key object is returned.</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>persistentStorageType</h3>
<p>Flag indicating the persistent storage the key is registered in.</p> <h3>algId</h3>
<p>This parameter indicates the algorithm of the requested key.</p> <h3>ulPublicInfoLength</h3>
<p>The length of the public key info provided at the parameter rgbPublicInfo.</p> <h3>rgbPublicInfo</h3>
<p>The public key info is provided to identify the key to be look for at the persistent storage. In case algID equals to TSS_ALG_RSA this prameter contains the modulus of the public RSA key.</p> <h3>hKey</h3>
<p>Recieves the handle of the key object representing the key. In case the key hasn't been found, this value will be NULL.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Context_GetKeyByPublicInfo</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_GetKeyByPublicInfo</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3).</p>
