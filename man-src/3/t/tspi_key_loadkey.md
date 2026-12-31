---
title: "tspi_key_loadkey(3)"
name: "tspi_key_loadkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_loadkey/"
description: "Tspi_Key_LoadKey – load a key into the TPM"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Key_LoadKey - load a key into the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_LoadKey(TSS_HKEY hKey, TSS_HKEY hUnwrappingKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Key_LoadKey</b> loads the key referenced by <i>hKey</i> into the TPM.</p>
 <h2>PARAMETERS</h2> <h3>hKey</h3>
<p>The <i>hKey</i> parameter is the handle of the key object to load.</p> <h3>hUnwrappingKey</h3>
<p>The <i>hUnwrappingKey</i> parameter is the handle of the key which should be used to unwrap the key addressed by <i>hKey</i>.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Key_LoadKey</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd>Either <i>hKey</i> or <i>hUnwrappingKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_LoadKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_unloadkey/">Tspi_Key_UnloadKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_getpubkey/">Tspi_Key_GetPubKey</a></b>(3).</p>
