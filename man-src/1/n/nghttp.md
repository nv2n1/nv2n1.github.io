---

title: "nghttp(1)"
name: "nghttp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nghttp/"
description: "nghttp – HTTP/2 client"
---

<p>nghttp – HTTP/2 client</p> <h2>SYNOPSIS</h2>
<pre><code>nghttp [OPTIONS]... &lt;URI&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>HTTP/2 client</p> <dl> 
<dt><b>&lt;URI&gt;</b></dt> 
<dd>Specify URI to access.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print debug information such as reception and transmission of frames and name/value pairs. Specifying this option multiple times increases verbosity.</dd>
</dl><dl> 
<dt><b>-n, --null-out</b></dt> 
<dd>Discard downloaded data.</dd>
</dl><dl> 
<dt><b>-O, --remote-name</b></dt> 
<dd>Save download data in the current directory. The filename is derived from URI. If URI ends with '<i>/</i>', 'index.html' is used as a filename. Not implemented yet.</dd>
</dl><dl> 
<dt><b>-t, --timeout=&lt;DURATION&gt;</b></dt> 
<dd>Timeout each request after &lt;DURATION&gt;. Set 0 to disable timeout.</dd>
</dl><dl> 
<dt><b>-w, --window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the stream level initial window size to 2**&lt;N&gt;-1.</dd>
</dl><dl> 
<dt><b>-W, --connection-window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the connection level initial window size to 2**&lt;N&gt;-1.</dd>
</dl><dl> 
<dt><b>-a, --get-assets</b></dt> 
<dd>Download assets such as stylesheets, images and script files linked from the downloaded resource. Only links whose origins are the same with the linking resource will be downloaded. nghttp prioritizes resources using HTTP/2 dependency based priority. The priority order, from highest to lowest, is html itself, css, javascript and images.</dd>
</dl><dl> 
<dt><b>-s, --stat</b></dt> 
<dd>Print statistics.</dd>
</dl><dl> 
<dt><b>-H, --header=&lt;HEADER&gt;</b></dt> 
<dd>Add a header to the requests. Example: <b>-H</b>':method: PUT'</dd>
</dl><dl> 
<dt><b>--trailer=&lt;HEADER&gt;</b></dt> 
<dd>Add a trailer header to the requests. &lt;HEADER&gt; must not include pseudo header field (header field name starting with ':'). To send trailer, one must use <b>-d</b> option to send request body. Example: <b>--trailer</b> 'foo: bar'.</dd>
</dl><dl> 
<dt><b>--cert=&lt;CERT&gt;</b></dt> 
<dd>Use the specified client certificate file. The file must be in PEM format.</dd>
</dl><dl> 
<dt><b>--key=&lt;KEY&gt;</b></dt> 
<dd>Use the client private key file. The file must be in PEM format.</dd>
</dl><dl> 
<dt><b>-d, --data=&lt;PATH&gt;</b></dt> 
<dd>Post FILE to server. If '-' is given, data will be read from stdin.</dd>
</dl><dl> 
<dt><b>-m, --multiply=&lt;N&gt;</b></dt> 
<dd>Request each URI &lt;N&gt; times. By default, same URI is not requested twice. This option disables it too.</dd>
</dl><dl> 
<dt><b>-u, --upgrade</b></dt> 
<dd>Perform HTTP Upgrade for HTTP/2. This option is ignored if the request URI has https scheme. If <b>-d</b> is used, the HTTP upgrade request is performed with OPTIONS method.</dd>
</dl><dl> 
<dt><b>--extpri=&lt;PRI&gt;</b></dt> 
<dd>Sets RFC 9218 priority of given URI. &lt;PRI&gt; must be the wire format of priority header field (e.g., &quot;u=3,i&quot;). This option can be used multiple times, and N-th <b>--extpri</b> option sets priority of N-th URI in the command line. If the number of this option is less than the number of URI, the last option value is repeated. If there is no <b>--extpri</b> option, urgency is 3, and incremental is false.</dd>
</dl><dl> 
<dt><b>-M, --peer-max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Use &lt;N&gt; as SETTINGS_MAX_CONCURRENT_STREAMS value of remote endpoint as if it is received in SETTINGS frame. <p>Default: <b>100</b></p> </dd>
</dl><dl> 
<dt><b>-c, --header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify decoder header table size. If this option is used multiple times, and the minimum value among the given values except for last one is strictly less than the last value, that minimum value is set in SETTINGS frame payload before the last value, to simulate multiple header table size change.</dd>
</dl><dl> 
<dt><b>--encoder-header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify encoder header table size. The decoder (server) specifies the maximum dynamic table size it accepts. Then the negotiated dynamic table size is the minimum of this option value and the value which server specified.</dd>
</dl><dl> 
<dt><b>-b, --padding=&lt;N&gt;</b></dt> 
<dd>Add at most &lt;N&gt; bytes to a frame payload as padding. Specify 0 to disable padding.</dd>
</dl><dl> 
<dt><b>-r, --har=&lt;PATH&gt;</b></dt> 
<dd>Output HTTP transactions &lt;PATH&gt; in HAR format. If '-' is given, data is written to stdout.</dd>
</dl><dl> 
<dt><b>--color</b></dt> 
<dd>Force colored log output.</dd>
</dl><dl> 
<dt><b>--continuation</b></dt> 
<dd>Send large header to test CONTINUATION.</dd>
</dl><dl> 
<dt><b>--no-content-length</b></dt> 
<dd>Don't send content-length header field.</dd>
</dl><dl> 
<dt><b>--hexdump</b></dt> 
<dd>Display the incoming traffic in hexadecimal (Canonical hex+ASCII display). If SSL/TLS is used, decrypted data are used.</dd>
</dl><dl> 
<dt><b>--no-push</b></dt> 
<dd>Disable server push.</dd>
</dl><dl> 
<dt><b>--max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>The number of concurrent pushed streams this client accepts.</dd>
</dl><dl> 
<dt><b>--expect-continue</b></dt> 
<dd>Perform an Expect/Continue handshake: wait to send DATA (up to a short timeout) until the server sends a 100 Continue interim response. This option is ignored unless combined with the <b>-d</b> option.</dd>
</dl><dl> 
<dt><b>-y, --no-verify-peer</b></dt> 
<dd>Suppress warning on server certificate verification failure.</dd>
</dl><dl> 
<dt><b>--ktls</b></dt> 
<dd>Enable ktls.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.</dd>
</dl><p>The &lt;SIZE&gt; argument is an integer and an optional unit (e.g., 10K is 10 * 1024). Units are K, M and G (powers of 1024).</p>
<p>The &lt;DURATION&gt; argument is an integer and an optional unit (e.g., 1s is 1 second and 500ms is 500 milliseconds). Units are h, m, s or ms (hours, minutes, seconds and milliseconds, respectively). If a unit is omitted, a second is used as unit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nghttpd/">nghttpd</a>(1)</b>, <b><a href="/docs/linux/man/1-nghttpx/">nghttpx</a>(1)</b>, <b><a href="/docs/linux/man/1-h2load/">h2load</a>(1)</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, 2016, Tatsuhiro Tsujikawa</p>
