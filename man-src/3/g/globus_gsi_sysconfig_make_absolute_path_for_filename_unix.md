---

title: "globus_gsi_sysconfig_make_absolute_path_for_filename_unix(3)"
name: "globus_gsi_sysconfig_make_absolute_path_for_filename_unix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_sysconfig_make_absolute_path_for_filename_unix/"
description: "globus_gsi_sysconfig_unix – Functions for UNIX platforms"
---

<p>globus_gsi_sysconfig_unix – Functions for UNIX platforms</p>
<p> <br/> - Functions for UNIX platforms.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_result_t globus_gsi_sysconfig_set_key_permissions_unix (char *filename) UNIX - Set Key Permissions. globus_result_t globus_gsi_sysconfig_get_user_id_string_unix (char **user_id_string) UNIX - Get User ID. globus_result_t globus_gsi_sysconfig_get_username_unix (char **username) UNIX - Get Username. globus_result_t globus_gsi_sysconfig_get_proc_id_string_unix (char **proc_id_string) UNIX - Get Process ID. globus_result_t globus_gsi_sysconfig_make_absolute_path_for_filename_unix (char *filename, char **absolute_path) UNIX - Make Absolute Path. globus_result_t globus_gsi_sysconfig_split_dir_and_filename_unix (char *full_filename, char **dir_string, char **filename_string) UNIX - Split Directory and Filename. globus_result_t globus_gsi_sysconfig_get_current_working_dir_unix (char **working_dir) UNIX - Get Current Working Directory. globus_result_t globus_gsi_sysconfig_get_home_dir_unix (char **home_dir) UNIX - Get HOME Directory</p><p>Get the HOME Directory of the current user. Should be the $HOME environment variable. " globus_result_t globus_gsi_sysconfig_file_exists_unix (const char *filename) UNIX - File Exists. globus_result_t globus_gsi_sysconfig_dir_exists_unix (const char *filename) UNIX - Directory Exists. globus_result_t globus_gsi_sysconfig_check_keyfile_unix (const char *filename) UNIX - Check File Status for Key. globus_result_t globus_gsi_sysconfig_check_keyfile_uid_unix (const char *filename, uid_t uid) UNIX - Check File Status for Key. globus_result_t globus_gsi_sysconfig_check_certfile_unix (const char *filename) UNIX - Check File Status for Cert. globus_result_t globus_gsi_sysconfig_check_certfile_uid_unix (const char *filename, uid_t uid) UNIX - Check File Status for Cert. globus_result_t globus_gsi_sysconfig_get_cert_dir_unix (char **cert_dir) UNIX - Get Trusted CA Cert Dir. globus_result_t globus_gsi_sysconfig_get_user_cert_filename_unix (char **user_cert, char **user_key) UNIX - Get User Certificate and Key Filenames. globus_result_t globus_gsi_sysconfig_get_host_cert_filename_unix (char **host_cert, char **host_key) UNIX - Get Host Certificate and Key Filenames. globus_result_t globus_gsi_sysconfig_get_service_cert_filename_unix (char *service_name, char **service_cert, char **service_key) UNIX - Get Service Certificate and Key Filenames. globus_result_t globus_gsi_sysconfig_get_proxy_filename_unix (char **user_proxy, globus_gsi_proxy_file_type_t proxy_file_type) UNIX - Get Proxy Filename. globus_result_t globus_gsi_sysconfig_get_signing_policy_filename_unix (X509_NAME *ca_name, char *cert_dir, char **signing_policy_filename) UNIX - Get Signing Policy Filename. globus_result_t globus_gsi_sysconfig_get_ca_cert_files_unix (char *ca_cert_dir, globus_fifo_t *ca_cert_list) UNIX - Get CA Cert Filenames. globus_result_t globus_gsi_sysconfig_remove_all_owned_files_unix (char *default_filename) UNIX - Remove all proxies owned by current uid. globus_result_t globus_gsi_sysconfig_is_superuser_unix (int *is_superuser) UNIX - Check if the current user is root. globus_result_t globus_gsi_sysconfig_get_gridmap_filename_unix (char **filename) UNIX - Get the path and file name of the grid map file. globus_result_t globus_gsi_sysconfig_get_authz_conf_filename_unix (char **filename) UNIX - Get the path of authorization callback configuration. globus_result_t globus_gsi_sysconfig_get_authz_lib_conf_filename_unix (char **filename) UNIX - Get the path and file name of the authorization callback configuration file. globus_result_t globus_gsi_sysconfig_get_gaa_conf_filename_unix (char **filename) UNIX - Get the path and file name of the gaa configuration file.</p><h2>Detailed Description</h2>
<p>Functions for UNIX platforms.</p>
<p>These functions implement the UNIX version of the Globus GSI System Configuration API. <b>They should never be called directly, please use the provided platform independent defines.</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_sysconfig_check_certfile_uid_unix (const char * filename, uid_t uid)</h3>
<p>UNIX - Check File Status for Cert. This is a convenience function used to check the status of a certificate file. The desired status is the current user has ownership and read/write permissions, while group and others only have read permissions.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The name of the file to check the status of
<br/>
<i>uid</i> The user id that may be the owner of the file</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the status of the file was able to be determined. Otherwise, an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_check_certfile_unix (const char * filename)</h3>
<p>UNIX - Check File Status for Cert. This is a convenience function used to check the status of a certificate file. The desired status is the current user has ownership and read/write permissions, while group and others only have read permissions.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The name of the file to check the status of</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the status of the file was able to be determined. Otherwise, an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_check_keyfile_uid_unix (const char * filename, uid_t uid)</h3>
<p>UNIX - Check File Status for Key. This is a convenience function used to check the status of a private key file. The desired status is only the specified user has ownership and read permissions, everyone else should not be able to access it.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The name of the file to check the status of
<br/>
<i>uid</i> The owner of the file to check the status of</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the status of the file was able to be determined. Otherwise, an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_check_keyfile_unix (const char * filename)</h3>
<p>UNIX - Check File Status for Key. This is a convenience function used to check the status of a private key file. The desired status is only the current user has ownership and read permissions, everyone else should not be able to access it.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The name of the file to check the status of</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the status of the file was able to be determined. Otherwise, an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_dir_exists_unix (const char * filename)</h3>
<p>UNIX - Directory Exists. Check if the directory exists</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The filename of the directory to check for</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the directory exists, otherwise an error object identifier.</p> <h3>globus_result_t globus_gsi_sysconfig_file_exists_unix (const char * filename)</h3>
<p>UNIX - File Exists. Check if the file exists</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The filename of the file to check for</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the file exists and is readable, otherwise an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_get_authz_conf_filename_unix (char ** filename)</h3>
<p>UNIX - Get the path of authorization callback configuration. Get the path and file name of the authorization callback configuration file</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Contains the location of the authorization callback configuration file upon successful return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_authz_lib_conf_filename_unix (char ** filename)</h3>
<p>UNIX - Get the path and file name of the authorization callback configuration file. Get the path and file name of the authorization callback configuration file</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Contains the location of the authorization callback configuration file upon successful return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_ca_cert_files_unix (char * ca_cert_dir, globus_fifo_t * ca_cert_list)</h3>
<p>UNIX - Get CA Cert Filenames. Gets a list of trusted CA certificate filenames in a trusted CA certificate directory.</p>

