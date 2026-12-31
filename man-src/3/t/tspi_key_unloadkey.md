---
title: "tspi_key_unloadkey(3)"
name: "tspi_key_unloadkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_unloadkey/"
description: "Tspi_Key_UnloadKey – unload a key from the TPM"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Key_UnloadKey - unload a key from the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_UnloadKey(TSS_HKEY hKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Key_UnloadKey</b> unloads the key referenced by the given key object from the TPM. This call will result in a TPM_EvictKey operation for the specified key.</p>

 <h2>PARAMETERS</h2> <h3>hKey</h3>
<p>The <i>hKey</i> parameter is the handle of the key object to unload.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Key_UnloadKey</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_UnloadKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_loadkey/">Tspi_Key_LoadKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_getpubkey/">Tspi_Key_GetPubKey</a></b>(3).</p>
