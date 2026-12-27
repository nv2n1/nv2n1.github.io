---

title: "globus_ftp_client_operationattr_set_list_uses_data_mode(3)"
name: "globus_ftp_client_operationattr_set_list_uses_data_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_operationattr_set_list_uses_data_mode/"
description: "globus_ftp_client_operationattr – FTP Operation Attributes"
---

<p>globus_ftp_client_operationattr – FTP Operation Attributes</p>
<p> <br/> - FTP Operation Attributes.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_i_ftp_client_range_t Byte range report.</p><h3>Typedefs</h3><pre><code>typedef struct globus_i_ftp_client_operationattr_t * globus_ftp_client_operationattr_t
Operation Attributes.</code></pre><h3>Plugin Management</h3><pre><code>globus_result_t globus_ftp_client_operationattr_init (globus_ftp_client_operationattr_t *attr)
globus_result_t globus_ftp_client_operationattr_destroy (globus_ftp_client_operationattr_t *attr)</code></pre><h3>Storage Module</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_storage_module (globus_ftp_client_operationattr_t *attr, const char *module_name, const char *module_args)</code></pre><h3>Custom Data Channel Driver Stack</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_net_stack (globus_ftp_client_operationattr_t *attr, const char *driver_list)</code></pre><h3>Custom Server File Driver Stack</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_disk_stack (globus_ftp_client_operationattr_t *attr, const char *driver_list)</code></pre><h3>Parallelism</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_parallelism (globus_ftp_client_operationattr_t *attr, const globus_ftp_control_parallelism_t *parallelism)</code></pre><h3>allocate</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_allocate (globus_ftp_client_operationattr_t *attr, const globus_off_t allocated_size)</code></pre><h3>authz_assert</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_authz_assert (globus_ftp_client_operationattr_t *attr, const char *authz_assert, globus_bool_t cache_authz_assert)</code></pre><h3>Striped Data Movement</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_striped (globus_ftp_client_operationattr_t *attr, globus_bool_t striped)</code></pre><h3>Striped File Layout</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_layout (globus_ftp_client_operationattr_t *attr, const globus_ftp_control_layout_t *layout)</code></pre><h3>TCP Buffer</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_tcp_buffer (globus_ftp_client_operationattr_t *attr, const globus_ftp_control_tcpbuffer_t *tcp_buffer)</code></pre><h3>File Type</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_type (globus_ftp_client_operationattr_t *attr, globus_ftp_control_type_t type)</code></pre><h3>Transfer Mode</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_mode (globus_ftp_client_operationattr_t *attr, globus_ftp_control_mode_t mode)
globus_result_t globus_ftp_client_operationattr_set_list_uses_data_mode (const globus_ftp_client_operationattr_t *attr, globus_bool_t list_uses_data_mode)
globus_result_t globus_ftp_client_operationattr_set_delayed_pasv (const globus_ftp_client_operationattr_t *attr, globus_bool_t delayed_pasv)</code></pre><h3>Authorization</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_authorization (globus_ftp_client_operationattr_t *attr, gss_cred_id_t credential, const char *user, const char *password, const char *account, const char *subject)</code></pre><h3>Data Channel Authentication</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_dcau (globus_ftp_client_operationattr_t *attr, const globus_ftp_control_dcau_t *dcau)</code></pre><h3>Data Channel Protection</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_data_protection (globus_ftp_client_operationattr_t *attr, globus_ftp_control_protection_t protection)</code></pre><h3>Data Channel Security Context</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_data_security (globus_ftp_client_operationattr_t *attr, int type, void *credential)</code></pre><h3>Control Channel Protection</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_control_protection (globus_ftp_client_operationattr_t *attr, globus_ftp_control_protection_t protection)</code></pre><h3>Append</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_append (globus_ftp_client_operationattr_t *attr, globus_bool_t append)</code></pre><h3>IPv6</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_allow_ipv6 (globus_ftp_client_operationattr_t *attr, globus_bool_t allow_ipv6)</code></pre><h3>Read into a Single Buffer</h3><pre><code>globus_result_t globus_ftp_client_operationattr_set_read_all (globus_ftp_client_operationattr_t *attr, globus_bool_t read_all, globus_ftp_client_data_callback_t intermediate_callback, void *intermediate_callback_arg)
globus_result_t globus_ftp_client_operationattr_copy (globus_ftp_client_operationattr_t *dst, const globus_ftp_client_operationattr_t *src)</code></pre><h2>Detailed Description</h2>
<p>FTP Operation Attributes.</p>
<p>Operation attributes are used to control the security and performance of an FTP operation. These features are often dependent on the capabilities of the FTP server which you are going to access.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>globus_i_ftp_client_operationattr_t</b>* <b>globus_ftp_client_operationattr_t</b></h3>
<p>Operation Attributes. FTP Client attributes are used to control the parameters needed to access an URL using the FTP protocol. Attributes are created and manipulated using the functions in the <b>attributes </b> section of the library.</p>

