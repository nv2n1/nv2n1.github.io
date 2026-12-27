---

title: "globus_gsi_sysconfig_get_unique_proxy_filename(3)"
name: "globus_gsi_sysconfig_get_unique_proxy_filename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_sysconfig_get_unique_proxy_filename/"
description: "globus_gsi_sysconfig_shared – Functions for all platforms"
---

<p>globus_gsi_sysconfig_shared – Functions for all platforms</p>
<p> <br/> - Functions for all platforms.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_result_t globus_gsi_sysconfig_get_unique_proxy_filename (char **unique_filename) Get Unique Proxy Filename. globus_result_t globus_gsi_sysconfig_get_vhost_cred_dir (char **dir_name_out) UNIX - Get vhost credential dir.</p><h2>Detailed Description</h2>
<p>Functions for all platforms.</p>
<p>These functions are platform independent members of the Globus GSI System Configuration API.</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_sysconfig_get_unique_proxy_filename (char ** unique_filename)</h3>
<p>Get Unique Proxy Filename. Get a unique proxy cert filename. This is mostly used for delegated proxy credentials. Each filename returned is going to be unique for each time the function is called.</p>

<p><b>Parameters</b></p>
<p><i>unique_filename</i> the unique filename for a delegated proxy cert</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS or an error object identifier</p> <h3>globus_result_t globus_gsi_sysconfig_get_vhost_cred_dir (char ** dir_name_out)</h3>
<p>UNIX - Get vhost credential dir. Get the Trusted Certificate Directory containing the trusted Certificate Authority certificates. This directory is determined in the order shown below. Failure in one method results in attempting the next.</p>

<dl> 
<dt>1.</dt> 
<dd>$X509_VHOST_CRED_DIR environment variable</dd> 
<dt>2.</dt> 
<dd>$GLOBUS_LOCATION/etc/vhosts</dd> 
<dt>3.</dt> 
<dd>/etc/grid-security/vhosts</dd>
</dl>
<p>If this function is successful, it modifies <b>dir_name_out</b> to point to the directory path. The caller must free this value.</p>
<p><b>Returns</b></p>
<p>If successful, this function returns GLOBUS_SUCCESS. Otherwise, this function returns an error result.</p>
<p><b>Parameters</b></p>
<p><i>dir_name_out</i> Pointer to set to the vhosts directory</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_sysconfig from the source code.</p>
