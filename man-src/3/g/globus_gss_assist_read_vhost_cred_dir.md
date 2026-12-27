---
title: "globus_gss_assist_read_vhost_cred_dir(3)"
name: "globus_gss_assist_read_vhost_cred_dir"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gss_assist_read_vhost_cred_dir/"
description: "globus_gss_assist_credential – Credential Management"
---

<p>globus_gss_assist_credential – Credential Management</p>
<p> <br/> - Acquire Credential.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>OM_uint32 globus_gss_assist_acquire_cred (OM_uint32 *minor_status, gss_cred_usage_t cred_usage, gss_cred_id_t *output_cred_handle) OM_uint32 globus_gss_assist_acquire_cred_ext (OM_uint32 *minor_status, char *desired_name_char, OM_uint32 time_req, const gss_OID_set desired_mechs, gss_cred_usage_t cred_usage, gss_cred_id_t *output_cred_handle, gss_OID_set *actual_mechs, OM_uint32 *time_rec) OM_uint32 globus_gss_assist_read_vhost_cred_dir (OM_uint32 *minor_status, const char *dir, gss_cred_id_t **output_credentials_array, size_t *output_credentials_array_size) Acquire all GSSAPI credentials in a directory.</p><h2>Detailed Description</h2>
<p>Acquire Credential.</p>
<p>The functions in this section are used to acquire security credentials.</p> <h2>Function Documentation</h2> <h3>OM_uint32 globus_gss_assist_acquire_cred (OM_uint32 * minor_status, gss_cred_usage_t cred_usage, gss_cred_id_t * output_cred_handle)</h3>
<p>Called once at the start of the process, to obtain the credentials the process is running under. The</p>

<p><b>Parameters</b></p>
<p><i>minor_status</i> pointer for return code
<br/>
<i>cred_usage</i> GSS_C_INITIATE, GSS_C_ACCEPT, or GSS_C_BOTH
<br/>
<i>output_cred_handle</i> Pointer to the returned handle. This needs to be passed to many gss routines.</p>
<p><b>Returns</b></p>
<p>GSS_S_COMPLETE on success Other GSSAPI return codes</p> <h3>OM_uint32 globus_gss_assist_acquire_cred_ext (OM_uint32 * minor_status, char * desired_name_char, OM_uint32 time_req, const gss_OID_set desired_mechs, gss_cred_usage_t cred_usage, gss_cred_id_t * output_cred_handle, gss_OID_set * actual_mechs, OM_uint32 * time_rec)</h3>
<p>Called once at the start of the process, to obtain the credentials the process is running under. All the parameters of the gss_acquire_cred(), except the desired_name is a string of the form: [type:]name. This will be imported with the type.</p>

<p><b>Returns</b></p>
<p>GSS_S_COMPLETE on success Other GSSPI return codes</p>
<p><b>See also</b></p>
<p>globus_gss_acquire_cred</p> <h3>OM_uint32 globus_gss_assist_read_vhost_cred_dir (OM_uint32 * minor_status, const char * dir, gss_cred_id_t ** output_credentials_array, size_t * output_credentials_array_size)</h3>
<p>Acquire all GSSAPI credentials in a directory. This function loads all of the credentials available in the vhost credential directory and returns them in its output parameters.</p>

<p>The credentials directory is expected to contain a directory for each credential, with the directory containing cert.pem and privkey.pem files.</p>

<p>If the dir parameter is NULL, then this function uses the X509_VHOST_CRED_DIR environment variable, or the default /etc/grid-security/vhosts/ if it is not set.</p>
<p><b>Parameters</b></p>
<p><i>minor_status</i> Mechanism-specific error code
<br/>
<i>dir</i> Optional directory name to override X509_VHOST_CRED_DIR
<br/>
<i>output_credentials_array</i> Pointer to a dynamic array allocated to hold credentials
<br/>
<i>output_credentials_array_size</i> Pointer to be set to the resulting size (in bytes) of the output_credentials_array</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gss_assist from the source code.</p>
