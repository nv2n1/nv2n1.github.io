---
title: "globus_xio_gridftp_error_outstanding_partial_xfer(3)"
name: "globus_xio_gridftp_error_outstanding_partial_xfer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_gridftp_error_outstanding_partial_xfer/"
description: "globus_xio_gridftp_driver – Globus XIO GRIDFTP Client Driver"
---

<p>globus_xio_gridftp_driver – Globus XIO GRIDFTP Client Driver</p>
<p> <br/> - Globus XIO GRIDFTP Client Driver.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef enum globus_l_xio_gridftp_mode_e globus_l_xio_gridftp_mode_t</code></pre><h3>Enumerations</h3><p>enum globus_xio_gridftp_error_type_t { GLOBUS_XIO_GRIDFTP_ERROR_ATTR, GLOBUS_XIO_GRIDFTP_ERROR_SEEK, GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_READ, GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_WRITE, GLOBUS_XIO_GRIDFTP_ERROR_PENDING_READ, GLOBUS_XIO_GRIDFTP_ERROR_PENDING_WRITE, GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_PARTIAL_XFER } enum globus_xio_gridftp_cmd_t { GLOBUS_XIO_GRIDFTP_SEEK, GLOBUS_XIO_GRIDFTP_SET_HANDLE, GLOBUS_XIO_GRIDFTP_GET_HANDLE, GLOBUS_XIO_GRIDFTP_SET_APPEND, GLOBUS_XIO_GRIDFTP_GET_APPEND, GLOBUS_XIO_GRIDFTP_SET_ERET, GLOBUS_XIO_GRIDFTP_GET_ERET, GLOBUS_XIO_GRIDFTP_SET_ESTO, GLOBUS_XIO_GRIDFTP_GET_ESTO, GLOBUS_XIO_GRIDFTP_SET_PARTIAL_TRANSFER, GLOBUS_XIO_GRIDFTP_GET_PARTIAL_TRANSFER, GLOBUS_XIO_GRIDFTP_SET_NUM_STREAMS, GLOBUS_XIO_GRIDFTP_GET_NUM_STREAMS, GLOBUS_XIO_GRIDFTP_SET_TCP_BUFFER, GLOBUS_XIO_GRIDFTP_GET_TCP_BUFFER, GLOBUS_XIO_GRIDFTP_SET_MODE, GLOBUS_XIO_GRIDFTP_GET_MODE, GLOBUS_XIO_GRIDFTP_SET_AUTH, GLOBUS_XIO_GRIDFTP_GET_AUTH, GLOBUS_XIO_GRIDFTP_SET_DCAU, GLOBUS_XIO_GRIDFTP_GET_DCAU, GLOBUS_XIO_GRIDFTP_SET_DATA_PROTECTION, GLOBUS_XIO_GRIDFTP_GET_DATA_PROTECTION, GLOBUS_XIO_GRIDFTP_SET_CONTROL_PROTECTION, GLOBUS_XIO_GRIDFTP_GET_CONTROL_PROTECTION } enum globus_l_xio_gridftp_mode_e</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_gridftp_handle_cntl (handle, driver, GLOBUS_XIO_GRIDFTP_SEEK, globus_off_t seek_offset)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_HANDLE, globus_ftp_client_handle_t *ftp_handle)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_HANDLE, globus_ftp_client_handle_t **ftp_handle_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_APPEND, globus_bool_t append)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_APPEND, globus_bool_t *append_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_ERET, const char *eret_alg_str)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_ERET, char **eret_alg_str_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_ESTO, const char *esto_alg_str)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_ESTO, char **esto_alg_str_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_PARTIAL_TRANSFER, globus_bool_t partial_xfer)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_PARTIAL_TRANSFER, globus_bool_t *partial_xfer_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_NUM_STREAMS, int num_streams)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_NUM_STREAMS, int *num_streams_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_TCP_BUFFER, int buf_size)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_TCP_BUFFER, int *buf_size_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_MODE, int mode)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_MODE, int *mode_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_AUTH, gss_cred_id_t credential, const char *user, const char *password, const char *account, const char *subject)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_AUTH, gss_cred_id_t *credential_out, const char **user_out, const char **password_out, const char **account_out, const char **subject_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_DCAU, int dcau_mode)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_DCAU, int *dcau_mode_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_DATA_PROTECTION, int protection)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_DATA_PROTECTION, int *protection_out)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_SET_CONTROL_PROTECTION, int protection)
globus_result_t globus_xio_gridftp_attr_cntl (attr, driver, GLOBUS_XIO_GRIDFTP_GET_CONTROL_PROTECTION, int *protection_out)</code></pre><h2>Detailed Description</h2>
<p>Globus XIO GRIDFTP Client Driver.</p>

 <h2>Handles</h2>
