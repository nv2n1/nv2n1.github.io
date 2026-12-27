---
title: "globus_gsi_proxy_error_with_cred_handle_attrs(3)"
name: "globus_gsi_proxy_error_with_cred_handle_attrs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_proxy_error_with_cred_handle_attrs/"
description: "globus_gsi_proxy_constants – Proxy Constants"
---

<p>globus_gsi_proxy_constants – Proxy Constants</p>
<p> <br/> - Proxy Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gsi_proxy_error_t { GLOBUS_GSI_PROXY_ERROR_SUCCESS = 0, GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE = 1, GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE_ATTRS = 2, GLOBUS_GSI_PROXY_ERROR_WITH_PROXYCERTINFO = 3, GLOBUS_GSI_PROXY_ERROR_WITH_PROXYPOLICY = 4, GLOBUS_GSI_PROXY_ERROR_WITH_PATHLENGTH = 5, GLOBUS_GSI_PROXY_ERROR_WITH_X509_REQ = 6, GLOBUS_GSI_PROXY_ERROR_WITH_X509 = 7, GLOBUS_GSI_PROXY_ERROR_WITH_X509_EXTENSIONS = 8, GLOBUS_GSI_PROXY_ERROR_WITH_PRIVATE_KEY = 9, GLOBUS_GSI_PROXY_ERROR_WITH_BIO = 10, GLOBUS_GSI_PROXY_ERROR_WITH_CREDENTIAL = 11, GLOBUS_GSI_PROXY_ERROR_WITH_CRED_HANDLE = 12, GLOBUS_GSI_PROXY_ERROR_WITH_CRED_HANDLE_ATTRS = 13, GLOBUS_GSI_PROXY_ERROR_ERRNO = 14, GLOBUS_GSI_PROXY_ERROR_SETTING_HANDLE_TYPE = 15, GLOBUS_GSI_PROXY_INVALID_PARAMETER = 16, GLOBUS_GSI_PROXY_ERROR_SIGNING = 17, GLOBUS_GSI_PROXY_ERROR_LAST = 18 }</p><h2>Detailed Description</h2>
<p>Proxy Constants.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_proxy_error_t</b></h3>
<p>Proxy Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE </i></b></dt> 
<dd>Invalid proxy handle state</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_HANDLE_ATTRS </i></b></dt> 
<dd>Invalid proxy handle attributes state</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_PROXYCERTINFO </i></b></dt> 
<dd>Error with ASN.1 proxycertinfo structure</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_PROXYPOLICY </i></b></dt> 
<dd>Error with ASN.1 proxypolicy structure</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_PATHLENGTH </i></b></dt> 
<dd>Error with proxy path length</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_X509_REQ </i></b></dt> 
<dd>Error with the X.509 request structure</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_X509 </i></b></dt> 
<dd>Error with X.509 structure</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_X509_EXTENSIONS </i></b></dt> 
<dd>Error with X.509 extensions</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_PRIVATE_KEY </i></b></dt> 
<dd>Error with private key</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_BIO </i></b></dt> 
<dd>Error with OpenSSL's BIO handle</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_CREDENTIAL </i></b></dt> 
<dd>Error with credential</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_CRED_HANDLE </i></b></dt> 
<dd>Error with credential handle</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_WITH_CRED_HANDLE_ATTRS </i></b></dt> 
<dd>Error with credential handle attributes</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_ERRNO </i></b></dt> 
<dd>System error</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_SETTING_HANDLE_TYPE </i></b></dt> 
<dd>Unable to set proxy type</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_INVALID_PARAMETER </i></b></dt> 
<dd>Invalid function parameter</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_SIGNING </i></b></dt> 
<dd>A error occurred while signing the proxy certificate</dd> 
<dt><b><i>GLOBUS_GSI_PROXY_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_proxy_core from the source code.</p>
