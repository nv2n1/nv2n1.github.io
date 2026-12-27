---
title: "globus_gsi_callback_error_mixing_different_proxy_types(3)"
name: "globus_gsi_callback_error_mixing_different_proxy_types"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_callback_error_mixing_different_proxy_types/"
description: "globus_gsi_callback_constants – GSI Callback Constants"
---

<p>globus_gsi_callback_constants – GSI Callback Constants</p>
<p> <br/> - GSI Callback Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gsi_callback_error_t { GLOBUS_GSI_CALLBACK_ERROR_SUCCESS = 0, GLOBUS_GSI_CALLBACK_ERROR_VERIFY_CRED = 1, GLOBUS_GSI_CALLBACK_ERROR_CERT_NOT_YET_VALID = 2, GLOBUS_GSI_CALLBACK_ERROR_CANT_GET_LOCAL_CA_CERT = 3, GLOBUS_GSI_CALLBACK_ERROR_CERT_HAS_EXPIRED = 4, GLOBUS_GSI_CALLBACK_ERROR_INVALID_PROXY = 5, GLOBUS_GSI_CALLBACK_ERROR_LIMITED_PROXY = 6, GLOBUS_GSI_CALLBACK_ERROR_INVALID_CRL = 7, GLOBUS_GSI_CALLBACK_ERROR_REVOKED_CERT = 8, GLOBUS_GSI_CALLBACK_ERROR_MIXING_DIFFERENT_PROXY_TYPES = 9, GLOBUS_GSI_CALLBACK_ERROR_WITH_SIGNING_POLICY = 10, GLOBUS_GSI_CALLBACK_ERROR_OLD_GAA = 11, GLOBUS_GSI_CALLBACK_ERROR_CALLBACK_DATA = 12, GLOBUS_GSI_CALLBACK_ERROR_ERRNO = 13, GLOBUS_GSI_CALLBACK_ERROR_CERT_CHAIN = 14, GLOBUS_GSI_CALLBACK_ERROR_WITH_CALLBACK_DATA_INDEX = 15, GLOBUS_GSI_CALLBACK_ERROR_PROXY_PATH_LENGTH_EXCEEDED = 16, GLOBUS_GSI_CALLBACK_ERROR_LAST = 18 }</p><h2>Detailed Description</h2>
<p>GSI Callback Constants.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_callback_error_t</b></h3>
<p>GSI Callback Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_VERIFY_CRED </i></b></dt> 
<dd>Error verifying credential</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_CERT_NOT_YET_VALID </i></b></dt> 
<dd>The certificate is not yet valid</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_CANT_GET_LOCAL_CA_CERT </i></b></dt> 
<dd>Unable to discover a local trusted CA for a given certificate</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_CERT_HAS_EXPIRED </i></b></dt> 
<dd>The certificate has expired</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_INVALID_PROXY </i></b></dt> 
<dd>The proxy format is invalid</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_LIMITED_PROXY </i></b></dt> 
<dd>Limited proxies are not accepted</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_INVALID_CRL </i></b></dt> 
<dd>Invalid CRL</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_REVOKED_CERT </i></b></dt> 
<dd>The certificate has been revoked</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_MIXING_DIFFERENT_PROXY_TYPES </i></b></dt> 
<dd>The cert chain contains both legacy on RFC compliant proxies</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_WITH_SIGNING_POLICY </i></b></dt> 
<dd>Could not verify certificate chain against the signing policy for the issuing CA</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_OLD_GAA </i></b></dt> 
<dd>OldGAA error</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_CALLBACK_DATA </i></b></dt> 
<dd>Error with the callback data structure</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_ERRNO </i></b></dt> 
<dd>System error</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_CERT_CHAIN </i></b></dt> 
<dd>Error setting or getting the cert chain from callback data</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_WITH_CALLBACK_DATA_INDEX </i></b></dt> 
<dd>Error getting callback data index</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_PROXY_PATH_LENGTH_EXCEEDED </i></b></dt> 
<dd>Exceeded the path length specified in the proxy cert info extension</dd> 
<dt><b><i>GLOBUS_GSI_CALLBACK_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_callback from the source code.</p>