<p>An XIO handle with the gridftp client driver can be created with globus_xio_handle_create()</p>

<p>The GridFTP client driver makes use of globus ftp client library. globus_xio_register_open() call creates a new ftp client handle (unless one is set on the attr passed), establishes connection with the GridFTP server. The contact string must contain the scheme, host name, and the resource, optionally it might contain port and subject also.</p>

<p>When the XIO handle is closed, the GridFTP driver will destroy its internal resources and the ftp client handle (unless this handle was set on an attr).</p> <h2>Reading/Writing</h2>
<p>The globus_xio_register_read() enforce that the waitforbytes parameter should be one. When multiple TCP streams are used between the client and the server, data might not be delivered in order. globus_xio_data_descriptor_cntl() can be used to get the offset of the data.</p>

<p>globus_xio_register_write() does not enforce any restriction on the waitforbytes parameter.</p>

<p>In any case, when an error or EOF occurs before the waitforbytes request has been met, the outgoing nbytes is set to the amount of data actually read/written before the error or EOF occurred.</p> <h2>Environment Variables</h2>
<dl> 
<dt>•</dt> 
<dd>GLOBUS_XIO_GRIDFTP_DEBUG Available if using a debug build. See globus_debug.h for format.</dd>
</dl> <h2>Attributes and Cntls</h2>
<p>GridFTP driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p>globus_xio_attr_cntl ()</p>
<p>globus_xio_handle_cntl ()</p>

<p>globus_xio_data_descriptor_cntl ()</p> <h2>Types</h2>
<p>The errors reported by the GRIDFTP driver include GLOBUS_XIO_ERROR_EOF, GLOBUS_XIO_ERROR_CANCELED, <b>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_READ</b>, <b>GLOBUS_XIO_GRIDFTP_ERROR_SEEK</b>, <b>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_WRITE</b>, <b>GLOBUS_XIO_GRIDFTP_ERROR_PENDING_READ</b>, <b>GLOBUS_XIO_GRIDFTP_ERROR_PENDING_WRITE</b>, <b>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_PARTIAL_XFER</b></p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match()</p>
<p>globus_error_errno_match()</p> <h2>Typedef Documentation</h2> <h3>typedef enum <b>globus_l_xio_gridftp_mode_e</b> <b>globus_l_xio_gridftp_mode_t</b></h3>
<p>GRIDFTP driver specific types</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_l_xio_gridftp_mode_e</b></h3>
<p>GRIDFTP driver specific types</p> <h3>enum <b>globus_xio_gridftp_cmd_t</b></h3>
<p>doxygen varargs filter stuff GRIDFTP driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SEEK </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_APPEND </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_APPEND </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_ERET </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_ERET </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_ESTO </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_ESTO </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_PARTIAL_TRANSFER </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_PARTIAL_TRANSFER </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_NUM_STREAMS </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_NUM_STREAMS </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_TCP_BUFFER </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_TCP_BUFFER </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_AUTH </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_AUTH </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_DCAU </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_DCAU </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_DATA_PROTECTION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_DATA_PROTECTION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_SET_CONTROL_PROTECTION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_GET_CONTROL_PROTECTION </i></b></dt> 
<dd>See usage for: <b>globus_xio_gridftp_attr_cntl </b></dd>
</dl> <h3>enum <b>globus_xio_gridftp_error_type_t</b></h3>
<p>GridFTP driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_ATTR </i></b></dt> 
<dd>Indicates that an error occurred in the attribute control</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_SEEK </i></b></dt> 
<dd>Indicates that a seek has been called while there is an outstanding I/O</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_READ </i></b></dt> 
<dd>Indicates that a write has been called while there is an outstanding read</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_WRITE </i></b></dt> 
<dd>Indicates that a read has been called while there is an outstanding write</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_PENDING_READ </i></b></dt> 
<dd>Indicates that a write has been called while there is a read pending</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_PENDING_WRITE </i></b></dt> 
<dd>Indicates that a read has been called while there is a write pending</dd> 
<dt><b><i>GLOBUS_XIO_GRIDFTP_ERROR_OUTSTANDING_PARTIAL_XFER </i></b></dt> 
<dd>Indicates that a second partial xfer has been initiated while the first one is still outstanding</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_APPEND</b> , globus_bool_t * append_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the append flag on the attr.</p>

