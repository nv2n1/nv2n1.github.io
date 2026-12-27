---
title: "SSL_get_stream_write_error_code(3)"
name: "ssl_get_stream_write_error_code"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_stream_write_error_code/"
description: "SSL_get_stream_read_state, SSL_get_stream_write_state, SSL_get_stream_read_error_code, SSL_get_stream_write_error_code, SSL_STREAM_STATE_NONE, SSL_STREAM_STATE_OK, SSL_STREAM_STATE_WRONG_DIR, SSL_STREAM_STATE_FINISHED, SSL_STREAM_STATE_RESET_LOCAL, SSL_STREAM_STATE_RESET_REMOTE, SSL_STREAM_STATE_CONN_CLOSED – get QUIC stream state"
---

<p>SSL_get_stream_read_state, SSL_get_stream_write_state, SSL_get_stream_read_error_code, SSL_get_stream_write_error_code, SSL_STREAM_STATE_NONE, SSL_STREAM_STATE_OK, SSL_STREAM_STATE_WRONG_DIR, SSL_STREAM_STATE_FINISHED, SSL_STREAM_STATE_RESET_LOCAL, SSL_STREAM_STATE_RESET_REMOTE, SSL_STREAM_STATE_CONN_CLOSED - get QUIC stream state</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_STREAM_STATE_NONE
 #define SSL_STREAM_STATE_OK
 #define SSL_STREAM_STATE_WRONG_DIR
 #define SSL_STREAM_STATE_FINISHED
 #define SSL_STREAM_STATE_RESET_LOCAL
 #define SSL_STREAM_STATE_RESET_REMOTE
 #define SSL_STREAM_STATE_CONN_CLOSED
 int SSL_get_stream_read_state(SSL *ssl);
 int SSL_get_stream_write_state(SSL *ssl);
 int SSL_get_stream_read_error_code(SSL *ssl, uint64_t *app_error_code);
 int SSL_get_stream_write_error_code(SSL *ssl, uint64_t *app_error_code);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_stream_read_state()</b> and <b>SSL_get_stream_write_state()</b> retrieve the overall state of the receiving and sending parts of a QUIC stream, respectively.</p>
<p>They both return one of the following values:</p>
<dl> 
<dt><b>SSL_STREAM_STATE_NONE</b></dt> 
<dd>This value is returned if called on a non-QUIC SSL object, or on a QUIC connection SSL object without a default stream attached.</dd> 
<dt><b>SSL_STREAM_STATE_OK</b></dt> 
<dd>This value is returned on a stream which has not been concluded and remains healthy.</dd> 
<dt><b>SSL_STREAM_STATE_WRONG_DIR</b></dt> 
<dd>This value is returned if <b>SSL_get_stream_read_state()</b> is called on a locally-initiated (and thus send-only) unidirectional stream, or, conversely, if <b>SSL_get_stream_write_state()</b> is called on a remotely-initiated (and thus receive-only) unidirectional stream.</dd> 
<dt><b>SSL_STREAM_STATE_FINISHED</b></dt> 
<dd>For <b>SSL_get_stream_read_state()</b>, this value is returned when the remote peer has signalled the end of the receiving part of the stream. Note that there may still be residual data available to read via <b>SSL_read</b>(3) when this state is returned. <p>For <b>SSL_get_stream_write_state()</b>, this value is returned when the local application has concluded the stream using <b>SSL_stream_conclude</b>(3). Future <b>SSL_write</b>(3) calls will not succeed.</p> </dd> 
<dt><b>SSL_STREAM_STATE_RESET_LOCAL</b></dt> 
<dd>This value is returned when the applicable stream part was reset by the local application. <p>For <b>SSL_get_stream_read_state()</b>, this means that the receiving part of the stream was aborted using a locally transmitted QUIC <b>STOP_SENDING</b> frame. It may or may not still be possible to obtain any residual data which remains to be read by calling <b>SSL_read</b>(3).</p> <p>For <b>SSL_get_stream_write_state()</b>, this means that the sending part of the stream was aborted, for example because the application called <b>SSL_stream_reset</b>(3), or because a QUIC stream SSL object with an un-concluded sending part was freed using <b>SSL_free</b>(3). Calls to <b>SSL_write</b>(3) will fail.</p> <p>When this value is returned, the application error code which was signalled can be obtained by calling <b>SSL_get_stream_read_error_code()</b> or <b>SSL_get_stream_write_error_code()</b> as appropriate.</p> </dd> 
<dt><b>SSL_STREAM_STATE_RESET_REMOTE</b></dt> 
<dd>This value is returned when the applicable stream part was reset by the remote peer. <p>For <b>SSL_get_stream_read_state()</b>, this means that the peer sent a QUIC <b>RESET_STREAM</b> frame for the receiving part of the stream; the receiving part of the stream was logically aborted by the peer.</p> <p>For <b>SSL_get_stream_write_state()</b>, this means that the peer sent a QUIC <b>STOP_SENDING</b> frame for the sending part of the stream; the peer has indicated that it does not wish to receive further data on the sending part of the stream. Calls to <b>SSL_write</b>(3) will fail.</p> <p>When this value is returned, the application error code which was signalled can be obtained by calling <b>SSL_get_stream_read_error_code()</b> or <b>SSL_get_stream_write_error_code()</b> as appropriate.</p> </dd> 
<dt><b>SSL_STREAM_STATE_CONN_CLOSED</b></dt> 
<dd>The QUIC connection to which the stream belongs was closed. You can obtain information about the circumstances of this closure using <b>SSL_get_conn_close_info</b>(3). There may still be residual data available to read via <b>SSL_read</b>(3) when this state is returned. Calls to <b>SSL_write</b>(3) will fail. <b>SSL_get_stream_read_state()</b> will return this state if and only if <b>SSL_get_stream_write_state()</b> will also return this state.</dd>
</dl>
<p><b>SSL_get_stream_read_error_code()</b> and <b>SSL_get_stream_write_error_code()</b> provide the application error code which was signalled during non-normal termination of the receiving or sending parts of a stream, respectively. On success, the application error code is written to <i>*app_error_code</i>.</p> <h2>NOTES</h2>
<p>If a QUIC connection is closed, the stream state for all streams transitions to <b>SSL_STREAM_STATE_CONN_CLOSED</b>, but no application error code can be retrieved using <b>SSL_get_stream_read_error_code()</b> or <b>SSL_get_stream_write_error_code()</b>, as the QUIC connection closure process does not cause an application error code to be associated with each individual stream still existing at the time of connection closure. However, you can obtain the overall error code associated with the connection closure using <b>SSL_get_conn_close_info</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_stream_read_state()</b> and <b>SSL_get_stream_write_state()</b> return one of the <b>SSL_STREAM_STATE</b> values. If called on a non-QUIC SSL object, or a QUIC connection SSL object without a default stream, <b>SSL_STREAM_STATE_NONE</b> is returned.</p>
<p><b>SSL_get_stream_read_error_code()</b> and <b>SSL_get_stream_write_error_code()</b> return 1 on success and 0 if the stream was terminated normally. They return -1 on error, for example if the stream is still healthy, was still healthy at the time of connection closure, if called on a stream for which the respective stream part does not exist (e.g. on a unidirectional stream), or if called on a non-QUIC object or a QUIC connection SSL object without a default stream attached.</p> <h2>SEE ALSO</h2>
<p><b>SSL_stream_conclude</b>(3), <b>SSL_stream_reset</b>(3), <b>SSL_new_stream</b>(3), <b>SSL_accept_stream</b>(3), <b>SSL_get_conn_close_info</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
