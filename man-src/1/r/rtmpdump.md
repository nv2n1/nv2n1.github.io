---

title: "rtmpdump(1)"
name: "rtmpdump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtmpdump/"
description: "rtmpdump – RTMP streaming media client"
---

<p>rtmpdump – RTMP streaming media client</p> <h2>SYNOPSIS</h2>
<pre><code>rtmpdump -r url [-n hostname] [-c port] [-l protocol] [-S host:port] [-a app] [-t tcUrl] [-p pageUrl] [-s swfUrl] [-f flashVer] [-u auth] [-C conndata] [-y playpath] [-Y] [-v] [-d subscription] [-e] [-k skip] [-A start] [-B stop] [-b buffer] [-m timeout] [-T key] [-j JSON] [-w swfHash] [-x swfSize] [-W swfUrl] [-X swfAge] [-o output] [-#] [-q] [-V] [-z]
rtmpdump -h</code></pre><h2>DESCRIPTION</h2>
<p><b>rtmpdump</b> is a tool for dumping media content streamed over RTMP.</p>
<p><b>rtmpdump</b> makes a connection to the specified RTMP server and plays the media specified by the given <i>url</i>. The url should be of the form</p>
<pre>  rtmp[t][e]://hostname[:port][/app[/playpath]]</pre>
<p>Plain rtmp, as well as tunneled and encrypted sessions are supported.</p> <h2>OPTIONS</h2> <h3>Network Parameters</h3>
<p>These options define how to connect to the media server.</p>
<dl> 
<dt><b>--rtmp		-r</b> <i>url</i></dt> 
<dd>URL of the server and media content.</dd> 
<dt><b>--host		-n</b> <i>hostname</i></dt> 
<dd>Overrides the hostname in the RTMP URL.</dd> 
<dt><b>--port		-c</b> <i>port</i></dt> 
<dd>Overrides the port number in the RTMP URL.</dd> 
<dt><b>--protocol	-l</b> <i>number</i></dt> 
<dd>Overrides the protocol in the RTMP URL. <pre>  0 = rtmp
  1 = rtmpt
  2 = rtmpe
  3 = rtmpte
  4 = rtmps
  5 = rtmpts</pre> </dd> 
<dt><b>--socks		-S</b> <i>host:port</i></dt> 
<dd>Use the specified SOCKS4 proxy.</dd>
</dl> <h3>Connection Parameters</h3>
<p>These options define the content of the RTMP Connect request packet. If correct values are not provided, the media server will reject the connection attempt.</p>
<dl> 
<dt><b>--app		-a</b> <i>app</i></dt> 
<dd>Name of application to connect to on the RTMP server. Overrides the app in the RTMP URL. Sometimes the rtmpdump URL parser cannot determine the app name automatically, so it must be given explicitly using this option.</dd> 
<dt><b>--tcUrl		-t</b> <i>url</i></dt> 
<dd>URL of the target stream. Defaults to rtmp[e]://host[:port]/app/playpath.</dd> 
<dt><b>--pageUrl		-p</b> <i>url</i></dt> 
<dd>URL of the web page in which the media was embedded. By default no value will be sent.</dd> 
<dt><b>--swfUrl		-s</b> <i>url</i></dt> 
<dd>URL of the SWF player for the media. By default no value will be sent.</dd> 
<dt><b>--flashVer	-f</b> <i>version</i></dt> 
<dd>Version of the Flash plugin used to run the SWF player. The default is &quot;LNX 10,0,32,18&quot;.</dd> 
<dt><b>--auth		-u</b> <i>string</i></dt> 
<dd>An authentication string to be appended to the Connect message. Using this option will append a Boolean TRUE and then the specified string. This option is only used by some particular servers and is deprecated. The more general <b>--conn</b> option should be used instead.</dd> 
<dt><b>--conn		-C</b> <i>type:data</i></dt> 
<dd>Append arbitrary AMF data to the Connect message. The type must be B for Boolean, N for number, S for string, O for object, or Z for null. For Booleans the data must be either 0 or 1 for FALSE or TRUE, respectively. Likewise for Objects the data must be 0 or 1 to end or begin an object, respectively. Data items in subobjects may be named, by prefixing the type with 'N' and specifying the name before the value, e.g. NB:myFlag:1. This option may be used multiple times to construct arbitrary AMF sequences. E.g. <pre>  -C B:1 -C S:authMe -C O:1 -C NN:code:1.23 -C NS:flag:ok -C O:0</pre> </dd>
</dl> <h3>Session Parameters</h3>
<p>These options take effect after the Connect request has succeeded.</p>
<dl> 
<dt><b>--playpath	-y</b> <i>path</i></dt> 
<dd>Overrides the playpath parsed from the RTMP URL. Sometimes the rtmpdump URL parser cannot determine the correct playpath automatically, so it must be given explicitly using this option.</dd> 
<dt><b>--playlist		-Y</b></dt> 
<dd>Issue a set_playlist command before sending the play command. The playlist will just contain the current playpath.</dd> 
<dt><b>--live		-v</b></dt> 
<dd>Specify that the media is a live stream. No resuming or seeking in live streams is possible.</dd> 
<dt><b>--subscribe	-d</b> <i>stream</i></dt> 
<dd>Name of live stream to subscribe to. Defaults to <i>playpath</i>.</dd> 
<dt><b>--realtime	-R</b></dt> 
<dd>Download approximately in realtime, without attempting to speed up via Pause/Unpause commands (&quot;the BUFX hack&quot;). Useful for servers that jump backwards in time at the Unpause command. Resuming and seeking in realtime streams is still possible.</dd> 
<dt><b>--resume		-e</b></dt> 
<dd>Resume an incomplete RTMP download.</dd> 
<dt><b>--skip		-k</b> <i>num</i></dt> 
<dd>Skip <i>num</i> keyframes when looking for the last keyframe from which to resume. This may be useful if a regular attempt to resume fails. The default is 0.</dd> 
<dt><b>--start		-A</b> <i>num</i></dt> 
<dd>Start at <i>num</i> seconds into the stream. Not valid for live streams.</dd> 
<dt><b>--stop		-B</b> <i>num</i></dt> 
<dd>Stop at <i>num</i> seconds into the stream.</dd> 
<dt><b>--buffer		-b</b> <i>num</i></dt> 
<dd>Set buffer time to <i>num</i> milliseconds. The default is 36000000.</dd> 
<dt><b>--timeout		-m</b> <i>num</i></dt> 
<dd>Timeout the session after <i>num</i> seconds without receiving any data from the server. The default is 120.</dd>
</dl> <h3>Security Parameters</h3>
<p>These options handle additional authentication requests from the server.</p>
<dl> 
<dt><b>--token		-T</b> <i>key</i></dt> 
<dd>Key for SecureToken response, used if the server requires SecureToken authentication.</dd> 
<dt><b>--jtv		-j</b> <i>JSON</i></dt> 
<dd>JSON token used by legacy Justin.tv servers. Invokes NetStream.Authenticate.UsherToken</dd> 
<dt><b>--swfhash		-w</b> <i>hexstring</i></dt> 
<dd>SHA256 hash of the decompressed SWF file. This option may be needed if the server uses SWF Verification, but see the <b>--swfVfy</b> option below. The hash is 32 bytes, and must be given in hexadecimal. The <b>--swfsize</b> option must always be used with this option.</dd> 
<dt><b>--swfsize		-x</b> <i>num</i></dt> 
<dd>Size of the decompressed SWF file. This option may be needed if the server uses SWF Verification, but see the <b>--swfVfy</b> option below. The <b>--swfhash</b> option must always be used with this option.</dd> 
<dt><b>--swfVfy		-W</b> <i>url</i></dt> 
<dd>URL of the SWF player for this media. This option replaces all three of the <b>--swfUrl</b>, <b>--swfhash</b>, and <b>--swfsize</b> options. When this option is used, the SWF player is retrieved from the specified URL and the hash and size are computed automatically. Also the information is cached in a <i>.swfinfo</i> file in the user's home directory, so that it doesn't need to be retrieved and recalculated every time rtmpdump is run. The .swfinfo file records the URL, the time it was fetched, the modification timestamp of the SWF file, its size, and its hash. By default, the cached info will be used for 30 days before re-checking.</dd> 
<dt><b>--swfAge		-X</b> <i>days</i></dt> 
<dd>Specify how many days to use the cached SWF info before re-checking. Use 0 to always check the SWF URL. Note that if the check shows that the SWF file has the same modification timestamp as before, it will not be retrieved again.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>--flv		-o</b> <i>output</i></dt> 
<dd>Specify the output file name. If the name is - or is omitted, the stream is written to stdout.</dd> 
<dt><b>--hashes		-#</b></dt> 
<dd>Display streaming progress with a hash mark for each 1% of progress, instead of a byte counter.</dd> 
<dt><b>--quiet		-q</b></dt> 
<dd>Suppress all command output.</dd> 
<dt><b>--verbose		-V</b></dt> 
<dd>Verbose command output.</dd> 
<dt><b>--debug		-z</b></dt> 
<dd>Debug level output. Extremely verbose, including hex dumps of all packet data.</dd> 
<dt><b>--help		-h</b></dt> 
<dd>Print a summary of command options.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Unrecoverable error.</dd> 
<dt><b>2</b></dt> 
<dd>Incomplete transfer, resuming may get further.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The value of $<b>HOME</b> is used as the location for the <i>.swfinfo</i> file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.swfinfo</i></dt> 
<dd>Cache of SWF Verification information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rtmpgw/">rtmpgw</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Andrej Stepanchuk, Howard Chu, The Flvstreamer Team <br/> &lt;http://rtmpdump.mplayerhq.hu&gt;</p>
