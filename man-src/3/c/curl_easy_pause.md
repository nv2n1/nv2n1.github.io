---

title: "curl_easy_pause(3)"
name: "curl_easy_pause"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_pause/"
description: "curl_easy_pause – pause and unpause a connection"
---

<p>curl_easy_pause – pause and unpause a connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_pause(CURL *handle, int action);</code></pre><h2>DESCRIPTION</h2>
<p>Using this function, you can explicitly mark a running transfer to get paused, and you can unpause a transfer that was previously paused. Unlike most other libcurl functions, <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i> can be used from within callbacks.</p>
<p>A transfer can be paused by using this function or by letting the read or the write callbacks return the proper return code (<i>CURL_READFUNC_PAUSE</i> and <i>CURL_WRITEFUNC_PAUSE</i>). A write callback that returns pause signals to the library that it could not take care of any data at all, and that data is then delivered again to the callback when the transfer is unpaused.</p>
<p>While it may feel tempting, take care and notice that you cannot call this function from another thread. To unpause, you may for example call it from the progress callback (<i><a href="/docs/linux/man/3-curlopt_progressfunction/">CURLOPT_PROGRESSFUNCTION</a>(3)</i>).</p>
<p>When this function is called to unpause receiving, the transfer is scheduled to run again on the next opportunity and then invokes the write callback before trying to send or receive more data.</p>
<p>When libcurl delivers such cached data to the write callback, it is delivered as fast as possible, which may overstep the boundary set in <i><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a>(3)</i> etc.</p>
<p>The <b>handle</b> argument identifies the transfer you want to pause or unpause.</p>
<p>A paused transfer is excluded from low speed cancels via the <i><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a>(3)</i> option and unpausing a transfer resets the time period required for the low speed limit to be met.</p>
<p>The <b>action</b> argument is a set of bits that sets the new state of the connection. The following bits can be used:</p>
<dl> 
<dt>CURLPAUSE_RECV</dt> 
<dd>Pause receiving data. There is no data received on this connection until this function is called again without this bit set. Thus, the write callback (<i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>) is not called.</dd> 
<dt>CURLPAUSE_SEND</dt> 
<dd>Pause sending data. There is no data sent on this connection until this function is called again without this bit set. Thus, the read callback (<i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i>) is not called.</dd> 
<dt>CURLPAUSE_ALL</dt> 
<dd>Convenience define that pauses both directions.</dd> 
<dt>CURLPAUSE_CONT</dt> 
<dd>Convenience define that unpauses both directions.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The pausing of transfers does not work with protocols that work without network connectivity, like FILE://. Trying to pause such a transfer, in any direction, might cause problems or error.</p> <h2>MULTIPLEXED</h2>
<p>When a connection is used multiplexed, like for HTTP/2, and one of the transfers over the connection is paused and the others continue flowing, libcurl might end up buffering contents for the paused transfer. It has to do this because it needs to drain the socket for the other transfers and the already announced window size for the paused transfer allows the server to continue sending data up to that window size amount. By default, libcurl announces a 32 megabyte window size, which thus can make libcurl end up buffering 32 megabyte of data for a paused stream.</p>
<p>When such a paused stream is unpaused again, any buffered data is delivered first.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    /* pause a transfer in both directions */
    curl_easy_pause(curl, CURLPAUSE_RECV | CURLPAUSE_SEND);
  }
}</pre> <h2>MEMORY USE</h2>
<p>When pausing a download transfer by returning the appropriate return code from a write callback, the read data is already in libcurl's internal buffers so it has to keep it in an allocated buffer until the receiving is again unpaused using this function.</p>
<p>If the downloaded data is compressed and is asked to get uncompressed automatically on download, libcurl continues to uncompress the entire downloaded chunk and it caches the data uncompressed. This has the side- effect that if you download something that is compressed a lot, it can result in a large data amount needing to be allocated to save the data during the pause. Consider not using paused receiving if you allow libcurl to uncompress data automatically.</p>
<p>If the download is done with HTTP/2 or HTTP/3, there is up to a stream window size worth of data that curl cannot stop but instead needs to cache while the transfer is paused. This means that if a window size of 64 MB is used, libcurl might end up having to cache 64 MB of data.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3)</p>
