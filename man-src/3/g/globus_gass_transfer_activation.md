---

title: "globus_gass_transfer_activation(3)"
name: "globus_gass_transfer_activation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_activation/"
description: "globus_gass_transfer_activation – Activation"
---

<p>globus_gass_transfer_activation – Activation</p>
<p> <br/> - Activation.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_GASS_TRANSFER_MODULE</code></pre><h2>Detailed Description</h2>
<p>Activation.</p>
<p>The Globus GASS Transfer library uses the standard module activation and deactivation API to initialize its state. Before any GASS functions are called, the module must be activated</p>

<pre>globus_module_activate(GLOBUS_GASS_TRANSFER_MODULE);</pre>
<p>This function returns GLOBUS_SUCCESS if the GASS library was successfully initialized. This may be called multiple times.</p>

<p>To deactivate the GASS transfer library, the following must be called</p>

<pre>globus_module_deactivate(GLOBUS_GASS_TRANSFER_MODULE);</pre> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_GASS_TRANSFER_MODULE</h3>
<p>Module descriptor</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
