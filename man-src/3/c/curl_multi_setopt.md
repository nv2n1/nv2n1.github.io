---

title: "curl_multi_setopt(3)"
name: "curl_multi_setopt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_setopt/"
description: "curl_multi_setopt – set options for a curl multi handle"
---

<p>curl_multi_setopt – set options for a curl multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *multi, CURLMoption option, parameter);</code></pre><h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> is used to tell a libcurl multi handle how to behave. By using the appropriate options to <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i>, you can change libcurl's behavior when using that multi handle. All options are set with the <i>option</i> followed by the <i>parameter</i>. That parameter can be a <b>long</b>, a <b>function pointer</b>, an <b>object pointer</b> or a <b>curl_off_t</b> type, depending on what the specific option expects. Read this manual carefully as bad input values may cause libcurl to behave badly. You can only set one option in each function call.</p> <h2>OPTIONS</h2>
<dl> 
<dt>CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</dt> 
<dd><b>deprecated</b> See <i><a href="/docs/linux/man/3-curlmopt_chunk_length_penalty_size/">CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</a>(3)</i></dd> 
<dt>CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</dt> 
<dd><b>deprecated</b> See <i><a href="/docs/linux/man/3-curlmopt_content_length_penalty_size/">CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</a>(3)</i></dd> 
<dt>CURLMOPT_MAXCONNECTS</dt> 
<dd>Size of connection cache. See <i><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a>(3)</i></dd> 
<dt>CURLMOPT_MAX_CONCURRENT_STREAMS</dt> 
<dd>Max concurrent streams for http2. See <i>CURLMOPT_MAX_CONCURRENT_STREAMS(3)</i></dd> 
<dt>CURLMOPT_MAX_HOST_CONNECTIONS</dt> 
<dd>Max number of connections to a single host. See <i><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a>(3)</i></dd> 
<dt>CURLMOPT_MAX_PIPELINE_LENGTH</dt> 
<dd><b>deprecated</b>. See <i><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a>(3)</i></dd> 
<dt>CURLMOPT_MAX_TOTAL_CONNECTIONS</dt> 
<dd>Max simultaneously open connections. See <i><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a>(3)</i></dd> 
<dt>CURLMOPT_NETWORK_CHANGED</dt> 
<dd>Signal that the network has changed. See <i>CURLMOPT_NETWORK_CHANGED(3)</i></dd> 
<dt>CURLMOPT_NOTIFYDATA</dt> 
<dd>Custom pointer passed to the notify callback. See <i>CURLMOPT_NOTIFYDATA(3)</i></dd> 
<dt>CURLMOPT_NOTIFYFUNCTION</dt> 
<dd>Callback that receives notifications. See <i>CURLMOPT_NOTIFYFUNCTION(3)</i></dd> 
<dt>CURLMOPT_PIPELINING</dt> 
<dd>Enable HTTP multiplexing. See <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i></dd> 
<dt>CURLMOPT_PIPELINING_SERVER_BL</dt> 
<dd><b>deprecated</b>. See <i><a href="/docs/linux/man/3-curlmopt_pipelining_server_bl/">CURLMOPT_PIPELINING_SERVER_BL</a>(3)</i></dd> 
<dt>CURLMOPT_PIPELINING_SITE_BL</dt> 
<dd><b>deprecated</b>. See <i><a href="/docs/linux/man/3-curlmopt_pipelining_site_bl/">CURLMOPT_PIPELINING_SITE_BL</a>(3)</i></dd> 
<dt>CURLMOPT_PUSHDATA</dt> 
<dd>Pointer to pass to push callback. See <i>CURLMOPT_PUSHDATA(3)</i></dd> 
<dt>CURLMOPT_PUSHFUNCTION</dt> 
<dd>Callback that approves or denies server pushes. See <i>CURLMOPT_PUSHFUNCTION(3)</i></dd> 
<dt>CURLMOPT_QUICK_EXIT</dt> 
<dd>Enable a quicker cleanup of the multi handle. See <i>CURLMOPT_QUICK_EXIT(3)</i></dd> 
<dt>CURLMOPT_RESOLVE_THREADS_MAX</dt> 
<dd>Max threads used for threaded DNS resolver. See <i>CURLMOPT_RESOLVE_THREADS_MAX(3)</i></dd> 
<dt>CURLMOPT_SOCKETDATA</dt> 
<dd>Custom pointer passed to the socket callback. See <i><a href="/docs/linux/man/3-curlmopt_socketdata/">CURLMOPT_SOCKETDATA</a>(3)</i></dd> 
<dt>CURLMOPT_SOCKETFUNCTION</dt> 
<dd>Callback informed about what to wait for. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i></dd> 
<dt>CURLMOPT_TIMERDATA</dt> 
<dd>Custom pointer to pass to timer callback. See <i><a href="/docs/linux/man/3-curlmopt_timerdata/">CURLMOPT_TIMERDATA</a>(3)</i></dd> 
<dt>CURLMOPT_TIMERFUNCTION</dt> 
<dd>Callback to receive timeout values. See <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i></dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#define MAX_PARALLEL 45
int main(void)
{
  CURLM *multi = curl_multi_init();
  /* Limit the amount of simultaneous connections curl should allow: */
  curl_multi_setopt(multi, CURLMOPT_MAXCONNECTS, (long)MAX_PARALLEL);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>Note that it returns a CURLM_UNKNOWN_OPTION if you try setting an option that this version of libcurl does not know of.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a></b>(3)</p>
