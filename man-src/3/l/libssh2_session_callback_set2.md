---
title: "libssh2_session_callback_set2(3)"
name: "libssh2_session_callback_set2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_callback_set2/"
description: "libssh2_session_callback_set2 – set a callback function"
---

<p>libssh2_session_callback_set2 – set a callback function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
libssh2_cb_generic *
libssh2_session_callback_set2(LIBSSH2_SESSION *session, int cbtype,
                              libssh2_cb_generic *callback);</code></pre><h2>DESCRIPTION</h2>
<p>Sets a custom callback handler for a previously initialized session object. Callbacks are triggered by the receipt of special packets at the Transport layer. To disable a callback, set it to NULL.</p>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>cbtype</i> - Callback type. One of the types listed in Callback Types.</p>
<p><i>callback</i> - Pointer to custom callback function. The prototype for this function must match the associated callback declaration macro.</p> <h2>CALLBACK TYPES</h2>
<dl> 
<dt>LIBSSH2_CALLBACK_IGNORE</dt> 
<dd>Called when a SSH_MSG_IGNORE message is received</dd> 
<dt>LIBSSH2_CALLBACK_DEBUG</dt> 
<dd>Called when a SSH_MSG_DEBUG message is received</dd> 
<dt>LIBSSH2_CALLBACK_DISCONNECT</dt> 
<dd>Called when a SSH_MSG_DISCONNECT message is received</dd> 
<dt>LIBSSH2_CALLBACK_MACERROR</dt> 
<dd>Called when a mismatched MAC has been detected in the transport layer. If the function returns 0, the packet will be accepted nonetheless.</dd> 
<dt>LIBSSH2_CALLBACK_X11</dt> 
<dd>Called when an X11 connection has been accepted</dd> 
<dt>LIBSSH2_CALLBACK_SEND</dt> 
<dd>Called when libssh2 wants to send data on the connection. Can be set to a custom function to handle I/O your own way. <p>The prototype of the callback:</p>  <pre>ssize_t sendcb(libssh2_socket_t sockfd, const void *buffer,
               size_t length, int flags, void **abstract);</pre> <p><b>sockfd</b> is the socket to write to, <b>buffer</b> points to the data to send, <b>length</b> is the size of the data, <b>flags</b> is the flags that would have been used to a <i>send()</i> call and <b>abstract</b> is a pointer to the abstract pointer set in the <i><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</i> call.</p> <p>The callback returns the number of bytes sent, or -1 for error. The special return code <b>-EAGAIN</b> can be returned to signal that the send was aborted to prevent getting blocked and it needs to be called again.</p> </dd> 
<dt>LIBSSH2_CALLBACK_RECV</dt> 
<dd>Called when libssh2 wants to read data from the connection. Can be set to a custom function to handle I/O your own way. <p>The prototype of the callback:</p>  <pre>ssize_t recvcb(libssh2_socket_t sockfd, void *buffer,
               size_t length, int flags, void **abstract);</pre> <p><b>sockfd</b> is the socket to read from, <b>buffer</b> where to store received data into, <b>length</b> is the size of the buffer, <b>flags</b> is the flags that would have been used to a <i>recv()</i> call and <b>abstract</b> is a pointer to the abstract pointer set in the <i><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</i> call.</p> <p>The callback returns the number of bytes read, or -1 for error. The special return code <b>-EAGAIN</b> can be returned to signal that the read was aborted to prevent getting blocked and it needs to be called again.</p> </dd> 
<dt>LIBSSH2_CALLBACK_AUTHAGENT</dt> 
<dd>Called during authentication process to allow the client to connect to the ssh-agent and perform any setup, such as configuring the agent or adding keys. <p>The prototype of the callback:</p>  <pre>void authagent(LIBSSH2_SESSION* session, LIBSSH2_CHANNEL *channel,
               void **abstract);</pre> </dd> 
<dt>LIBSSH2_CALLBACK_AUTHAGENT_IDENTITIES</dt> 
<dd>Not called by libssh2. The client is responsible for calling this method when a SSH2_AGENTC_REQUEST_IDENTITIES message has been received. <p>The prototype of the callback:</p>  <pre>void identities(LIBSSH2_SESSION* session, void *buffer,
                const char *agent_path,
                void **abstract)</pre> <p><b>buffer</b> must be filled in by the callback. Different clients may implement this differently. For example, one client may pass in an unsigned char ** for this parameter, while another may pass in a pointer to a struct.</p> <p>Regardless of the type of buffer used, the client will need to send back a list of identities in the following format.</p> <p>uint32 buffer length uint32 number of entries entries</p> <p>Where each entry in the entries list is of the format:</p> <p>string data cstring comment</p> <p><b>agent_path</b> The path to a running ssh-agent on the client machine, from which identities can be listed.</p> </dd> 
<dt>LIBSSH2_CALLBACK_AUTHAGENT_SIGN</dt> 
<dd>Not called by libssh2. The client is responsible for calling this method when a SSH2_AGENTC_SIGN_REQUEST message has been received. <p>The prototype of the callback:</p>  <pre>void sign(LIBSSH2_SESSION* session,
          unsigned char *blob, unsigned int blen,
          const unsigned char *data, unsigned int dlen,
          unsigned char **sig, unsigned int *sig_len,
          const char *agent_path,
          void **abstract);</pre> <p>When interfacing with an ssh-agent installed on the client system, this method can call libssh2_agent_sign(3) to perform signing.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Pointer to previous callback handler. Returns NULL if no prior callback handler was set or the callback type was unknown.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> <b>libssh2_agent_sign(3)</b></p>