<p><b>Parameters</b></p>
<p><i>append_out</i> The append flag will be stored here.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_AUTH</b> , gss_cred_id_t * credential_out, const char ** user_out, const char ** password_out, const char ** account_out, const char ** subject_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the authentication information on the attr.</p>

<p><b>Parameters</b></p>
<p><i>credential_out</i> The credential will be stored here.
<br/>
<i>user_out</i> The user name will be stored here.
<br/>
<i>password_out</i> The password will be stored here.
<br/>
<i>account_out</i> The account information will be stored here.
<br/>
<i>subject_out</i> The subject name will be stored here.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_CONTROL_PROTECTION</b> , int * protection_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the control channel protection level on the attr.</p>

<p><b>Parameters</b></p>
<p><i>protection_out</i> The control channel protection level will be stored here.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_protection_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_DATA_PROTECTION</b> , int * protection_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the data channel protection level on the attr.</p>

<p><b>Parameters</b></p>
<p><i>protection_out</i> The data channel protection level will be stored here.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_dcau_mode_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_DCAU</b> , int * dcau_mode_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the data channel authentication mode on the attr.</p>

<p><b>Parameters</b></p>
<p><i>dcau_mode_out</i> The data channel authentication mode will be stored here.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_dcau_mode_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_ERET</b> , char ** eret_alg_str_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the ERET algorithm string.</p>

<p><b>Parameters</b></p>
<p><i>eret_alg_str_out</i> The ERET algorithm string will be stored here. It is the responsibility of the user to free the memory allocated for this string.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_ESTO</b> , char ** esto_alg_str_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the ESTO algorithm string.</p>

<p><b>Parameters</b></p>
<p><i>esto_alg_str_out</i> The ESTO algorithm string will be stored here. It is the responsibility of the user to free the memory allocated for this string.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_HANDLE</b> , globus_ftp_client_handle_t ** ftp_handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the ftp client handle on the attr.</p>

<p><b>Parameters</b></p>
<p><i>ftp_handle_out</i> The ftp client handle pointer will be stored here. If none is set, NULL will be set.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_MODE</b> , int * mode_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the data transmission mode on the attr.</p>

<p><b>Parameters</b></p>
<p><i>mode_out</i> The data transmission mode will be stored here.</p>
<p><b>See also</b></p>
<p><b>globus_l_xio_gridftp_mode_t</b></p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_NUM_STREAMS</b> , int * num_streams_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the number of TCP streams on the attr.</p>

<p><b>Parameters</b></p>
<p><i>num_streams_out</i> The stream count will be stored here.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_PARTIAL_TRANSFER</b> , globus_bool_t * partial_xfer_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the partial transfer flag on the attr.</p>

<p><b>Parameters</b></p>
<p><i>partial_xfer_out</i> The partial xfer flag will be stored here.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_GET_TCP_BUFFER</b> , int * buf_size_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the TCP socket send/recv buffer size on the attr.</p>

<p><b>Parameters</b></p>
<p><i>buf_size_out</i> The send/recv buffer size will be stored here.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_APPEND</b> , globus_bool_t append)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable or disable opening the file in append mode.</p>

