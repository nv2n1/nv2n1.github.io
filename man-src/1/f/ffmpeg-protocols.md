---

title: "ffmpeg-protocols(1)"
name: "ffmpeg-protocols"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-protocols/"
description: "ffmpeg-protocols – FFmpeg protocols"
---

<p>ffmpeg-protocols – FFmpeg protocols</p> <h2>DESCRIPTION</h2>
<p>This document describes the input and output protocols provided by the libavformat library.</p> <h2>PROTOCOL OPTIONS</h2>
<p>The libavformat library provides some generic global options, which can be set on all the protocols. In addition each protocol may support so-called private options, which are specific for that component.</p>
<p>Options may be set by specifying -<i>option</i> <i>value</i> in the FFmpeg tools, or by setting the value explicitly in the &quot;AVFormatContext&quot; options or using the <i>libavutil/opt.h</i> API for programmatic use.</p>
<p>The list of supported options follows:</p>
<dl> 
<dt><b>protocol_whitelist</b> <i>list</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Set a &quot;,&quot;-separated list of allowed protocols. &quot;ALL&quot; matches all protocols. Protocols prefixed by &quot;-&quot; are disabled. All protocols are allowed by default but protocols used by an another protocol (nested protocols) are restricted to a per protocol subset.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>Protocols are configured elements in FFmpeg that enable access to resources that require specific protocols.</p>
<p>When you configure your FFmpeg build, all the supported protocols are enabled by default. You can list all available ones using the configure option &quot;--list-protocols&quot;.</p>
<p>You can disable all the protocols using the configure option &quot;--disable-protocols&quot;, and selectively enable a protocol using the option &quot;--enable-protocol=<i>PROTOCOL</i>&quot;, or you can disable a particular protocol using the option &quot;--disable-protocol=<i>PROTOCOL</i>&quot;.</p>
<p>The option &quot;-protocols&quot; of the ff* tools will display the list of supported protocols.</p>
<p>All protocols accept the following options:</p>
<dl> 
<dt><b>rw_timeout</b></dt> 
<dd>Maximum time to wait for (network) read/write operations to complete, in microseconds.</dd>
</dl>
<p>A description of the currently available protocols follows.</p> <h3>amqp</h3>
<p>Advanced Message Queueing Protocol (AMQP) version 0-9-1 is a broker based publish-subscribe communication protocol.</p>
<p>FFmpeg must be compiled with --enable-librabbitmq to support AMQP. A separate AMQP broker must also be run. An example open-source AMQP broker is RabbitMQ.</p>
<p>After starting the broker, an FFmpeg client may stream data to the broker using the command:</p>

<pre>        ffmpeg -re -i input -f mpegts amqp://[[user]:[password]@]hostname[:port][/vhost]
</pre>
<p>Where hostname and port (default is 5672) is the address of the broker. The client may also set a user/password for authentication. The default for both fields is &quot;guest&quot;. Name of virtual host on broker can be set with vhost. The default value is &quot;/&quot;.</p>
<p>Multiple subscribers may stream from the broker using the command:</p>

<pre>        ffplay amqp://[[user]:[password]@]hostname[:port][/vhost]
</pre>
<p>In RabbitMQ all data published to the broker flows through a specific exchange, and each subscribing client has an assigned queue/buffer. When a packet arrives at an exchange, it may be copied to a client's queue depending on the exchange and routing_key fields.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>exchange</b></dt> 
<dd>Sets the exchange to use on the broker. RabbitMQ has several predefined exchanges: &quot;amq.direct&quot; is the default exchange, where the publisher and subscriber must have a matching routing_key; &quot;amq.fanout&quot; is the same as a broadcast operation (i.e. the data is forwarded to all queues on the fanout exchange independent of the routing_key); and &quot;amq.topic&quot; is similar to &quot;amq.direct&quot;, but allows for more complex pattern matching (refer to the RabbitMQ documentation).</dd> 
<dt><b>routing_key</b></dt> 
<dd>Sets the routing key. The default value is &quot;amqp&quot;. The routing key is used on the &quot;amq.direct&quot; and &quot;amq.topic&quot; exchanges to decide whether packets are written to the queue of a subscriber.</dd> 
<dt><b>pkt_size</b></dt> 
<dd>Maximum size of each packet sent/received to the broker. Default is 131072. Minimum is 4096 and max is any large value (representable by an int). When receiving packets, this sets an internal buffer size in FFmpeg. It should be equal to or greater than the size of the published packets to the broker. Otherwise the received message may be truncated causing decoding errors.</dd> 
<dt><b>connection_timeout</b></dt> 
<dd>The timeout in seconds during the initial connection to the broker. The default value is rw_timeout, or 5 seconds if rw_timeout is not set.</dd> 
<dt><b>delivery_mode</b> <i>mode</i></dt> 
<dd>Sets the delivery mode of each message sent to broker. The following values are accepted:</dd>
</dl> <dl> 
<dt><b>persistent</b></dt> 
<dd>Delivery mode set to &quot;persistent&quot; (2). This is the default value. Messages may be written to the broker's disk depending on its setup.</dd> 
<dt><b>non-persistent</b></dt> 
<dd>Delivery mode set to &quot;non-persistent&quot; (1). Messages will stay in broker's memory unless the broker is under memory pressure.</dd>
</dl>  <h3>async</h3>
<p>Asynchronous data filling wrapper for input stream.</p>
<p>Fill data in a background thread, to decouple I/O operation from demux thread.</p>

<pre>        async:&lt;URL&gt;
        async:http://host/resource
        async:cache:http://host/resource
</pre> <h3>bluray</h3>
<p>Read BluRay playlist.</p>
<p>The accepted options are:</p>
<dl> 
<dt><b>angle</b></dt> 
<dd>BluRay angle</dd> 
<dt><b>chapter</b></dt> 
<dd>Start chapter (1...N)</dd> 
<dt><b>playlist</b></dt> 
<dd>Playlist to read (BDMV/PLAYLIST/?????.mpls)</dd>
</dl>
<p>Examples:</p>
<p>Read longest playlist from BluRay mounted to /mnt/bluray:</p>

<pre>        bluray:/mnt/bluray
</pre>
<p>Read angle 2 of playlist 4 from BluRay mounted to /mnt/bluray, start from chapter 2:</p>

<pre>        -playlist 4 -angle 2 -chapter 2 bluray:/mnt/bluray
</pre> <h3>cache</h3>
<p>Caching wrapper for input stream.</p>
<p>Cache the input stream to temporary file. It brings seeking capability to live streams.</p>
<p>The accepted options are:</p>
<dl> 
<dt><b>read_ahead_limit</b></dt> 
<dd>Amount in bytes that may be read ahead when seeking isn't supported. Range is -1 to INT_MAX. -1 for unlimited. Default is 65536.</dd>
</dl>
<p>URL Syntax is</p>

<pre>        cache:&lt;URL&gt;
</pre> <h3>concat</h3>
<p>Physical concatenation protocol.</p>
<p>Read and seek from many resources in sequence as if they were a unique resource.</p>
<p>A URL accepted by this protocol has the syntax:</p>

<pre>        concat:&lt;URL1&gt;|&lt;URL2&gt;|...|&lt;URLN&gt;
</pre>
<p>where <i>URL1</i>, <i>URL2</i>, ..., <i>URLN</i> are the urls of the resource to be concatenated, each one possibly specifying a distinct protocol.</p>
<p>For example to read a sequence of files <i>split1.mpeg</i>, <i>split2.mpeg</i>, <i>split3.mpeg</i> with <b>ffplay</b> use the command:</p>

<pre>        ffplay concat:split1.mpeg\|split2.mpeg\|split3.mpeg
</pre>
<p>Note that you may need to escape the character &quot;|&quot; which is special for many shells.</p> <h3>concatf</h3>
<p>Physical concatenation protocol using a line break delimited list of resources.</p>
<p>Read and seek from many resources in sequence as if they were a unique resource.</p>
<p>A URL accepted by this protocol has the syntax:</p>

<pre>        concatf:&lt;URL&gt;
</pre>
<p>where <i>URL</i> is the url containing a line break delimited list of resources to be concatenated, each one possibly specifying a distinct protocol. Special characters must be escaped with backslash or single quotes. See <b>the &quot;Quoting and escaping&quot;</b> <b>section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p>
<p>For example to read a sequence of files <i>split1.mpeg</i>, <i>split2.mpeg</i>, <i>split3.mpeg</i> listed in separate lines within a file <i>split.txt</i> with <b>ffplay</b> use the command:</p>

<pre>        ffplay concatf:split.txt
</pre>
<p>Where <i>split.txt</i> contains the lines:</p>

<pre>        split1.mpeg
        split2.mpeg
        split3.mpeg
</pre> <h3>crypto</h3>
<p>AES-encrypted stream reading protocol.</p>
<p>The accepted options are:</p>
<dl> 
<dt><b>key</b></dt> 
<dd>Set the AES decryption key binary block from given hexadecimal representation.</dd> 
<dt><b>iv</b></dt> 
<dd>Set the AES decryption initialization vector binary block from given hexadecimal representation.</dd>
</dl>
<p>Accepted URL formats:</p>

<pre>        crypto:&lt;URL&gt;
        crypto+&lt;URL&gt;
</pre> <h3>data</h3>
<p>Data in-line in the URI. See &lt;<b>http://en.wikipedia.org/wiki/Data_URI_scheme</b>&gt;.</p>
<p>For example, to convert a GIF file given inline with <b>ffmpeg</b>:</p>

<pre>        ffmpeg -i &quot;data:image/gif;base64,R0lGODdhCAAIAMIEAAAAAAAA//8AAP//AP///////////////ywAAAAACAAIAAADF0gEDLojDgdGiJdJqUX02iB4E8Q9jUMkADs=&quot; smiley.png
</pre> <h3>fd</h3>
<p>File descriptor access protocol.</p>
<p>The accepted syntax is:</p>

<pre>        fd: -fd &lt;file_descriptor&gt;
</pre>
<p>If <b>fd</b> is not specified, by default the stdout file descriptor will be used for writing, stdin for reading. Unlike the pipe protocol, fd protocol has seek support if it corresponding to a regular file. fd protocol doesn't support pass file descriptor via URL for security.</p>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>blocksize</b></dt> 
<dd>Set I/O operation maximum block size, in bytes. Default value is &quot;INT_MAX&quot;, which results in not limiting the requested block size. Setting this value reasonably low improves user termination request reaction time, which is valuable if data transmission is slow.</dd> 
<dt><b>fd</b></dt> 
<dd>Set file descriptor.</dd>
</dl> <h3>file</h3>
<p>File access protocol.</p>
<p>Read from or write to a file.</p>
<p>A file URL can have the form:</p>

