---
title: "tspi_context_getkeybyuuid(3)"
name: "tspi_context_getkeybyuuid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_getkeybyuuid/"
description: "Tspi_Context_GetKeyByUUID – get a handle to a key registered in persistent storage."
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_Context_GetKeyByUUID - get a handle to a key registered in persistent storage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_GetKeyByUUID(TSS_HCONTEXT hContext, TSS_FLAG  persistentStorageType,
                                     TSS_UUID     uuidData, TSS_HKEY* phKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_GetKeyByUUID</b> searches the Persistent Storage database for a registered key using the given UUID. It then creates a key object initialized to the found data and returns a handle to the key object.</p>
 <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The <i>hContext</i> parameter is the handle of the context object.</p> <h3>persistentStorageType</h3>
<p>The <i>persistentStorageType</i> parameter indicates the persistent storage the key is registered in.</p> <h3>uuidData</h3>
<p>The <i>uuidData</i> parameter is the UUID by which the key is registered in persistent storage.</p> <h3>phKey</h3>
<p>The <i>phKey</i> parameter receives the handle of the key object representing the key.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_GetKeyByUUID</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hContext</i> is an invalid handle.  </dd> 
<dt><small>TSS_E_PS_KEY_NOTFOUND</small></dt> 
<dd>The key cannot be found in the persistent storage database.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_GetKeyByUUID</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_gettpmobject/">Tspi_Context_GetTpmObject</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_getregisteredkeysbyuuid/">Tspi_Context_GetRegisteredKeysByUUID</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_getkeybypublicinfo/">Tspi_Context_GetKeyByPublicInfo</a></b>(3).</p>
