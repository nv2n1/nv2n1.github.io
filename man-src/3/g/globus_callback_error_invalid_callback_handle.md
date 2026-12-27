---
title: "globus_callback_error_invalid_callback_handle(3)"
name: "globus_callback_error_invalid_callback_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callback_error_invalid_callback_handle/"
description: "globus_callback – Globus Callback"
---

<p>globus_callback – Globus Callback</p>
<p> <br/> - Globus Callback Function Interface.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Globus Callback API Globus Callback API. Globus Callback Spaces Globus Callback Spaces. Globus Callback Signal Handling Globus Callback Signal Handling.</p><h3>Macros</h3><pre><code>#define GLOBUS_CALLBACK_MODULE
Module descriptor. #define GLOBUS_POLL_MODULE
Module descriptor.</code></pre><h3>Typedefs</h3><pre><code>typedef int globus_callback_handle_t
Periodic callback handle. typedef int globus_callback_space_t
Callback space handle. typedef struct globus_l_callback_space_attr_s * globus_callback_space_attr_t
Callback space attribute.</code></pre><h3>Enumerations</h3><p>enum globus_callback_error_type_t { GLOBUS_CALLBACK_ERROR_INVALID_CALLBACK_HANDLE = 1024, GLOBUS_CALLBACK_ERROR_INVALID_SPACE, GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC, GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT, GLOBUS_CALLBACK_ERROR_ALREADY_CANCELED, GLOBUS_CALLBACK_ERROR_NO_ACTIVE_CALLBACK } Error types.</p><h2>Detailed Description</h2>
<p>Globus Callback Function Interface.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_CALLBACK_MODULE</h3>
<p>Module descriptor. Module descriptor for for globus_callback module. Must be activated before any of the following api is called.</p>

<p>Note: You would not normally activate this module directly. Activating the GLOBUS_COMMON_MODULE will in turn activate this also.</p> <h3>#define GLOBUS_POLL_MODULE</h3>
<p>Module descriptor.</p>
<p><b>Deprecated</b></p>  <p>Backward compatible name</p> <h2>Typedef Documentation</h2> <h3>typedef int <b>globus_callback_handle_t</b></h3>
<p>Periodic callback handle. This handle can be copied or compared, and represented as NULL with GLOBUS_NULL_HANDLE</p> <h3>typedef struct globus_l_callback_space_attr_s* <b>globus_callback_space_attr_t</b></h3>
<p>Callback space attribute. This handle can be copied and represented as NULL with GLOBUS_NULL</p> <h3>typedef int <b>globus_callback_space_t</b></h3>
<p>Callback space handle. This handle can be copied or compared and represented as NULL with GLOBUS_NULL_HANDLE</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_callback_error_type_t</b></h3>
<p>Error types. Possible error types returned by the api in this module. You can use the error API to check results against these types.</p>

<p><b>See also</b></p>
<p><b>Error Handling Helpers</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_INVALID_CALLBACK_HANDLE </i></b></dt> 
<dd>The callback handle is not valid or it has already been destroyed</dd> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_INVALID_SPACE </i></b></dt> 
<dd>The space handle is not valid or it has already been destroyed</dd> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC </i></b></dt> 
<dd>Could not allocate memory for an internal structure</dd> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT </i></b></dt> 
<dd>One of the arguments is NULL or out of range</dd> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_ALREADY_CANCELED </i></b></dt> 
<dd>Attempt to unregister callback again</dd> 
<dt><b><i>GLOBUS_CALLBACK_ERROR_NO_ACTIVE_CALLBACK </i></b></dt> 
<dd>Attempt to retrieve info about a callback not in callers's stack</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
