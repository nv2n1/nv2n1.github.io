---

title: "globus_i_ftp_client_data_target_t(3)"
name: "globus_i_ftp_client_data_target_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_i_ftp_client_data_target_t/"
description: "globus_i_ftp_client_data_target_t – Data connection caching information."
---

<p>globus_i_ftp_client_data_target_t – Data connection caching information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;globus_i_ftp_client.h&gt;</code></pre><h3>Data Fields</h3><p>struct globus_i_ftp_client_target_s * source struct globus_i_ftp_client_target_s * dest globus_i_ftp_client_operation_t operation</p><h2>Detailed Description</h2>
<p>Data connection caching information.</p> <h2>Field Documentation</h2> <h3>struct <b>globus_i_ftp_client_target_s</b>* globus_i_ftp_client_data_target_t::dest</h3>
<p>A pointer to the source of whatever FTP operation this data channel was last used on.</p> <h3>globus_i_ftp_client_operation_t globus_i_ftp_client_data_target_t::operation</h3>
<p>The type of operation which this data channel was used for.</p> <h3>struct <b>globus_i_ftp_client_target_s</b>* globus_i_ftp_client_data_target_t::source</h3>
<p>A pointer to the source of whatever FTP operation this data channel was last used on.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