<p><b>See also</b></p>
<p><b>globus_ftp_client_operationattr_init()</b>, <b>globus_ftp_client_operationattr_destroy()</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_operationattr_copy (<b>globus_ftp_client_operationattr_t</b> * dst, const <b>globus_ftp_client_operationattr_t</b> * src)</h3>
<p>Create a duplicate of an attribute set.</p>

<p>The duplicated attribute set has a deep copy of all data in the attribute set, so the original may be destroyed, while the copy is still valid.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The attribute set to be initialized to the same values as src.
<br/>
<i>src</i> The original attribute set to duplicate.</p> <h3>globus_result_t globus_ftp_client_operationattr_destroy (<b>globus_ftp_client_operationattr_t</b> * attr)</h3>
<p>Destroy an FTP client attribute set.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A pointer to the attribute to destroy.</p> <h3>globus_result_t globus_ftp_client_operationattr_init (<b>globus_ftp_client_operationattr_t</b> * attr)</h3>
<p>Initialize an FTP client attribute set.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A pointer to the new attribute set.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_allocate (<b>globus_ftp_client_operationattr_t</b> * attr, const globus_off_t allocated_size)</h3>
<p>Set/Get the allocate attribute for an ftp client attribute set.</p>

<p>This attribute lets the user set a size to be passed to the server before a put operation.</p>

<p>This attribute is ignored for get operations.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>allocated_size</i> The size to direct server to allocate.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_allow_ipv6 (<b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t allow_ipv6)</h3>
<p>Set/Get the allow ipv6 attribute for an ftp client attribute set.</p>

<p>This attribute allows client library to make use of ipv6 when possible.</p>

<p>Use of this is currently very experimental.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>allow_ipv6</i> GLOBUS_TRUE to allow ipv6 or GLOBUS_FALSE to disallow(default)</p> <h3>globus_result_t globus_ftp_client_operationattr_set_append (<b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t append)</h3>
<p>Set/Get the append attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to append to a file on an FTP server, instead of replacing the existing file when doing a <b>globus_ftp_client_put()</b> or globus_ftp_client_transfer().</p>

<p>This attribute is ignored on the retrieving side of a transfer, or a <b>globus_ftp_client_get()</b>.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>append</i> The value of append attribute.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_authorization (<b>globus_ftp_client_operationattr_t</b> * attr, gss_cred_id_t credential, const char * user, const char * password, const char * account, const char * subject)</h3>
<p>Set/Get the authorization attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to pass authentication information to the ftp client library. This information is used to authenticate with the ftp server.</p>

