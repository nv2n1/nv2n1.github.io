---
title: "globus_gsi_gss_assist_error_initializing_callout_handle(3)"
name: "globus_gsi_gss_assist_error_initializing_callout_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_gss_assist_error_initializing_callout_handle/"
description: "globus_gss_assist_constants – GSI GSS Assist Constants"
---

<p>globus_gss_assist_constants – GSI GSS Assist Constants</p>
<p> <br/> - Constant Definitions.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gsi_gss_assist_error_t { GLOBUS_GSI_GSS_ASSIST_ERROR_SUCCESS = 0, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_ARGUMENTS = 1, GLOBUS_GSI_GSS_ASSIST_ERROR_USER_ID_DOESNT_MATCH = 2, GLOBUS_GSI_GSS_ASSIST_ERROR_IN_GRIDMAP_NO_USER_ENTRY = 3, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_GRIDMAP = 4, GLOBUS_GSI_GSS_ASSIST_ERROR_INVALID_GRIDMAP_FORMAT = 5, GLOBUS_GSI_GSS_ASSIST_ERROR_ERRNO = 6, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_INIT = 7, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_WRAP = 8, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_TOKEN = 9, GLOBUS_GSI_GSS_ASSIST_ERROR_EXPORTING_CONTEXT = 10, GLOBUS_GSI_GSS_ASSIST_ERROR_IMPORTING_CONTEXT = 11, GLOBUS_GSI_GSS_ASSIST_ERROR_INITIALIZING_CALLOUT_HANDLE = 12, GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_CALLOUT_CONFIG = 13, GLOBUS_GSI_GSS_ASSIST_CALLOUT_ERROR = 14, GLOBUS_GSI_GSS_ASSIST_GSSAPI_ERROR = 15, GLOBUS_GSI_GSS_ASSIST_GRIDMAP_LOOKUP_FAILED = 16, GLOBUS_GSI_GSS_ASSIST_BUFFER_TOO_SMALL = 17, GLOBUS_GSI_GSS_ASSIST_ERROR_CANONICALIZING_HOSTNAME = 18, GLOBUS_GSI_GSS_ASSIST_ERROR_LAST = 19 }</p><h2>Detailed Description</h2>
<p>Constant Definitions.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_gss_assist_error_t</b></h3>
<p>GSI GSS Assist Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_SUCCESS </i></b></dt> 
<dd>Success</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_ARGUMENTS </i></b></dt> 
<dd>No user entry in gridmap file</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_USER_ID_DOESNT_MATCH </i></b></dt> 
<dd>Error user ID doesn't match</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_IN_GRIDMAP_NO_USER_ENTRY </i></b></dt> 
<dd>Error with arguments passed to function</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_GRIDMAP </i></b></dt> 
<dd>Error querying gridmap file</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_INVALID_GRIDMAP_FORMAT </i></b></dt> 
<dd>Invalid gridmap file format</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_ERRNO </i></b></dt> 
<dd>System Error</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_INIT </i></b></dt> 
<dd>Error during context initialization</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_WRAP </i></b></dt> 
<dd>Error during message wrap</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_TOKEN </i></b></dt> 
<dd>Error with token</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_EXPORTING_CONTEXT </i></b></dt> 
<dd>Error exporting context</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_IMPORTING_CONTEXT </i></b></dt> 
<dd>Error importing context</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_INITIALIZING_CALLOUT_HANDLE </i></b></dt> 
<dd>Error initializing callout handle</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_WITH_CALLOUT_CONFIG </i></b></dt> 
<dd>Error reading callout configuration</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_CALLOUT_ERROR </i></b></dt> 
<dd>Error invoking callout</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_GSSAPI_ERROR </i></b></dt> 
<dd>A GSSAPI returned an error</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_GRIDMAP_LOOKUP_FAILED </i></b></dt> 
<dd>Gridmap lookup failure</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_BUFFER_TOO_SMALL </i></b></dt> 
<dd>Caller provided insufficient buffer space for local identity</dd> 
<dt><b><i>GLOBUS_GSI_GSS_ASSIST_ERROR_CANONICALIZING_HOSTNAME </i></b></dt> 
<dd>Failed to obtain canonical host name</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gss_assist from the source code.</p>
