---
title: "tspi_context_getregisteredkeysbyuuid2(3)"
name: "tspi_context_getregisteredkeysbyuuid2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_getregisteredkeysbyuuid2/"
description: "Tspi_Context_GetRegisteredKeysByUUID2 – get an array of TSS_KM_KEYINFO2 structures based on the state of persistent storage."
---

<p>Tspi_Context_GetRegisteredKeysByUUID2 – get an array of TSS_KM_KEYINFO2 structures based on the state of persistent storage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_GetRegisteredKeysByUUID2(TSS_HCONTEXT     hContext,  TSS_FLAG persistentStorageType,
                                                TSS_UUID*        pUuidData, UINT32*  pulKeyHierarchySize,
                                                TSS_KM_KEYINFO2** ppKeyHierarchy);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_GetRegisteredKeysByUUID2</b> gets an array of TSS_KM_KEYINFO2 structures. This information reflects the state of the registered key hierarchy. The keys stored in the persistent storage are totallly independent from either the context provided in the function call or the context, which was provided while processing the key registration.</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>persistentStorageType</h3>
<p>Flag indicating the persistent storage the key is registered in.</p> <h3>pUuidData</h3>
<p>The UUID the key was registered in the persistent storage (TSP or connected TCS). If no key UUID is provided, thus KeyUUID is NULL, the returned array of the TSS_KM_KEYINFO2 structure contains data reflecting the whole key hierarchy starting with root key. If a certain key is UUID is provided, the returned array of TSS_KM_KEYINFO2 structures only contains data reflecting the path of the key hierarchy regarding that key. The first array entry is the key addressed by the given UUID followed by its parent key up to the root key.</p> <h3>pulKeyHierarchySize</h3>
<p>Recieves the length (number of array entries) of the ppKeyHierarchy parameter.</p> <h3>ppKeyHierarchy</h3>
<p>On successful completion of the command, this parameter points to a buffer containing the actual key hierarchy data.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Context_GetRegisteredKeysByUUID2</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.</dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_GetRegisteredKeysByUUID2</b> conforms to the Trusted Computing Group Software Specification version 1.2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3).</p>
