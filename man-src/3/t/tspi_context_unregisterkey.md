---
title: "tspi_context_unregisterkey(3)"
name: "tspi_context_unregisterkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_unregisterkey/"
description: "Tspi_Context_UnregisterKey – unregister a key from the persistent storage device."
---

<p>Tspi_Context_UnregisterKey – unregister a key from the persistent storage device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_UnregisterKey(TSS_HCONTEXT hContext, TSS_FLAG  persistentStorageType,
                                      TSS_UUID     uuidKey,  TSS_HKEY* phKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_UnregisterKey</b> provides the capabilities of the TSS Core Service or TSS Service Provider</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>persistentStorageType</h3>
<p>Flag indicating the persistent storage.</p> <h3>uuidKey</h3>
<p>The UUID of the key to be removed from the persistent storage.</p> <h3>phKey</h3>
<p>Recieves the handle of a key object containing the information from the archive.</p> <h3>pulRespDataLength</h3>
<p>Recieves the length (in bytes) of the prgbRespData parameter.</p> <h3>prgbRespData</h3>
<p>On successful completion of the command, this parameter points to the buffer containing the actual data of the specified capability. The handle of the object to be destroyed</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_UnregisterKey</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - the parameter <i>hContext</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_PS_KEY_NOTFOUND - the parameter <i>uuidKey</i> is an invalid UUID.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;trousers/tss.h&gt;
int
main(void)
{
	TSS_FLAGS	initFlags = ...;
	TSS_HKEY	hKey, hSRK;
	TSS_UUID	keyUUID = {...};
	// Create a TSP handle
	result = Tspi_Context_Create(&amp;hContext);
	if (result != TSS_SUCCESS)
		Error_Path();
	// Connect to the TCSD
	result = Tspi_Context_Connect(hContext, GLOBALSERVER);
	if (result != TSS_SUCCESS)
		Error_Path();
	// Create the Key Object
	result = Tspi_Context_CreateObject(hContext,
			TSS_OBJECT_TYPE_RSAKEY,
			initFlags, &amp;hKey);
	if (result != TSS_SUCCESS)
		Error_Path();
	// Load parent Key by UUID
	result = Tspi_Context_LoadKeyByUUID(hContext, TSS_PS_TYPE_SYSTEM,
			SRK_UUID, &amp;hSRK);
	if (result != TSS_SUCCESS)
		Error_Path();
	// Do policy/secret handling here
	result = Tspi_Key_CreateKey(hKey, hSRK, 0);
	if (result != TSS_SUCCESS)
		Error_Path();
	// Register the Key in System PS (on the TCSD's platform)
	result = Tspi_Context_RegisterKey(hContext, hKey, TSS_PS_TYPE_SYSTEM,
			keyUUID, TSS_PS_TYPE_SYSTEM,
			SRK_UUID);
	if (result != TSS_SUCCESS)
		Error_Path();
	/* ...
	 *
	 * Use the key as needed, exiting the program if necessary, reloading
	 * the key using Tspi_Context_LoadKeyByUUID() after each restart. Once
	 * the key is no longer useful, unregister it from system PS as part
	 * of clean up.
	 */
	// Unregister the Key
	result = Tspi_Context_UnregisterKey(hContext, TSS_PS_TYPE_SYSTEM,
			migratableSignUUID, &amp;hKey);
	if (result != TSS_SUCCESS)
		Error_Path();
	// exit, discarding hKey
}</pre>
 <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_UnregisterKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_createkey/">Tspi_Key_CreateKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_registerkey/">Tspi_Context_RegisterKey</a></b>(3).</p>
