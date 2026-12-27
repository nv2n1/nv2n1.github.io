---

title: "globus_gass_transfer_requestattr_implementation(3)"
name: "globus_gass_transfer_requestattr_implementation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_transfer_requestattr_implementation/"
description: "globus_gass_transfer_requestattr_implementation – Implementing Request Attributes"
---

<p>globus_gass_transfer_requestattr_implementation – Implementing Request Attributes</p>
<p> <br/> - Implementing Request Attributes.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>globus_object_t * globus_gass_transfer_requestattr_initialize (globus_object_t *obj, char *proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse)</code></pre><h3>Connection Reuse</h3><pre><code>globus_object_t * globus_gass_transfer_socket_requestattr_initialize (globus_object_t *obj, char *proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay)</code></pre><h3>TCP Nodelay</h3><pre><code>globus_object_t * globus_gass_transfer_secure_requestattr_initialize (globus_object_t *obj, char *proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay, globus_gass_transfer_authorization_t authorization, char *subject)</code></pre><h3>Authorization</h3><pre><code>globus_object_t * globus_gass_transfer_listenerattr_initialize (globus_object_t *obj, int backlog, unsigned short port)</code></pre><h2>Detailed Description</h2>
<p>Implementing Request Attributes.</p>

 <h2>Function Documentation</h2> <h3>globus_object_t * globus_gass_transfer_listenerattr_initialize (globus_object_t * obj, int backlog, unsigned short port)</h3>
<p>Initialize a base listener attribute.</p>

<p><b>Parameters</b></p>
<p><i>obj</i>
<br/>
<i>backlog</i>
<br/>
<i>port</i></p>
<p><b>Returns</b></p>
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_LISTENERTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h3>globus_object_t * globus_gass_transfer_requestattr_initialize (globus_object_t * obj, char * proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse)</h3>
<p>Initialize a base request attribute.</p>

<p><b>Parameters</b></p>
<p><i>obj</i>
<br/>
<i>proxy_url</i>
<br/>
<i>block_size</i>
<br/>
<i>file_mode</i>
<br/>
<i>connection_reuse</i></p>
<p><b>Returns</b></p>
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_REQUESTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h3>globus_object_t * globus_gass_transfer_secure_requestattr_initialize (globus_object_t * obj, char * proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay, globus_gass_transfer_authorization_t authorization, char * subject)</h3>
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
<p>Returns the <i>obj</i> pointer if the object inherited from the <i>GLOBUS_GASS_OBJECT_TYPE_SECURE_REQUESTATTR</i> type and the attribute could be initialized; GLOBUS_NULL otherwise.</p> <h3>globus_object_t * globus_gass_transfer_socket_requestattr_initialize (globus_object_t * obj, char * proxy_url, globus_size_t block_size, globus_gass_transfer_file_mode_t file_mode, globus_bool_t connection_reuse, int sndbuf, int rcvbuf, globus_bool_t nodelay)</h3>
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
