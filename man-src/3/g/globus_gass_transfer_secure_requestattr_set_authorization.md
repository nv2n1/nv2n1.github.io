---

title: "globus_gass_transfer_secure_requestattr_set_authorization(3)"
name: "globus_gass_transfer_secure_requestattr_set_authorization"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_secure_requestattr_set_authorization/"
description: "globus_gass_transfer_requestattr – Request Attributes"
---

<p>globus_gass_transfer_requestattr – Request Attributes</p>
<p> <br/> - Request Attributes.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int globus_gass_transfer_requestattr_init (globus_gass_transfer_requestattr_t *attr, char *url_scheme)
int globus_gass_transfer_requestattr_destroy (globus_gass_transfer_requestattr_t *attr)</code></pre><h3>Proxy Server</h3><pre><code>int globus_gass_transfer_requestattr_set_proxy_url (globus_gass_transfer_requestattr_t *attr, char *proxy_url)</code></pre><h3>Block Size</h3><pre><code>int globus_gass_transfer_requestattr_set_block_size (globus_gass_transfer_requestattr_t *attr, globus_size_t block_size)</code></pre><h3>File Mode</h3><pre><code>int globus_gass_transfer_requestattr_set_file_mode (globus_gass_transfer_requestattr_t *attr, globus_gass_transfer_file_mode_t file_mode)</code></pre><h3>Connection Reuse</h3><pre><code>int globus_gass_transfer_requestattr_set_connection_reuse (globus_gass_transfer_requestattr_t *attr, globus_bool_t connection_reuse)
globus_object_t * globus_gass_transfer_socket_requestattr_initialize (globus_object_t *obj, char *proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay)</code></pre><h3>Socket Send Buffer Size</h3><pre><code>int globus_gass_transfer_requestattr_set_socket_sndbuf (globus_gass_transfer_requestattr_t *attr, int sndbuf)</code></pre><h3>Receive Socket Buffer</h3><pre><code>int globus_gass_transfer_requestattr_set_socket_rcvbuf (globus_gass_transfer_requestattr_t *attr, int rcvbuf)</code></pre><h3>TCP Nodelay</h3><pre><code>int globus_gass_transfer_requestattr_set_socket_nodelay (globus_gass_transfer_requestattr_t *attr, globus_bool_t nodelay)
globus_object_t * globus_gass_transfer_secure_requestattr_initialize (globus_object_t *obj, char *proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay, globus_gass_transfer_authorization_t authorization, char *subject)</code></pre><h3>Authorization</h3><pre><code>int globus_gass_transfer_secure_requestattr_set_authorization (globus_gass_transfer_requestattr_t *attr, globus_gass_transfer_authorization_t mode, char *subject)
globus_object_t * globus_gass_transfer_listenerattr_initialize (globus_object_t *obj, int backlog, unsigned short port)
int globus_gass_transfer_listenerattr_init (globus_gass_transfer_listenerattr_t *attr, char *url_scheme)</code></pre><h2>Detailed Description</h2>
<p>Request Attributes.</p>
<p>The GASS Transfer library uses Globus objects to provide an extensible way of creating protocol-specific attributes.</p> <h2>Function Documentation</h2> <h3>int globus_gass_transfer_listenerattr_init (globus_gass_transfer_listenerattr_t * attr, char * url_scheme)</h3>
<p>Initialize a listener attribute.</p>

<p>This function initializes the <i>attr</i> to contain a new protocol-specific listener attribute.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to be initialized.
<br/>
<i>url_scheme</i> The scheme which which the attribute will be used for.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully initialized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> Either <i>attr</i> or <i>url_scheme</i> was GLOBUS_NULL.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> No protocol module currently registered with GASS Transfer Library handles URLs with the specified <i>url_scheme</i>.</p> <h3>globus_object_t * globus_gass_transfer_listenerattr_initialize (globus_object_t * obj, int backlog, unsigned short port)</h3>
<p>Initialize a base listener attribute.</p>

<p><b>Parameters</b></p>
<p><i>obj</i>
<br/>
<i>backlog</i>
<br/>
<i>port</i></p>
<p><b>Returns</b></p>
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_LISTENERTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h3>int globus_gass_transfer_requestattr_destroy (globus_gass_transfer_requestattr_t * attr)</h3>
<p>Destroy a request attribute.</p>

<p>This function destroys the attribute set specified in <i>attr</i>.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to be destroyed.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully destroyed.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_init (globus_gass_transfer_requestattr_t * attr, char * url_scheme)</h3>
<p>Initialize a request attribute.</p>