<p>The Globus FTP client library supports authentication using either the GSSAPI, or standard plaintext username and passwords. The type of authentication is determined by the URL scheme which is used for the individual get, put, or 3rd party transfer calls.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>credential</i> The credential to use for authenticating with a GSIFTP server. This may be GSS_C_NO_CREDENTIAL to use the default credential.
<br/>
<i>user</i> The user name to send to the FTP server. When doing a gsiftp transfer, this may be set to NULL, and the default globusmap entry for the user's GSI identity will be usd.
<br/>
<i>password</i> The password to send to the FTP server. When doing a gsiftp transfer, this may be set to NULL.
<br/>
<i>account</i> The account to use for the data transfer. Most FTP servers do not require this.
<br/>
<i>subject</i> The subject name of the FTP server. This is only used when doing a gsiftp transfer, and then only when the security subject name does not match the hostname of the server (ie, when the server is being run by a user).</p> <h3>globus_result_t globus_ftp_client_operationattr_set_authz_assert (<b>globus_ftp_client_operationattr_t</b> * attr, const char * authz_assert, globus_bool_t cache_authz_assert)</h3>
<p>Set/Get the authz_assert attribute for an ftp client attribute set.</p>

<p>This attribute lets the user set an AUTHORIZATION assertion to be passed to the server</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>authz_assert</i> The AUTHORIZATION assertion.
<br/>
<i>cache_authz_assert</i> Boolean that specifies whether to cache this assertion for subsequent operations</p> <h3>globus_result_t globus_ftp_client_operationattr_set_control_protection (<b>globus_ftp_client_operationattr_t</b> * attr, globus_ftp_control_protection_t protection)</h3>
<p>Set/Get the control channel protection attribute for an ftp client attribute set.</p>

<p>The control channel protection attribute allows the user to decide whether to encrypt or integrity check the command session between the client and the FTP server. This attribute is only relevant if used with a gsiftp URL.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>protection</i> The value of control channel protection attribute.</p>
<p><b>Note</b></p>
<p>The clear and safe protection levels are treated identically, with the client integrity checking all commands. The confidential and private protection levels are treated identically, with the client encrypting all commands.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_data_protection (<b>globus_ftp_client_operationattr_t</b> * attr, globus_ftp_control_protection_t protection)</h3>
<p>Set/Get the data channel protection attribute for an ftp client attribute set.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>protection</i> The value of data channel protection attribute.</p>
<p><b>Note</b></p>
<p>Only safe and private protection levels are supported by gsiftp.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_data_security (<b>globus_ftp_client_operationattr_t</b> * attr, int type, void * credential)</h3>
<p>Set/Get the data channel security context type and credential.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>type</i> The type of credential. Currently only 'P' is supported, and requires a gss_cred_id_t for the credential.
<br/>
<i>credential</i> A credential appropriate for the type specified.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_dcau (<b>globus_ftp_client_operationattr_t</b> * attr, const globus_ftp_control_dcau_t * dcau)</h3>
<p>Set/Get the data channel authentication attribute for an ftp client attribute set.</p>

<p>Data channel authentication is a GridFTP extension, and may not be supported by all servers. If a server supports it, then the default is to delegate a credential to the server, and authenticate all data channels with that delegated credential.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>dcau</i> The value of data channel authentication attribute.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_delayed_pasv (const <b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t delayed_pasv)</h3>
<p>Set/Get whether or not delayed passive should be used</p>

<p>This attribute allows the user to enable delayed passive so the server can provide the passive address after it knows the filename to be transferred.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>delayed_pasv</i> globus_bool_t</p>
<p><b>Note</b></p>
<p>Delayed passive is a GridFTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_disk_stack (<b>globus_ftp_client_operationattr_t</b> * attr, const char * driver_list)</h3>
<p>Set/Get the gridftp xio driver stack used for the file storage.</p>

<p>This attribute allows the user to control which xio drivers will be used for file DSI only. This is an experimental feature of the gridftp server. Only works for third party transfers.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>driver_list</i> driver list in the following format: driver1[:driver1opts][,driver2[:driver2opts]][...]. The string &quot;default&quot; will reset the stack list to the server default.</p>
<p><b>Note</b></p>
<p>This is a GridFTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_layout (<b>globus_ftp_client_operationattr_t</b> * attr, const globus_ftp_control_layout_t * layout)</h3>
<p>Set/Get the layout attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to control the layout of a file being transferred to a striped Grid-FTP server. The striping layout defines what regions of a file will be stored on each stripe of a multiple-striped ftp server.</p>

