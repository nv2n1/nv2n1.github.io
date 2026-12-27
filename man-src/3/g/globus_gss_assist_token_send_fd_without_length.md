---

title: "globus_gss_assist_token_send_fd_without_length(3)"
name: "globus_gss_assist_token_send_fd_without_length"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gss_assist_token_send_fd_without_length/"
description: "globus_gss_assist_tokens – Token Transport"
---

<p>globus_gss_assist_tokens – Token Transport</p>
<p> <br/> - Send and Receive Security Tokens.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_gss_assist_token_get_fd (void *arg, void **bufp, size_t *sizep) Get token from a FILE *. int globus_gss_assist_token_send_fd (void *arg, void *buf, size_t size) Send token via a FILE *. int globus_gss_assist_token_send_fd_without_length (void *arg, void *buf, size_t size) Send token to a FILE *. int globus_gss_assist_token_send_fd_ex (void *exp, void *buf, size_t size) Send a token to a FILE *.</p><h2>Detailed Description</h2>
<p>Send and Receive Security Tokens.</p>
<p>The functions in this section are used to send and receive GSSAPI tokens using various methods. These are used by the <b>Security Context Management</b> functions.</p> <h2>Function Documentation</h2> <h3>int globus_gss_assist_token_get_fd (void * arg, void ** bufp, size_t * sizep)</h3>
<p>Get token from a FILE *. Use a open FILE handle to get a token. This function provides parameter types that allow it to be passed to <b>globus_gss_assist_init_sec_context</b> and <b>globus_gss_assist_accept_sec_context</b></p>

<p><b>Parameters</b></p>
<p><i>arg</i> the FILE * stream cast to a void pointer
<br/>
<i>bufp</i> the resulting token
<br/>
<i>sizep</i> the size (number of bytes) read into bufp</p>
<p><b>Returns</b></p>
<p>0 on success &gt; 0 is internal return &lt; 0 is the -errno</p> <h3>int globus_gss_assist_token_send_fd (void * arg, void * buf, size_t size)</h3>
<p>Send token via a FILE *. Write a token to the open FILE handle. Will write it with a 4 byte length. This function provides parameter types that allow it to be passed to <b>globus_gss_assist_init_sec_context</b> and <b>globus_gss_assist_accept_sec_context</b></p>

<p><b>Parameters</b></p>
<p><i>arg</i> the FILE * stream to send the token on
<br/>
<i>buf</i> the token
<br/>
<i>size</i> the size of the token in bytes</p>
<p><b>Returns</b></p>
<p>0 on success &gt;0 on error &lt;0 on errno error</p> <h3>int globus_gss_assist_token_send_fd_ex (void * exp, void * buf, size_t size)</h3>
<p>Send a token to a FILE *. Write a token to the open FILE *. This function will look at the flag to determine if the length field needs to be written.</p>

<p><b>Parameters</b></p>
<p><i>exp</i> the globus_gss_assist_ex variable that holds the FILE * stream and flags to bet set
<br/>
<i>buf</i> the token buffer to send
<br/>
<i>size</i> size of the token buffer</p>
<p><b>Returns</b></p>
<p>0 on success &gt;0 on error &lt;0 on errno error (-errno)</p> <h3>int globus_gss_assist_token_send_fd_without_length (void * arg, void * buf, size_t size)</h3>
<p>Send token to a FILE *. Write a token to the open FILE. This function will write it without a length, so that the FILE stream only contains GSSAPI tokens.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gss_assist from the source code.</p>
