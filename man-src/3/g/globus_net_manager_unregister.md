---

title: "globus_net_manager_unregister(3)"
name: "globus_net_manager_unregister"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_unregister/"
description: "globus_net_manager – Net Manager"
---

<p>globus_net_manager – Net Manager</p>
<p> <br/> - Net Manager API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Attributes Net Manager Attribute Management Functions. Context Net Manager Context Management Functions. Net Manager Data Types Net Manager Data Types. Function Signatures Net Manager Function Signatures. Python Module Net Manager Python Module. Globus XIO Net Manager Driver Net Manager XIO Driver.</p><h3>Macros</h3><pre><code>#define GLOBUS_NET_MANAGER_MODULE
Module descriptor.</code></pre><h3>Functions</h3><p>globus_result_t globus_net_manager_register (globus_net_manager_t *manager, globus_module_descriptor_t *module) Register a network manager. globus_result_t globus_net_manager_unregister (globus_net_manager_t *manager) Unregister a network manager.</p><h2>Detailed Description</h2>
<p>Net Manager API.</p>
<p>This API defines the plug-in points for network manager functionality, as well as functions for registering a particular network manager implementation so that it can be invoked during network events.</p>

<p>To implement a network manager, define a struct <b>globus_net_manager_s</b> with the functions you want called, and register it by calling <b>globus_net_manager_register()</b>. More details are included in <b>globus_net_manager_tutorial</b></p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_NET_MANAGER_MODULE</h3>
<p>Module descriptor. The Globus Net Manager uses Grid Community Toolkit module activation and deactivation. Before any Net Manager functions can be called, the module must be activated, like this:</p>

<pre>globus_module_activate(GLOBUS_NET_MANAGER_MODULE);
</pre>
<p>This function returns GLOBUS_SUCCESS if the library is successfully initialized. Otherwise, an error code is returned, and Net Manager functions should not be subsequently called.</p>

<p>Activations are reference counted, so it is safe to activate the module multiple times or in different modules.</p>

<p>To deactivate Net Manager, call</p>

<pre>globus_module_deactivate(GLOBUS_NET_MANAGER_MODULE);</pre>
<p>This function should be done once for each time the Net Manager was activated.</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_net_manager_register (<b>globus_net_manager_t</b> * manager, globus_module_descriptor_t * module)</h3>
<p>Register a network manager. The <b>globus_net_manager_register()</b> function adds this network manager to those which will be called by the network manager interface when network events occur. This is typically called by the network manager when its module is activated.</p>
<p><b>Parameters</b></p>
<p><i>manager</i> Manager information to register.
<br/>
<i>module</i> Module descriptor to register. Use GlobusExtensionMyModule(module name)</p> <h3>globus_result_t globus_net_manager_unregister (<b>globus_net_manager_t</b> * manager)</h3>
<p>Unregister a network manager. The <b>globus_net_manager_unregister()</b> function removes this network manager from those which will be called by the network manager interface when network events occur. This is typically called by the network manager when its module is deactivated.</p>
<p><b>Parameters</b></p>
<p><i>manager</i> Manager information to unregister.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