<pre>        file:&lt;filename&gt;
</pre>
<p>where <i>filename</i> is the path of the file to read.</p>
<p>An URL that does not have a protocol prefix will be assumed to be a file URL. Depending on the build, an URL that looks like a Windows path with the drive letter at the beginning will also be assumed to be a file URL (usually not the case in builds for unix-like systems).</p>
<p>For example to read from a file <i>input.mpeg</i> with <b>ffmpeg</b> use the command:</p>

<pre>        ffmpeg -i file:input.mpeg output.mpeg
</pre>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>truncate</b></dt> 
<dd>Truncate existing files on write, if set to 1. A value of 0 prevents truncating. Default value is 1.</dd> 
<dt><b>blocksize</b></dt> 
<dd>Set I/O operation maximum block size, in bytes. Default value is &quot;INT_MAX&quot;, which results in not limiting the requested block size. Setting this value reasonably low improves user termination request reaction time, which is valuable for files on slow medium.</dd> 
<dt><b>follow</b></dt> 
<dd>If set to 1, the protocol will retry reading at the end of the file, allowing reading files that still are being written. In order for this to terminate, you either need to use the rw_timeout option, or use the interrupt callback (for API users).</dd> 
<dt><b>seekable</b></dt> 
<dd>Controls if seekability is advertised on the file. 0 means non-seekable, -1 means auto (seekable for normal files, non-seekable for named pipes). <p>Many demuxers handle seekable and non-seekable resources differently, overriding this might speed up opening certain files at the cost of losing some features (e.g. accurate seeking).</p> </dd> 
<dt><b>pkt_size</b></dt> 
<dd>Set the maximum packet size used for file I/O. A smaller value may reduce memory usage. A higher value may increase throughput especially with networked filesystems. <p>For reading, if explicitly set, it overrides the default internal buffer size (32 KB) and limits the maximum amount of data read per operation.</p> <p>For writing, this sets the size of each write operation. The default is 256 KB for regular files, 32 KB otherwise.</p> </dd>
</dl> <h3>ftp</h3>
<p>FTP (File Transfer Protocol).</p>
<p>Read from or write to remote resources using FTP protocol.</p>
<p>Following syntax is required.</p>

<pre>        ftp://[user[:password]@]server[:port]/path/to/remote/resource.mpeg
</pre>
<p>This protocol accepts the following options.</p>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Set timeout in microseconds of socket I/O operations used by the underlying low level operation. By default it is set to -1, which means that the timeout is not specified.</dd> 
<dt><b>ftp-user</b></dt> 
<dd>Set a user to be used for authenticating to the FTP server. This is overridden by the user in the FTP URL.</dd> 
<dt><b>ftp-password</b></dt> 
<dd>Set a password to be used for authenticating to the FTP server. This is overridden by the password in the FTP URL, or by <b>ftp-anonymous-password</b> if no user is set.</dd> 
<dt><b>ftp-anonymous-password</b></dt> 
<dd>Password used when login as anonymous user. Typically an e-mail address should be used.</dd> 
<dt><b>ftp-write-seekable</b></dt> 
<dd>Control seekability of connection during encoding. If set to 1 the resource is supposed to be seekable, if set to 0 it is assumed not to be seekable. Default value is 0.</dd>
</dl>
<p>NOTE: Protocol can be used as output, but it is recommended to not do it, unless special care is taken (tests, customized server configuration etc.). Different FTP servers behave in different way during seek operation. ff* tools may produce incomplete content due to server limitations.</p> <h3>gopher</h3>
<p>Gopher protocol.</p> <h3>gophers</h3>
<p>Gophers protocol.</p>
<p>The Gopher protocol with TLS encapsulation.</p> <h3>http</h3>
<p>HTTP (Hyper Text Transfer Protocol).</p>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>seekable</b></dt> 
<dd>Control seekability of connection. If set to 1 the resource is supposed to be seekable, if set to 0 it is assumed not to be seekable, if set to -1 it will try to autodetect if it is seekable. Default value is -1.</dd> 
<dt><b>chunked_post</b></dt> 
<dd>If set to 1 use chunked Transfer-Encoding for posts, default is 1.</dd> 
<dt><b>http_proxy</b></dt> 
<dd>set HTTP proxy to tunnel through e.g. http://example.com:1234</dd> 
<dt><b>headers</b></dt> 
<dd>Set custom HTTP headers, can override built in default headers. The value must be a string encoding the headers.</dd> 
<dt><b>content_type</b></dt> 
<dd>Set a specific content type for the POST messages or for listen mode.</dd> 
<dt><b>user_agent</b></dt> 
<dd>Override the User-Agent header. If not specified the protocol will use a string describing the libavformat build. (&quot;Lavf/&lt;version&gt;&quot;)</dd> 
<dt><b>referer</b></dt> 
<dd>Set the Referer header. Include 'Referer: URL' header in HTTP request.</dd> 
<dt><b>multiple_requests</b></dt> 
<dd>Use persistent connections if set to 1, default is 0.</dd> 
<dt><b>request_size</b></dt> 
<dd>Limit the size of requests made. This is useful for some pathological servers that throttle unbounded range requests, as well as when expecting to seek frequently. Disabled (set to 0) by default. <p>Note that if enabling this option, it's strongly recommended to also enable the <b>multiple_requests</b> option, as well as setting <b>short_seek_size</b> to the same value or higher. Doing so allows FFmpeg to reuse a single HTTP connection wherever possible.</p> </dd> 
<dt><b>initial_request_size</b></dt> 
<dd>Limit the size of initial requests. Similar to &quot;request_size&quot;, but only used during initial format parsing. Useful for formats like MXF or MOV that require frequent seeks during header parsing. Lasts until the demuxer makes a read request larger than this size (without a seek in between), after which the implementation will continue using requests as usual. Disabled (set to 0) by default. <p>Note that if enabling this option, it's strongly recommended to also enable the <b>multiple_requests</b> option, as well as setting <b>short_seek_size</b> to the same value or higher.</p> </dd> 
<dt><b>post_data</b></dt> 
<dd>Set custom HTTP post data.</dd> 
<dt><b>mime_type</b></dt> 
<dd>Export the MIME type.</dd> 
<dt><b>http_version</b></dt> 
<dd>Exports the HTTP response version number. Usually &quot;1.0&quot; or &quot;1.1&quot;.</dd> 
<dt><b>cookies</b></dt> 
<dd>Set the cookies to be sent in future requests. The format of each cookie is the same as the value of a Set-Cookie HTTP response field. Multiple cookies can be delimited by a newline character.</dd> 
<dt><b>icy</b></dt> 
<dd>If set to 1 request ICY (SHOUTcast) metadata from the server. If the server supports this, the metadata has to be retrieved by the application by reading the <b>icy_metadata_headers</b> and <b>icy_metadata_packet</b> options. The default is 1.</dd> 
<dt><b>icy_metadata_headers</b></dt> 
<dd>If the server supports ICY metadata, this contains the ICY-specific HTTP reply headers, separated by newline characters.</dd> 
<dt><b>icy_metadata_packet</b></dt> 
<dd>If the server supports ICY metadata, and <b>icy</b> was set to 1, this contains the last non-empty metadata packet sent by the server. It should be polled in regular intervals by applications interested in mid-stream metadata updates.</dd> 
<dt><b>metadata</b></dt> 
<dd>Set an exported dictionary containing Icecast metadata from the bitstream, if present. Only useful with the C API.</dd> 
<dt><b>auth_type</b></dt> 
<dd>Set HTTP authentication type. No option for Digest, since this method requires getting nonce parameters from the server first and can't be used straight away like Basic.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Choose the HTTP authentication type automatically. This is the default.</dd> 
<dt><b>basic</b></dt> 
<dd>Choose the HTTP basic authentication. <p>Basic authentication sends a Base64-encoded string that contains a user name and password for the client. Base64 is not a form of encryption and should be considered the same as sending the user name and password in clear text (Base64 is a reversible encoding). If a resource needs to be protected, strongly consider using an authentication scheme other than basic authentication. HTTPS/TLS should be used with basic authentication. Without these additional security enhancements, basic authentication should not be used to protect sensitive or valuable information.</p> </dd>
</dl> 
<dl> 
<dt><b>send_expect_100</b></dt> 
<dd>Send an Expect: 100-continue header for POST. If set to 1 it will send, if set to 0 it won't, if set to -1 it will try to send if it is applicable. Default value is -1.</dd> 
<dt><b>location</b></dt> 
<dd>An exported dictionary containing the content location. Only useful with the C API.</dd> 
<dt><b>offset</b></dt> 
<dd>Set initial byte offset.</dd> 
<dt><b>end_offset</b></dt> 
<dd>Try to limit the request to bytes preceding this offset.</dd> 
<dt><b>method</b></dt> 
<dd>When used as a client option it sets the HTTP method for the request. <p>When used as a server option it sets the HTTP method that is going to be expected from the client(s). If the expected and the received HTTP method do not match the client will be given a Bad Request response. When unset the HTTP method is not checked for now. This will be replaced by autodetection in the future.</p> </dd> 
<dt><b>reconnect</b></dt> 
<dd>Reconnect automatically when disconnected before EOF is hit.</dd> 
<dt><b>reconnect_at_eof</b></dt> 
<dd>If set then eof is treated like an error and causes reconnection, this is useful for live / endless streams.</dd> 
<dt><b>reconnect_on_network_error</b></dt> 
<dd>Reconnect automatically in case of TCP/TLS errors during connect.</dd> 
<dt><b>reconnect_on_http_error</b></dt> 
<dd>A comma separated list of HTTP status codes to reconnect on. The list can include specific status codes (e.g. '503') or the strings '4xx' / '5xx'.</dd> 
<dt><b>reconnect_streamed</b></dt> 
<dd>If set then even streamed/non seekable streams will be reconnected on errors.</dd> 
<dt><b>reconnect_delay_max</b></dt> 
<dd>Set the maximum delay in seconds after which to give up reconnecting.</dd> 
<dt><b>reconnect_max_retries</b></dt> 
<dd>Set the maximum number of times to retry a connection. Default unset.</dd> 
<dt><b>reconnect_delay_total_max</b></dt> 
<dd>Set the maximum total delay in seconds after which to give up reconnecting.</dd> 
<dt><b>respect_retry_after</b></dt> 
<dd>If enabled, and a Retry-After header is encountered, its requested reconnection delay will be honored, rather than using exponential backoff. Useful for 429 and 503 errors. Default enabled.</dd> 
<dt><b>listen</b></dt> 
<dd>If set to 1 enables experimental HTTP server. This can be used to send data when used as an output option, or read data from a client with HTTP POST when used as an input option. If set to 2 enables experimental multi-client HTTP server. This is not yet implemented in ffmpeg.c and thus must not be used as a command line option.  <pre>        # Server side (sending):
        ffmpeg -i somefile.ogg -c copy -listen 1 -f ogg http://&lt;server&gt;:&lt;port&gt;
        
        # Client side (receiving):
        ffmpeg -i http://&lt;server&gt;:&lt;port&gt; -c copy somefile.ogg
        
        # Client can also be done with wget:
        wget http://&lt;server&gt;:&lt;port&gt; -O somefile.ogg
        
        # Server side (receiving):
        ffmpeg -listen 1 -i http://&lt;server&gt;:&lt;port&gt; -c copy somefile.ogg
        
        # Client side (sending):
        ffmpeg -i somefile.ogg -chunked_post 0 -c copy -f ogg http://&lt;server&gt;:&lt;port&gt;
        
        # Client can also be done with wget:
        wget --post-file=somefile.ogg http://&lt;server&gt;:&lt;port&gt;
    </pre> </dd> 
