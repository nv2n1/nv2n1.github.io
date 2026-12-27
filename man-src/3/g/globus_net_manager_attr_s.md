---

title: "globus_net_manager_attr_s(3)"
name: "globus_net_manager_attr_s"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_attr_s/"
description: "globus_net_manager_attr_s – Net Manager Attributes."
---

<p>globus_net_manager_attr_s – Net Manager Attributes.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;globus_net_manager_attr.h&gt;</code></pre><h3>Data Fields</h3><p>char * scope char * name char * value</p><h2>Detailed Description</h2>
<p>Net Manager Attributes.</p>
<p>The <b>globus_net_manager_attr_t</b> structure defines a scoped (attribute, value) tuple. The scope in most cases is either the name of the transport driver or the &quot;globus_net_manager&quot; scope, for attributes specific to the network manager implementation.</p> <h2>Field Documentation</h2> <h3>char* globus_net_manager_attr_s::name</h3>
<p>Name of the attribute</p> <h3>char* globus_net_manager_attr_s::scope</h3>
<p>Scope of the attribute</p> <h3>char* globus_net_manager_attr_s::value</h3>
<p>Value of the attribute</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
