---
title: "tspi_tpm_authorizemigrationticket(3)"
name: "tspi_tpm_authorizemigrationticket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_authorizemigrationticket/"
description: "Tspi_TPM_AuthorizeMigrationTicket- create the migration ticket required for the migration process."
---

<p>Tspi_TPM_AuthorizeMigrationTicket- create the migration ticket required for the migration process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_AuthorizeMigrationTicket(TSS_HTPM           hTPM,            TSS_HKEY hMigrationKey,
                                             TSS_MIGRATE_SCHEME migrationScheme, UINT32*  pulMigTicketLength,
                                             BYTE**             prgbMigTicket);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_AuthorizeMigrationTicket</b> is used by the owner to authorize a target public key for migration. This mean sthat when a system is set up, the owner can decide that all archives should be done on a particular server. Then as keys are created, the user can pick one of these servers for the target of the migration of their keys, if they wish. This provides one of the two authorizations necessary to migrate a key.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object</p> <h3>hMigrationKey</h3>
<p>Handle of the object representing the migration key.</p> <h3>migrationScheme</h3>
<p>Flag indiating the migration scheme to be used.</p> <h3>pulMigTicketLength</h3>
<p>Recieves the length (in bytes) of the prgbMigTicket parameter.</p> <h3>prgbMigTicket</h3>
<p>Recieves a pointer to thememory block containing the migration ticket blob.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_AuthorizeMigrationTicket</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd>Either <b>hTPM</b> or <b>hMigrationKey</b> is not a valid handle.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_AuthorizeMigrationTicket</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b>(none)</b>.</p>
