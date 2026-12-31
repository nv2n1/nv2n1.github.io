---
title: "tspi_changeauthasym(3)"
name: "tspi_changeauthasym"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_changeauthasym/"
description: "Tspi_ChangeAuthAsym – change the authorization data of an entity using asymmetric change protocol."
---

<p>Tspi_ChangeAuthAsym – change the authorization data of an entity using asymmetric change protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_ChangeAuthAsym(TSS_HOBJECT hObjectToChange, TSS_HOBJECT hParentObject,
                               TSS_HKEY    hIdentKey,       TSS_HPOLICY hNewPolicy);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_ChangeAuthAsym</b> changes the authorization data (secret) of an entity (object) utilizing the asymmetric change protocol and assigns the object to the policy object. All classes using secrets provide this method for changing their authorization data. This method changes the authorization data of an object ensuring that the parent of the object does not get knowledge of the new secret.</p> <h2>PARAMETERS</h2> <h3>hObjectToChange</h3>
<p>Handle of the object the authorization data should be changed.</p> <h3>hParentObject</h3>
<p>Handle of the parent object wrapping the object addressed by <i>hObjectToChange</i>.</p> <h3>hIdentKey</h3>
<p>Handle of the identity key object required to proof the internally created temporary key.</p> <h3>hNewPolicy</h3>
<p>Handle of the policy object providing the new authorization data.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_ChangeAuthAsym</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hObjectToChange</i>, <i>hParentObject</i>, or <i>hIdentKey</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_ChangeAuthAsym</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_changeauth/">Tspi_ChangeAuth</a></b>(3).</p>
