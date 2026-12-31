---
title: "tspi_policy_setsecret(3)"
name: "tspi_policy_setsecret"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_policy_setsecret/"
description: "Tspi_Policy_SetSecret – set the authorization data of a policy object and define the handling of its retrieval"
---

<p>Tspi_Policy_SetSecret – set the authorization data of a policy object and define the handling of its retrieval</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Policy_SetSecret(TSS_HPOLICY hPolicy,        TSS_FLAG secretMode,
                                 UINT32      ulSecretLength, BYTE*    rgbSecret);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Policy_SetSecret</b> sets the authorization data for an object. This mthod also defines the handling of its retrieving. There are mand different paths as specified by the secretMode Flag.</p> <h2>PARAMETERS</h2> <h3>hPolicy</h3>
<p>The handle of the policy object.</p> <h3>secretMode</h3>
<p>Flag indicating the policy secret mode to set. Possible values are: <br/> <b>TSS_SECRET_MODE_SHA1</b> - Secret in the form of 20 bytes of SHA-1 data. The secret will not be touched by the TSP. <br/> <b>TSS_SECRET_MODE_PLAIN</b> - The data passed in will be hashed by the TSP using SHA-1. <br/> <b>TSS_SECRET_MODE_POPUP</b> - The TSP will ask for a secret by displaying a GUI pop-up window. <br/> <b>TSS_SECRET_MODE_CALLBACK</b> - The application will provide a callback function for authorization data. <br/> <b>TSS_SECRET_MODE_NONE</b> - <i>ulSecretLen</i> and <i>rgbSecret</i> are ignored and any object requiring auth assigned this policy will return an error.</p> <h3>ulSecretLength</h3>
<p>The length (in bytes) of the rgbSecret parameter.</p> <h3>rgbSecret</h3>
<p>The secret data blob.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Policy_SetSecret</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - hPolicy is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Policy_SetSecret</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_policy_flushsecret/">Tspi_Policy_FlushSecret</a></b>(3).</p>
