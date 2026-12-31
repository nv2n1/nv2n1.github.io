---
title: "tspi_context_loadkeybyuuid(3)"
name: "tspi_context_loadkeybyuuid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_loadkeybyuuid/"
description: "Tspi_Context_LoadKeyByUUID – load a key that's been registered in persistent storage."
---

<p>Tspi_Context_LoadKeyByUUID – load a key that's been registered in persistent storage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_LoadKeyByUUID(TSS_HCONTEXT hContext, TSS_FLAG persistentStorageType, 
                                      TSS_UUID     uuidData, TSS_HKEY* phKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_LoadKeyByUUID</b> creates a key object based on the information got from the manager using the UUID and loads the key into the TPM. The persistent storage provides all information to load the parent keys required to load the key associated with the given UUID.</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>persistentStorageType</h3>
<p>Flag indicating the persistent storage the key is registered in. Should be either TSS_PS_TYPE_USER ot TSS_PS_TYPE_SYSTEM.</p> <h3>uuidData</h3>
<p>The UUID of the key by which the key was registered in the persistent storage (TSP or connected TCS).</p> <h3>phKey</h3>
<p>Receives the handle of the key object representing the loaded key.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Context_LoadKeyByUUID</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER - <i>persistentStorageType</i> is not valid.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.</dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_LoadKeyByUUID</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_loadkeybyblob/">Tspi_Context_LoadKeyByBlob</a>(3)</b>, <b><a href="/docs/linux/man/3-tspi_key_loadkey/">Tspi_Key_LoadKey</a>(3)</b>.</p>
