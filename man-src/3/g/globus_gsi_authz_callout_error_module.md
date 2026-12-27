---
title: "globus_gsi_authz_callout_error_module(3)"
name: "globus_gsi_authz_callout_error_module"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_authz_callout_error_module/"
description: "globus_gsi_authz_callout_error.h – GSI Authorization Callout Error API."
---

<p>globus_gsi_authz_callout_error.h – GSI Authorization Callout Error API.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common.h'</code></pre><h3>Macros</h3><pre><code>#define GLOBUS_GSI_AUTHZ_CALLOUT_ERROR_MODULE (&amp;globus_gsi_authz_callout_error_module)
Module descriptor. #define GLOBUS_GSI_AUTHZ_CALLOUT_ERROR(__RESULT, __TYPE, __ERRSTR)
Create an authorization callout error object. #define GLOBUS_GSI_AUTHZ_CALLOUT_ERRNO_ERROR(__RESULT, __ERRNO)
Create an authorization callout error object with an errno.</code></pre><h3>Enumerations</h3><p>enum globus_gsi_authz_callout_error_t { GLOBUS_GSI_AUTHZ_CALLOUT_AUTHZ_CALLOUT_ERROR = 0, GLOBUS_GSI_AUTHZ_CALLOUT_AUTHZ_DENIED_BY_CALLOUT = 1, GLOBUS_GSI_AUTHZ_CALLOUT_CONFIGURATION_ERROR = 2, GLOBUS_GSI_AUTHZ_CALLOUT_SYSTEM_ERROR = 3, GLOBUS_GSI_AUTHZ_CALLOUT_CREDENTIAL_ERROR = 4, GLOBUS_GSI_AUTHZ_CALLOUT_BAD_ARGUMENT_ERROR = 5, GLOBUS_GSI_AUTHZ_CALLOUT_ERROR_LAST = 6 } Error codes.</p><h2>Detailed Description</h2>
<p>GSI Authorization Callout Error API.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_authz_callout_error from the source code.</p>