<p>The layout attribute is used only when the data is being stored on the server (on a put or 3rd party transfer). This attribute is ignored for stream mode data transfers.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>layout</i> The value of layout attribute.</p>
<p><b>See also</b></p>
<p><br/> <b>globus_ftp_client_operationattr_set_parallelism()</b>, <b>globus_ftp_client_operationattr_set_mode()</b></p>
<p><b>Note</b></p>
<p>This is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_list_uses_data_mode (const <b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t list_uses_data_mode)</h3>
<p>Set/Get whether or not list data will use the current data mode</p>

<p>This attribute allows the user to allow list data to be transferred using the current data channel mode.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>list_uses_data_mode</i> globus_bool_t</p>
<p><b>Note</b></p>
<p>List data transfers in nonstandard modes is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_mode (<b>globus_ftp_client_operationattr_t</b> * attr, globus_ftp_control_mode_t mode)</h3>
<p>Set/Get the file transfer mode attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to choose the data channel protocol used to transfer a file. There are two modes supported by this library: stream mode and extended block mode.</p>

<p>Stream mode is a file transfer mode where all data is sent over a single TCP socket, without any data framing. In stream mode, data will arrive in sequential order. This mode is supported by nearly all FTP servers.</p>

<p>Extended block mode is a file transfer mode where data can be sent over multiple parallel connections and to multiple data storage nodes to provide a high-performance data transfer. In extended block mode, data may arrive out-of-order. ASCII type files are not supported in extended block mode.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>mode</i> The value of mode attribute</p>
<p><b>See also</b></p>
<p><br/> <b>globus_ftp_client_operationattr_set_parallelism()</b>, <b>globus_ftp_client_operationattr_set_layout()</b></p>
<p><b>Note</b></p>
<p>Extended block mode is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_net_stack (<b>globus_ftp_client_operationattr_t</b> * attr, const char * driver_list)</h3>
<p>Set/Get the gridftp xio driver stack used for the data channel.</p>

<p>This attribute allows the user to control which xio drivers will be used for data transport. The driver MUST be installed and allowed by the server or the transfer/get/put will result in an error.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>driver_list</i> driver list in the following format: driver1[:driver1opts][,driver2[:driver2opts]][...]. The string &quot;default&quot; will reset the stack list to the server default.</p>
<p><b>Note</b></p>
<p>This is a GridFTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_parallelism (<b>globus_ftp_client_operationattr_t</b> * attr, const globus_ftp_control_parallelism_t * parallelism)</h3>
<p>Set/Get the parallelism attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to control the level of parallelism to be used on an extended block mode file transfer. Currently, only a &quot;fixed&quot; parallelism level is supported. This is interpreted by the FTP server as the number of parallel data connections to be allowed for each stripe of data. Currently, only the &quot;fixed&quot; parallelism type is</p>

<p>This attribute is ignored in stream mode.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>parallelism</i> The value of parallelism attribute.</p>
<p><b>See also</b></p>
<p><br/> <b>globus_ftp_client_operationattr_set_layout()</b>, <b>globus_ftp_client_operationattr_set_mode()</b></p>
<p><b>Note</b></p>
<p>This is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_read_all (<b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t read_all, <b>globus_ftp_client_data_callback_t</b> intermediate_callback, void * intermediate_callback_arg)</h3>
<p>Set/Get the read_all attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to pass in a single buffer to receive all of the data for the current transfer. This buffer must be large enough to hold all of the data for the transfer. Only one buffer may be registered with <b>globus_ftp_client_register_read()</b> when this attribute is used for a get.</p>

<p>In extended block mode, this attribute will cause data to be stored directly into the buffer from multiple streams without any extra data copies.</p>