<p><b>Parameters</b></p>
<p><i>append</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default).</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_AUTH</b> , gss_cred_id_t credential, const char * user, const char * password, const char * account, const char * subject)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the authentication information used to authenticate with the GridFTP server</p>

<p><b>Parameters</b></p>
<p><i>credential</i> The credential to use for authenticating with a GridFTP server. This may be GSS_C_NO_CREDENTIAL to use the default credential.
<br/>
<i>user</i> The user name to send to the GridFTP server. When doing a GSI transfer, this may be set to NULL, and the default gridmap entry for the user's GSI identity will be used
<br/>
<i>password</i> The password to send to the GridFTP server. When doing a GSI transfer, this may be set to NULL.
<br/>
<i>account</i> The account to use for the data transfer.
<br/>
<i>subject</i> The subject name of the GridFTP server. This is only used when doing a GSI transfer, and then only when the security subject name does not match the hostname of the server (ie, when the server is being run by a user).</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_CONTROL_PROTECTION</b> , int protection)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set protection level on the control channel.</p>

<p><b>Parameters</b></p>
<p><i>protection</i> Specifies the protection level.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_protection_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_DATA_PROTECTION</b> , int protection)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set protection level on the data channel.</p>

<p><b>Parameters</b></p>
<p><i>protection</i> Specifies the protection level.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_protection_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_DCAU</b> , int dcau_mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the mode of authentication to be performed on GridFTP data channels.</p>

<p><b>Parameters</b></p>
<p><i>dcau_mode</i> Specifies the authentication mode.</p>
<p><b>See also</b></p>
<p>globus_l_xio_gridftp_dcau_mode_t</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_ERET</b> , const char * eret_alg_str)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the ERET algorithm string. This string contains information needed to invoke a server-specific data reduction algorithm on the file being retrieved.</p>

<p><b>Parameters</b></p>
<p><i>eret_alg_str</i> Specifies the ERET algorithm string.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_ESTO</b> , const char * esto_alg_str)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the ESTO algorithm string. This string contains information needed to invoke a server-specific data reduction algorithm on the file being stored.</p>

<p><b>Parameters</b></p>
<p><i>esto_alg_str</i> Specifies the ESTO algorithm string.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_HANDLE</b> , globus_ftp_client_handle_t * ftp_handle)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the ftp client handle to use.</p>

<p>Do not create a new ftp client handle, use this handle instead.</p>

<p><b>Parameters</b></p>
<p><i>ftp_handle</i> Specifies the pointer to globus ftp client handle. Note: this handle will not be destroyed.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_MODE</b> , int mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the transmission mode used for data transfer</p>

<p><b>Parameters</b></p>
<p><i>mode</i> Specifies the data transmission mode. (default is stream mode)</p>
<p><b>See also</b></p>
<p><b>globus_l_xio_gridftp_mode_t</b></p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_NUM_STREAMS</b> , int num_streams)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the number of TCP streams to be used between the client and the server.</p>

<p><b>Parameters</b></p>
<p><i>num_streams</i> Specifies the number of streams to use.</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_PARTIAL_TRANSFER</b> , globus_bool_t partial_xfer)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable or disable partial transfer (associate a transfer with each read/write) on the GridFTP handle.</p>

<p><b>Parameters</b></p>
<p><i>partial_xfer</i> GLOBUS_TRUE to enable, GLOBUS_FALSE to disable (default).</p> <h3>globus_result_t globus_xio_gridftp_attr_cntl (attr , driver , <b>GLOBUS_XIO_GRIDFTP_SET_TCP_BUFFER</b> , int buf_size)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the TCP socket send/recv buffer size.</p>

<p><b>Parameters</b></p>
<p><i>buf_size</i> The send/recv buffer size in bytes to use. (default is system specific)</p> <h3>globus_result_t globus_xio_gridftp_handle_cntl (handle , driver , <b>GLOBUS_XIO_GRIDFTP_SEEK</b> , globus_off_t seek_offset)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Reposition the offset of the file being read/written.</p>

<p><b>Parameters</b></p>
<p><i>seek_offset</i> Specifies the desired offset.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio_gridftp_driver from the source code.</p>