<dt><b>resource</b></dt> 
<dd>The resource requested by a client, when the experimental HTTP server is in use.</dd> 
<dt><b>reply_code</b></dt> 
<dd>The HTTP code returned to the client, when the experimental HTTP server is in use.</dd> 
<dt><b>short_seek_size</b></dt> 
<dd>Set the threshold, in bytes, for when a readahead should be preferred over a seek and new HTTP request. This is useful, for example, to make sure the same connection is used for reading large video packets with small audio packets in between.</dd>
</dl>
<p><i>HTTP Cookies</i></p>
<p>Some HTTP requests will be denied unless cookie values are passed in with the request. The <b>cookies</b> option allows these cookies to be specified. At the very least, each cookie must specify a value along with a path and domain. HTTP requests that match both the domain and path will automatically include the cookie value in the HTTP Cookie header field. Multiple cookies can be delimited by a newline.</p>
<p>The required syntax to play a stream specifying a cookie is:</p>

<pre>        ffplay -cookies &quot;nlqptid=nltid=tsn; path=/; domain=somedomain.com;&quot; http://somedomain.com/somestream.m3u8
</pre> <h3>Icecast</h3>
<p>Icecast protocol (stream to Icecast servers)</p>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>ice_genre</b></dt> 
<dd>Set the stream genre.</dd> 
<dt><b>ice_name</b></dt> 
<dd>Set the stream name.</dd> 
<dt><b>ice_description</b></dt> 
<dd>Set the stream description.</dd> 
<dt><b>ice_url</b></dt> 
<dd>Set the stream website URL.</dd> 
<dt><b>ice_public</b></dt> 
<dd>Set if the stream should be public. The default is 0 (not public).</dd> 
<dt><b>user_agent</b></dt> 
<dd>Override the User-Agent header. If not specified a string of the form &quot;Lavf/&lt;version&gt;&quot; will be used.</dd> 
<dt><b>password</b></dt> 
<dd>Set the Icecast mountpoint password.</dd> 
<dt><b>content_type</b></dt> 
<dd>Set the stream content type. This must be set if it is different from audio/mpeg.</dd> 
<dt><b>legacy_icecast</b></dt> 
<dd>This enables support for Icecast versions &lt; 2.4.0, that do not support the HTTP PUT method but the SOURCE method.</dd> 
<dt><b>tls</b></dt> 
<dd>Establish a TLS (HTTPS) connection to Icecast.</dd>
</dl>

