---
title: "globus_callout_error_type_not_registered(3)"
name: "globus_callout_error_type_not_registered"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callout_error_type_not_registered/"
description: "globus_callout_constants – Callout Constants"
---

<p>globus_callout_constants – Callout Constants</p>
<p> <br/> - Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_callout_error_t { GLOBUS_CALLOUT_ERROR_SUCCESS = 0, GLOBUS_CALLOUT_ERROR_WITH_HASHTABLE = 1, GLOBUS_CALLOUT_ERROR_OPENING_CONF_FILE = 2, GLOBUS_CALLOUT_ERROR_PARSING_CONF_FILE = 3, GLOBUS_CALLOUT_ERROR_WITH_DL = 4, GLOBUS_CALLOUT_ERROR_OUT_OF_MEMORY = 5, GLOBUS_CALLOUT_ERROR_TYPE_NOT_REGISTERED = 6, GLOBUS_CALLOUT_ERROR_CALLOUT_ERROR = 7, GLOBUS_CALLOUT_ERROR_LAST = 8 }</p><h2>Detailed Description</h2>
<p>Constants.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_callout_error_t</b></h3>
<p>Globus Callout Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_WITH_HASHTABLE </i></b></dt> 
<dd>Hash table operation failed</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_OPENING_CONF_FILE </i></b></dt> 
<dd>Failed to open configuration file</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_PARSING_CONF_FILE </i></b></dt> 
<dd>Failed to parse configuration file</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_WITH_DL </i></b></dt> 
<dd>Dynamic library operation failed</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_OUT_OF_MEMORY </i></b></dt> 
<dd>Out of memory</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_TYPE_NOT_REGISTERED </i></b></dt> 
<dd>The abstract type could not be found</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_CALLOUT_ERROR </i></b></dt> 
<dd>The callout itself returned a error</dd> 
<dt><b><i>GLOBUS_CALLOUT_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_callout from the source code.</p>
