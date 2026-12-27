---
title: "librtmp(3)"
name: "librtmp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-librtmp/"
description: "librtmp – RTMPDump Real-Time Messaging Protocol API"
---

<p>librtmp – RTMPDump Real-Time Messaging Protocol API</p> <h2>LIBRARY</h2>
<p>RTMPDump RTMP (librtmp, -lrtmp)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librtmp/rtmp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Real-Time Messaging Protocol (RTMP) is used for streaming multimedia content across a TCP/IP network. This API provides most client functions and a few server functions needed to support RTMP, RTMP tunneled in HTTP (RTMPT), encrypted RTMP (RTMPE), RTMP over SSL/TLS (RTMPS) and tunneled variants of these encrypted types (RTMPTE, RTMPTS). The basic RTMP specification has been published by Adobe but this API was reverse-engineered without use of the Adobe specification. As such, it may deviate from any published specifications but it usually duplicates the actual behavior of the original Adobe clients.</p>
<p>The RTMPDump software package includes a basic client utility program in <b><a href="/docs/linux/man/1-rtmpdump/">rtmpdump</a></b>(1), some sample servers, and a library used to provide programmatic access to the RTMP protocol. This man page gives an overview of the RTMP library routines. These routines are found in the -lrtmp library. Many other routines are also available, but they are not documented yet.</p>
<p>The basic interaction is as follows. A session handle is created using <b>RTMP_Alloc</b>() and initialized using <b>RTMP_Init</b>(). All session parameters are provided using <b>RTMP_SetupURL</b>(). The network connection is established using <b>RTMP_Connect</b>(), and then the RTMP session is established using <b>RTMP_ConnectStream</b>(). The stream is read using <b>RTMP_Read</b>(). A client can publish a stream by calling <b>RTMP_EnableWrite</b>() before the <b>RTMP_Connect</b>() call, and then using <b>RTMP_Write</b>() after the session is established. While a stream is playing it may be paused and unpaused using <b>RTMP_Pause</b>(). The stream playback position can be moved using <b>RTMP_Seek</b>(). When <b>RTMP_Read</b>() returns 0 bytes, the stream is complete and may be closed using <b>RTMP_Close</b>(). The session handle is freed using <b>RTMP_Free</b>().</p>
<p>All data is transferred using FLV format. The basic session requires an RTMP URL. The RTMP URL format is of the form</p>
<pre>  rtmp[t][e|s]://hostname[:port][/app[/playpath]]</pre>
<p>Plain rtmp, as well as tunneled and encrypted sessions are supported.</p>
<p>Additional options may be specified by appending space-separated key=value pairs to the URL. Special characters in values may need to be escaped to prevent misinterpretation by the option parser. The escape encoding uses a backslash followed by two hexadecimal digits representing the ASCII value of the character. E.g., spaces must be escaped as <b>\20</b> and backslashes must be escaped as <b>\5c</b>.</p> <h2>OPTIONS</h2> <h3>Network Parameters</h3>
<p>These options define how to connect to the media server.</p>
<dl> 
<dt><b>socks=</b><i>host:port</i></dt> 
<dd>Use the specified SOCKS4 proxy.</dd>
</dl> <h3>Connection Parameters</h3>
<p>These options define the content of the RTMP Connect request packet. If correct values are not provided, the media server will reject the connection attempt.</p>
<dl> 
<dt><b>app=</b><i>name</i></dt> 
<dd>Name of application to connect to on the RTMP server. Overrides the app in the RTMP URL. Sometimes the librtmp URL parser cannot determine the app name automatically, so it must be given explicitly using this option.</dd> 
<dt><b>tcUrl=</b><i>url</i></dt> 
<dd>URL of the target stream. Defaults to rtmp[t][e|s]://host[:port]/app.</dd> 
<dt><b>pageUrl=</b><i>url</i></dt> 
<dd>URL of the web page in which the media was embedded. By default no value will be sent.</dd> 
<dt><b>swfUrl=</b><i>url</i></dt> 
<dd>URL of the SWF player for the media. By default no value will be sent.</dd> 
<dt><b>flashVer=</b><i>version</i></dt> 
<dd>Version of the Flash plugin used to run the SWF player. The default is &quot;LNX 10,0,32,18&quot;.</dd> 
<dt><b>conn=</b><i>type:data</i></dt> 
<dd>Append arbitrary AMF data to the Connect message. The type must be B for Boolean, N for number, S for string, O for object, or Z for null. For Booleans the data must be either 0 or 1 for FALSE or TRUE, respectively. Likewise for Objects the data must be 0 or 1 to end or begin an object, respectively. Data items in subobjects may be named, by prefixing the type with 'N' and specifying the name before the value, e.g. NB:myFlag:1. This option may be used multiple times to construct arbitrary AMF sequences. E.g. <pre>  conn=B:1 conn=S:authMe conn=O:1 conn=NN:code:1.23 conn=NS:flag:ok conn=O:0</pre> </dd>
</dl> <h3>Session Parameters</h3>
<p>These options take effect after the Connect request has succeeded.</p>
<dl> 
<dt><b>playpath=</b><i>path</i></dt> 
<dd>Overrides the playpath parsed from the RTMP URL. Sometimes the rtmpdump URL parser cannot determine the correct playpath automatically, so it must be given explicitly using this option.</dd> 
<dt><b>playlist=</b><i>0|1</i></dt> 
<dd>If the value is 1 or TRUE, issue a set_playlist command before sending the play command. The playlist will just contain the current playpath. If the value is 0 or FALSE, the set_playlist command will not be sent. The default is FALSE.</dd> 
<dt><b>live=</b><i>0|1</i></dt> 
<dd>Specify that the media is a live stream. No resuming or seeking in live streams is possible.</dd> 
<dt><b>subscribe=</b><i>path</i></dt> 
<dd>Name of live stream to subscribe to. Defaults to <i>playpath</i>.</dd> 
<dt><b>start=</b><i>num</i></dt> 
<dd>Start at <i>num</i> seconds into the stream. Not valid for live streams.</dd> 
<dt><b>stop=</b><i>num</i></dt> 
<dd>Stop at <i>num</i> seconds into the stream.</dd> 
<dt><b>buffer=</b><i>num</i></dt> 
<dd>Set buffer time to <i>num</i> milliseconds. The default is 30000.</dd> 
<dt><b>timeout=</b><i>num</i></dt> 
<dd>Timeout the session after <i>num</i> seconds without receiving any data from the server. The default is 120.</dd>
</dl> <h3>Security Parameters</h3>
<p>These options handle additional authentication requests from the server.</p>
<dl> 
<dt><b>token=</b><i>key</i></dt> 
<dd>Key for SecureToken response, used if the server requires SecureToken authentication.</dd> 
<dt><b>jtv=</b><i>JSON</i></dt> 
<dd>JSON token used by legacy Justin.tv servers. Invokes NetStream.Authenticate.UsherToken</dd> 
<dt><b>swfVfy=</b><i>0|1</i></dt> 
<dd>If the value is 1 or TRUE, the SWF player is retrieved from the specified <i>swfUrl</i> for performing SWF Verification. The SWF hash and size (used in the verification step) are computed automatically. Also the SWF information is cached in a <i>.swfinfo</i> file in the user's home directory, so that it doesn't need to be retrieved and recalculated every time. The .swfinfo file records the SWF URL, the time it was fetched, the modification timestamp of the SWF file, its size, and its hash. By default, the cached info will be used for 30 days before re-checking.</dd> 
<dt><b>swfAge=</b><i>days</i></dt> 
<dd>Specify how many days to use the cached SWF info before re-checking. Use 0 to always check the SWF URL. Note that if the check shows that the SWF file has the same modification timestamp as before, it will not be retrieved again.</dd>
</dl> <h2>EXAMPLES</h2>
<p>An example character string suitable for use with <b>RTMP_SetupURL</b>():</p>
<pre>  &quot;rtmp://flashserver:1935/ondemand/thefile swfUrl=http://flashserver/player.swf swfVfy=1&quot;</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The value of $<b>HOME</b> is used as the location for the <i>.swfinfo</i> file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.swfinfo</i></dt> 
<dd>Cache of SWF Verification information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rtmpdump/">rtmpdump</a></b>(1), <b><a href="/docs/linux/man/8-rtmpgw/">rtmpgw</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Andrej Stepanchuk, Howard Chu, The Flvstreamer Team <br/> &lt;http://rtmpdump.mplayerhq.hu&gt;</p>
