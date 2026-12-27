---

title: "globus_module_print_activated_versions(3)"
name: "globus_module_print_activated_versions"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_module_print_activated_versions/"
description: "globus_module.h – Reference Counting Module Activation and Deactivation."
---

<p>globus_module.h – Reference Counting Module Activation and Deactivation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_error_generic.h'
#include &lt;stdio.h&gt;</code></pre><h3>Data Structures</h3><p>struct globus_module_descriptor_s Module Descriptor.</p><h3>Typedefs</h3><pre><code>typedef int(* globus_module_deactivate_proxy_cb_t) (globus_module_descriptor_t *module_descriptor, void *user_arg)</code></pre><h3>Functions</h3><pre><code>int globus_module_activate (globus_module_descriptor_t *module_descriptor)
Activate a module. int globus_module_activate_array (globus_module_descriptor_t *modules[], globus_module_descriptor_t **failed_module)
Activate a group of modules. int globus_module_deactivate (globus_module_descriptor_t *module_descriptor)
Deactivate a module. int globus_module_activate_proxy (globus_module_descriptor_t *module_descriptor, globus_module_deactivate_proxy_cb_t deactivate_cb, void *user_arg)
void globus_module_setenv (const char *name, const char *value)
char * globus_module_getenv (const char *name)
void * globus_module_get_module_pointer (globus_module_descriptor_t *)
int globus_module_get_version (globus_module_descriptor_t *module_descriptor, globus_version_t *version)
void globus_module_print_version (globus_module_descriptor_t *module_descriptor, FILE *stream, globus_bool_t verbose)
void globus_module_print_activated_versions (FILE *stream, globus_bool_t verbose)
void globus_version_print (const char *name, const globus_version_t *version, FILE *stream, globus_bool_t verbose)</code></pre><h2>Detailed Description</h2>
<p>Reference Counting Module Activation and Deactivation.</p>

 <h2>Typedef Documentation</h2> <h3>typedef int(* globus_module_deactivate_proxy_cb_t) (globus_module_descriptor_t *module_descriptor, void *user_arg)</h3>
<p>module must be deactivated in this call with module_descriptor-&gt;deactivation_func(); (be sure module_descriptor-&gt;deactivation_func is !NULL)</p> <h2>Function Documentation</h2> <h3>int globus_module_activate_proxy (globus_module_descriptor_t * module_descriptor, <b>globus_module_deactivate_proxy_cb_t</b> deactivate_cb, void * user_arg)</h3>
<p>this call registers a callback to be called to handle deactivation when <b>globus_module_deactivate()</b> or globus_module_deactivate_all() is called</p>

<p>The callback is only respected for the first call to activate this module. The purpose of these proxy calls is to allow 'private' module descriptors that are activated by some other user function, but may still be affected by deactivate_all().</p> <h3>void * globus_module_get_module_pointer (globus_module_descriptor_t * structptr)</h3>
<p>Get a module pointer</p> <h3>int globus_module_get_version (globus_module_descriptor_t * module_descriptor, globus_version_t * version)</h3>
<p>get version associated with module</p>

<p>This function copies the version structure associated with the module into 'version'.</p>

<p><b>Parameters</b></p>
<p><i>module_descriptor</i> pointer to a module descriptor (module does NOT need to be activated)
<br/>
<i>version</i> pointer to storage for a globus_version_t. The version will be copied into this</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_SUCCESS</li> <li>GLOBUS_FAILURE if there is no version associated with this module (module-&gt;version == null)</li>
</ul> <h3>char * globus_module_getenv (const char * name)</h3>
<p>Get the value of an environment variable</p> <h3>void globus_module_print_activated_versions (FILE * stream, <b>globus_bool_t</b> verbose)</h3>
<p>print all activated modules' versions</p>

<p>This function prints all activated modules' version info using the standard form provided by globus_version_print</p>

<p><b>Parameters</b></p>
<p><i>stream</i> stream to print on (stdout, stderr, etc)
<br/>
<i>verbose</i> If GLOBUS_TRUE, then all available version info is printed (ex: globus_module: 1.1 (1013708618-5)) else, only the major.minor is printed (ex: globus_module: 1.1)</p> <h3>void globus_module_print_version (globus_module_descriptor_t * module_descriptor, FILE * stream, <b>globus_bool_t</b> verbose)</h3>
<p>print module's version</p>

<p>This function prints a modules version info using the standard form provided by globus_version_print</p>

<p><b>Parameters</b></p>
<p><i>module_descriptor</i> pointer to a module descriptor (module does NOT need to be activated)
<br/>
<i>stream</i> stream to print on (stdout, stderr, etc)
<br/>
<i>verbose</i> If GLOBUS_TRUE, then all available version info is printed (ex: globus_module: 1.1 (1013708618-5)) else, only the major.minor is printed (ex: globus_module: 1.1)</p> <h3>void globus_module_setenv (const char * name, const char * value)</h3>
<p>set an environment variable</p> <h3>void globus_version_print (const char * name, const globus_version_t * version, FILE * stream, <b>globus_bool_t</b> verbose)</h3>
<p>print version structure</p>

<p>This function provides a stand way of printing version information The version is printed to stream with the following form: name: major.minor if verbose = false name: major.minor.timestamp-branch_id if verbose = true</p>

<p>In either case, if name is NULL, then only the numerical version will be printed.</p>

<p><b>Parameters</b></p>
<p><i>name</i> A string to prefix the version. May be NULL
<br/>
<i>version</i> The version structure containing the info to print. (May be NULL, although pointless to do so)
<br/>
<i>stream</i> stream to print on (stdout, stderr, etc)
<br/>
<i>verbose</i> If GLOBUS_TRUE, then all available version info is printed (ex: globus_module: 1.1 (1013708618-5)) else, only the major.minor is printed (ex: globus_module: 1.1)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