<p><b>Parameters</b></p>
<p><i>ca_cert_dir</i> The trusted CA certificate directory to get the filenames from
<br/>
<i>ca_cert_list</i> The resulting list of CA certificate filenames. This is a a globus list structure.</p>
<p><b>See also</b></p>
<p>globus_fifo_t</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_cert_dir_unix (char ** cert_dir)</h3>
<p>UNIX - Get Trusted CA Cert Dir. Get the Trusted Certificate Directory containing the trusted Certificate Authority certificates. This directory is determined in the order shown below. Failure in one method results in attempting the next.</p>

<dl> 
<dt>1.</dt> 
<dd><b>X509_CERT_DIR environment variable</b> - if this is set, the trusted certificates will be searched for in that directory. This variable allows the end user to specify the location of trusted certificates.</dd> 
<dt>2.</dt> 
<dd><b>$HOME/.globus/certificates</b> - If this directory exists, and the previous methods of determining the trusted certs directory failed, this directory will be used.</dd> 
<dt>3.</dt> 
<dd><b>/etc/grid-security/certificates</b> - This location is intended to be independent of the globus installation ($GLOBUS_LOCATION), and is generally only writeable by the host system administrator.</dd> 
<dt>4.</dt> 
<dd><b>$GLOBUS_LOCATION/share/certificates</b></dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cert_dir</i> The trusted certificates directory</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, and a sufficient trusted certificates directory was found. Otherwise, an error object identifier returned.</p> <h3>globus_result_t globus_gsi_sysconfig_get_current_working_dir_unix (char ** working_dir)</h3>
<p>UNIX - Get Current Working Directory. Get the current working directory on the system.</p>

