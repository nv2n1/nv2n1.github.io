---

title: "globus_extension_register_builtin(3)"
name: "globus_extension_register_builtin"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_extension_register_builtin/"
description: "globus_extension.h – Globus Extension Modules."
---

<p>globus_extension.h – Globus Extension Modules.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common_include.h'
#include 'globus_module.h'
#include 'globus_hashtable.h'</code></pre><h3>Macros</h3><pre><code>#define GlobusExtensionDefineModule(name)</code></pre><h3>Functions</h3><pre><code>int globus_extension_activate (const char *extension_name)
void * globus_extension_lookup (globus_extension_handle_t *handle, globus_extension_registry_t *registry, void *symbol)
int globus_extension_register_builtin (const char *extension_name, globus_module_descriptor_t *module_descriptor)</code></pre><h2>Detailed Description</h2>
<p>Globus Extension Modules.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GlobusExtensionDefineModule( name)</h3>
<p><b>Value:</b></p>
<pre>    globus_module_descriptor_t name##_module</pre>

<p>Declare your module with the following.</p>

<p>Ex: <b>GlobusExtensionDefineModule(my_module)</b> = { &quot;my_module&quot;, globus_l_my_module_activate, globus_l_my_module_deactivate, NULL, NULL, &amp;local_version };</p> <h2>Function Documentation</h2> <h3>int globus_extension_activate (const char * extension_name)</h3>
<p>loads the shared library 'lib<b>extension_name</b>_<b>flavor</b>.so' from $GLOBUS_LOCATION/lib (or other location in LD_LIBRARY_PATH and activates the module defined within.</p>

<p>In the future, a configuration file will be supported allowing arbitrary extension names to be mapped to a specific library name.</p>

<p>Also, when builtin (compiled in) extensions are supported, this will activate those directly without needing to load the library.</p>

<p>Search order:</p>
<dl> 
<dt>•</dt> 
<dd><b>extension_name</b> in mappings hash XXX not implemented</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>mapped name in builtin hash XXX not implemented</dd> 
<dt> •</dt> 
<dd>mapped name in dll hash XXX not implemented</dd> 
<dt> •</dt> 
<dd>load mapped name XXX not implemented</dd>
</dl>
<ul> <li><b>extension_name</b> in builtin hash</li> <li><b>extension_name</b> in dll hash</li> <li>load library if(strchr(<b>extension_name</b>, '/'))</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>concatenate / + dirname(<b>extension_name</b>) + /lib + basename(<b>extension_name</b>) + _&lt;flavor&gt;.so to $GLOBUS_LOCATION/lib and each search path in mappings file XXX not implemented (eg, for <b>extension_name</b> == wsrf/services/CounterService, load $GLOBUS_LOCATION/lib/wsrf/services/libCounterService_gcc32dbg.so)</dd> 
<dt> •</dt> 
<dd>lib + basename(<b>entension_name</b>) + _<b>flavor</b>.so subject to LD_LIBRARY_PATH else</dd> 
<dt> •</dt> 
<dd>load lib<b>extension_name</b>_<b>build_flavor</b> subject to LD_LIBRARY_PATH</dd>
</dl> <h3>void * globus_extension_lookup (globus_extension_handle_t * handle, globus_extension_registry_t * registry, void * symbol)</h3>
<p>Get the datum associated with symbol in this registry.</p>

<p>You MUST call globus_extension_release() when you are done using the data. the lookup() and release() calls handle the reference counting that prevents an extension from being unloaded while things it provides are being used. Do NOT call release() until you are done accessing the data from * the lookup() call.</p>

<p>release() could potentially block as a result of module deactivation and unloading. ensuring that globus_extension_deactivate() is not called with outstanding references will prevent that.</p>

<p>symbol is a char * by default. the key can be changed by calling globus_extension_registry_set_hashing() before it is accessed.</p> <h3>int globus_extension_register_builtin (const char * extension_name, globus_module_descriptor_t * module_descriptor)</h3>
<p>hopefully in the future, these functions will only be needed by generated code</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
