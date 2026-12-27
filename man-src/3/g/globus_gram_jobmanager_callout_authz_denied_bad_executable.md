---
title: "globus_gram_jobmanager_callout_authz_denied_bad_executable(3)"
name: "globus_gram_jobmanager_callout_authz_denied_bad_executable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_jobmanager_callout_authz_denied_bad_executable/"
description: "globus_gram_jobmanager_callout_error_datatypes – Datatypes"
---

<p>globus_gram_jobmanager_callout_error_datatypes – Datatypes</p>
<p> <br/> - Datatypes.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gram_jobmanager_callout_error_t { GLOBUS_GRAM_JOBMANAGER_CALLOUT_BAD_CREDS = 0, GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_SYSTEM_ERROR = 1, GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED = 2, GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED_INVALID_JOB = 3, GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED_BAD_EXECUTABLE = 4, GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_LAST = 5 }</p><h2>Detailed Description</h2>
<p>Datatypes.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gram_jobmanager_callout_error_t</b></h3>
<p>GRAM Jobmanager Callout Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_BAD_CREDS </i></b></dt> 
<dd>Credentials not accepted</dd> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_SYSTEM_ERROR </i></b></dt> 
<dd>Authorization system misconfigured</dd> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED </i></b></dt> 
<dd>Authorization denied</dd> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED_INVALID_JOB </i></b></dt> 
<dd>Authorization denied - invalid job id</dd> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_AUTHZ_DENIED_BAD_EXECUTABLE </i></b></dt> 
<dd>Authorization denied - executable not allowed</dd> 
<dt><b><i>GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_job_manager_callout_error from the source code.</p>