<p><b>Parameters</b></p>
<p><i>working_dir</i> The current working directory</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_get_gaa_conf_filename_unix (char ** filename)</h3>
<p>UNIX - Get the path and file name of the gaa configuration file. Get the path and file name of the GAA configuration file</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Contains the location of the GAA callback configuration file upon successful return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_gridmap_filename_unix (char ** filename)</h3>
<p>UNIX - Get the path and file name of the grid map file. Get the path and file name of the grid map file.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Contains the location of the grid map file upon successful return</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_home_dir_unix (char ** home_dir)</h3>
<p>UNIX - Get HOME Directory</p>

<p>Get the HOME Directory of the current user. Should be the $HOME environment variable.</p>
<p><b>Parameters</b></p>
<p><i>home_dir</i> The home directory of the current user</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object is returned.</p> <h3>globus_result_t globus_gsi_sysconfig_get_host_cert_filename_unix (char ** host_cert, char ** host_key)</h3>
<p>UNIX - Get Host Certificate and Key Filenames. Get the Host Certificate and Key Filenames based on the current user's environment. The host cert and key are searched for in the following locations (in order):</p>

<dl> 
<dt>1.</dt> 
<dd>X509_USER_CERT and X509_USER_KEY environment variables</dd> 
<dt>2.</dt> 
<dd><i>$GLOBUS_LOCATION</i>/etc/host[cert|key].pem</dd> 
<dt>3.</dt> 
<dd><i>$HOME</i>/.globus/host[cert|key].pem</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>host_cert</i> pointer to the host certificate filename
<br/>
<i>host_key</i> pointer to the host key filename</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the host cert and key were found, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_proc_id_string_unix (char ** proc_id_string)</h3>
<p>UNIX - Get Process ID. Get a unique string representing the current process. This is just the pid converted to a string.</p>

<p><b>Parameters</b></p>
<p><i>proc_id_string</i> A unique string representing the process</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred</p> <h3>globus_result_t globus_gsi_sysconfig_get_proxy_filename_unix (char ** user_proxy, <b>globus_gsi_proxy_file_type_t</b> proxy_file_type)</h3>
<p>UNIX - Get Proxy Filename. Get the proxy cert filename based on the following search order:</p>

<dl> 
<dt>1.</dt> 
<dd>X509_USER_PROXY environment variable - This environment variable is set by the at run time for the specific application. If the proxy_file_type variable is set to GLOBUS_PROXY_OUTPUT (a proxy filename for writing is requested), and the X509_USER_PROXY is set, this will be the resulting value of the user_proxy filename string passed in. If the proxy_file_type is set to GLOBUS_PROXY_INPUT and X509_USER_PROXY is set, but the file it points to does not exist, or has some other readability issues, the function will continue checking using the other methods available.  </dd> 
<dt>2.</dt> 
<dd>Check the default location for the proxy file of \/tmp\/x509_u\&lt;user_id\&gt; where \&lt;user id\&gt; is some unique string for that user on the host</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>user_proxy</i> the proxy filename of the user
<br/>
<i>proxy_file_type</i> Switch for determining whether to return a existing proxy filename or if a filename suitable for creating a proxy should be returned</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_get_service_cert_filename_unix (char * service_name, char ** service_cert, char ** service_key)</h3>
<p>UNIX - Get Service Certificate and Key Filenames. Get the Service Certificate Filename based on the current user's environment. The host cert and key are searched for in the following locations (in order):</p>

<dl> 
<dt>1.</dt> 
<dd>X509_USER_CERT and X509_USER_KEY environment variables</dd> 
<dt>2.</dt> 
<dd>\/etc\/grid-security\/{service_name}\/{service_name}[cert|key].pem</dd> 
<dt>3.</dt> 
<dd>GLOBUS_LOCATION\/etc\/{service_name}\/{service_name}[cert|key].pem So for example, if my service was named: myservice, the location of the certificate would be: GLOBUS_LOCATION\/etc\/myservice\/myservicecert.pem</dd> 
<dt>4.</dt> 
<dd>\&lt;users home\&gt;\/.globus\/{service_name}\/{service_name}[cert|key].pem</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>service_name</i> The name of the service which allows us to determine the locations of cert and key files to look for
<br/>
<i>service_cert</i> pointer to the host certificate filename
<br/>
<i>service_key</i> pointer to the host key filename</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the service cert and key were found, otherwise an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_get_signing_policy_filename_unix (X509_NAME * ca_name, char * cert_dir, char ** signing_policy_filename)</h3>
<p>UNIX - Get Signing Policy Filename. Get the Signing Policy Filename on the current system, based on the CA's subject name, and the trusted certificates directory</p>

