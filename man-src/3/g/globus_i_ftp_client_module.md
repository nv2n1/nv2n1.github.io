---

title: "globus_i_ftp_client_module(3)"
name: "globus_i_ftp_client_module"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_i_ftp_client_module/"
description: "globus_ftp_client.h – GridFTP Client."
---

<p>globus_ftp_client.h – GridFTP Client.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_ftp_control.h'
#include 'globus_priority_q.h'</code></pre><h3>Data Structures</h3><p>struct globus_ftp_client_restart_stream_t Stream mode restart marker. struct globus_ftp_client_restart_extended_block_t Extended block mode restart marker. union globus_ftp_client_restart_marker_t Restart marker.</p><h3>Macros</h3><pre><code>#define GLOBUS_FTP_CLIENT_MODULE</code></pre><h3>Typedefs</h3><pre><code>typedef struct globus_i_ftp_client_handle_t * globus_ftp_client_handle_t
FTP Client Handle. typedef struct globus_i_ftp_client_plugin_t * globus_ftp_client_plugin_t
FTP Client plugin. typedef void(* globus_ftp_client_complete_callback_t) (void *user_arg, globus_ftp_client_handle_t *handle, globus_object_t *error)
typedef void(* globus_ftp_client_data_callback_t) (void *user_arg, globus_ftp_client_handle_t *handle, globus_object_t *error, globus_byte_t *buffer, globus_size_t length, globus_off_t offset, globus_bool_t eof)
typedef struct globus_i_ftp_client_operationattr_t * globus_ftp_client_operationattr_t
Operation Attributes. typedef struct globus_i_ftp_client_handleattr_t * globus_ftp_client_handleattr_t
Handle Attributes. typedef struct globus_i_ftp_client_features_s * globus_ftp_client_features_t
Feature Handle.</code></pre><h3>Enumerations</h3><p>enum globus_ftp_client_error_t enum globus_ftp_client_restart_type_t enum globus_ftp_client_tristate_t enum globus_ftp_client_probed_feature_t</p><h3>Variables</h3><p>globus_module_descriptor_t globus_i_ftp_client_module</p><h2>Detailed Description</h2>
<p>GridFTP Client.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_ftp_client_error_t</b></h3>
<p>Error types</p> <h2>Variable Documentation</h2> <h3>globus_module_descriptor_t globus_i_ftp_client_module [extern]</h3>
<p>Module descriptor static initializer.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
