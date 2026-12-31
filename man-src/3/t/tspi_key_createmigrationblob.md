---
title: "tspi_key_createmigrationblob(3)"
name: "tspi_key_createmigrationblob"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_key_createmigrationblob/"
description: "Tspi_Key_CreateMigrationBlob – create a key blob suitable for migrating to another TPM."
---

<p>Tspi_Key_CreateMigrationBlob – create a key blob suitable for migrating to another TPM.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Key_CreateMigrationBlob(TSS_HKEY hKeyToMigrate,          TSS_HKEY hParentKey,
                                        UINT32   ulMigTicketLength,      BYTE*    rgbMigTicket,
                                        UINT32*  pulRandomLength,        BYTE**   prgbRandom,
                                        UINT32*  pulMigrationBlobLength, BYTE**   prgbMigrationBlob);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Key_CreateMigrationBlob</b> returns a key blob containing an encrypted section, which will be different depending on the migration scheme indicated within the migration ticket previously created by the method Tspi_TPM_AuthorizeMigrationTicket().</p> <h2>PARAMETERS</h2> <h3>hKeyToMigrate</h3>
<p>Handle of the key object to migrate.</p> <h3>hParentKey</h3>
<p>Handle to the parent key related to the key addressed by hKeyToMigrate.</p> <h3>ulMigTicketLength</h3>
<p>The length (in bytes) of the rgbMigTickey parameter.</p> <h3>rgbMigTicket</h3>
<p>Pointer to memory containing the migration ticket (migration public key and its authorization digest).</p> <h3>pulRandomLength</h3>
<p>On successful completion this parameter returns the random data length returned at the parameter prgbRandom.</p> <h3>prgbRandom</h3>
<p>On successful completion this parameter returns the random data.</p> <h3>pulMigrationBlobLength</h3>
<p>On successful completion this parameter returns the length of the migration blob data returned at the parameter prgbMigrationBlob.</p> <h3>prgbMigrationBlob</h3>
<p>On successful completion this parameter returns the migration data blob.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Key_CreateMigrationBlob</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hKeyToMigrate</i>, <i>hParentKey</i> or <i>rgbMigTicket</i> are invalid parameters.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER - One of the passed parameters is wrong.</small></dt> 
 
<dt><small>TSS_E_KEY_NO_MIGRATION_POLICY - No migration policy picked.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Key_CreateMigrationBlob</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_createkey/">Tspi_Key_CreateKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_certifykey/">Tspi_Key_CertifyKey</a></b>(3).</p>
