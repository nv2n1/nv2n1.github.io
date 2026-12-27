---

title: "globus_module_activate_array(3)"
name: "globus_module_activate_array"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_module_activate_array/"
description: "globus_module – Module Activation Management"
---

<p>globus_module – Module Activation Management</p>
<p> <br/> - Module Activation Management.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_module_descriptor_s Module Descriptor.</p><h3>Functions</h3><p>int globus_module_activate (globus_module_descriptor_t *module_descriptor) Activate a module. int globus_module_activate_array (globus_module_descriptor_t *module_array[], globus_module_descriptor_t **failed_module) Activate a group of modules. int globus_module_deactivate (globus_module_descriptor_t *module_descriptor) Deactivate a module.</p><h2>Detailed Description</h2>
<p>Module Activation Management.</p>

 <h2>Function Documentation</h2> <h3>int globus_module_activate (globus_module_descriptor_t * module_descriptor)</h3>
<p>Activate a module. Add a reference to the module named by module_descriptor to the list of activated modules. If this is the first reference to this module, its activation function will be called.</p>

<p><b>Parameters</b></p>
<p><i>module_descriptor</i> Module to activate</p> <h3>int globus_module_activate_array (globus_module_descriptor_t * module_array[], globus_module_descriptor_t ** failed_module)</h3>
<p>Activate a group of modules. Activate an NULL-terminated array of modules. If any fail to activate, all are deactivated and the error from the failed activation is returned. If nonzero is returned, and failed_module is non-NULL, it will be set to point to the 1st module which failed to activate.</p>
<p><b>Parameters</b></p>
<p><i>module_array</i> NULL-terminated array of module descriptors to activate.
<br/>
<i>failed_module</i> Pointer to set to the first module whose activation function failed.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