<p><b>Parameters</b></p>
<p><i>ca_name</i> The X509 subject name of the CA to get the signing policy of. The hash of the CA is generated from this
<br/>
<i>cert_dir</i> The trusted CA certificates directory, containing the singing_policy files of the trusted CA's.
<br/>
<i>signing_policy_filename</i> The resulting singing_policy filename</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID</p> <h3>globus_result_t globus_gsi_sysconfig_get_user_cert_filename_unix (char ** user_cert, char ** user_key)</h3>
<p>UNIX - Get User Certificate and Key Filenames. Get the User Certificate Filename based on the current user's environment. The following locations are searched for cert and key files in order:</p>

<dl> 
<dt>1.</dt> 
<dd>environment variables X509_USER_CERT and X509_USER_KEY</dd> 
<dt>2.</dt> 
<dd>$HOME/.globus/usercert.pem and $HOME/.globus/userkey.pem</dd> 
<dt>3.</dt> 
<dd>$HOME/.globus/usercred.p12 - this is a PKCS12 credential</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>user_cert</i> pointer the filename of the user certificate
<br/>
<i>user_key</i> pointer to the filename of the user key</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the cert and key files were found in one of the possible locations, otherwise an error object identifier is returned</p> <h3>globus_result_t globus_gsi_sysconfig_get_user_id_string_unix (char ** user_id_string)</h3>
<p>UNIX - Get User ID. Get a unique string representing the current user. This is just the uid converted to a string.</p>

<p><b>Parameters</b></p>
<p><i>user_id_string</i> A unique string representing the user</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred</p> <h3>globus_result_t globus_gsi_sysconfig_get_username_unix (char ** username)</h3>
<p>UNIX - Get Username. Get the username of the current user.</p>

<p><b>Parameters</b></p>
<p><i>username</i> This parameter will contain the current user name upon a successful return. It is the users responsibility to free memory allocated for this return value.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred</p> <h3>globus_result_t globus_gsi_sysconfig_is_superuser_unix (int * is_superuser)</h3>
<p>UNIX - Check if the current user is root. Checks whether the current user is root.</p>

<p><b>Parameters</b></p>
<p><i>is_superuser</i> 1 if the user is the superuser 0 if not</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_make_absolute_path_for_filename_unix (char * filename, char ** absolute_path)</h3>
<p>UNIX - Make Absolute Path. Make the filename into an absolute path string based on the current working directory.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> the filename to get the absolute path of.
<br/>
<i>absolute_path</i> The resulting absolute path. This needs to be freed when no longer needed.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_remove_all_owned_files_unix (char * default_filename)</h3>
<p>UNIX - Remove all proxies owned by current uid. Removes all proxies (ie. all delegated and grid-proxy-init generated proxies) found in the secure tmp directory that are owned by the current user.</p>

<p><b>Parameters</b></p>
<p><i>default_filename</i> The filename of the default proxy</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred, otherwise an error object ID is returned</p> <h3>globus_result_t globus_gsi_sysconfig_set_key_permissions_unix (char * filename)</h3>
<p>UNIX - Set Key Permissions. Set the file permissions of a file to read-write only by the user which are the permissions that should be set for all private keys.</p>

<p><b>Parameters</b></p>
<p><i>filename</i></p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object id</p> <h3>globus_result_t globus_gsi_sysconfig_split_dir_and_filename_unix (char * full_filename, char ** dir_string, char ** filename_string)</h3>
<p>UNIX - Split Directory and Filename. Split the directory and filename portions of a filename string into two separate strings</p>

<p><b>Parameters</b></p>
<p><i>full_filename</i> The filename to split. Splits on the last occurrence of '/' where the directory is everything before the last '/', and the filename is everything after.
<br/>
<i>dir_string</i> The directory portion of the filename string. If no '/' is found throughout the string, this variable points to NULL. This needs to be freed when no longer needed.
<br/>
<i>filename_string</i> The filename portion of the filename string. If no '/' is found throughout, this variable is a duplicate of the full_filename parameter. This needs to be freed when no longer needed.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if no error occurred. Otherwise an error object ID is returned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_sysconfig from the source code.</p>
