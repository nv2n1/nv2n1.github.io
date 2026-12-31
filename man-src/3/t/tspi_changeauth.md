---
title: "tspi_changeauth(3)"
name: "tspi_changeauth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_changeauth/"
description: "Tspi_ChangeAuth – change the authorization data of an entity."
---

<p>Tspi_ChangeAuth – change the authorization data of an entity.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_ChangeAuth(TSS_HOBJECT hObjectToChange, TSS_HOBJECT hParentObject,
                           TSS_HPOLICY hNewPolicy );</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_ChangeAuth </b> changes the authorization data (secret) of an entity (object) and assigns the object to the policy object. All classes using secrets provide this method for changing their authorization data.</p> <h2>PARAMETERS</h2> <h3>hObjectToChange</h3>
<p>Handle of the object to change authorization for.</p> <h3>hParentObject</h3>
<p>Handle of the parent object wrapping the object addressed by hObjectToChange.</p> <h3>hNewPolicy</h3>
<p>Handle of the policy object providing the new authorization data.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_ChangeAuth</b> returns TSS_SUCCESS on success,otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hObjectToChange</i>, or <i>hParentObject</i> are not a valid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_ChangeAuth</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_changeauthasym/">Tspi_ChangeAuthAsym</a></b>(3).</p>