<p>This function initializes the <i>attr</i> to contain a new protocol-specific request attribute.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to be initialized.
<br/>
<i>url_scheme</i> The scheme which which the attribute will be used for.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully initialized.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> Either <i>attr</i> or <i>url_scheme</i> was GLOBUS_NULL.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NOT_IMPLEMENTED</i> No protocol module currently registered with GASS Transfer Library handles URLs with the specified <i>url_scheme</i>.</p> <h3>int globus_gass_transfer_requestattr_set_block_size (globus_gass_transfer_requestattr_t * attr, globus_size_t block_size)</h3>
<p>Set/Get the block size attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to suggest a preferred block size of a server to handle a URL request.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>block_size</i> The data block size that should be used to process requests with this attribute set.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_connection_reuse (globus_gass_transfer_requestattr_t * attr, globus_bool_t connection_reuse)</h3>
<p>Set/Get the connection reuse attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control whether the connection associated with a GASS Transfer request should be reused after the file transfer has completed.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>connection_reuse</i> The value of the connection reuse attribute.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_file_mode (globus_gass_transfer_requestattr_t * attr, globus_gass_transfer_file_mode_t file_mode)</h3>
<p>Set/Get the file mode attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control whether the file will be transferred in ASCII or binary file mode.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>file_mode</i> The value of the file mode attribute.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_proxy_url (globus_gass_transfer_requestattr_t * attr, char * proxy_url)</h3>
<p>Set/Get the proxy server attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to use a proxy server to handle a URL request.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to be modified
<br/>
<i>proxy_url</i> The new value of the proxy_url attribute. This may be GLOBUS_NULL if no proxy is to be used to access URLs with this attribute set.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_socket_nodelay (globus_gass_transfer_requestattr_t * attr, globus_bool_t nodelay)</h3>
<p>Set/Get the TCP nodelay attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control the socket receive buffer associated with a GASS Transfer request should be reused after the file transfer has completed.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>nodelay</i> The value of the nodelay attribute.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_socket_rcvbuf (globus_gass_transfer_requestattr_t * attr, int rcvbuf)</h3>
<p>Set/Get the receive buffer size attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control the socket receive buffer associated with a GASS Transfer request should be reused after the file transfer has completed.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>rcvbuf</i> The value of the socket buffer.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>int globus_gass_transfer_requestattr_set_socket_sndbuf (globus_gass_transfer_requestattr_t * attr, int sndbuf)</h3>
<p>Set/Get the send buffer size attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control the socket send buffer associated with a GASS Transfer request should be reused after the file transfer has completed.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>sndbuf</i> The value of the socket buffer.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>globus_object_t * globus_gass_transfer_secure_requestattr_initialize (globus_object_t * obj, char * proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay, globus_gass_transfer_authorization_t authorization, char * subject)</h3>
<p>Initialize a secure request attribute.</p>

<p><b>Parameters</b></p>
<p><i>obj</i>
<br/>
<i>proxy_url</i>
<br/>
<i>block_size</i>
<br/>
<i>file_mode</i>
<br/>
<i>connection_reuse</i>
<br/>
<i>sndbuf</i>
<br/>
<i>rcvbuf</i>
<br/>
<i>nodelay</i>
<br/>
<i>authorization</i>
<br/>
<i>subject</i></p>
<p><b>Returns</b></p>
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_SECURE_REQUESTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h3>int globus_gass_transfer_secure_requestattr_set_authorization (globus_gass_transfer_requestattr_t * attr, globus_gass_transfer_authorization_t mode, char * subject)</h3>
<p>Set/Get the authorization attribute for a GASS transfer attribute set.</p>

<p>This attribute allows the user to control what type of authorization should be done when GASS Transfer requests are processed.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The attribute set to query or modify.
<br/>
<i>mode</i> The authorization mode to use.
<br/>
<i>subject</i> The subject name of the authorized subject, if <i>mode</i> is GLOBUS_GASS_TRANSFER_AUTHORIZE_SUBJECT</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The attribute was successfully updated.
<br/>
<i>GLOBUS_GASS_TRANSFER_ERROR_NULL_POINTER</i> The <i>attr</i> was GLOBUS_NULL.</p> <h3>globus_object_t * globus_gass_transfer_socket_requestattr_initialize (globus_object_t * obj, char * proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay)</h3>
<p>Initialize a socket request attribute.</p>

<p><b>Parameters</b></p>
<p><i>obj</i>
<br/>
<i>proxy_url</i>
<br/>
<i>block_size</i>
<br/>
<i>file_mode</i>
<br/>
<i>connection_reuse</i>
<br/>
<i>sndbuf</i>
<br/>
<i>rcvbuf</i>
<br/>
<i>nodelay</i></p>
<p><b>Returns</b></p>
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_SOCKET_REQUESTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_transfer from the source code.</p>