<p>If the user sets the intermediate callback to a non-null value, this function will be called whenever an intermediate sub-section of the data is received into the buffer.</p>

<p>This attribute is ignored for <b>globus_ftp_client_put()</b> or <b>globus_ftp_client_third_party_transfer()</b> operations.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>read_all</i> The value of read_all attribute.
<br/>
<i>intermediate_callback</i> Callback to be invoked when a subsection of the data has been retreived. This callback may be GLOBUS_NULL, if the user only wants to be notified when the data transfer is completed.
<br/>
<i>intermediate_callback_arg</i> User data to be passed to the intermediate callback function.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_storage_module (<b>globus_ftp_client_operationattr_t</b> * attr, const char * module_name, const char * module_args)</h3>
<p>Set/Get the gridftp storage module (DSI).</p>

<p>This attribute allows the user to control what backend module they use with the gridftp server. The module MUST be implemented by the server or the transfer/get/put will result in an error.</p>

<p>This attribute is ignored in stream mode.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>module_name</i> The backend storage module name
<br/>
<i>module_args</i> The backend storage module parameters</p>
<p><b>Note</b></p>
<p>This is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_striped (<b>globus_ftp_client_operationattr_t</b> * attr, globus_bool_t striped)</h3>
<p>Set/Get the striped attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to force the client library to used the FTP commands to do a striped data transfer, even when the user has not requested a specific file layout via the layout attribute. This is useful when transferring files between servers which use the server side processing commands ERET or ESTO to transform data and send it to particular stripes on the destination server.</p>

<p>The layout attribute is used only when the data is being stored the server (on a put or 3rd party transfer). This attribute is ignored for stream mode data transfers.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>striped</i> The value of striped attribute.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_operationattr_set_parallelism()</b>, <b>globus_ftp_client_operationattr_set_layout()</b> <b>globus_ftp_client_operationattr_set_mode()</b></p>
<p><b>Note</b></p>
<p>This is a Grid-FTP extension, and may not be supported on all FTP servers.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_tcp_buffer (<b>globus_ftp_client_operationattr_t</b> * attr, const globus_ftp_control_tcpbuffer_t * tcp_buffer)</h3>
<p>Set/Get the TCP buffer attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to control the TCP buffer size used for all data channels used in a file transfer. The size of the TCP buffer can make a significant impact on the performance of a file transfer. The user may set the buffer to either a system-dependent default value, or to a fixed value.</p>

<p>The actual implementation of this attribute is designed to be as widely interoperable as possible. In addition to supporting the SBUF command described in the GridFTP protocol extensions document, it also supports other commands and site commands which are used by other servers to set TCP buffer sizes. These are</p>
<ul> <li>SITE RETRBUFSIZE</li> <li>SITE RBUFSZ</li> <li>SITE RBUFSIZ</li> <li>SITE STORBUFIZE</li> <li>SITE SBUFSZ</li> <li>SITE SBUFSIZ</li> <li>SITE BUFSIZE</li>
</ul>
<p>This attribute is affects any type of data transfer done with the ftp client library.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>tcp_buffer</i> The value of tcp_buffer attribute.</p> <h3>globus_result_t globus_ftp_client_operationattr_set_type (<b>globus_ftp_client_operationattr_t</b> * attr, globus_ftp_control_type_t type)</h3>
<p>Set/Get the file representation type attribute for an ftp client attribute set.</p>

<p>This attribute allows the user to choose the file type used for an FTP file transfer. The file may be transferred as either ASCII or a binary image.</p>

<p>When transferring an ASCII file, the data will be transformed in the following way</p>
<ul> <li>the high-order bit will be set to zero</li> <li>end-of line characters will be converted to a CRLF pair for the data transfer, and then converted to native format before being returned to the user's data callbacks.</li>
</ul>
<p>The default type for the ftp client library is binary.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>type</i> The value of type attribute.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
