---
title: "globus_gsi_cred_error_with_cred_handle_attrs(3)"
name: "globus_gsi_cred_error_with_cred_handle_attrs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_cred_error_with_cred_handle_attrs/"
description: "globus_gsi_credential_constants – Credential Constants"
---

<p>globus_gsi_credential_constants – Credential Constants</p>
<p> <br/> - Credential Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gsi_cred_error_t { GLOBUS_GSI_CRED_ERROR_SUCCESS = 0, GLOBUS_GSI_CRED_ERROR_READING_PROXY_CRED = 1, GLOBUS_GSI_CRED_ERROR_READING_HOST_CRED = 2, GLOBUS_GSI_CRED_ERROR_READING_SERVICE_CRED = 3, GLOBUS_GSI_CRED_ERROR_READING_CRED = 4, GLOBUS_GSI_CRED_ERROR_WRITING_CRED = 5, GLOBUS_GSI_CRED_ERROR_WRITING_PROXY_CRED = 6, GLOBUS_GSI_CRED_ERROR_CHECKING_PROXY = 7, GLOBUS_GSI_CRED_ERROR_VERIFYING_CRED = 8, GLOBUS_GSI_CRED_ERROR_WITH_CRED = 9, GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT = 10, GLOBUS_GSI_CRED_ERROR_WITH_CRED_PRIVATE_KEY = 11, GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT_CHAIN = 12, GLOBUS_GSI_CRED_ERROR_ERRNO = 13, GLOBUS_GSI_CRED_ERROR_SYSTEM_CONFIG = 14, GLOBUS_GSI_CRED_ERROR_WITH_CRED_HANDLE_ATTRS = 15, GLOBUS_GSI_CRED_ERROR_WITH_SSL_CTX = 16, GLOBUS_GSI_CRED_ERROR_WITH_CALLBACK_DATA = 17, GLOBUS_GSI_CRED_ERROR_CREATING_ERROR_OBJ = 18, GLOBUS_GSI_CRED_ERROR_KEY_IS_PASS_PROTECTED = 19, GLOBUS_GSI_CRED_ERROR_NO_CRED_FOUND = 20, GLOBUS_GSI_CRED_ERROR_SUBJECT_CMP = 21, GLOBUS_GSI_CRED_ERROR_GETTING_SERVICE_NAME = 22, GLOBUS_GSI_CRED_ERROR_BAD_PARAMETER = 23, GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT_NAME = 24, GLOBUS_GSI_CRED_ERROR_LAST = 25 } enum globus_gsi_cred_type_t</p><h2>Detailed Description</h2>
<p>Credential Constants.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_cred_error_t</b></h3>
<p>Credential Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_READING_PROXY_CRED </i></b></dt> 
<dd>Failed to read proxy credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_READING_HOST_CRED </i></b></dt> 
<dd>Failed to read host credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_READING_SERVICE_CRED </i></b></dt> 
<dd>Failed to read service credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_READING_CRED </i></b></dt> 
<dd>Failed to read user credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WRITING_CRED </i></b></dt> 
<dd>Failed to write credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WRITING_PROXY_CRED </i></b></dt> 
<dd>Failed to write proxy credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_CHECKING_PROXY </i></b></dt> 
<dd>Error checking for proxy credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_VERIFYING_CRED </i></b></dt> 
<dd>Failed to verify credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED </i></b></dt> 
<dd>Invalid credential</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT </i></b></dt> 
<dd>Invalid certificate</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED_PRIVATE_KEY </i></b></dt> 
<dd>Invalid private key</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT_CHAIN </i></b></dt> 
<dd>Invalid certificate chain</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_ERRNO </i></b></dt> 
<dd>System error</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_SYSTEM_CONFIG </i></b></dt> 
<dd>A Globus GSI System Configuration call failed</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED_HANDLE_ATTRS </i></b></dt> 
<dd>Invalid credential handle attributes</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_SSL_CTX </i></b></dt> 
<dd>Faulty SSL context</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CALLBACK_DATA </i></b></dt> 
<dd>Faulty callback data</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_CREATING_ERROR_OBJ </i></b></dt> 
<dd>Failed to aggregate errors</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_KEY_IS_PASS_PROTECTED </i></b></dt> 
<dd>Error reading private key - the key is password protected</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_NO_CRED_FOUND </i></b></dt> 
<dd>Couldn't find credential to read</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_SUBJECT_CMP </i></b></dt> 
<dd>Credential subjects do not compare</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_GETTING_SERVICE_NAME </i></b></dt> 
<dd>Unable to obtain service name from CN entry</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_BAD_PARAMETER </i></b></dt> 
<dd>Invalid function parameter</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_WITH_CRED_CERT_NAME </i></b></dt> 
<dd>Failed to process certificate subject</dd> 
<dt><b><i>GLOBUS_GSI_CRED_ERROR_LAST </i></b></dt> 
<dd>End marker - never used</dd>
</dl> <h3>enum <b>globus_gsi_cred_type_t</b></h3>
<p>Credential Type</p>

<p>An enum representing a GSI Credential Type which holds info about the type of a particular credential. The three types of credential can be: GLOBUS_PROXY, GLOBUS_USER, or GLOBUS_HOST.</p>

<p><b>See also</b></p>
<p><b>Credential Handle Management</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_credential from the source code.</p>