<pre>        icecast://[&lt;username&gt;[:&lt;password&gt;]@]&lt;server&gt;:&lt;port&gt;/&lt;mountpoint&gt;
</pre> <h3>ipfs</h3>
<p>InterPlanetary File System (IPFS) protocol support. One can access files stored on the IPFS network through so-called gateways. These are http(s) endpoints. This protocol wraps the IPFS native protocols (ipfs:// and ipns://) to be sent to such a gateway. Users can (and should) host their own node which means this protocol will use one's local gateway to access files on the IPFS network.</p>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>gateway</b></dt> 
<dd>Defines the gateway to use. When not set, the protocol will first try locating the local gateway by looking at $IPFS_GATEWAY, $IPFS_PATH and &quot;$HOME/.ipfs/&quot;, in that order.</dd>
</dl>
<p>One can use this protocol in 2 ways. Using IPFS:</p>

<pre>        ffplay ipfs://&lt;hash&gt;
</pre>
<p>Or the IPNS protocol (IPNS is mutable IPFS):</p>

<pre>        ffplay ipns://&lt;hash&gt;
</pre> <h3>mmst</h3>
<p>MMS (Microsoft Media Server) protocol over TCP.</p> <h3>mmsh</h3>
<p>MMS (Microsoft Media Server) protocol over HTTP.</p>
<p>The required syntax is:</p>

<pre>        mmsh://&lt;server&gt;[:&lt;port&gt;][/&lt;app&gt;][/&lt;playpath&gt;]
</pre> <h3>md5</h3>
<p>MD5 output protocol.</p>
<p>Computes the MD5 hash of the data to be written, and on close writes this to the designated output or stdout if none is specified. It can be used to test muxers without writing an actual file.</p>
<p>Some examples follow.</p>

<pre>        # Write the MD5 hash of the encoded AVI file to the file output.avi.md5.
        ffmpeg -i input.flv -f avi -y md5:output.avi.md5
        
        # Write the MD5 hash of the encoded AVI file to stdout.
        ffmpeg -i input.flv -f avi -y md5:
</pre>
<p>Note that some formats (typically MOV) require the output protocol to be seekable, so they will fail with the MD5 output protocol.</p> <h3>pipe</h3>
<p>UNIX pipe access protocol.</p>
<p>Read and write from UNIX pipes.</p>
<p>The accepted syntax is:</p>

<pre>        pipe:[&lt;number&gt;]
</pre>
<p>If <b>fd</b> isn't specified, <i>number</i> is the number corresponding to the file descriptor of the pipe (e.g. 0 for stdin, 1 for stdout, 2 for stderr). If <i>number</i> is not specified, by default the stdout file descriptor will be used for writing, stdin for reading.</p>
<p>For example to read from stdin with <b>ffmpeg</b>:</p>

<pre>        cat test.wav | ffmpeg -i pipe:0
        # ...this is the same as...
        cat test.wav | ffmpeg -i pipe:
</pre>
<p>For writing to stdout with <b>ffmpeg</b>:</p>

<pre>        ffmpeg -i test.wav -f avi pipe:1 | cat &gt; test.avi
        # ...this is the same as...
        ffmpeg -i test.wav -f avi pipe: | cat &gt; test.avi
</pre>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>blocksize</b></dt> 
<dd>Set I/O operation maximum block size, in bytes. Default value is &quot;INT_MAX&quot;, which results in not limiting the requested block size. Setting this value reasonably low improves user termination request reaction time, which is valuable if data transmission is slow.</dd> 
<dt><b>fd</b></dt> 
<dd>Set file descriptor.</dd>
</dl>
<p>Note that some formats (typically MOV), require the output protocol to be seekable, so they will fail with the pipe output protocol.</p> <h3>prompeg</h3>
<p>Pro-MPEG Code of Practice #3 Release 2 FEC protocol.</p>
<p>The Pro-MPEG CoP#3 FEC is a 2D parity-check forward error correction mechanism for MPEG-2 Transport Streams sent over RTP.</p>
<p>This protocol must be used in conjunction with the &quot;rtp_mpegts&quot; muxer and the &quot;rtp&quot; protocol.</p>
<p>The required syntax is:</p>

<pre>        -f rtp_mpegts -fec prompeg=&lt;option&gt;=&lt;val&gt;... rtp://&lt;hostname&gt;:&lt;port&gt;
</pre>
<p>The destination UDP ports are &quot;port + 2&quot; for the column FEC stream and &quot;port + 4&quot; for the row FEC stream.</p>
<p>This protocol accepts the following options:</p>
<dl> 
<dt><b>l=</b><i>n</i></dt> 
<dd>The number of columns (4-20, LxD &lt;= 100)</dd> 
<dt><b>d=</b><i>n</i></dt> 
<dd>The number of rows (4-20, LxD &lt;= 100)</dd>
</dl>
<p>Example usage:</p>

<pre>        -f rtp_mpegts -fec prompeg=l=8:d=4 rtp://&lt;hostname&gt;:&lt;port&gt;
</pre> <h3>rist</h3>
<p>Reliable Internet Streaming Transport protocol</p>
<p>The accepted options are:</p>
<dl> 
<dt><b>rist_profile</b></dt> 
<dd>Supported values:</dd>
</dl> <dl> 
<dt><b>simple</b></dt> 
 
<dt><b>main</b></dt> 
<dd>This one is default.</dd> 
<dt><b>advanced</b></dt> 

</dl> 
<dl> 
<dt><b>buffer_size</b></dt> 
<dd>Set internal RIST buffer size in milliseconds for retransmission of data. Default value is 0 which means the librist default (1 sec). Maximum value is 30 seconds.</dd> 
<dt><b>fifo_size</b></dt> 
<dd>Size of the librist receiver output fifo in number of packets. This must be a power of 2. Defaults to 8192 (vs the librist default of 1024).</dd> 
<dt><b>overrun_nonfatal=</b><i>1|0</i></dt> 
<dd>Survive in case of librist fifo buffer overrun. Default value is 0.</dd> 
<dt><b>pkt_size</b></dt> 
<dd>Set maximum packet size for sending data. 1316 by default.</dd> 
<dt><b>log_level</b></dt> 
<dd>Set loglevel for RIST logging messages. You only need to set this if you explicitly want to enable debug level messages or packet loss simulation, otherwise the regular loglevel is respected.</dd> 
<dt><b>secret</b></dt> 
<dd>Set override of encryption secret, by default is unset.</dd> 
<dt><b>encryption</b></dt> 
<dd>Set encryption type, by default is disabled. Acceptable values are 128 and 256.</dd>
</dl> <h3>rtmp</h3>
<p>Real-Time Messaging Protocol.</p>
<p>The Real-Time Messaging Protocol (RTMP) is used for streaming multimedia content across a TCP/IP network.</p>
<p>The required syntax is:</p>

<pre>        rtmp://[&lt;username&gt;:&lt;password&gt;@]&lt;server&gt;[:&lt;port&gt;][/&lt;app&gt;][/&lt;instance&gt;][/&lt;playpath&gt;]
</pre>
<p>The accepted parameters are:</p>
<dl> 
<dt><b>username</b></dt> 
<dd>An optional username (mostly for publishing).</dd> 
<dt><b>password</b></dt> 
<dd>An optional password (mostly for publishing).</dd> 
<dt><b>server</b></dt> 
<dd>The address of the RTMP server.</dd> 
<dt><b>port</b></dt> 
<dd>The number of the TCP port to use (by default is 1935).</dd> 
<dt><b>app</b></dt> 
<dd>It is the name of the application to access. It usually corresponds to the path where the application is installed on the RTMP server (e.g. <i>/ondemand/</i>, <i>/flash/live/</i>, etc.). You can override the value parsed from the URI through the &quot;rtmp_app&quot; option, too.</dd> 
<dt><b>playpath</b></dt> 
<dd>It is the path or name of the resource to play with reference to the application specified in <i>app</i>, may be prefixed by &quot;mp4:&quot;. You can override the value parsed from the URI through the &quot;rtmp_playpath&quot; option, too.</dd> 
<dt><b>listen</b></dt> 
<dd>Act as a server, listening for an incoming connection.</dd> 
<dt><b>timeout</b></dt> 
<dd>Maximum time to wait for the incoming connection. Implies listen.</dd>
</dl>
<p>Additionally, the following parameters can be set via command line options (or in code via &quot;AVOption&quot;s):</p>
<dl> 
<dt><b>rtmp_app</b></dt> 
<dd>Name of application to connect on the RTMP server. This option overrides the parameter specified in the URI.</dd> 
<dt><b>rtmp_buffer</b></dt> 
<dd>Set the client buffer time in milliseconds. The default is 3000.</dd> 
<dt><b>rtmp_conn</b></dt> 
<dd>Extra arbitrary AMF connection parameters, parsed from a string, e.g. like &quot;B:1 S:authMe O:1 NN:code:1.23 NS:flag:ok O:0&quot;. Each value is prefixed by a single character denoting the type, B for Boolean, N for number, S for string, O for object, or Z for null, followed by a colon. For Booleans the data must be either 0 or 1 for FALSE or TRUE, respectively. Likewise for Objects the data must be 0 or 1 to end or begin an object, respectively. Data items in subobjects may be named, by prefixing the type with 'N' and specifying the name before the value (i.e. &quot;NB:myFlag:1&quot;). This option may be used multiple times to construct arbitrary AMF sequences.</dd> 
<dt><b>rtmp_enhanced_codecs</b></dt> 
<dd>Specify the list of codecs the client advertises to support in an enhanced RTMP stream. This option should be set to a comma separated list of fourcc values, like &quot;hvc1,av01,vp09&quot; for multiple codecs or &quot;hvc1&quot; for only one codec. The specified list will be presented in the &quot;fourCcLive&quot; property of the Connect Command Message.</dd> 
<dt><b>rtmp_flashver</b></dt> 
<dd>Version of the Flash plugin used to run the SWF player. The default is LNX 9,0,124,2. (When publishing, the default is FMLE/3.0 (compatible; &lt;libavformat version&gt;).)</dd> 
<dt><b>rtmp_flush_interval</b></dt> 
<dd>Number of packets flushed in the same request (RTMPT only). The default is 10.</dd> 
<dt><b>rtmp_live</b></dt> 
<dd>Specify that the media is a live stream. No resuming or seeking in live streams is possible. The default value is &quot;any&quot;, which means the subscriber first tries to play the live stream specified in the playpath. If a live stream of that name is not found, it plays the recorded stream. The other possible values are &quot;live&quot; and &quot;recorded&quot;.</dd> 
<dt><b>rtmp_pageurl</b></dt> 
<dd>URL of the web page in which the media was embedded. By default no value will be sent.</dd> 
<dt><b>rtmp_playpath</b></dt> 
<dd>Stream identifier to play or to publish. This option overrides the parameter specified in the URI.</dd> 
<dt><b>rtmp_subscribe</b></dt> 
<dd>Name of live stream to subscribe to. By default no value will be sent. It is only sent if the option is specified or if rtmp_live is set to live.</dd> 
<dt><b>rtmp_swfhash</b></dt> 
<dd>SHA256 hash of the decompressed SWF file (32 bytes).</dd> 
<dt><b>rtmp_swfsize</b></dt> 
<dd>Size of the decompressed SWF file, required for SWFVerification.</dd> 
<dt><b>rtmp_swfurl</b></dt> 
<dd>URL of the SWF player for the media. By default no value will be sent.</dd> 
<dt><b>rtmp_swfverify</b></dt> 
<dd>URL to player swf file, compute hash/size automatically.</dd> 
<dt><b>rtmp_tcurl</b></dt> 
<dd>URL of the target stream. Defaults to proto://host[:port]/app.</dd> 
<dt><b>tcp_nodelay=</b><i>1|0</i></dt> 
<dd>Set TCP_NODELAY to disable Nagle's algorithm. Default value is 0. <p><i>Remark: Writing to the socket is currently not optimized to minimize system calls and reduces the efficiency / effect of TCP_NODELAY.</i></p> </dd> 
<dt><b>tcp_keepalive=</b><i>1|0</i></dt> 
<dd>Enable the TCP keepalive mechanism to detect dead peers and help maintain long-lived idle connections. Default value is 0. <p>Only the basic keepalive option (SO_KEEPALIVE) can be enabled or disabled. Platform-specific tuning parameters such as TCP_KEEPIDLE, TCP_KEEPINTVL, or TCP_KEEPCNT are not configurable and will use the operating system's default values.</p> </dd>
</dl>
<p>For example to read with <b>ffplay</b> a multimedia resource named &quot;sample&quot; from the application &quot;vod&quot; from an RTMP server &quot;myserver&quot;:</p>

<pre>        ffplay rtmp://myserver/vod/sample
</pre>
<p>To publish to a password protected server, passing the playpath and app names separately:</p>

<pre>        ffmpeg -re -i &lt;input&gt; -f flv -rtmp_playpath some/long/path -rtmp_app long/app/name rtmp://username:password@myserver/
</pre> <h3>rtmpe</h3>
<p>Encrypted Real-Time Messaging Protocol.</p>
<p>The Encrypted Real-Time Messaging Protocol (RTMPE) is used for streaming multimedia content within standard cryptographic primitives, consisting of Diffie-Hellman key exchange and HMACSHA256, generating a pair of RC4 keys.</p> <h3>rtmps</h3>
<p>Real-Time Messaging Protocol over a secure SSL connection.</p>
<p>The Real-Time Messaging Protocol (RTMPS) is used for streaming multimedia content across an encrypted connection.</p> <h3>rtmpt</h3>
<p>Real-Time Messaging Protocol tunneled through HTTP.</p>
<p>The Real-Time Messaging Protocol tunneled through HTTP (RTMPT) is used for streaming multimedia content within HTTP requests to traverse firewalls.</p> <h3>rtmpte</h3>
<p>Encrypted Real-Time Messaging Protocol tunneled through HTTP.</p>
<p>The Encrypted Real-Time Messaging Protocol tunneled through HTTP (RTMPTE) is used for streaming multimedia content within HTTP requests to traverse firewalls.</p> <h3>rtmpts</h3>
<p>Real-Time Messaging Protocol tunneled through HTTPS.</p>
<p>The Real-Time Messaging Protocol tunneled through HTTPS (RTMPTS) is used for streaming multimedia content within HTTPS requests to traverse firewalls.</p> <h3>libsmbclient</h3>
<p>libsmbclient permits one to manipulate CIFS/SMB network resources.</p>
<p>Following syntax is required.</p>

<pre>        smb://[[domain:]user[:password@]]server[/share[/path[/file]]]
</pre>
<p>This protocol accepts the following options.</p>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Set timeout in milliseconds of socket I/O operations used by the underlying low level operation. By default it is set to -1, which means that the timeout is not specified.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate existing files on write, if set to 1. A value of 0 prevents truncating. Default value is 1.</dd> 
<dt><b>workgroup</b></dt> 
<dd>Set the workgroup used for making connections. By default workgroup is not specified.</dd>
</dl>
<p>For more information see: &lt;<b>http://www.samba.org/</b>&gt;.</p> <h3>libssh</h3>
<p>Secure File Transfer Protocol via libssh</p>
<p>Read from or write to remote resources using SFTP protocol.</p>
<p>Following syntax is required.</p>

<pre>        sftp://[user[:password]@]server[:port]/path/to/remote/resource.mpeg
</pre>
<p>This protocol accepts the following options.</p>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Set timeout of socket I/O operations used by the underlying low level operation. By default it is set to -1, which means that the timeout is not specified.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate existing files on write, if set to 1. A value of 0 prevents truncating. Default value is 1.</dd> 
<dt><b>private_key</b></dt> 
<dd>Specify the path of the file containing private key to use during authorization. By default libssh searches for keys in the <i>~/.ssh/</i> directory.</dd>
</dl>
<p>Example: Play a file stored on remote server.</p>

<pre>        ffplay sftp://user:password@server_address:22/home/user/resource.mpeg
</pre> <h3>librtmp rtmp, rtmpe, rtmps, rtmpt, rtmpte</h3>
<p>Real-Time Messaging Protocol and its variants supported through librtmp.</p>
<p>Requires the presence of the librtmp headers and library during configuration. You need to explicitly configure the build with &quot;--enable-librtmp&quot;. If enabled this will replace the native RTMP protocol.</p>
<p>This protocol provides most client functions and a few server functions needed to support RTMP, RTMP tunneled in HTTP (RTMPT), encrypted RTMP (RTMPE), RTMP over SSL/TLS (RTMPS) and tunneled variants of these encrypted types (RTMPTE, RTMPTS).</p>
<p>The required syntax is:</p>

<pre>        &lt;rtmp_proto&gt;://&lt;server&gt;[:&lt;port&gt;][/&lt;app&gt;][/&lt;playpath&gt;] &lt;options&gt;
</pre>
<p>where <i>rtmp_proto</i> is one of the strings &quot;rtmp&quot;, &quot;rtmpt&quot;, &quot;rtmpe&quot;, &quot;rtmps&quot;, &quot;rtmpte&quot;, &quot;rtmpts&quot; corresponding to each RTMP variant, and <i>server</i>, <i>port</i>, <i>app</i> and <i>playpath</i> have the same meaning as specified for the RTMP native protocol. <i>options</i> contains a list of space-separated options of the form <i>key</i>=<i>val</i>.</p>
<p>See the librtmp manual page (man 3 librtmp) for more information.</p>
<p>For example, to stream a file in real-time to an RTMP server using <b>ffmpeg</b>:</p>

<pre>        ffmpeg -re -i myfile -f flv rtmp://myserver/live/mystream
</pre>
<p>To play the same stream using <b>ffplay</b>:</p>

<pre>        ffplay &quot;rtmp://myserver/live/mystream live=1&quot;
</pre> <h3>rtp</h3>
<p>Real-time Transport Protocol.</p>
<p>The required syntax for an RTP URL is:</p>

<pre>        rtp://&lt;hostname&gt;[:&lt;port&gt;][?&lt;options&gt;]
</pre>
<p><i>port</i> specifies the RTP port to use.</p>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>ttl=</b><i>n</i></dt> 
<dd>Set the TTL (Time-To-Live) value (for multicast only).</dd> 
<dt><b>rtcpport=</b><i>n</i></dt> 
<dd>Set the remote RTCP port to <i>n</i>.</dd> 
<dt><b>localport, local_rtpport, localrtpport=</b><i>n</i></dt> 
<dd>Set the local RTP port to <i>n</i>. <p>Using the localport option name is deprecated and should not be used.</p> </dd> 
<dt><b>local_rtcpport, localrtcpport=</b><i>n</i><b>'</b></dt> 
<dd>Set the local RTCP port to <i>n</i>.</dd> 
<dt><b>pkt_size=</b><i>n</i></dt> 
<dd>Set max packet size (in bytes) to <i>n</i>.</dd> 
<dt><b>buffer_size=</b><i>size</i></dt> 
<dd>Set the maximum UDP socket buffer size in bytes.</dd> 
<dt><b>connect=0|1</b></dt> 
<dd>Do a connect() on the UDP socket (if set to 1) or not (if set to 0).</dd> 
<dt><b>sources=</b><i>ip</i><b>[,</b><i>ip</i><b>]</b></dt> 
<dd>List allowed source IP addresses.</dd> 
<dt><b>block=</b><i>ip</i><b>[,</b><i>ip</i><b>]</b></dt> 
<dd>List disallowed (blocked) source IP addresses.</dd> 
<dt><b>write_to_source=0|1</b></dt> 
<dd>Send packets to the source address of the latest received packet (if set to 1) or to a default remote address (if set to 0).</dd> 
<dt><b>localaddr=</b><i>addr</i></dt> 
<dd>Local IP address of a network interface used for sending packets or joining multicast groups.</dd> 
<dt><b>timeout=</b><i>n</i></dt> 
<dd>Set timeout (in microseconds) of socket I/O operations to <i>n</i>.</dd>
</dl>
<p>Important notes:</p>
<dl> 
<dt>1.</dt> 
<dd>If <b>rtcpport</b> is not set the RTCP port will be set to the RTP port value plus 1.</dd> 
<dt>2.</dt> 
<dd>If <b>localrtpport</b> (the local RTP port) is not set any available port will be used for the local RTP and RTCP ports.</dd> 
<dt>3.</dt> 
<dd>If <b>localrtcpport</b> (the local RTCP port) is not set it will be set to the local RTP port value plus 1.</dd>
</dl> <h3>rtsp</h3>
<p>Real-Time Streaming Protocol.</p>
<p>RTSP is not technically a protocol handler in libavformat, it is a demuxer and muxer. The demuxer supports both normal RTSP (with data transferred over RTP; this is used by e.g. Apple and Microsoft) and Real-RTSP (with data transferred over RDT).</p>
<p>The muxer can be used to send a stream using RTSP ANNOUNCE to a server supporting it (currently Darwin Streaming Server and Mischa Spiegelmock's &lt;<b>https://github.com/revmischa/rtsp-server</b>&gt;).</p>
<p>The required syntax for a RTSP url is:</p>

<pre>        rtsp://&lt;hostname&gt;[:&lt;port&gt;]/&lt;path&gt;
</pre>
<p>Options can be set on the <b>ffmpeg</b>/<b>ffplay</b> command line, or set in code via &quot;AVOption&quot;s or in &quot;avformat_open_input&quot;.</p>
<p><i>Muxer</i></p>
<p>The following options are supported.</p>
<dl> 
<dt><b>rtsp_transport</b></dt> 
<dd>Set RTSP transport protocols. <p>It accepts the following values:</p> </dd>
</dl> <dl> 
<dt><b>udp</b></dt> 
<dd>Use UDP as lower transport protocol.</dd> 
<dt><b>tcp</b></dt> 
<dd>Use TCP (interleaving within the RTSP control channel) as lower transport protocol.</dd>
</dl> <p>Default value is <b>0</b>.</p> <dl> 
<dt><b>rtsp_flags</b></dt> 
<dd>Set RTSP flags. <p>The following values are accepted:</p> </dd>
</dl> <dl> 
<dt><b>latm</b></dt> 
<dd>Use MP4A-LATM packetization instead of MPEG4-GENERIC for AAC.</dd> 
<dt><b>rfc2190</b></dt> 
<dd>Use RFC 2190 packetization instead of RFC 4629 for H.263.</dd> 
<dt><b>skip_rtcp</b></dt> 
<dd>Don't send RTCP sender reports.</dd> 
<dt><b>h264_mode0</b></dt> 
<dd>Use mode 0 for H.264 in RTP.</dd> 
<dt><b>send_bye</b></dt> 
<dd>Send RTCP BYE packets when finishing.</dd>
</dl> <p>Default value is <b>0</b>.</p> <dl> 
<dt><b>min_port</b></dt> 
<dd>Set minimum local UDP port. Default value is 5000.</dd> 
<dt><b>max_port</b></dt> 
<dd>Set maximum local UDP port. Default value is 65000.</dd> 
<dt><b>buffer_size</b></dt> 
<dd>Set the maximum socket buffer size in bytes.</dd> 
<dt><b>pkt_size</b></dt> 
<dd>Set max send packet size (in bytes). Default value is 1472.</dd>
</dl>
<p><i>Demuxer</i></p>
<p>The following options are supported.</p>
<dl> 
<dt><b>initial_pause</b></dt> 
<dd>Do not start playing the stream immediately if set to 1. Default value is 0.</dd> 
<dt><b>rtsp_transport</b></dt> 
<dd>Set RTSP transport protocols. <p>It accepts the following values:</p> </dd>
</dl> <dl> 
<dt><b>udp</b></dt> 
<dd>Use UDP as lower transport protocol.</dd> 
<dt><b>tcp</b></dt> 
<dd>Use TCP (interleaving within the RTSP control channel) as lower transport protocol.</dd> 
<dt><b>udp_multicast</b></dt> 
<dd>Use UDP multicast as lower transport protocol.</dd> 
<dt><b>http</b></dt> 
<dd>Use HTTP tunneling as lower transport protocol, which is useful for passing proxies.</dd> 
<dt><b>https</b></dt> 
<dd>Use HTTPs tunneling as lower transport protocol, which is useful for passing proxies and widely used for security consideration.</dd>
</dl> <p>Multiple lower transport protocols may be specified, in that case they are tried one at a time (if the setup of one fails, the next one is tried). For the muxer, only the <b>tcp</b> and <b>udp</b> options are supported.</p> <dl> 
<dt><b>rtsp_flags</b></dt> 
<dd>Set RTSP flags. <p>The following values are accepted:</p> </dd>
</dl> <dl> 
<dt><b>filter_src</b></dt> 
<dd>Accept packets only from negotiated peer address and port.</dd> 
<dt><b>listen</b></dt> 
<dd>Act as a server, listening for an incoming connection.</dd> 
<dt><b>prefer_tcp</b></dt> 
<dd>Try TCP for RTP transport first, if TCP is available as RTSP RTP transport.</dd> 
<dt><b>satip_raw</b></dt> 
<dd>Export raw MPEG-TS stream instead of demuxing. The flag will simply write out the raw stream, with the original PAT/PMT/PIDs intact.</dd>
</dl> <p>Default value is <b>none</b>.</p> <dl> 
<dt><b>allowed_media_types</b></dt> 
<dd>Set media types to accept from the server. <p>The following flags are accepted:</p> </dd>
</dl> <dl> 
<dt><b>video</b></dt> 
 
<dt><b>audio</b></dt> 
 
<dt><b>data</b></dt> 
 
<dt><b>subtitle</b></dt> 

</dl> <p>By default it accepts all media types.</p> <dl> 
<dt><b>min_port</b></dt> 
<dd>Set minimum local UDP port. Default value is 5000.</dd> 
<dt><b>max_port</b></dt> 
<dd>Set maximum local UDP port. Default value is 65000.</dd> 
<dt><b>listen_timeout</b></dt> 
<dd>Set maximum timeout (in seconds) to establish an initial connection. Setting <b>listen_timeout</b> &gt; 0 sets <b>rtsp_flags</b> to <b>listen</b>. Default is -1 which means an infinite timeout when <b>listen</b> mode is set.</dd> 
<dt><b>reorder_queue_size</b></dt> 
<dd>Set number of packets to buffer for handling of reordered packets.</dd> 
<dt><b>timeout</b></dt> 
<dd>Set socket TCP I/O timeout in microseconds.</dd> 
<dt><b>user_agent</b></dt> 
<dd>Override User-Agent header. If not specified, it defaults to the libavformat identifier string.</dd> 
<dt><b>buffer_size</b></dt> 
<dd>Set the maximum socket buffer size in bytes.</dd>
</dl>
<p>When receiving data over UDP, the demuxer tries to reorder received packets (since they may arrive out of order, or packets may get lost totally). This can be disabled by setting the maximum demuxing delay to zero (via the &quot;max_delay&quot; field of AVFormatContext).</p>
<p>When watching multi-bitrate Real-RTSP streams with <b>ffplay</b>, the streams to display can be chosen with &quot;-vst&quot; <i>n</i> and &quot;-ast&quot; <i>n</i> for video and audio respectively, and can be switched on the fly by pressing &quot;v&quot; and &quot;a&quot;.</p>
<p><i>Examples</i></p>
<p>The following examples all make use of the <b>ffplay</b> and <b>ffmpeg</b> tools.</p>
<ul> <li>Watch a stream over UDP, with a max reordering delay of 0.5 seconds:  <pre>        ffplay -max_delay 500000 -rtsp_transport udp rtsp://server/video.mp4
    </pre> </li> <li>Watch a stream tunneled over HTTP:  <pre>        ffplay -rtsp_transport http rtsp://server/video.mp4
    </pre> </li> <li>Send a stream in realtime to a RTSP server, for others to watch:  <pre>        ffmpeg -re -i &lt;input&gt; -f rtsp -muxdelay 0.1 rtsp://server/live.sdp
    </pre> </li> <li>Receive a stream in realtime:  <pre>        ffmpeg -rtsp_flags listen -i rtsp://ownaddress/live.sdp &lt;output&gt;
    </pre> </li>
</ul> <h3>sap</h3>
<p>Session Announcement Protocol (RFC 2974). This is not technically a protocol handler in libavformat, it is a muxer and demuxer. It is used for signalling of RTP streams, by announcing the SDP for the streams regularly on a separate port.</p>
<p><i>Muxer</i></p>
<p>The syntax for a SAP url given to the muxer is:</p>

<pre>        sap://&lt;destination&gt;[:&lt;port&gt;][?&lt;options&gt;]
</pre>
<p>The RTP packets are sent to <i>destination</i> on port <i>port</i>, or to port 5004 if no port is specified. <i>options</i> is a &quot;&amp;&quot;-separated list. The following options are supported:</p>
<dl> 
<dt><b>announce_addr=</b><i>address</i></dt> 
<dd>Specify the destination IP address for sending the announcements to. If omitted, the announcements are sent to the commonly used SAP announcement multicast address 224.2.127.254 (sap.mcast.net), or ff0e::2:7ffe if <i>destination</i> is an IPv6 address.</dd> 
<dt><b>announce_port=</b><i>port</i></dt> 
<dd>Specify the port to send the announcements on, defaults to 9875 if not specified.</dd> 
<dt><b>ttl=</b><i>ttl</i></dt> 
<dd>Specify the time to live value for the announcements and RTP packets, defaults to 255.</dd> 
<dt><b>same_port=</b><i>0|1</i></dt> 
<dd>If set to 1, send all RTP streams on the same port pair. If zero (the default), all streams are sent on unique ports, with each stream on a port 2 numbers higher than the previous. VLC/Live555 requires this to be set to 1, to be able to receive the stream. The RTP stack in libavformat for receiving requires all streams to be sent on unique ports.</dd>
</dl>
<p>Example command lines follow.</p>
<p>To broadcast a stream on the local subnet, for watching in VLC:</p>

<pre>        ffmpeg -re -i &lt;input&gt; -f sap sap://224.0.0.255?same_port=1
</pre>
<p>Similarly, for watching in <b>ffplay</b>:</p>

<pre>        ffmpeg -re -i &lt;input&gt; -f sap sap://224.0.0.255
</pre>
<p>And for watching in <b>ffplay</b>, over IPv6:</p>

<pre>        ffmpeg -re -i &lt;input&gt; -f sap sap://[ff0e::1:2:3:4]
</pre>
<p><i>Demuxer</i></p>
<p>The syntax for a SAP url given to the demuxer is:</p>

<pre>        sap://[&lt;address&gt;][:&lt;port&gt;]
</pre>
<p><i>address</i> is the multicast address to listen for announcements on, if omitted, the default 224.2.127.254 (sap.mcast.net) is used. <i>port</i> is the port that is listened on, 9875 if omitted.</p>
<p>The demuxers listens for announcements on the given address and port. Once an announcement is received, it tries to receive that particular stream.</p>
<p>Example command lines follow.</p>
<p>To play back the first stream announced on the normal SAP multicast address:</p>

<pre>        ffplay sap://
</pre>
<p>To play back the first stream announced on one the default IPv6 SAP multicast address:</p>

<pre>        ffplay sap://[ff0e::2:7ffe]
</pre> <h3>sctp</h3>
<p>Stream Control Transmission Protocol.</p>
<p>The accepted URL syntax is:</p>

<pre>        sctp://&lt;host&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>listen</b></dt> 
<dd>If set to any value, listen for an incoming connection. Outgoing connection is done by default.</dd> 
<dt><b>max_streams</b></dt> 
<dd>Set the maximum number of streams. By default no limit is set.</dd>
</dl> <h3>srt</h3>
<p>Haivision Secure Reliable Transport Protocol via libsrt.</p>
<p>The supported syntax for a SRT URL is:</p>

<pre>        srt://&lt;hostname&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>connect_timeout=</b><i>milliseconds</i></dt> 
<dd>Connection timeout; SRT cannot connect for RTT &gt; 1500 msec (2 handshake exchanges) with the default connect timeout of 3 seconds. This option applies to the caller and rendezvous connection modes. The connect timeout is 10 times the value set for the rendezvous mode (which can be used as a workaround for this connection problem with earlier versions).</dd> 
<dt><b>ffs=</b><i>bytes</i></dt> 
<dd>Flight Flag Size (Window Size), in bytes. FFS is actually an internal parameter and you should set it to not less than <b>recv_buffer_size</b> and <b>mss</b>. The default value is relatively large, therefore unless you set a very large receiver buffer, you do not need to change this option. Default value is 25600.</dd> 
<dt><b>inputbw=</b><i>bytes/seconds</i></dt> 
<dd>Sender nominal input rate, in bytes per seconds. Used along with <b>oheadbw</b>, when <b>maxbw</b> is set to relative (0), to calculate maximum sending rate when recovery packets are sent along with the main media stream: <b>inputbw</b> * (100 + <b>oheadbw</b>) / 100 if <b>inputbw</b> is not set while <b>maxbw</b> is set to relative (0), the actual input rate is evaluated inside the library. Default value is 0.</dd> 
<dt><b>iptos=</b><i>tos</i></dt> 
<dd>IP Type of Service. Applies to sender only. Default value is 0xB8.</dd> 
<dt><b>ipttl=</b><i>ttl</i></dt> 
<dd>IP Time To Live. Applies to sender only. Default value is 64.</dd> 
<dt><b>latency=</b><i>microseconds</i></dt> 
<dd>Timestamp-based Packet Delivery Delay. Used to absorb bursts of missed packet retransmissions. This flag sets both <b>rcvlatency</b> and <b>peerlatency</b> to the same value. Note that prior to version 1.3.0 this is the only flag to set the latency, however this is effectively equivalent to setting <b>peerlatency</b>, when side is sender and <b>rcvlatency</b> when side is receiver, and the bidirectional stream sending is not supported.</dd> 
<dt><b>listen_timeout=</b><i>microseconds</i></dt> 
<dd>Set socket listen timeout.</dd> 
<dt><b>maxbw=</b><i>bytes/seconds</i></dt> 
<dd>Maximum sending bandwidth, in bytes per seconds. -1 infinite (CSRTCC limit is 30mbps) 0 relative to input rate (see <b>inputbw</b>) &gt;0 absolute limit value Default value is 0 (relative)</dd> 
<dt><b>mode=</b><i>caller|listener|rendezvous</i></dt> 
<dd>Connection mode. <b>caller</b> opens client connection. <b>listener</b> starts server to listen for incoming connections. <b>rendezvous</b> use Rendez-Vous connection mode. Default value is caller.</dd> 
<dt><b>mss=</b><i>bytes</i></dt> 
<dd>Maximum Segment Size, in bytes. Used for buffer allocation and rate calculation using a packet counter assuming fully filled packets. The smallest MSS between the peers is used. This is 1500 by default in the overall internet. This is the maximum size of the UDP packet and can be only decreased, unless you have some unusual dedicated network settings. Default value is 1500.</dd> 
<dt><b>nakreport=</b><i>1|0</i></dt> 
<dd>If set to 1, Receiver will send `UMSG_LOSSREPORT` messages periodically until a lost packet is retransmitted or intentionally dropped. Default value is 1.</dd> 
<dt><b>oheadbw=</b><i>percents</i></dt> 
<dd>Recovery bandwidth overhead above input rate, in percents. See <b>inputbw</b>. Default value is 25%.</dd> 
<dt><b>passphrase=</b><i>string</i></dt> 
<dd>HaiCrypt Encryption/Decryption Passphrase string, length from 10 to 79 characters. The passphrase is the shared secret between the sender and the receiver. It is used to generate the Key Encrypting Key using PBKDF2 (Password-Based Key Derivation Function). It is used only if <b>pbkeylen</b> is non-zero. It is used on the receiver only if the received data is encrypted. The configured passphrase cannot be recovered (write-only).</dd> 
<dt><b>enforced_encryption=</b><i>1|0</i></dt> 
<dd>If true, both connection parties must have the same password set (including empty, that is, with no encryption). If the password doesn't match or only one side is unencrypted, the connection is rejected. Default is true.</dd> 
<dt><b>kmrefreshrate=</b><i>packets</i></dt> 
<dd>The number of packets to be transmitted after which the encryption key is switched to a new key. Default is -1. -1 means auto (0x1000000 in srt library). The range for this option is integers in the 0 - &quot;INT_MAX&quot;.</dd> 
<dt><b>kmpreannounce=</b><i>packets</i></dt> 
<dd>The interval between when a new encryption key is sent and when switchover occurs. This value also applies to the subsequent interval between when switchover occurs and when the old encryption key is decommissioned. Default is -1. -1 means auto (0x1000 in srt library). The range for this option is integers in the 0 - &quot;INT_MAX&quot;.</dd> 
<dt><b>snddropdelay=</b><i>microseconds</i></dt> 
<dd>The sender's extra delay before dropping packets. This delay is added to the default drop delay time interval value. <p>Special value -1: Do not drop packets on the sender at all.</p> </dd> 
<dt><b>payload_size=</b><i>bytes</i></dt> 
<dd>Sets the maximum declared size of a packet transferred during the single call to the sending function in Live mode. Use 0 if this value isn't used (which is default in file mode). Default is -1 (automatic), which typically means MPEG-TS; if you are going to use SRT to send any different kind of payload, such as, for example, wrapping a live stream in very small frames, then you can use a bigger maximum frame size, though not greater than 1456 bytes.</dd> 
<dt><b>pkt_size=</b><i>bytes</i></dt> 
<dd>Alias for <b>payload_size</b>.</dd> 
<dt><b>peerlatency=</b><i>microseconds</i></dt> 
<dd>The latency value (as described in <b>rcvlatency</b>) that is set by the sender side as a minimum value for the receiver.</dd> 
<dt><b>pbkeylen=</b><i>bytes</i></dt> 
<dd>Sender encryption key length, in bytes. Only can be set to 0, 16, 24 and 32. Enable sender encryption if not 0. Not required on receiver (set to 0), key size obtained from sender in HaiCrypt handshake. Default value is 0.</dd> 
<dt><b>rcvlatency=</b><i>microseconds</i></dt> 
<dd>The time that should elapse since the moment when the packet was sent and the moment when it's delivered to the receiver application in the receiving function. This time should be a buffer time large enough to cover the time spent for sending, unexpectedly extended RTT time, and the time needed to retransmit the lost UDP packet. The effective latency value will be the maximum of this options' value and the value of <b>peerlatency</b> set by the peer side. Before version 1.3.0 this option is only available as <b>latency</b>.</dd> 
<dt><b>recv_buffer_size=</b><i>bytes</i></dt> 
<dd>Set UDP receive buffer size, expressed in bytes.</dd> 
<dt><b>send_buffer_size=</b><i>bytes</i></dt> 
<dd>Set UDP send buffer size, expressed in bytes.</dd> 
<dt><b>timeout=</b><i>microseconds</i></dt> 
<dd>Set raise error timeouts for read, write and connect operations. Note that the SRT library has internal timeouts which can be controlled separately, the value set here is only a cap on those.</dd> 
<dt><b>tlpktdrop=</b><i>1|0</i></dt> 
<dd>Too-late Packet Drop. When enabled on receiver, it skips missing packets that have not been delivered in time and delivers the following packets to the application when their time-to-play has come. It also sends a fake ACK to the sender. When enabled on sender and enabled on the receiving peer, the sender drops the older packets that have no chance of being delivered in time. It was automatically enabled in the sender if the receiver supports it.</dd> 
<dt><b>sndbuf=</b><i>bytes</i></dt> 
<dd>Set send buffer size, expressed in bytes.</dd> 
<dt><b>rcvbuf=</b><i>bytes</i></dt> 
<dd>Set receive buffer size, expressed in bytes. <p>Receive buffer must not be greater than <b>ffs</b>.</p> </dd> 
<dt><b>lossmaxttl=</b><i>packets</i></dt> 
<dd>The value up to which the Reorder Tolerance may grow. When Reorder Tolerance is &gt; 0, then packet loss report is delayed until that number of packets come in. Reorder Tolerance increases every time a &quot;belated&quot; packet has come, but it wasn't due to retransmission (that is, when UDP packets tend to come out of order), with the difference between the latest sequence and this packet's sequence, and not more than the value of this option. By default it's 0, which means that this mechanism is turned off, and the loss report is always sent immediately upon experiencing a &quot;gap&quot; in sequences.</dd> 
<dt><b>minversion</b></dt> 
<dd>The minimum SRT version that is required from the peer. A connection to a peer that does not satisfy the minimum version requirement will be rejected. <p>The version format in hex is 0xXXYYZZ for x.y.z in human readable form.</p> </dd> 
<dt><b>streamid=</b><i>string</i></dt> 
<dd>A string limited to 512 characters that can be set on the socket prior to connecting. This stream ID will be able to be retrieved by the listener side from the socket that is returned from srt_accept and was connected by a socket with that set stream ID. SRT does not enforce any special interpretation of the contents of this string. This option doesn’t make sense in Rendezvous connection; the result might be that simply one side will override the value from the other side and it’s the matter of luck which one would win</dd> 
<dt><b>srt_streamid=</b><i>string</i></dt> 
<dd>Alias for <b>streamid</b> to avoid conflict with ffmpeg command line option.</dd> 
<dt><b>smoother=</b><i>live|file</i></dt> 
<dd>The type of Smoother used for the transmission for that socket, which is responsible for the transmission and congestion control. The Smoother type must be exactly the same on both connecting parties, otherwise the connection is rejected.</dd> 
<dt><b>messageapi=</b><i>1|0</i></dt> 
<dd>When set, this socket uses the Message API, otherwise it uses Buffer API. Note that in live mode (see <b>transtype</b>) there’s only message API available. In File mode you can chose to use one of two modes: <p>Stream API (default, when this option is false). In this mode you may send as many data as you wish with one sending instruction, or even use dedicated functions that read directly from a file. The internal facility will take care of any speed and congestion control. When receiving, you can also receive as many data as desired, the data not extracted will be waiting for the next call. There is no boundary between data portions in the Stream mode.</p> <p>Message API. In this mode your single sending instruction passes exactly one piece of data that has boundaries (a message). Contrary to Live mode, this message may span across multiple UDP packets and the only size limitation is that it shall fit as a whole in the sending buffer. The receiver shall use as large buffer as necessary to receive the message, otherwise the message will not be given up. When the message is not complete (not all packets received or there was a packet loss) it will not be given up.</p> </dd> 
<dt><b>transtype=</b><i>live|file</i></dt> 
<dd>Sets the transmission type for the socket, in particular, setting this option sets multiple other parameters to their default values as required for a particular transmission type. <p>live: Set options as for live transmission. In this mode, you should send by one sending instruction only so many data that fit in one UDP packet, and limited to the value defined first in <b>payload_size</b> (1316 is default in this mode). There is no speed control in this mode, only the bandwidth control, if configured, in order to not exceed the bandwidth with the overhead transmission (retransmitted and control packets).</p> <p>file: Set options as for non-live transmission. See <b>messageapi</b> for further explanations</p> </dd> 
<dt><b>linger=</b><i>seconds</i></dt> 
<dd>The number of seconds that the socket waits for unsent data when closing. Default is -1. -1 means auto (off with 0 seconds in live mode, on with 180 seconds in file mode). The range for this option is integers in the 0 - &quot;INT_MAX&quot;.</dd> 
<dt><b>tsbpd=</b><i>1|0</i></dt> 
<dd>When true, use Timestamp-based Packet Delivery mode. The default behavior depends on the transmission type: enabled in live mode, disabled in file mode.</dd>
</dl>
<p>For more information see: &lt;<b>https://github.com/Haivision/srt</b>&gt;.</p> <h3>srtp</h3>
<p>Secure Real-time Transport Protocol.</p>
<p>The accepted options are:</p>
<dl> 
<dt><b>srtp_in_suite</b></dt> 
 
<dt><b>srtp_out_suite</b></dt> 
<dd>Select input and output encoding suites. <p>Supported values:</p> </dd>
</dl> <dl> 
<dt><b>AES_CM_128_HMAC_SHA1_80</b></dt> 
 
<dt><b>SRTP_AES128_CM_HMAC_SHA1_80</b></dt> 
 
<dt><b>AES_CM_128_HMAC_SHA1_32</b></dt> 
 
<dt><b>SRTP_AES128_CM_HMAC_SHA1_32</b></dt> 

</dl> 
<dl> 
<dt><b>srtp_in_params</b></dt> 
 
<dt><b>srtp_out_params</b></dt> 
<dd>Set input and output encoding parameters, which are expressed by a base64-encoded representation of a binary block. The first 16 bytes of this binary block are used as master key, the following 14 bytes are used as master salt.</dd>
</dl> <h3>subfile</h3>
<p>Virtually extract a segment of a file or another stream. The underlying stream must be seekable.</p>
<p>Accepted options:</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Start offset of the extracted segment, in bytes.</dd> 
<dt><b>end</b></dt> 
<dd>End offset of the extracted segment, in bytes. If set to 0, extract till end of file.</dd>
</dl>
<p>Examples:</p>
<p>Extract a chapter from a DVD VOB file (start and end sectors obtained externally and multiplied by 2048):</p>

<pre>        subfile,,start,153391104,end,268142592,,:/media/dvd/VIDEO_TS/VTS_08_1.VOB
</pre>
<p>Play an AVI file directly from a TAR archive:</p>

<pre>        subfile,,start,183241728,end,366490624,,:archive.tar
</pre>
<p>Play a MPEG-TS file from start offset till end:</p>

<pre>        subfile,,start,32815239,end,0,,:video.ts
</pre> <h3>tee</h3>
<p>Writes the output to multiple protocols. The individual outputs are separated by |</p>

<pre>        tee:file://path/to/local/this.avi|file://path/to/local/that.avi
</pre> <h3>tcp</h3>
<p>Transmission Control Protocol.</p>
<p>The required syntax for a TCP url is:</p>

<pre>        tcp://&lt;hostname&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>listen=</b><i>2|1|0</i></dt> 
<dd>Listen for an incoming connection. 0 disables listen, 1 enables listen in single client mode, 2 enables listen in multi-client mode. Default value is 0.</dd> 
<dt><b>local_addr=</b><i>addr</i></dt> 
<dd>Local IP address of a network interface used for tcp socket connect.</dd> 
<dt><b>local_port=</b><i>port</i></dt> 
<dd>Local port used for tcp socket connect.</dd> 
<dt><b>timeout=</b><i>microseconds</i></dt> 
<dd>Set raise error timeout, expressed in microseconds. <p>This option is only relevant in read mode: if no data arrived in more than this time interval, raise error.</p> </dd> 
<dt><b>listen_timeout=</b><i>milliseconds</i></dt> 
<dd>Set listen timeout, expressed in milliseconds.</dd> 
<dt><b>recv_buffer_size=</b><i>bytes</i></dt> 
<dd>Set receive buffer size, expressed bytes.</dd> 
<dt><b>send_buffer_size=</b><i>bytes</i></dt> 
<dd>Set send buffer size, expressed bytes.</dd> 
<dt><b>tcp_nodelay=</b><i>1|0</i></dt> 
<dd>Set TCP_NODELAY to disable Nagle's algorithm. Default value is 0. <p><i>Remark: Writing to the socket is currently not optimized to minimize system calls and reduces the efficiency / effect of TCP_NODELAY.</i></p> </dd> 
<dt><b>tcp_mss=</b><i>bytes</i></dt> 
<dd>Set maximum segment size for outgoing TCP packets, expressed in bytes.</dd>
</dl>
<p>The following example shows how to setup a listening TCP connection with <b>ffmpeg</b>, which is then accessed with <b>ffplay</b>:</p>

<pre>        ffmpeg -i &lt;input&gt; -f &lt;format&gt; tcp://&lt;hostname&gt;:&lt;port&gt;?listen
        ffplay tcp://&lt;hostname&gt;:&lt;port&gt;
</pre> <h3>tls</h3>
<p>Transport Layer Security (TLS) / Secure Sockets Layer (SSL)</p>
<p>The required syntax for a TLS/SSL url is:</p>

<pre>        tls://&lt;hostname&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>ca_file, cafile=</b><i>filename</i></dt> 
<dd>A file containing certificate authority (CA) root certificates to treat as trusted. If the linked TLS library contains a default this might not need to be specified for verification to work, but not all libraries and setups have defaults built in. The file must be in OpenSSL PEM format.</dd> 
<dt><b>tls_verify, verify=</b><i>1|0</i></dt> 
<dd>If enabled, try to verify the peer that we are communicating with. Note, if using OpenSSL, this currently only makes sure that the peer certificate is signed by one of the root certificates in the CA database, but it does not validate that the certificate actually matches the host name we are trying to connect to. (With other backends, the host name is validated as well.) <p>This is disabled by default since it requires a CA database to be provided by the caller in many cases.</p> </dd> 
<dt><b>cert_file, cert=</b><i>filename</i></dt> 
<dd>A file containing a certificate to use in the handshake with the peer. (When operating as server, in listen mode, this is more often required by the peer, while client certificates only are mandated in certain setups.)</dd> 
<dt><b>key_file, key=</b><i>filename</i></dt> 
<dd>A file containing the private key for the certificate.</dd> 
<dt><b>listen=</b><i>1|0</i></dt> 
<dd>If enabled, listen for connections on the provided port, and assume the server role in the handshake instead of the client role.</dd> 
<dt><b>http_proxy</b></dt> 
<dd>The HTTP proxy to tunnel through, e.g. &quot;http://example.com:1234&quot;. The proxy must support the CONNECT method.</dd>
</dl>
<p>Example command lines:</p>
<p>To create a TLS/SSL server that serves an input stream.</p>

<pre>        ffmpeg -i &lt;input&gt; -f &lt;format&gt; tls://&lt;hostname&gt;:&lt;port&gt;?listen&amp;cert=&lt;server.crt&gt;&amp;key=&lt;server.key&gt;
</pre>
<p>To play back a stream from the TLS/SSL server using <b>ffplay</b>:</p>

<pre>        ffplay tls://&lt;hostname&gt;:&lt;port&gt;
</pre> <h3>dtls</h3>
<p>Datagram Transport Layer Security (DTLS)</p>
<p>The required syntax for a DTLS URL is:</p>

<pre>        dtls://&lt;hostname&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>DTLS shares most options with TLS, but operates over UDP instead of TCP.</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>ca_file, cafile=</b><i>filename</i></dt> 
<dd>A file containing certificate authority (CA) root certificates to treat as trusted. If the linked TLS library contains a default this might not need to be specified for verification to work, but not all libraries and setups have defaults built in. The file must be in OpenSSL PEM format.</dd> 
<dt><b>tls_verify, verify=</b><i>1|0</i></dt> 
<dd>If enabled, try to verify the peer that we are communicating with. Note, if using OpenSSL, this currently only makes sure that the peer certificate is signed by one of the root certificates in the CA database, but it does not validate that the certificate actually matches the host name we are trying to connect to. <p>This is disabled by default since it requires a CA database to be provided by the caller in many cases.</p> </dd> 
<dt><b>cert_file, cert=</b><i>filename</i></dt> 
<dd>A file containing a certificate to use in the handshake with the peer. (When operating as server, in listen mode, this is more often required by the peer, while client certificates only are mandated in certain setups.)</dd> 
<dt><b>key_file, key=</b><i>filename</i></dt> 
<dd>A file containing the private key for the certificate.</dd> 
<dt><b>cert_pem=</b><i>string</i></dt> 
<dd>Certificate PEM string</dd> 
<dt><b>key_pem=</b><i>string</i></dt> 
<dd>Private key PEM string</dd> 
<dt><b>listen=</b><i>1|0</i></dt> 
<dd>If enabled, listen for connections on the provided port, and assume the server role in the handshake instead of the client role.</dd> 
<dt><b>mtu=</b><i>size</i></dt> 
<dd>Set the Maximum Transmission Unit (MTU) for DTLS packets.</dd> 
<dt><b>use_srtp=</b><i>1|0</i></dt> 
<dd>Enable the use_srtp DTLS extension. This is used in WebRTC applications to establish SRTP encryption keys through the DTLS handshake. Default is disabled.</dd> 
<dt><b>external_sock=</b><i>1|0</i></dt> 
<dd>Use an external socket instead of creating a new one. This option only makes sense to pass when interacting with the code via API, enabling this from CLI will cause immediate failure. Default is disabled.</dd>
</dl>
<p>Example command lines:</p>
<p>To create a DTLS server:</p>

<pre>        ffmpeg -listen 1 -i dtls://&lt;hostname&gt;:&lt;port&gt; &lt;output&gt;
</pre>
<p>To create a DTLS client and send data to server:</p>

<pre>        ffmpeg -i &lt;input&gt; -f &lt;format&gt; dtls://&lt;hostname&gt;:&lt;port&gt;
</pre> <h3>udp</h3>
<p>User Datagram Protocol.</p>
<p>The required syntax for an UDP URL is:</p>

<pre>        udp://&lt;hostname&gt;:&lt;port&gt;[?&lt;options&gt;]
</pre>
<p><i>options</i> contains a list of &amp;-separated options of the form <i>key</i>=<i>val</i>. Standard percent-encoding (and using the plus sign for space) can be used to escape keys and values.</p>
<p>Options can also can be specified via command line options (or in code via &quot;AVOption&quot;s).</p>
<p>In case threading is enabled on the system, a circular buffer is used to store the incoming data, which allows one to reduce loss of data due to UDP socket buffer overruns. The <i>fifo_size</i> and <i>overrun_nonfatal</i> options are related to this buffer.</p>
<p>The list of supported options follows.</p>
<dl> 
<dt><b>buffer_size=</b><i>size</i></dt> 
<dd>Set the UDP maximum socket buffer size in bytes. This is used to set either the receive or send buffer size, depending on what the socket is used for. Default is 32 KB for output, 384 KB for input. See also <i>fifo_size</i>.</dd> 
<dt><b>bitrate=</b><i>bitrate</i></dt> 
<dd>If set to nonzero, the output will have the specified constant bitrate if the input has enough packets to sustain it.</dd> 
<dt><b>burst_bits=</b><i>bits</i></dt> 
<dd>When using <i>bitrate</i> this specifies the maximum number of bits in packet bursts.</dd> 
<dt><b>localport=</b><i>port</i></dt> 
<dd>Override the local UDP port to bind with.</dd> 
<dt><b>localaddr=</b><i>addr</i></dt> 
<dd>Local IP address of a network interface used for sending packets or joining multicast groups.</dd> 
<dt><b>pkt_size=</b><i>size</i></dt> 
<dd>Set the size in bytes of UDP packets.</dd> 
<dt><b>reuse=</b><i>1|0</i></dt> 
<dd>Explicitly allow or disallow reusing UDP sockets.</dd> 
<dt><b>ttl=</b><i>ttl</i></dt> 
<dd>Set the time to live value (for multicast only).</dd> 
<dt><b>dscp=</b><i>dscp</i></dt> 
<dd>Set the 6-bit DSCP field for outgoing packets.</dd> 
<dt><b>connect=</b><i>1|0</i></dt> 
<dd>Initialize the UDP socket with connect(). In this case, the destination address can't be changed with ff_udp_set_remote_url later. If the destination address isn't known at the start, this option can be specified in ff_udp_set_remote_url, too. This allows finding out the source address for the packets with getsockname, and makes writes return with AVERROR(ECONNREFUSED) if &quot;destination unreachable&quot; is received. For receiving, this gives the benefit of only receiving packets from the specified peer address/port.</dd> 
<dt><b>sources=</b><i>address</i><b>[,</b><i>address</i><b>]</b></dt> 
<dd>Only receive packets sent from the specified addresses. In case of multicast, also subscribe to multicast traffic coming from these addresses only.</dd> 
<dt><b>block=</b><i>address</i><b>[,</b><i>address</i><b>]</b></dt> 
<dd>Ignore packets sent from the specified addresses. In case of multicast, also exclude the source addresses in the multicast subscription.</dd> 
<dt><b>fifo_size=</b><i>units</i></dt> 
<dd>Set the UDP receiving circular buffer size, expressed as a number of packets with size of 188 bytes. If not specified defaults to 7*4096.</dd> 
<dt><b>overrun_nonfatal=</b><i>1|0</i></dt> 
<dd>Survive in case of UDP receiving circular buffer overrun. Default value is 0.</dd> 
<dt><b>timeout=</b><i>microseconds</i></dt> 
<dd>Set raise error timeout, expressed in microseconds. <p>This option is only relevant in read mode: if no data arrived in more than this time interval, raise error.</p> </dd> 
<dt><b>broadcast=</b><i>1|0</i></dt> 
<dd>Explicitly allow or disallow UDP broadcasting. <p>Note that broadcasting may not work properly on networks having a broadcast storm protection.</p> </dd>
</dl>
<p><i>Examples</i></p>
<ul> <li>Use <b>ffmpeg</b> to stream over UDP to a remote endpoint:  <pre>        ffmpeg -i &lt;input&gt; -f &lt;format&gt; udp://&lt;hostname&gt;:&lt;port&gt;
    </pre> </li> <li>Use <b>ffmpeg</b> to stream in mpegts format over UDP using 188 sized UDP packets, using a large input buffer:  <pre>        ffmpeg -i &lt;input&gt; -f mpegts udp://&lt;hostname&gt;:&lt;port&gt;?pkt_size=188&amp;buffer_size=65535
    </pre> </li> <li>Use <b>ffmpeg</b> to receive over UDP from a remote endpoint:  <pre>        ffmpeg -i udp://[&lt;multicast-address&gt;]:&lt;port&gt; ...
    </pre> </li>
</ul> <h3>unix</h3>
<p>Unix local socket</p>
<p>The required syntax for a Unix socket URL is:</p>

<pre>        unix://&lt;filepath&gt;
</pre>
<p>The following parameters can be set via command line options (or in code via &quot;AVOption&quot;s):</p>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Timeout in ms.</dd> 
<dt><b>listen</b></dt> 
<dd>Create the Unix socket in listening mode.</dd> 
<dt><b>type</b></dt> 
<dd>Select socket type.</dd>
</dl> <dl> 
<dt><b>stream Corresponds to SOCK_STREAM (reliable stream-oriented)</b></dt> 
 
<dt><b>datagram Corresponds to SOCK_DGRAM (unreliable packet-oriented)</b></dt> 
 
<dt><b>seqpacket Corresponds to SOCK_SEQPACKET (reliable packet-oriented)</b></dt> 

</dl> 
<dl> 
<dt><b>pkt_size</b></dt> 
<dd>Maximum packet size for packet-oriented sockets (SOCK_DGRAM and SOCK_SEQPACKET). If greater than zero, this value is used as &quot;max_packet_size&quot;. Ignored for SOCK_STREAM. Default is 0.</dd>
</dl> <h3>zmq</h3>
<p>ZeroMQ asynchronous messaging using the libzmq library.</p>
<p>This library supports unicast streaming to multiple clients without relying on an external server.</p>
<p>The required syntax for streaming or connecting to a stream is:</p>

<pre>        zmq:tcp://ip-address:port
</pre>
<p>Example: Create a localhost stream on port 5555:</p>

<pre>        ffmpeg -re -i input -f mpegts zmq:tcp://127.0.0.1:5555
</pre>
<p>Multiple clients may connect to the stream using:</p>

<pre>        ffplay zmq:tcp://127.0.0.1:5555
</pre>
<p>Streaming to multiple clients is implemented using a ZeroMQ Pub-Sub pattern. The server side binds to a port and publishes data. Clients connect to the server (via IP address/port) and subscribe to the stream. The order in which the server and client start generally does not matter.</p>
<p>ffmpeg must be compiled with the --enable-libzmq option to support this protocol.</p>
<p>Options can be set on the <b>ffmpeg</b>/<b>ffplay</b> command line. The following options are supported:</p>
<dl> 
<dt><b>pkt_size</b></dt> 
<dd>Forces the maximum packet size for sending/receiving data. The default value is 131,072 bytes. On the server side, this sets the maximum size of sent packets via ZeroMQ. On the clients, it sets an internal buffer size for receiving packets. Note that pkt_size on the clients should be equal to or greater than pkt_size on the server. Otherwise the received message may be truncated causing decoding errors.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libavformat/">libavformat</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
