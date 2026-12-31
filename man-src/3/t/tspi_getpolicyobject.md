---
title: "tspi_getpolicyobject(3)"
name: "tspi_getpolicyobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_getpolicyobject/"
description: "Tspi_GetPolicyObject – get a policy object assigned to a working object"
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_GetPolicyObject - get a policy object assigned to a working object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_GetPolicyObject(TSS_HOBJECT  hObject, TSS_FLAG policyType,
                                TSS_HPOLICY* phPolicy); </code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_GetPolicyObject</b> returns a policy object currently assigned to a working object. If you determine that the policy is different from what you require, you can change the policy by creating a new one and using Tspi_Policy_AssignToObject.</p>
 <h2>PARAMETERS</h2> <h3>hObject</h3>
<p>The <i>hObject</i> parameter is the handle of the object.</p> <h3>policyType</h3>
<p>The <i>policyType</i> parameter indicates the policy type of interest. Types are TSS_POLICY_USAGE and TSS_POLICY_MIGRATION.</p> <h3>phPolicy</h3>
<p>The <i>phPolicy</i> parameter receives the handle to the assigned policy object.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_GetPolicyObject</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hContext</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_GetPolicyObject</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_gettpmobject/">Tspi_Context_GetTpmObject</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3), <b><a href="/docs/linux/man/3-tspi_setattribuint32/">Tspi_SetAttribUint32</a></b>(3), <b><a href="/docs/linux/man/3-tspi_policy_assigntoobject/">Tspi_Policy_AssignToObject</a></b>(3).</p>
