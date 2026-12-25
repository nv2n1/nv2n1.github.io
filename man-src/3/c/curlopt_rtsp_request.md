---
title: "curlopt_rtsp_request(3)"
name: "curlopt_rtsp_request"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_rtsp_request/"
description: "curlopt_rtsp_request – RTSP request"
---

<p>CURLOPT_RTSP_REQUEST – RTSP request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RTSP_REQUEST, long request);</code></pre><h2>DESCRIPTION</h2>
<p>Tell libcurl what kind of RTSP request to make. Pass one of the following RTSP enum values as a long in the <i>request</i> argument. Unless noted otherwise, commands require the Session ID to be initialized.</p>
<dl> 
<dt>CURL_RTSPREQ_OPTIONS</dt> 
<dd>Used to retrieve the available methods of the server. The application is responsible for parsing and obeying the response. The session ID is not needed for this method.</dd> 
<dt>CURL_RTSPREQ_DESCRIBE</dt> 
<dd>Used to get the low level description of a stream. The application should note what formats it understands in the <i>'Accept:'</i> header. Unless set manually, libcurl automatically adds in <i>'Accept: application/sdp'</i>. Time-condition headers are added to Describe requests if the <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i> option is used. (The session ID is not needed for this method)</dd> 
<dt>CURL_RTSPREQ_ANNOUNCE</dt> 
<dd>When sent by a client, this method changes the description of the session. For example, if a client is using the server to record a meeting, the client can use Announce to inform the server of all the meta-information about the session. ANNOUNCE acts like an HTTP PUT or POST like <i>CURL_RTSPREQ_SET_PARAMETER</i></dd> 
<dt>CURL_RTSPREQ_SETUP</dt> 
<dd>Setup is used to initialize the transport layer for the session. The application must set the desired Transport options for a session by using the <i><a href="/docs/linux/man/3-curlopt_rtsp_transport/">CURLOPT_RTSP_TRANSPORT</a>(3)</i> option prior to calling setup. If no session ID is currently set with <i><a href="/docs/linux/man/3-curlopt_rtsp_session_id/">CURLOPT_RTSP_SESSION_ID</a>(3)</i>, libcurl extracts and uses the session ID in the response to this request. The session ID is not needed for this method.</dd> 
<dt>CURL_RTSPREQ_PLAY</dt> 
<dd>Send a Play command to the server. Use the <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i> option to modify the playback time (e.g. <i>npt=10-15</i>).</dd> 
<dt>CURL_RTSPREQ_PAUSE</dt> 
<dd>Send a Pause command to the server. Use the <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i> option with a single value to indicate when the stream should be halted. (e.g. <i>npt=25</i>)</dd> 
<dt>CURL_RTSPREQ_TEARDOWN</dt> 
<dd>This command terminates an RTSP session. Closing a connection does not terminate the RTSP session since it is valid to control an RTSP session over different connections.</dd> 
<dt>CURL_RTSPREQ_GET_PARAMETER</dt> 
<dd>Retrieve a parameter from the server. By default, libcurl adds a <i>Content-Type: text/parameters</i> header on all non-empty requests unless a custom one is set. GET_PARAMETER acts like an HTTP PUT or POST (see <i>CURL_RTSPREQ_SET_PARAMETER</i>). Applications wishing to send a heartbeat message (e.g. in the presence of a server-specified timeout) should send use an empty GET_PARAMETER request.</dd> 
<dt>CURL_RTSPREQ_SET_PARAMETER</dt> 
<dd>Set a parameter on the server. By default, libcurl uses a *Content-Type: text/parameters* header unless a custom one is set. The interaction with SET_PARAMETER is much like an HTTP PUT or POST. An application may either use <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i> with <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i> like an HTTP PUT, or it may use <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> like an HTTP POST. No chunked transfers are allowed, so the application must set the <i><a href="/docs/linux/man/3-curlopt_infilesize/">CURLOPT_INFILESIZE</a>(3)</i> in the former and <i><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a>(3)</i> in the latter. Also, there is no use of multi-part POSTs within RTSP.</dd> 
<dt>CURL_RTSPREQ_RECORD</dt> 
<dd>Used to tell the server to record a session. Use the <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i> option to modify the record time.</dd> 
<dt>CURL_RTSPREQ_RECEIVE</dt> 
<dd>This is a special request because it does not send any data to the server. The application may call this function in order to receive interleaved RTP data. It returns after processing one read buffer of data in order to give the application a chance to run.</dd>
</dl>  <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;rtsp://example.com/&quot;);
    /* ask for options */
    curl_easy_setopt(curl, CURLOPT_RTSP_REQUEST, CURL_RTSPREQ_OPTIONS);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_RTSPREQ_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_rtsp_session_id/">CURLOPT_RTSP_SESSION_ID</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_stream_uri/">CURLOPT_RTSP_STREAM_URI</a></b>(3)</p>
