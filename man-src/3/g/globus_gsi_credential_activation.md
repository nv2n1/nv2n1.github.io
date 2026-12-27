---

title: "globus_gsi_credential_activation(3)"
name: "globus_gsi_credential_activation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_credential_activation/"
description: "globus_gsi_credential_activation – Activation"
---

<p>globus_gsi_credential_activation – Activation</p>
<p> <br/> - Activation.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_GSI_CREDENTIAL_MODULE</code></pre><h2>Detailed Description</h2>
<p>Activation.</p>
<p>Globus GSI Credential uses standard Globus module activation and deactivation. Before any Globus GSI Credential functions are called, the following function must be called:</p>

<pre>globus_module_activate(GLOBUS_GSI_CREDENTIAL_MODULE)</pre>
<p>This function returns GLOBUS_SUCCESS if Globus GSI Credential was successfully initialized, and you are therefore allowed to subsequently call Globus GSI Credential functions. Otherwise, an error code is returned, and Globus GSI Credential functions should not be subsequently called. This function may be called multiple times.</p>

<p>To deactivate Globus GSI Credential, the following function must be called:</p>

<pre>globus_module_deactivate(GLOBUS_GSI_CREDENTIAL_MODULE)</pre>
<p>This function should be called once for each time Globus GSI Credential was activated.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_GSI_CREDENTIAL_MODULE</h3>
<p>Module descriptor</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_credential from the source code.</p>
