---
title: "tspi_tpm_cmksetrestrictions(3)"
name: "tspi_tpm_cmksetrestrictions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_cmksetrestrictions/"
description: "Tspi_TPM_CMKSetRestrictions – set restrictions on use of delegated Certified Migratable Keys"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_CMKSetRestrictions - set restrictions on use of delegated Certified Migratable Keys</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_CMKSetRestrictions(TSS_HTPM hTPM, TSS_CMK_DELEGATE CmkDelegate);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_CMKSetRestrictions</b> is used to set restrictions on the delegated use of Certified Migratable Keys (CMKs). Use of this command cannot itself be delegated.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>CmkDelegate</h3>
<p>The <i>CmkDelegate</i> parameter is a bitmask describing the kinds of CMKs that can be used in a delegated auth session. Each bit represents a type of key. If the bit of a key type is set, then the CMK can be used in a delegated authorization session, otherwise use of that key will result in a TPM_E_INVALID_KEYUSAGE return code from the TPM.</p>
<p>The possible values of <i>CmkDelegate</i> are any combination of the following flags logically OR'd together:</p>

<dl> 
<dt><small>TSS_CMK_DELEGATE_SIGNING</small></dt> 
<dd>Allow use of signing keys.  </dd> 
<dt><small>TSS_CMK_DELEGATE_STORAGE</small></dt> 
<dd>Allow use of storage keys.  </dd> 
<dt><small>TSS_CMK_DELEGATE_BIND</small></dt> 
<dd>Allow use of binding keys.  </dd> 
<dt><small>TSS_CMK_DELEGATE_LEGACY</small></dt> 
<dd>Allow use of legacy keys.  </dd> 
<dt><small>TSS_CMK_DELEGATE_MIGRATE</small></dt> 
<dd>Allow use of migratable keys.  </dd>
</dl> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_CMKSetRestrictions</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_CMKSetRestrictions</b> conforms to the Trusted Computing Group Software Specification version 1.2 Errata A</p>
 <h2>SEE ALSO</h2>
<p><b>Tspi_TPM_CMKApproveMA</b>(3), <b>Tspi_TPM_CMKCreateTicket</b>(3), <b>Tspi_Key_CMKCreateBlob</b>(3)</p>
