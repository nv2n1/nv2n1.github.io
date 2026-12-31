---
title: "tspi_policy_assigntoobject(3)"
name: "tspi_policy_assigntoobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_policy_assigntoobject/"
description: "Tspi_Policy_AssignToObject – assign a policy to an object"
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_Policy_AssignToObject - assign a policy to an object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Policy_AssignToObject(TSS_HPOLICY hPolicy, TSS_HOBJECT hObject);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Policy_AssignToObject</b> assigns a given object to a certain policy. The object then uses its assigned policy to process an authorized TPM command. When each new object is initialized, it is assigned to the default policy, which is created when a context object is created. When an object is assigned to a policy, a reference is added to the list of assigned objects stored in the policy, and a reference to the policy is stored in the object by internal object functions.</p>
 <h2>PARAMETERS</h2> <h3>hPolicy</h3>
<p>The <i>hPolicy</i> parameter is the handle of the policy object to be assigned to.</p> <h3>hObject</h3>
<p>The <i>hObject</i> parameter is the object that will be assigned to <i>hPolicy</i>.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Policy_AssignToObject</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hPolicy</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Policy_AssignToObject</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_policy_setsecret/">Tspi_Policy_SetSecret</a></b>(3), <b><a href="/docs/linux/man/3-tspi_policy_flushsecret/">Tspi_Policy_FlushSecret</a></b>(3).</p>
