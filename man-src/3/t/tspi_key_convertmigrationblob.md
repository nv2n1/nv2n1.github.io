---
title: "tspi_key_convertmigrationblob(3)"
name: "tspi_key_convertmigrationblob"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_convertmigrationblob/"
description: "Tspi_Key_ConvertMigrationBlob – create a wrapped key from a migration blob"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_Key_ConvertMigrationBlob - create a wrapped key from a migration blob</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_ConvertMigrationBlob(TSS_HKEY hKeyToMigrate,         TSS_HKEY hParentKey,
                                         UINT32   ulRandomLength,        BYTE*    rgbRandom,
                                         UINT32   ulMigrationBlobLength, BYTE*    rgbMigrationBlob);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Key_ConvertMigrationBlob</b> takes the migration blob built by <b>Tspi_Key_CreateMigrationBlob</b> using the migration scheme TSS_MS_MIGRATE and creates a normal wrapped key. The resulting normal wrapped key blob is stored in the instance associated with hKeyToMigrate and may be retrieved from that instance by <b>Tspi_GetAttribData</b>.</p>
 <h2>PARAMETERS</h2> <h3>hKeyToMigrate</h3>
<p>The handle of the key object to convert.</p> <h3>hParentKey</h3>
<p>Handle to the parent key related to the key addressed by <i>hKeyToMigrate</i>.</p> <h3>ulRandomLength</h3>
<p>Length of random data provided at the parameter <i>rgbRandom</i>.</p> <h3>rgbRandom</h3>
<p>Random data as returned together with the migration blob by the method <b>Tspi_Key_CreateMigrationBlob</b>.</p> <h3>ulMigrationBlobLength</h3>
<p>Length of the migration blob data provided at the parameter <i>rgbMigrationBlob</i>.</p> <h3>rgbMigrationBlob</h3>
<p>Migration blob data as returned by a previously called method <b>Tspi_Key_CreateMigrationBlob</b>.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Key_ConvertMigrationBlob</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hKeyToMigrate</i> or <i>hParentKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_ConvertMigrationBlob</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_loadkey/">Tspi_Key_LoadKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_unloadkey/">Tspi_Key_UnloadKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_certifykey/">Tspi_Key_CertifyKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_createmigrationblob/">Tspi_Key_CreateMigrationBlob</a></b>(3).</p>
