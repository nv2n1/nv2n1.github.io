---

title: "nghttpd(1)"
name: "nghttpd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nghttpd/"
description: "nghttpd – HTTP/2 server"
---

<p>nghttpd – HTTP/2 server</p> <h2>SYNOPSIS</h2>
<pre><code>nghttpd [OPTION]... &lt;PORT&gt; [&lt;PRIVATE_KEY&gt; &lt;CERT&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>HTTP/2 server</p> <dl> 
<dt><b>&lt;PORT&gt;</b></dt> 
<dd>Specify listening port number.</dd>
</dl><dl> 
<dt><b>&lt;PRIVATE_KEY&gt;</b></dt> 
<dd>Set path to server's private key. Required unless <b>--no-tls</b> is specified.</dd>
</dl><dl> 
<dt><b>&lt;CERT&gt;</b></dt> 
<dd>Set path to server's certificate. Required unless <b>--no-tls</b> is specified.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-a, --address=&lt;ADDR&gt;</b></dt> 
<dd>The address to bind to. If not specified the default IP address determined by getaddrinfo is used.</dd>
</dl><dl> 
<dt><b>-D, --daemon</b></dt> 
<dd>Run in a background. If <b>-D</b> is used, the current working directory is changed to '<i>/</i>'. Therefore if this option is used, <b>-d</b> option must be specified.</dd>
</dl><dl> 
<dt><b>-V, --verify-client</b></dt> 
<dd>The server sends a client certificate request. If the client did not return a certificate, the handshake is terminated. Currently, this option just requests a client certificate and does not verify it.</dd>
</dl><dl> 
<dt><b>-d, --htdocs=&lt;PATH&gt;</b></dt> 
<dd>Specify document root. If this option is not specified, the document root is the current working directory.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print debug information such as reception/ transmission of frames and name/value pairs.</dd>
</dl><dl> 
<dt><b>--no-tls</b></dt> 
<dd>Disable SSL/TLS.</dd>
</dl><dl> 
<dt><b>-c, --header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify decoder header table size.</dd>
</dl><dl> 
<dt><b>--encoder-header-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify encoder header table size. The decoder (client) specifies the maximum dynamic table size it accepts. Then the negotiated dynamic table size is the minimum of this option value and the value which client specified.</dd>
</dl><dl> 
<dt><b>--color</b></dt> 
<dd>Force colored log output.</dd>
</dl><dl> 
<dt><b>-p, --push=&lt;PATH&gt;=&lt;PUSH_PATH,...&gt;</b></dt> 
<dd>Push resources &lt;PUSH_PATH&gt;s when &lt;PATH&gt; is requested. This option can be used repeatedly to specify multiple push configurations. &lt;PATH&gt; and &lt;PUSH_PATH&gt;s are relative to document root. See <b>--htdocs</b> option. Example: <b>-p</b>/=/foo.png <b>-p</b>/doc=/bar.css</dd>
</dl><dl> 
<dt><b>-b, --padding=&lt;N&gt;</b></dt> 
<dd>Add at most &lt;N&gt; bytes to a frame payload as padding. Specify 0 to disable padding.</dd>
</dl><dl> 
<dt><b>-m, --max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Set the maximum number of the concurrent streams in one HTTP/2 session. <p>Default: <b>100</b></p> </dd>
</dl><dl> 
<dt><b>-n, --workers=&lt;N&gt;</b></dt> 
<dd>Set the number of worker threads. <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>-e, --error-gzip</b></dt> 
<dd>Make error response gzipped.</dd>
</dl><dl> 
<dt><b>-w, --window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the stream level initial window size to 2**&lt;N&gt;-1.</dd>
</dl><dl> 
<dt><b>-W, --connection-window-bits=&lt;N&gt;</b></dt> 
<dd>Sets the connection level initial window size to 2**&lt;N&gt;-1.</dd>
</dl><dl> 
<dt><b>--dh-param-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains DH parameters in PEM format. Without this option, DHE cipher suites are not available.</dd>
</dl><dl> 
<dt><b>--early-response</b></dt> 
<dd>Start sending response when request HEADERS is received, rather than complete request is received.</dd>
</dl><dl> 
<dt><b>--trailer=&lt;HEADER&gt;</b></dt> 
<dd>Add a trailer header to a response. &lt;HEADER&gt; must not include pseudo header field (header field name starting with ':'). The trailer is sent only if a response has body part. Example: <b>--trailer</b> 'foo: bar'.</dd>
</dl><dl> 
<dt><b>--hexdump</b></dt> 
<dd>Display the incoming traffic in hexadecimal (Canonical hex+ASCII display). If SSL/TLS is used, decrypted data are used.</dd>
</dl><dl> 
<dt><b>--echo-upload</b></dt> 
<dd>Send back uploaded content if method is POST or PUT.</dd>
</dl><dl> 
<dt><b>--mime-types-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains MIME media types and the extensions that represent them. <p>Default: <b>/etc/mime.types</b></p> </dd>
</dl><dl> 
<dt><b>--no-content-length</b></dt> 
<dd>Don't send content-length header field.</dd>
</dl><dl> 
<dt><b>--groups=&lt;GROUPS&gt;</b></dt> 
<dd>Specify the supported groups. <p>Default: <b>X25519:P-256:P-384:P-521</b></p> </dd>
</dl><dl> 
<dt><b>--ktls</b></dt> 
<dd>Enable ktls.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.</dd>
</dl><p>The &lt;SIZE&gt; argument is an integer and an optional unit (e.g., 10K is 10 * 1024). Units are K, M and G (powers of 1024).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nghttp/">nghttp</a>(1)</b>, <b><a href="/docs/linux/man/1-nghttpx/">nghttpx</a>(1)</b>, <b><a href="/docs/linux/man/1-h2load/">h2load</a>(1)</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, 2016, Tatsuhiro Tsujikawa</p>
