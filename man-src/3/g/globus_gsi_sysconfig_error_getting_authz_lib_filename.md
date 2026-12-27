---
title: "globus_gsi_sysconfig_error_getting_authz_lib_filename(3)"
name: "globus_gsi_sysconfig_error_getting_authz_lib_filename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_sysconfig_error_getting_authz_lib_filename/"
description: "globus_gsi_sysconfig_datatypes – Data Types"
---

<p>globus_gsi_sysconfig_datatypes – Data Types</p>
<p> <br/> - Data Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gsi_sysconfig_error_t { GLOBUS_GSI_SYSCONFIG_ERROR_SUCCESS = 0, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_DIR = 1, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_STRING = 2, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_KEY_STRING = 3, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_HOME_DIR = 4, GLOBUS_GSI_SYSCONFIG_ERROR_ERRNO = 5, GLOBUS_GSI_SYSCONFIG_ERROR_CHECKING_FILE_EXISTS = 6, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_FILENAME = 7, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_PROXY_FILENAME = 8, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_DELEG_FILENAME = 9, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CA_CERT_FILENAMES = 10, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CWD = 11, GLOBUS_GSI_SYSCONFIG_ERROR_REMOVING_OWNED_FILES = 12, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_GRIDMAP_FILENAME = 13, GLOBUS_GSI_SYSCONFIG_ERROR_CHECKING_SUPERUSER = 14, GLOBUS_GSI_SYSCONFIG_ERROR_SETTING_PERMS = 15, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_SIGNING_POLICY = 16, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_PW_ENTRY = 17, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_AUTHZ_FILENAME = 18, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_REGULAR = 19, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_DOES_NOT_EXIST = 20, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_BAD_PERMISSIONS = 21, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_OWNED = 22, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_IS_DIR = 23, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_ZERO_LENGTH = 24, GLOBUS_GSI_SYSCONFIG_INVALID_ARG = 25, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_HAS_LINKS = 26, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_HAS_CHANGED = 27, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_AUTHZ_LIB_FILENAME = 28, GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_GAA_FILENAME = 29, GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_DIR = 30, GLOBUS_GSI_SYSCONFIG_ERROR_LAST = 31 } enum globus_gsi_proxy_file_type_t { GLOBUS_PROXY_FILE_INPUT, GLOBUS_PROXY_FILE_OUTPUT }</p><h2>Detailed Description</h2>
<p>Data Types.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gsi_proxy_file_type_t</b></h3>
<p>Enumerator used to keep track of input/output types of filenames</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_PROXY_FILE_INPUT </i></b></dt> 
<dd>The proxy filename is intended for reading (it should already exist)</dd> 
<dt><b><i>GLOBUS_PROXY_FILE_OUTPUT </i></b></dt> 
<dd>The proxy filename is intended for writing (it does not need to exist)</dd>
</dl> <h3>enum <b>globus_gsi_sysconfig_error_t</b></h3>
<p>GSI System Config Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_SUCCESS </i></b></dt> 
<dd>Success - never used</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_DIR </i></b></dt> 
<dd>Unable to determine trusted certificates directory</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_STRING </i></b></dt> 
<dd>Error while generating certificate filename</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_KEY_STRING </i></b></dt> 
<dd>Error while generating private key filename</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_HOME_DIR </i></b></dt> 
<dd>Unable to determine user's home directory</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_ERRNO </i></b></dt> 
<dd>System Error -- see underlying error for details</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_CHECKING_FILE_EXISTS </i></b></dt> 
<dd>Unable to determine whether file exists</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CERT_FILENAME </i></b></dt> 
<dd>Unable to determine the location of the certificate file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_PROXY_FILENAME </i></b></dt> 
<dd>Unable to determine the location of the proxy file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_DELEG_FILENAME </i></b></dt> 
<dd>Unable to determine the location of the delegated proxy file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CA_CERT_FILENAMES </i></b></dt> 
<dd>Unable to generate a list of CA certificate filenames</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_CWD </i></b></dt> 
<dd>Error while discovering the current working directory</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_REMOVING_OWNED_FILES </i></b></dt> 
<dd>Failed to remove all proxy files</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_GRIDMAP_FILENAME </i></b></dt> 
<dd>Unable to determine the location of the grid map file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_CHECKING_SUPERUSER </i></b></dt> 
<dd>Failure while checking whether the current user is the super user</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_SETTING_PERMS </i></b></dt> 
<dd>Error while trying to set file permissions</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_SIGNING_POLICY </i></b></dt> 
<dd>Unable to determine the location of a signing policy file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_PW_ENTRY </i></b></dt> 
<dd>Could not find password entry for user</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_AUTHZ_FILENAME </i></b></dt> 
<dd>Failed to locate the authorization callout configuration file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_REGULAR </i></b></dt> 
<dd>File is not a regular file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_DOES_NOT_EXIST </i></b></dt> 
<dd>File does not exist</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_BAD_PERMISSIONS </i></b></dt> 
<dd>File has incorrect permissions for operation</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_OWNED </i></b></dt> 
<dd>File is not owned by current user</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_IS_DIR </i></b></dt> 
<dd>File is a directory</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_ZERO_LENGTH </i></b></dt> 
<dd>File has zero length</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_INVALID_ARG </i></b></dt> 
<dd>Invalid argument</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_HAS_LINKS </i></b></dt> 
<dd>File has more than one link</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_HAS_CHANGED </i></b></dt> 
<dd>File has changed in the meantime</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_AUTHZ_LIB_FILENAME </i></b></dt> 
<dd>Failed to locate the authorization callout library configuration file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_GETTING_GAA_FILENAME </i></b></dt> 
<dd>Failed to locate the GAA configuration file</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_FILE_NOT_DIR </i></b></dt> 
<dd>File is not a directory</dd> 
<dt><b><i>GLOBUS_GSI_SYSCONFIG_ERROR_LAST </i></b></dt> 
<dd>Last marker - never used</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_sysconfig from the source code.</p>
