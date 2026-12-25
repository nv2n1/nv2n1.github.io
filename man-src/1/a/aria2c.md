---

title: "aria2c(1)"
name: "aria2c"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aria2c/"
description: "aria2c – The ultra fast download utility"
---

<p>aria2c – The ultra fast download utility</p> <h2>SYNOPSIS</h2>
<pre><code>aria2c [&lt;OPTIONS&gt;]
    [&lt;URI&gt;|&lt;MAGNET&gt;|&lt;TORRENT_FILE&gt;|&lt;METALINK_FILE&gt;]
  ...</code></pre><h2>DESCRIPTION</h2>
<p>aria2 is a utility for downloading files. The supported protocols are HTTP(S), FTP, SFTP, BitTorrent, and Metalink. aria2 can download a file from multiple sources/protocols and tries to utilize your maximum download bandwidth. It supports downloading a file from HTTP(S)/FTP /SFTP and BitTorrent at the same time, while the data downloaded from HTTP(S)/FTP/SFTP is uploaded to the BitTorrent swarm. Using Metalink chunk checksums, aria2 automatically validates chunks of data while downloading a file.</p> <h2>OPTIONS</h2>
<p><b>Note:</b></p> <p>Most FTP related options are applicable to SFTP as well. Some options are not effective against SFTP (e.g., <b>--ftp-pasv</b>)</p><h3>Basic Options</h3> <dl> 
<dt><b>-d, --dir=&lt;DIR&gt;</b></dt> 
<dd>The directory to store the downloaded file.</dd>
</dl><dl> 
<dt><b>-i, --input-file=&lt;FILE&gt;</b></dt> 
<dd>Downloads the URIs listed in <b>FILE</b>. You can specify multiple sources for a single entity by putting multiple URIs on a single line separated by the <b>TAB</b> character. Additionally, options can be specified after each URI line. Option lines must start with one or more white space characters (<b>SPACE</b> or <b>TAB</b>) and must only contain one option per line. Input files can use gzip compression. When <b>FILE</b> is specified as <b>-</b>, aria2 will read the input from <b>stdin</b>. See the Input File subsection for details. See also the <b>--deferred-input</b> option. See also the <b>--save-session</b> option.</dd>
</dl><dl> 
<dt><b>-l, --log=&lt;LOG&gt;</b></dt> 
<dd>The file name of the log file. If <b>-</b> is specified, log is written to <b>stdout</b>. If empty string(&quot;&quot;) is specified, or this option is omitted, no log is written to disk at all.</dd>
</dl><dl> 
<dt><b>-j, --max-concurrent-downloads=&lt;N&gt;</b></dt> 
<dd>Set the maximum number of parallel downloads for every queue item. See also the <b>--split</b> option. Default: <b>5</b> <p><b>Note:</b></p> </dd>
</dl> <p><b>--max-concurrent-downloads</b> limits the number of items which are downloaded concurrently. <b>--split</b> and <b>--min-split-size</b> affect the number of connections inside each item. Imagine that you have an input file (see <b>--input-file</b> option) like this:</p> 
<pre>http://example.com/foo
http://example.com/bar
</pre>
<p>Here is 2 download items. aria2 can download these items concurrently if the value more than or equal 2 is given to <b>--max-concurrent-downloads</b>. In each download item, you can configure the number of connections using <b>--split</b> and/or <b>--min-split-size</b>, etc.</p>
<dl> 
<dt><b>-V, --check-integrity [true|false]</b></dt> 
<dd>Check file integrity by validating piece hashes or a hash of entire file. This option has effect only in BitTorrent, Metalink downloads with checksums or HTTP(S)/FTP downloads with <b>--checksum</b> option. If piece hashes are provided, this option can detect damaged portions of a file and re-download them. If a hash of entire file is provided, hash check is only done when file has been already download. This is determined by file length. If hash check fails, file is re-downloaded from scratch. If both piece hashes and a hash of entire file are provided, only piece hashes are used. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>-c, --continue [true|false]</b></dt> 
<dd>Continue downloading a partially downloaded file. Use this option to resume a download started by a web browser or another program which downloads files sequentially from the beginning. Currently this option is only applicable to HTTP(S)/FTP downloads.</dd>
</dl><dl> 
<dt><b>-h, --help[=&lt;TAG&gt;|&lt;KEYWORD&gt;]</b></dt> 
<dd>The help messages are classified with tags. A tag starts with <b>#</b>. For example, type <b>--help=#http</b> to get the usage for the options tagged with <b>#http</b>. If non-tag word is given, print the usage for the options whose name includes that word. Available Values: <b>#basic</b>, <b>#advanced</b>, <b>#http</b>, <b>#https</b>, <b>#ftp</b>, <b>#metalink</b>, <b>#bittorrent</b>, <b>#cookie</b>, <b>#hook</b>, <b>#file</b>, <b>#rpc</b>, <b>#checksum</b>, <b>#experimental</b>, <b>#deprecated</b>, <b>#help</b>, <b>#all</b> Default: <b>#basic</b></dd>
</dl><h3>HTTP/FTP/SFTP Options</h3> <dl> 
<dt><b>--all-proxy=&lt;PROXY&gt;</b></dt> 
<dd>Use a proxy server for all protocols. To override a previously defined proxy, use &quot;&quot;. You also can override this setting and specify a proxy server for a particular protocol using <b>--http-proxy</b>, <b>--https-proxy</b> and <b>--ftp-proxy</b> options. This affects all downloads. The format of PROXY is <b>[http://][USER:PASSWORD@]HOST[:PORT]</b>. See also ENVIRONMENT section. <p><b>Note:</b></p> </dd>
</dl> <p>If user and password are embedded in proxy URI and they are also specified by <i>--{http,https,ftp,all}-proxy-{user,passwd}</i> options, those specified later override prior options. For example, if you specified <b>http-proxy-user=myname</b>, <b>http-proxy-passwd=mypass</b> in aria2.conf and you specified <b>--http-proxy=&quot;http://proxy&quot;</b> on the command-line, then you'd get HTTP proxy <b>http://proxy</b> with user <b>myname</b> and password <b>mypass</b>.</p><p>Another example: if you specified on the command-line <b>--http-proxy=&quot;http://user:pass@proxy&quot; --http-proxy-user=&quot;myname&quot;</b> <b>--http-proxy-passwd=&quot;mypass&quot;</b>, then you'd get HTTP proxy <b>http://proxy</b> with user <b>myname</b> and password <b>mypass</b>.</p>
<p>One more example: if you specified in command-line <b>--http-proxy-user=&quot;myname&quot;</b> <b>--http-proxy-passwd=&quot;mypass&quot; --http-proxy=&quot;http://user:pass@proxy&quot;</b>, then you'd get HTTP proxy <b>http://proxy</b> with user <b>user</b> and password <b>pass</b>.</p>
<dl> 
<dt><b>--all-proxy-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set password for <b>--all-proxy</b> option.</dd>
</dl><dl> 
<dt><b>--all-proxy-user=&lt;USER&gt;</b></dt> 
<dd>Set user for <b>--all-proxy</b> option.</dd>
</dl><dl> 
<dt><b>--checksum=&lt;TYPE&gt;=&lt;DIGEST&gt;</b></dt> 
<dd>Set checksum. TYPE is hash type. The supported hash type is listed in <b>Hash Algorithms</b> in <b>aria2c -v</b>. DIGEST is hex digest. For example, setting sha-1 digest looks like this: <b>sha-1=0192ba11326fe2298c8cb4de616f4d4140213838</b> This option applies only to HTTP(S)/FTP downloads.</dd>
</dl><dl> 
<dt><b>--connect-timeout=&lt;SEC&gt;</b></dt> 
<dd>Set the connect timeout in seconds to establish connection to HTTP/FTP/proxy server. After the connection is established, this option makes no effect and <b>--timeout</b> option is used instead. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>--dry-run [true|false]</b></dt> 
<dd>If <b>true</b> is given, aria2 just checks whether the remote file is available and doesn't download data. This option has effect on HTTP/FTP download. BitTorrent downloads are canceled if <b>true</b> is specified. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--lowest-speed-limit=&lt;SPEED&gt;</b></dt> 
<dd>Close connection if download speed is lower than or equal to this value(bytes per sec). <b>0</b> means aria2 does not have a lowest speed limit. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). This option does not affect BitTorrent downloads. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>-x, --max-connection-per-server=&lt;NUM&gt;</b></dt> 
<dd>The maximum number of connections to one server for each download. Default: <b>1</b></dd>
</dl><dl> 
<dt><b>--max-file-not-found=&lt;NUM&gt;</b></dt> 
<dd>If aria2 receives &quot;file not found&quot; status from the remote HTTP/FTP servers NUM times without getting a single byte, then force the download to fail. Specify <b>0</b> to disable this option. This options is effective only when using HTTP/FTP servers. The number of retry attempt is counted toward <b>--max-tries</b>, so it should be configured too. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>-m, --max-tries=&lt;N&gt;</b></dt> 
<dd>Set number of tries. <b>0</b> means unlimited. See also <b>--retry-wait</b>. Default: <b>5</b></dd>
</dl><dl> 
<dt><b>-k, --min-split-size=&lt;SIZE&gt;</b></dt> 
<dd>aria2 does not split less than 2*SIZE byte range. For example, let's consider downloading 20MiB file. If SIZE is 10M, aria2 can split file into 2 range [0-10MiB) and [10MiB-20MiB) and download it using 2 sources(if <b>--split</b> &gt;= 2, of course). If SIZE is 15M, since 2*15M &gt; 20MiB, aria2 does not split file and download it using 1 source. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). Possible Values: <b>1M</b> -<b>1024M</b> Default: <b>20M</b></dd>
</dl><dl> 
<dt><b>--netrc-path=&lt;FILE&gt;</b></dt> 
<dd>Specify the path to the netrc file. Default: <b>$(HOME)/.netrc</b> <p><b>Note:</b></p> </dd>
</dl> <p>Permission of the .netrc file must be 600. Otherwise, the file will be ignored.</p><dl> 
<dt><b>-n, --no-netrc [true|false]</b></dt> 
<dd>Disables netrc support. netrc support is enabled by default. <p><b>Note:</b></p> </dd>
</dl> <p>netrc file is only read at the startup if <b>--no-netrc</b> is <b>false</b>. So if <b>--no-netrc</b> is <b>true</b> at the startup, no netrc is available throughout the session. You cannot get netrc enabled even if you send <b>--no-netrc=false</b> using <b>aria2.changeGlobalOption()</b>.</p><dl> 
<dt><b>--no-proxy=&lt;DOMAINS&gt;</b></dt> 
<dd>Specify a comma separated list of host names, domains and network addresses with or without a subnet mask where no proxy should be used. <p><b>Note:</b></p> </dd>
</dl> <p>For network addresses with a subnet mask, both IPv4 and IPv6 addresses work. The current implementation does not resolve the host name in an URI to compare network addresses specified in <b>--no-proxy</b>. So it is only effective if URI has numeric IP addresses.</p><dl> 
<dt><b>-o, --out=&lt;FILE&gt;</b></dt> 
<dd>The file name of the downloaded file. It is always relative to the directory given in <b>--dir</b> option. When the <b>--force-sequential</b> option is used, this option is ignored. <p><b>Note:</b></p> </dd>
</dl> <p>You cannot specify a file name for Metalink or BitTorrent downloads. The file name specified here is only used when the URIs fed to aria2 are given on the command line directly, but not when using <b>--input-file</b>, <b>--force-sequential</b> option.</p><p>Example:</p> 
<pre>$ aria2c -o myfile.zip &quot;http://mirror1/file.zip&quot; &quot;http://mirror2/file.zip&quot;
</pre>
<dl> 
<dt><b>--proxy-method=&lt;METHOD&gt;</b></dt> 
<dd>Set the method to use in proxy request. METHOD is either <b>get</b> or <b>tunnel</b>. HTTPS downloads always use <b>tunnel</b> regardless of this option. Default: <b>get</b></dd>
</dl><dl> 
<dt><b>-R, --remote-time [true|false]</b></dt> 
<dd>Retrieve timestamp of the remote file from the remote HTTP/FTP server and if it is available, apply it to the local file. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--reuse-uri [true|false]</b></dt> 
<dd>Reuse already used URIs if no unused URIs are left. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--retry-wait=&lt;SEC&gt;</b></dt> 
<dd>Set the seconds to wait between retries. When <b>SEC &gt; 0</b>, aria2 will retry downloads when the HTTP server returns a 503 response. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--server-stat-of=&lt;FILE&gt;</b></dt> 
<dd>Specify the file name to which performance profile of the servers is saved. You can load saved data using <b>--server-stat-if</b> option. See Server Performance Profile subsection below for file format.</dd>
</dl><dl> 
<dt><b>--server-stat-if=&lt;FILE&gt;</b></dt> 
<dd>Specify the file name to load performance profile of the servers. The loaded data will be used in some URI selector such as <b>feedback</b>. See also <b>--uri-selector</b> option. See Server Performance Profile subsection below for file format.</dd>
</dl><dl> 
<dt><b>--server-stat-timeout=&lt;SEC&gt;</b></dt> 
<dd>Specifies timeout in seconds to invalidate performance profile of the servers since the last contact to them. Default: <b>86400</b> (24hours)</dd>
</dl><dl> 
<dt><b>-s, --split=&lt;N&gt;</b></dt> 
<dd>Download a file using N connections. If more than N URIs are given, first N URIs are used and remaining URIs are used for backup. If less than N URIs are given, those URIs are used more than once so that N connections total are made simultaneously. The number of connections to the same host is restricted by the <b>--max-connection-per-server</b> option. See also the <b>--min-split-size</b> option. Default: <b>5</b> <p><b>Note:</b></p> </dd>
</dl> <p>Some Metalinks regulate the number of servers to connect. aria2 strictly respects them. This means that if Metalink defines the <b>maxconnections</b> attribute lower than N, then aria2 uses the value of this lower value instead of N.</p><dl> 
<dt><b>--stream-piece-selector=&lt;SELECTOR&gt;</b></dt> 
<dd>Specify piece selection algorithm used in HTTP/FTP download. A piece is a fixed length segment which is downloaded in parallel in a segmented download. Default: <b>default</b>.</dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Select a piece to reduce the number of connections established. This is reasonable default behavior because establishing a connection is an expensive operation.</dd> 
<dt><b>inorder</b></dt> 
<dd>Select a piece closest to the beginning of the file. This is useful for viewing movies while downloading. <b>--enable-http-pipelining</b> option may be useful to reduce re-connection overhead. Note that aria2 honors <b>--min-split-size</b> option, so it will be necessary to specify a reasonable value to <b>--min-split-size</b> option.</dd> 
<dt><b>random</b></dt> 
<dd>Select a piece randomly. Like <b>inorder</b>, <b>--min-split-size</b> option is honored.</dd> 
<dt><b>geom</b></dt> 
<dd>When starting to download a file, select a piece closest to the beginning of the file like <b>inorder</b>, but then exponentially increases space between pieces. This reduces the number of connections established, while at the same time downloads the beginning part of the file first. This is useful for viewing movies while downloading.</dd>
</dl>
<dl> 
<dt><b>-t, --timeout=&lt;SEC&gt;</b></dt> 
<dd>Set timeout in seconds. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>--uri-selector=&lt;SELECTOR&gt;</b></dt> 
<dd>Specify URI selection algorithm. The possible values are <b>inorder</b>, <b>feedback</b> and <b>adaptive</b>. If <b>inorder</b> is given, URI is tried in the order appeared in the URI list. If <b>feedback</b> is given, aria2 uses download speed observed in the previous downloads and choose fastest server in the URI list. This also effectively skips dead mirrors. The observed download speed is a part of performance profile of servers mentioned in <b>--server-stat-of</b> and <b>--server-stat-if</b> options. If <b>adaptive</b> is given, selects one of the best mirrors for the first and reserved connections. For supplementary ones, it returns mirrors which has not been tested yet, and if each of them has already been tested, returns mirrors which has to be tested again. Otherwise, it doesn't select anymore mirrors. Like <b>feedback</b>, it uses a performance profile of servers. Default: <b>feedback</b></dd>
</dl><h3>HTTP Specific Options</h3> <dl> 
<dt><b>--ca-certificate=&lt;FILE&gt;</b></dt> 
<dd>Use the certificate authorities in FILE to verify the peers. The certificate file must be in PEM format and can contain multiple CA certificates. Use <b>--check-certificate</b> option to enable verification. <p><b>Note:</b></p> </dd>
</dl> <p>If you build with OpenSSL or the recent version of GnuTLS which has <b>gnutls_certificate_set_x509_system_trust()</b> function and the library is properly configured to locate the system-wide CA certificates store, aria2 will automatically load those certificates at the startup.</p><p><b>Note:</b></p> <p><i>WinTLS</i> and <i>AppleTLS</i> do not support this option. Instead you will have to import the certificate into the OS trust store.</p><dl> 
<dt><b>--certificate=&lt;FILE&gt;</b></dt> 
<dd>Use the client certificate in FILE. The certificate must be either in PKCS12 (.p12, .pfx) or in PEM format. <p>PKCS12 files must contain the certificate, a key and optionally a chain of additional certificates. Only PKCS12 files with a blank import password can be opened!</p> <p>When using PEM, you have to specify the private key via <b>--private-key</b> as well.</p> <p><b>Note:</b></p> </dd>
</dl> <p><i>WinTLS</i> does not support PEM files at the moment. Users have to use PKCS12 files.</p><p><b>Note:</b></p> <p><i>AppleTLS</i> users should use the KeyChain Access utility to import the client certificate and get the SHA-1 fingerprint from the Information dialog corresponding to that certificate. To start aria2c use <i>--certificate=&lt;SHA-1&gt;</i>. Alternatively PKCS12 files are also supported. PEM files, however, are not supported.</p><dl> 
<dt><b>--check-certificate [true|false]</b></dt> 
<dd>Verify the peer using certificates specified in <b>--ca-certificate</b> option. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--http-accept-gzip [true|false]</b></dt> 
<dd>Send <b>Accept-Encoding: deflate, gzip</b> request header and inflate response if remote server responds with <b>Content-Encoding: gzip</b> or <b>Content-Encoding: deflate</b>. Default: <b>false</b> <p><b>Note:</b></p> </dd>
</dl> <p>Some server responds with <b>Content-Encoding: gzip</b> for files which itself is gzipped file. aria2 inflates them anyway because of the response header.</p><dl> 
<dt><b>--http-auth-challenge [true|false]</b></dt> 
<dd>Send HTTP authorization header only when it is requested by the server. If <b>false</b> is set, then authorization header is always sent to the server. There is an exception: if user name and password are embedded in URI, authorization header is always sent to the server regardless of this option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--http-no-cache [true|false]</b></dt> 
<dd>Send <b>Cache-Control: no-cache</b> and <b>Pragma: no-cache</b> header to avoid cached content. If <b>false</b> is given, these headers are not sent and you can add Cache-Control header with a directive you like using <b>--header</b> option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--http-user=&lt;USER&gt;</b></dt> 
<dd>Set HTTP user. This affects all URIs.</dd>
</dl><dl> 
<dt><b>--http-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set HTTP password. This affects all URIs.</dd>
</dl><dl> 
<dt><b>--http-proxy=&lt;PROXY&gt;</b></dt> 
<dd>Use a proxy server for HTTP. To override a previously defined proxy, use &quot;&quot;. See also the <b>--all-proxy</b> option. This affects all http downloads. The format of PROXY is <b>[http://][USER:PASSWORD@]HOST[:PORT]</b></dd>
</dl><dl> 
<dt><b>--http-proxy-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set password for <b>--http-proxy</b>.</dd>
</dl><dl> 
<dt><b>--http-proxy-user=&lt;USER&gt;</b></dt> 
<dd>Set user for <b>--http-proxy</b>.</dd>
</dl><dl> 
<dt><b>--https-proxy=&lt;PROXY&gt;</b></dt> 
<dd>Use a proxy server for HTTPS. To override a previously defined proxy, use &quot;&quot;. See also the <b>--all-proxy</b> option. This affects all https download. The format of PROXY is <b>[http://][USER:PASSWORD@]HOST[:PORT]</b></dd>
</dl><dl> 
<dt><b>--https-proxy-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set password for <b>--https-proxy</b>.</dd>
</dl><dl> 
<dt><b>--https-proxy-user=&lt;USER&gt;</b></dt> 
<dd>Set user for <b>--https-proxy</b>.</dd>
</dl><dl> 
<dt><b>--private-key=&lt;FILE&gt;</b></dt> 
<dd>Use the private key in FILE. The private key must be decrypted and in PEM format. An encrypted key may cause undefined behavior. See also <b>--certificate</b> option.</dd>
</dl><dl> 
<dt><b>--referer=&lt;REFERER&gt;</b></dt> 
<dd>Set an http referrer (Referer). This affects all http/https downloads. If <b>*</b> is given, the download URI is also used as the referrer. This may be useful when used together with the <b>--parameterized-uri</b> option.</dd>
</dl><dl> 
<dt><b>--enable-http-keep-alive [true|false]</b></dt> 
<dd>Enable HTTP/1.1 persistent connection. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--enable-http-pipelining [true|false]</b></dt> 
<dd>Enable HTTP/1.1 pipelining. Default: <b>false</b> <p><b>Note:</b></p> </dd>
</dl> <p>There is usually no performance gain from enabling this option.</p><dl> 
<dt><b>--header=&lt;HEADER&gt;</b></dt> 
<dd>Append HEADER to HTTP request header. You can use this option repeatedly to specify more than one header:</dd>
</dl> 
<pre>$ aria2c --header=&quot;X-A: b78&quot; --header=&quot;X-B: 9J1&quot; &quot;http://host/file&quot;
</pre>
<dl> 
<dt><b>--load-cookies=&lt;FILE&gt;</b></dt> 
<dd>Load Cookies from FILE using the Firefox3 format (SQLite3), Chromium/Google Chrome (SQLite3) and the Mozilla/Firefox(1.x/2.x)/Netscape format. <p><b>Note:</b></p> </dd>
</dl> <p>If aria2 is built without libsqlite3, then it doesn't support Firefox3 and Chromium/Google Chrome cookie format.</p><dl> 
<dt><b>--save-cookies=&lt;FILE&gt;</b></dt> 
<dd>Save Cookies to FILE in Mozilla/Firefox(1.x/2.x)/ Netscape format. If FILE already exists, it is overwritten. Session Cookies are also saved and their expiry values are treated as 0. Possible Values: <b>/path/to/file</b></dd>
</dl><dl> 
<dt><b>--use-head [true|false]</b></dt> 
<dd>Use HEAD method for the first request to the HTTP server. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--no-want-digest-header [true|false]</b></dt> 
<dd>Whether to disable Want-Digest header when doing requests. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>-U, --user-agent=&lt;USER_AGENT&gt;</b></dt> 
<dd>Set user agent for HTTP(S) downloads. Default: <b>aria2/$VERSION</b>, $VERSION is replaced by package version.</dd>
</dl><h3>FTP/SFTP Specific Options</h3> <dl> 
<dt><b>--ftp-user=&lt;USER&gt;</b></dt> 
<dd>Set FTP user. This affects all URIs. Default: <b>anonymous</b></dd>
</dl><dl> 
<dt><b>--ftp-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set FTP password. This affects all URIs. If user name is embedded but password is missing in URI, aria2 tries to resolve password using .netrc. If password is found in .netrc, then use it as password. If not, use the password specified in this option. Default: <b>ARIA2USER@</b></dd>
</dl><dl> 
<dt><b>-p, --ftp-pasv [true|false]</b></dt> 
<dd>Use the passive mode in FTP. If <b>false</b> is given, the active mode will be used. Default: <b>true</b> <p><b>Note:</b></p> </dd>
</dl> <p>This option is ignored for SFTP transfer.</p><dl> 
<dt><b>--ftp-proxy=&lt;PROXY&gt;</b></dt> 
<dd>Use a proxy server for FTP. To override a previously defined proxy, use &quot;&quot;. See also the <b>--all-proxy</b> option. This affects all ftp downloads. The format of PROXY is <b>[http://][USER:PASSWORD@]HOST[:PORT]</b></dd>
</dl><dl> 
<dt><b>--ftp-proxy-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set password for <b>--ftp-proxy</b> option.</dd>
</dl><dl> 
<dt><b>--ftp-proxy-user=&lt;USER&gt;</b></dt> 
<dd>Set user for <b>--ftp-proxy</b> option.</dd>
</dl><dl> 
<dt><b>--ftp-type=&lt;TYPE&gt;</b></dt> 
<dd>Set FTP transfer type. TYPE is either <b>binary</b> or <b>ascii</b>. Default: <b>binary</b> <p><b>Note:</b></p> </dd>
</dl> <p>This option is ignored for SFTP transfer.</p><dl> 
<dt><b>--ftp-reuse-connection [true|false]</b></dt> 
<dd>Reuse connection in FTP. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--ssh-host-key-md=&lt;TYPE&gt;=&lt;DIGEST&gt;</b></dt> 
<dd>Set checksum for SSH host public key. TYPE is hash type. The supported hash type is <b>sha-1</b> or <b>md5</b>. DIGEST is hex digest. For example: <b>sha-1=b030503d4de4539dc7885e6f0f5e256704edf4c3</b>. This option can be used to validate server's public key when SFTP is used. If this option is not set, which is default, no validation takes place.</dd>
</dl><h3>BitTorrent/Metalink Options</h3> <dl> 
<dt><b>--select-file=&lt;INDEX&gt;...</b></dt> 
<dd>Set file to download by specifying its index. You can find the file index using the <b>--show-files</b> option. Multiple indexes can be specified by using <b>,</b>, for example: <b>3,6</b>. You can also use <b>-</b> to specify a range: <b>1-5</b>. <b>,</b> and <b>-</b> can be used together: <b>1-5,8,9</b>. When used with the -M option, index may vary depending on the query (see <i>--metalink-*</i> options). <p><b>Note:</b></p> </dd>
</dl> <p>In multi file torrent, the adjacent files specified by this option may also be downloaded. This is by design, not a bug. A single piece may include several files or part of files, and aria2 writes the piece to the appropriate files.</p><dl> 
<dt><b>-S, --show-files [true|false]</b></dt> 
<dd>Print file listing of &quot;.torrent&quot;, &quot;.meta4&quot; and &quot;.metalink&quot; file and exit. In case of &quot;.torrent&quot; file, additional information (infohash, piece length, etc) is also printed.</dd>
</dl><h3>BitTorrent Specific Options</h3> <dl> 
<dt><b>--bt-detach-seed-only [true|false]</b></dt> 
<dd>Exclude seed only downloads when counting concurrent active downloads (See <b>-j</b> option). This means that if <b>-j3</b> is given and this option is turned on and 3 downloads are active and one of those enters seed mode, then it is excluded from active download count (thus it becomes 2), and the next download waiting in queue gets started. But be aware that seeding item is still recognized as active download in RPC method. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-enable-hook-after-hash-check [true|false]</b></dt> 
<dd>Allow hook command invocation after hash check (see <b>-V</b> option) in BitTorrent download. By default, when hash check succeeds, the command given by <b>--on-bt-download-complete</b> is executed. To disable this action, give <b>false</b> to this option. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--bt-enable-lpd [true|false]</b></dt> 
<dd>Enable Local Peer Discovery. If a private flag is set in a torrent, aria2 doesn't use this feature for that download even if <b>true</b> is given. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-exclude-tracker=&lt;URI&gt;[,...]</b></dt> 
<dd>Comma separated list of BitTorrent tracker's announce URI to remove. You can use special value <b>*</b> which matches all URIs, thus removes all announce URIs. When specifying <b>*</b> in shell command-line, don't forget to escape or quote it. See also <b>--bt-tracker</b> option.</dd>
</dl><dl> 
<dt><b>--bt-external-ip=&lt;IPADDRESS&gt;</b></dt> 
<dd>Specify the external IP address to use in BitTorrent download and DHT. It may be sent to BitTorrent tracker. For DHT, this option should be set to report that local node is downloading a particular torrent. This is critical to use DHT in a private network. Although this function is named <b>external</b>, it can accept any kind of IP addresses.</dd>
</dl><dl> 
<dt><b>--bt-force-encryption [true|false]</b></dt> 
<dd>Requires BitTorrent message payload encryption with arc4. This is a shorthand of <b>--bt-require-crypto</b> <b>--bt-min-crypto-level</b>=arc4. This option does not change the option value of those options. If <b>true</b> is given, deny legacy BitTorrent handshake and only use Obfuscation handshake and always encrypt message payload. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-hash-check-seed [true|false]</b></dt> 
<dd>If <b>true</b> is given, after hash check using <b>--check-integrity</b> option and file is complete, continue to seed file. If you want to check file and download it only when it is damaged or incomplete, set this option to <b>false</b>. This option has effect only on BitTorrent download. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--bt-load-saved-metadata [true|false]</b></dt> 
<dd>Before getting torrent metadata from DHT when downloading with magnet link, first try to read file saved by <b>--bt-save-metadata</b> option. If it is successful, then skip downloading metadata from DHT. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-lpd-interface=&lt;INTERFACE&gt;</b></dt> 
<dd>Use given interface for Local Peer Discovery. If this option is not specified, the default interface is chosen. You can specify interface name and IP address. Possible Values: interface, IP address</dd>
</dl><dl> 
<dt><b>--bt-max-open-files=&lt;NUM&gt;</b></dt> 
<dd>Specify maximum number of files to open in multi-file BitTorrent/Metalink download globally. Default: <b>100</b></dd>
</dl><dl> 
<dt><b>--bt-max-peers=&lt;NUM&gt;</b></dt> 
<dd>Specify the maximum number of peers per torrent. <b>0</b> means unlimited. See also <b>--bt-request-peer-speed-limit</b> option. Default: <b>55</b></dd>
</dl><dl> 
<dt><b>--bt-metadata-only [true|false]</b></dt> 
<dd>Download metadata only. The file(s) described in metadata will not be downloaded. This option has effect only when BitTorrent Magnet URI is used. See also <b>--bt-save-metadata</b> option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-min-crypto-level=plain|arc4</b></dt> 
<dd>Set minimum level of encryption method. If several encryption methods are provided by a peer, aria2 chooses the lowest one which satisfies the given level. Default: <b>plain</b></dd>
</dl><dl> 
<dt><b>--bt-prioritize-piece=head[=&lt;SIZE&gt;],tail[=&lt;SIZE&gt;]</b></dt> 
<dd>Try to download first and last pieces of each file first. This is useful for previewing files. The argument can contain 2 keywords: <b>head</b> and <b>tail</b>. To include both keywords, they must be separated by comma. These keywords can take one parameter, SIZE. For example, if <b>head=&lt;SIZE&gt;</b> is specified, pieces in the range of first SIZE bytes of each file get higher priority. <b>tail=&lt;SIZE&gt;</b> means the range of last SIZE bytes of each file. SIZE can include <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). If SIZE is omitted, SIZE=1M is used.</dd>
</dl><dl> 
<dt><b>--bt-remove-unselected-file [true|false]</b></dt> 
<dd>Removes the unselected files when download is completed in BitTorrent. To select files, use <b>--select-file</b> option. If it is not used, all files are assumed to be selected. Please use this option with care because it will actually remove files from your disk. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-require-crypto [true|false]</b></dt> 
<dd>If <b>true</b> is given, aria2 doesn't accept and establish connection with legacy BitTorrent handshake(\19BitTorrent protocol). Thus aria2 always uses Obfuscation handshake. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-request-peer-speed-limit=&lt;SPEED&gt;</b></dt> 
<dd>If the whole download speed of every torrent is lower than SPEED, aria2 temporarily increases the number of peers to try for more download speed. Configuring this option with your preferred download speed can increase your download speed in some cases. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). Default: <b>50K</b></dd>
</dl><dl> 
<dt><b>--bt-save-metadata [true|false]</b></dt> 
<dd>Save metadata as &quot;.torrent&quot; file. This option has effect only when BitTorrent Magnet URI is used. The file name is hex encoded info hash with suffix &quot;.torrent&quot;. The directory to be saved is the same directory where download file is saved. If the same file already exists, metadata is not saved. See also <b>--bt-metadata-only</b> option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-seed-unverified [true|false]</b></dt> 
<dd>Seed previously downloaded files without verifying piece hashes. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--bt-stop-timeout=&lt;SEC&gt;</b></dt> 
<dd>Stop BitTorrent download if download speed is 0 in consecutive SEC seconds. If <b>0</b> is given, this feature is disabled. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--bt-tracker=&lt;URI&gt;[,...]</b></dt> 
<dd>Comma separated list of additional BitTorrent tracker's announce URI. These URIs are not affected by <b>--bt-exclude-tracker</b> option because they are added after URIs in <b>--bt-exclude-tracker</b> option are removed.</dd>
</dl><dl> 
<dt><b>--bt-tracker-connect-timeout=&lt;SEC&gt;</b></dt> 
<dd>Set the connect timeout in seconds to establish connection to tracker. After the connection is established, this option makes no effect and <b>--bt-tracker-timeout</b> option is used instead. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>--bt-tracker-interval=&lt;SEC&gt;</b></dt> 
<dd>Set the interval in seconds between tracker requests. This completely overrides interval value and aria2 just uses this value and ignores the min interval and interval value in the response of tracker. If <b>0</b> is set, aria2 determines interval based on the response of tracker and the download progress. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--bt-tracker-timeout=&lt;SEC&gt;</b></dt> 
<dd>Set timeout in seconds. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>--dht-entry-point=&lt;HOST&gt;:&lt;PORT&gt;</b></dt> 
<dd>Set host and port as an entry point to IPv4 DHT network.</dd>
</dl><dl> 
<dt><b>--dht-entry-point6=&lt;HOST&gt;:&lt;PORT&gt;</b></dt> 
<dd>Set host and port as an entry point to IPv6 DHT network.</dd>
</dl><dl> 
<dt><b>--dht-file-path=&lt;PATH&gt;</b></dt> 
<dd>Change the IPv4 DHT routing table file to PATH. Default: <b>$HOME/.aria2/dht.dat</b> if present, otherwise <b>$XDG_CACHE_HOME/aria2/dht.dat</b>.</dd>
</dl><dl> 
<dt><b>--dht-file-path6=&lt;PATH&gt;</b></dt> 
<dd>Change the IPv6 DHT routing table file to PATH. Default: <b>$HOME/.aria2/dht6.dat</b> if present, otherwise <b>$XDG_CACHE_HOME/aria2/dht6.dat</b>.</dd>
</dl><dl> 
<dt><b>--dht-listen-addr6=&lt;ADDR&gt;</b></dt> 
<dd>Specify address to bind socket for IPv6 DHT. It should be a global unicast IPv6 address of the host.</dd>
</dl><dl> 
<dt><b>--dht-listen-port=&lt;PORT&gt;...</b></dt> 
<dd>Set UDP listening port used by DHT(IPv4, IPv6) and UDP tracker. Multiple ports can be specified by using <b>,</b>, for example: <b>6881,6885</b>. You can also use <b>-</b> to specify a range: <b>6881-6999</b>. <b>,</b> and <b>-</b> can be used together. Default: <b>6881-6999</b> <p><b>Note:</b></p> </dd>
</dl> <p>Make sure that the specified ports are open for incoming UDP traffic.</p><dl> 
<dt><b>--dht-message-timeout=&lt;SEC&gt;</b></dt> 
<dd>Set timeout in seconds. Default: <b>10</b></dd>
</dl><dl> 
<dt><b>--enable-dht [true|false]</b></dt> 
<dd>Enable IPv4 DHT functionality. It also enables UDP tracker support. If a private flag is set in a torrent, aria2 doesn't use DHT for that download even if <b>true</b> is given. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--enable-dht6 [true|false]</b></dt> 
<dd>Enable IPv6 DHT functionality. If a private flag is set in a torrent, aria2 doesn't use DHT for that download even if <b>true</b> is given. Use <b>--dht-listen-port</b> option to specify port number to listen on. See also <b>--dht-listen-addr6</b> option.</dd>
</dl><dl> 
<dt><b>--enable-peer-exchange [true|false]</b></dt> 
<dd>Enable Peer Exchange extension. If a private flag is set in a torrent, this feature is disabled for that download even if <b>true</b> is given. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--follow-torrent=true|false|mem</b></dt> 
<dd>If <b>true</b> or <b>mem</b> is specified, when a file whose suffix is <b>.torrent</b> or content type is <b>application/x-bittorrent</b> is downloaded, aria2 parses it as a torrent file and downloads files mentioned in it. If <b>mem</b> is specified, a torrent file is not written to the disk, but is just kept in memory. If <b>false</b> is specified, the <b>.torrent</b> file is downloaded to the disk, but is not parsed as a torrent and its contents are not downloaded. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>-O, --index-out=&lt;INDEX&gt;=&lt;PATH&gt;</b></dt> 
<dd>Set file path for file with index=INDEX. You can find the file index using the <b>--show-files</b> option. PATH is a relative path to the path specified in <b>--dir</b> option. You can use this option multiple times. Using this option, you can specify the output file names of BitTorrent downloads.</dd>
</dl><dl> 
<dt><b>--listen-port=&lt;PORT&gt;...</b></dt> 
<dd>Set TCP port number for BitTorrent downloads. Multiple ports can be specified by using <b>,</b>, for example: <b>6881,6885</b>. You can also use <b>-</b> to specify a range: <b>6881-6999</b>. <b>,</b> and <b>-</b> can be used together: <b>6881-6889,6999</b>. Default: <b>6881-6999</b> <p><b>Note:</b></p> </dd>
</dl> <p>Make sure that the specified ports are open for incoming TCP traffic.</p><dl> 
<dt><b>--max-overall-upload-limit=&lt;SPEED&gt;</b></dt> 
<dd>Set max overall upload speed in bytes/sec. <b>0</b> means unrestricted. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). To limit the upload speed per torrent, use <b>--max-upload-limit</b> option. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>-u, --max-upload-limit=&lt;SPEED&gt;</b></dt> 
<dd>Set max upload speed per each torrent in bytes/sec. <b>0</b> means unrestricted. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). To limit the overall upload speed, use <b>--max-overall-upload-limit</b> option. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--peer-id-prefix=&lt;PEER_ID_PREFIX&gt;</b></dt> 
<dd>Specify the prefix of peer ID. The peer ID in BitTorrent is 20 byte length. If more than 20 bytes are specified, only first 20 bytes are used. If less than 20 bytes are specified, random byte data are added to make its length 20 bytes. <p>Default: <b>A2-$MAJOR-$MINOR-$PATCH-</b>, $MAJOR, $MINOR and $PATCH are replaced by major, minor and patch version number respectively. For instance, aria2 version 1.18.8 has prefix ID <b>A2-1-18-8-</b>.</p> </dd>
</dl><dl> 
<dt><b>--peer-agent=&lt;PEER_AGENT&gt;</b></dt> 
<dd>Specify the string used during the bitorrent extended handshake for the peer's client version. <p>Default: <b>aria2/$MAJOR.$MINOR.$PATCH</b>, $MAJOR, $MINOR and $PATCH are replaced by major, minor and patch version number respectively. For instance, aria2 version 1.18.8 has peer agent <b>aria2/1.18.8</b>.</p> </dd>
</dl><dl> 
<dt><b>--seed-ratio=&lt;RATIO&gt;</b></dt> 
<dd>Specify share ratio. Seed completed torrents until share ratio reaches RATIO. You are strongly encouraged to specify equals or more than <b>1.0</b> here. Specify <b>0.0</b> if you intend to do seeding regardless of share ratio. If <b>--seed-time</b> option is specified along with this option, seeding ends when at least one of the conditions is satisfied. Default: <b>1.0</b></dd>
</dl><dl> 
<dt><b>--seed-time=&lt;MINUTES&gt;</b></dt> 
<dd>Specify seeding time in (fractional) minutes. Also see the <b>--seed-ratio</b> option. <p><b>Note:</b></p> </dd>
</dl> <p>Specifying <b>--seed-time=0</b> disables seeding after download completed.</p><dl> 
<dt><b>-T, --torrent-file=&lt;TORRENT_FILE&gt;</b></dt> 
<dd>The path to the &quot;.torrent&quot; file. You are not required to use this option because you can specify &quot;.torrent&quot; files without <b>--torrent-file</b>.</dd>
</dl><h3>Metalink Specific Options</h3> <dl> 
<dt><b>--follow-metalink=true|false|mem</b></dt> 
<dd>If <b>true</b> or <b>mem</b> is specified, when a file whose suffix is <b>.meta4</b> or <b>.metalink</b> or content type of <b>application/metalink4+xml</b> or <b>application/metalink+xml</b> is downloaded, aria2 parses it as a metalink file and downloads files mentioned in it. If <b>mem</b> is specified, a metalink file is not written to the disk, but is just kept in memory. If <b>false</b> is specified, the <b>.metalink</b> file is downloaded to the disk, but is not parsed as a metalink file and its contents are not downloaded. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--metalink-base-uri=&lt;URI&gt;</b></dt> 
<dd>Specify base URI to resolve relative URI in metalink:url and metalink:metaurl element in a metalink file stored in local disk. If URI points to a directory, URI must end with <b>/</b>.</dd>
</dl><dl> 
<dt><b>-M, --metalink-file=&lt;METALINK_FILE&gt;</b></dt> 
<dd>The file path to &quot;.meta4&quot; and &quot;.metalink&quot; file. Reads input from <b>stdin</b> when <b>-</b> is specified. You are not required to use this option because you can specify &quot;.metalink&quot; files without <b>--metalink-file</b>.</dd>
</dl><dl> 
<dt><b>--metalink-language=&lt;LANGUAGE&gt;</b></dt> 
<dd>The language of the file to download.</dd>
</dl><dl> 
<dt><b>--metalink-location=&lt;LOCATION&gt;[,...]</b></dt> 
<dd>The location of the preferred server. A comma-delimited list of locations is acceptable, for example, <b>jp,us</b>.</dd>
</dl><dl> 
<dt><b>--metalink-os=&lt;OS&gt;</b></dt> 
<dd>The operating system of the file to download.</dd>
</dl><dl> 
<dt><b>--metalink-version=&lt;VERSION&gt;</b></dt> 
<dd>The version of the file to download.</dd>
</dl><dl> 
<dt><b>--metalink-preferred-protocol=&lt;PROTO&gt;</b></dt> 
<dd>Specify preferred protocol. The possible values are <b>http</b>, <b>https</b>, <b>ftp</b> and <b>none</b>. Specify <b>none</b> to disable this feature. Default: <b>none</b></dd>
</dl><dl> 
<dt><b>--metalink-enable-unique-protocol [true|false]</b></dt> 
<dd>If <b>true</b> is given and several protocols are available for a mirror in a metalink file, aria2 uses one of them. Use <b>--metalink-preferred-protocol</b> option to specify the preference of protocol. Default: <b>true</b></dd>
</dl><h3>RPC Options</h3> <dl> 
<dt><b>--enable-rpc [true|false]</b></dt> 
<dd>Enable JSON-RPC/XML-RPC server. It is strongly recommended to set secret authorization token using <b>--rpc-secret</b> option. See also <b>--rpc-listen-port</b> option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--pause [true|false]</b></dt> 
<dd>Pause download after added. This option is effective only when <b>--enable-rpc=true</b> is given. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--pause-metadata [true|false]</b></dt> 
<dd>Pause downloads created as a result of metadata download. There are 3 types of metadata downloads in aria2: (1) downloading .torrent file. (2) downloading torrent metadata using magnet link. (3) downloading metalink file. These metadata downloads will generate downloads using their metadata. This option pauses these subsequent downloads. This option is effective only when <b>--enable-rpc=true</b> is given. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--rpc-allow-origin-all [true|false]</b></dt> 
<dd>Add Access-Control-Allow-Origin header field with value <b>*</b> to the RPC response. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--rpc-certificate=&lt;FILE&gt;</b></dt> 
<dd>Use the certificate in FILE for RPC server. The certificate must be either in PKCS12 (.p12, .pfx) or in PEM format. <p>PKCS12 files must contain the certificate, a key and optionally a chain of additional certificates. Only PKCS12 files with a blank import password can be opened!</p> <p>When using PEM, you have to specify the private key via <b>--rpc-private-key</b> as well. Use <b>--rpc-secure</b> option to enable encryption.</p> <p><b>Note:</b></p> </dd>
</dl> <p><i>WinTLS</i> does not support PEM files at the moment. Users have to use PKCS12 files.</p><p><b>Note:</b></p> <p><i>AppleTLS</i> users should use the KeyChain Access utility to first generate a self-signed SSL-Server certificate, e.g. using the wizard, and get the SHA-1 fingerprint from the Information dialog corresponding to that new certificate. To start aria2c with <b>--rpc-secure</b> use <i>--rpc-certificate=&lt;SHA-1&gt;</i>. Alternatively PKCS12 files are also supported. PEM files, however, are not supported.</p><dl> 
<dt><b>--rpc-listen-all [true|false]</b></dt> 
<dd>Listen incoming JSON-RPC/XML-RPC requests on all network interfaces. If false is given, listen only on local loopback interface. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--rpc-listen-port=&lt;PORT&gt;</b></dt> 
<dd>Specify a port number for JSON-RPC/XML-RPC server to listen to. Possible Values: <b>1024</b> -<b>65535</b> Default: <b>6800</b></dd>
</dl><dl> 
<dt><b>--rpc-max-request-size=&lt;SIZE&gt;</b></dt> 
<dd>Set max size of JSON-RPC/XML-RPC request. If aria2 detects the request is more than SIZE bytes, it drops connection. Default: <b>2M</b></dd>
</dl><dl> 
<dt><b>--rpc-passwd=&lt;PASSWD&gt;</b></dt> 
<dd>Set JSON-RPC/XML-RPC password. <p><b>Warning:</b></p> </dd>
</dl> <p><b>--rpc-passwd</b> option will be deprecated in the future release. Migrate to <b>--rpc-secret</b> option as soon as possible.</p><dl> 
<dt><b>--rpc-private-key=&lt;FILE&gt;</b></dt> 
<dd>Use the private key in FILE for RPC server. The private key must be decrypted and in PEM format. Use <b>--rpc-secure</b> option to enable encryption. See also <b>--rpc-certificate</b> option.</dd>
</dl><dl> 
<dt><b>--rpc-save-upload-metadata [true|false]</b></dt> 
<dd>Save the uploaded torrent or metalink metadata in the directory specified by <b>--dir</b> option. The file name consists of SHA-1 hash hex string of metadata plus extension. For torrent, the extension is '.torrent'. For metalink, it is '.meta4'. If false is given to this option, the downloads added by <b>aria2.addTorrent()</b> or <b>aria2.addMetalink()</b> will not be saved by <b>--save-session</b> option. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--rpc-secret=&lt;TOKEN&gt;</b></dt> 
<dd>Set RPC secret authorization token. Read RPC authorization secret token to know how this option value is used.</dd>
</dl><dl> 
<dt><b>--rpc-secure [true|false]</b></dt> 
<dd>RPC transport will be encrypted by SSL/TLS. The RPC clients must use https scheme to access the server. For WebSocket client, use wss scheme. Use <b>--rpc-certificate</b> and <b>--rpc-private-key</b> options to specify the server certificate and private key.</dd>
</dl><dl> 
<dt><b>--rpc-user=&lt;USER&gt;</b></dt> 
<dd>Set JSON-RPC/XML-RPC user. <p><b>Warning:</b></p> </dd>
</dl> <p><b>--rpc-user</b> option will be deprecated in the future release. Migrate to <b>--rpc-secret</b> option as soon as possible.</p><h3>Advanced Options</h3> <dl> 
<dt><b>--allow-overwrite [true|false]</b></dt> 
<dd>Restart download from scratch if the corresponding control file doesn't exist. See also <b>--auto-file-renaming</b> option. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--allow-piece-length-change [true|false]</b></dt> 
<dd>If false is given, aria2 aborts download when a piece length is different from one in a control file. If true is given, you can proceed but some download progress will be lost. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--always-resume [true|false]</b></dt> 
<dd>Always resume download. If <b>true</b> is given, aria2 always tries to resume download and if resume is not possible, aborts download. If <b>false</b> is given, when all given URIs do not support resume or aria2 encounters <b>N</b> URIs which does not support resume (<b>N</b> is the value specified using <b>--max-resume-failure-tries</b> option), aria2 downloads file from scratch. See <b>--max-resume-failure-tries</b> option. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--async-dns [true|false]</b></dt> 
<dd>Enable asynchronous DNS. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--async-dns-server=&lt;IPADDRESS&gt;[,...]</b></dt> 
<dd>Comma separated list of DNS server address used in asynchronous DNS resolver. Usually asynchronous DNS resolver reads DNS server addresses from <b>/etc/resolv.conf</b>. When this option is used, it uses DNS servers specified in this option instead of ones in <b>/etc/resolv.conf</b>. You can specify both IPv4 and IPv6 address. This option is useful when the system does not have <b>/etc/resolv.conf</b> and user does not have the permission to create it.</dd>
</dl><dl> 
<dt><b>--auto-file-renaming [true|false]</b></dt> 
<dd>Rename file name if the same file already exists. This option works only in HTTP(S)/FTP download. The new file name has a dot and a number(1..9999) appended after the name, but before the file extension, if any. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--auto-save-interval=&lt;SEC&gt;</b></dt> 
<dd>Save a control file(*.aria2) every SEC seconds. If <b>0</b> is given, a control file is not saved during download. aria2 saves a control file when it stops regardless of the value. The possible values are between <b>0</b> to <b>600</b>. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>--conditional-get [true|false]</b></dt> 
<dd>Download file only when the local file is older than remote file. This function only works with HTTP(S) downloads only. It does not work if file size is specified in Metalink. It also ignores Content-Disposition header. If a control file exists, this option will be ignored. This function uses If-Modified-Since header to get only newer file conditionally. When getting modification time of local file, it uses user supplied file name (see <b>--out</b> option) or file name part in URI if <b>--out</b> is not specified. To overwrite existing file, <b>--allow-overwrite</b> is required. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--conf-path=&lt;PATH&gt;</b></dt> 
<dd>Change the configuration file path to PATH. Default: <b>$HOME/.aria2/aria2.conf</b> if present, otherwise <b>$XDG_CONFIG_HOME/aria2/aria2.conf</b>.</dd>
</dl><dl> 
<dt><b>--console-log-level=&lt;LEVEL&gt;</b></dt> 
<dd>Set log level to output to console. LEVEL is either <b>debug</b>, <b>info</b>, <b>notice</b>, <b>warn</b> or <b>error</b>. Default: <b>notice</b></dd>
</dl><dl> 
<dt><b>--content-disposition-default-utf8 [true|false]</b></dt> 
<dd>Handle quoted string in Content-Disposition header as UTF-8 instead of ISO-8859-1, for example, the filename parameter, but not the extended version filename*. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>-D, --daemon [true|false]</b></dt> 
<dd>Run as daemon. The current working directory will be changed to <b>/</b> and standard input, standard output and standard error will be redirected to <b>/dev/null</b>. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--deferred-input [true|false]</b></dt> 
<dd>If <b>true</b> is given, aria2 does not read all URIs and options from file specified by <b>--input-file</b> option at startup, but it reads one by one when it needs later. This may reduce memory usage if input file contains a lot of URIs to download. If <b>false</b> is given, aria2 reads all URIs and options at startup. Default: <b>false</b> <p><b>Warning:</b></p> </dd>
</dl> <p><b>--deferred-input</b> option will be disabled when <b>--save-session</b> is used together.</p><dl> 
<dt><b>--disable-ipv6 [true|false]</b></dt> 
<dd>Disable IPv6. This is useful if you have to use broken DNS and want to avoid terribly slow AAAA record lookup. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--disk-cache=&lt;SIZE&gt;</b></dt> 
<dd>Enable disk cache. If SIZE is <b>0</b>, the disk cache is disabled. This feature caches the downloaded data in memory, which grows to at most SIZE bytes. The cache storage is created for aria2 instance and shared by all downloads. The one advantage of the disk cache is reduce the disk I/O because the data are written in larger unit and it is reordered by the offset of the file. If hash checking is involved and the data are cached in memory, we don't need to read them from the disk. SIZE can include <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). Default: <b>16M</b></dd>
</dl><dl> 
<dt><b>--download-result=&lt;OPT&gt;</b></dt> 
<dd>This option changes the way <b>Download Results</b> is formatted. If OPT is <b>default</b>, print GID, status, average download speed and path/URI. If multiple files are involved, path/URI of first requested file is printed and remaining ones are omitted. If OPT is <b>full</b>, print GID, status, average download speed, percentage of progress and path/URI. The percentage of progress and path/URI are printed for each requested file in each row. If OPT is <b>hide</b>, <b>Download Results</b> is hidden. Default: <b>default</b></dd>
</dl><dl> 
<dt><b>--dscp=&lt;DSCP&gt;</b></dt> 
<dd>Set DSCP value in outgoing IP packets of BitTorrent traffic for QoS. This parameter sets only DSCP bits in TOS field of IP packets, not the whole field. If you take values from <i>/usr/include/netinet/ip.h</i> divide them by 4 (otherwise values would be incorrect, e.g. your <b>CS1</b> class would turn into <b>CS4</b>). If you take commonly used values from RFC, network vendors' documentation, Wikipedia or any other source, use them as they are.</dd>
</dl><dl> 
<dt><b>--rlimit-nofile=&lt;NUM&gt;</b></dt> 
<dd>Set the soft limit of open file descriptors. This open will only have effect when:</dd>
</dl> <dl> 
<dt>a.</dt> 
<dd>The system supports it (posix)</dd> 
<dt>b.</dt> 
<dd>The limit does not exceed the hard limit.</dd> 
<dt>c.</dt> 
<dd>The specified limit is larger than the current soft limit.</dd>
</dl>
<p>This is equivalent to setting nofile via ulimit, except that it will never decrease the limit.</p>
<p>This option is only available on systems supporting the rlimit API.</p><dl> 
<dt><b>--enable-color [true|false]</b></dt> 
<dd>Enable color output for a terminal. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--enable-mmap [true|false]</b></dt> 
<dd>Map files into memory. This option may not work if the file space is not pre-allocated. See <b>--file-allocation</b>. <p>Default: <b>false</b></p> </dd>
</dl><dl> 
<dt><b>--event-poll=&lt;POLL&gt;</b></dt> 
<dd>Specify the method for polling events. The possible values are <b>epoll</b>, <b>kqueue</b>, <b>port</b>, <b>poll</b> and <b>select</b>. For each <b>epoll</b>, <b>kqueue</b>, <b>port</b> and <b>poll</b>, it is available if system supports it. <b>epoll</b> is available on recent Linux. <b>kqueue</b> is available on various *BSD systems including Mac OS X. <b>port</b> is available on Open Solaris. The default value may vary depending on the system you use.</dd>
</dl><dl> 
<dt><b>--file-allocation=&lt;METHOD&gt;</b></dt> 
<dd>Specify file allocation method. <b>none</b> doesn't pre-allocate file space. <b>prealloc</b> pre-allocates file space before download begins. This may take some time depending on the size of the file. If you are using newer file systems such as ext4 (with extents support), btrfs, xfs or NTFS(MinGW build only), <b>falloc</b> is your best choice. It allocates large(few GiB) files almost instantly. Don't use <b>falloc</b> with legacy file systems such as ext3 and FAT32 because it takes almost the same time as <b>prealloc</b> and it blocks aria2 entirely until allocation finishes. <b>falloc</b> may not be available if your system doesn't have <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a>(3)</b> function. <b>trunc</b> uses <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2)</b> system call or platform-specific counterpart to truncate a file to a specified length. <p>Possible Values: <b>none</b>, <b>prealloc</b>, <b>trunc</b>, <b>falloc</b> Default: <b>prealloc</b></p> <p><b>Warning:</b></p> </dd>
</dl> <p>Using <b>trunc</b> seemingly allocates disk space very quickly, but what it actually does is that it sets file length metadata in file system, and does not allocate disk space at all. This means that it does not help avoiding fragmentation.</p><p><b>Note:</b></p> <p>In multi file torrent downloads, the files adjacent forward to the specified files are also allocated if they share the same piece.</p><dl> 
<dt><b>--force-save [true|false]</b></dt> 
<dd>Save download with <b>--save-session</b> option even if the download is completed or removed. This option also saves control file in that situations. This may be useful to save BitTorrent seeding which is recognized as completed state. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--save-not-found [true|false]</b></dt> 
<dd>Save download with <b>--save-session</b> option even if the file was not found on the server. This option also saves control file in that situations. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--gid=&lt;GID&gt;</b></dt> 
<dd>Set GID manually. aria2 identifies each download by the ID called GID. The GID must be hex string of 16 characters, thus [0-9a-fA-F] are allowed and leading zeros must not be stripped. The GID all 0 is reserved and must not be used. The GID must be unique, otherwise error is reported and the download is not added. This option is useful when restoring the sessions saved using <b>--save-session</b> option. If this option is not used, new GID is generated by aria2.</dd>
</dl><dl> 
<dt><b>--hash-check-only [true|false]</b></dt> 
<dd>If <b>true</b> is given, after hash check using <b>--check-integrity</b> option, abort download whether or not download is complete. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--human-readable [true|false]</b></dt> 
<dd>Print sizes and speed in human readable format (e.g., 1.2Ki, 3.4Mi) in the console readout. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--interface=&lt;INTERFACE&gt;</b></dt> 
<dd>Bind sockets to given interface. You can specify interface name, IP address and host name. Possible Values: interface, IP address, host name <p><b>Note:</b></p> </dd>
</dl> <p>If an interface has multiple addresses, it is highly recommended to specify IP address explicitly. See also <b>--disable-ipv6</b>. If your system doesn't have <b><a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a>(3)</b>, this option doesn't accept interface name.</p><dl> 
<dt><b>--keep-unfinished-download-result [true|false]</b></dt> 
<dd>Keep unfinished download results even if doing so exceeds <b>--max-download-result</b>. This is useful if all unfinished downloads must be saved in session file (see <b>--save-session</b> option). Please keep in mind that there is no upper bound to the number of unfinished download result to keep. If that is undesirable, turn this option off. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--max-download-result=&lt;NUM&gt;</b></dt> 
<dd>Set maximum number of download result kept in memory. The download results are completed/error/removed downloads. The download results are stored in FIFO queue and it can store at most NUM download results. When queue is full and new download result is created, oldest download result is removed from the front of the queue and new one is pushed to the back. Setting big number in this option may result high memory consumption after thousands of downloads. Specifying 0 means no download result is kept. Note that unfinished downloads are kept in memory regardless of this option value. See <b>--keep-unfinished-download-result</b> option. Default: <b>1000</b></dd>
</dl><dl> 
<dt><b>--max-mmap-limit=&lt;SIZE&gt;</b></dt> 
<dd>Set the maximum file size to enable mmap (see <b>--enable-mmap</b> option). The file size is determined by the sum of all files contained in one download. For example, if a download contains 5 files, then file size is the total size of those files. If file size is strictly greater than the size specified in this option, mmap will be disabled. Default: <b>9223372036854775807</b></dd>
</dl><dl> 
<dt><b>--max-resume-failure-tries=&lt;N&gt;</b></dt> 
<dd>When used with <b>--always-resume=false,</b> aria2 downloads file from scratch when aria2 detects N number of URIs that does not support resume. If N is <b>0</b>, aria2 downloads file from scratch when all given URIs do not support resume. See <b>--always-resume</b> option. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--min-tls-version=&lt;VERSION&gt;</b></dt> 
<dd>Specify minimum SSL/TLS version to enable. Possible Values: <b>TLSv1.1</b>, <b>TLSv1.2</b>, <b>TLSv1.3</b> Default: <b>TLSv1.2</b></dd>
</dl><dl> 
<dt><b>--multiple-interface=&lt;INTERFACES&gt;</b></dt> 
<dd>Comma separated list of interfaces to bind sockets to. Requests will be split among the interfaces to achieve link aggregation. You can specify interface name, IP address and hostname. If <b>--interface</b> is used, this option will be ignored. Possible Values: interface, IP address, hostname</dd>
</dl><dl> 
<dt><b>--log-level=&lt;LEVEL&gt;</b></dt> 
<dd>Set log level to output. LEVEL is either <b>debug</b>, <b>info</b>, <b>notice</b>, <b>warn</b> or <b>error</b>. Default: <b>debug</b></dd>
</dl><dl> 
<dt><b>--on-bt-download-complete=&lt;COMMAND&gt;</b></dt> 
<dd>For BitTorrent, a command specified in <b>--on-download-complete</b> is called after download completed and seeding is over. On the other hand, this option set the command to be executed after download completed but before seeding. See Event Hook for more details about COMMAND. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--on-download-complete=&lt;COMMAND&gt;</b></dt> 
<dd>Set the command to be executed after download completed. See Event Hook for more details about COMMAND. See also <b>--on-download-stop</b> option. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--on-download-error=&lt;COMMAND&gt;</b></dt> 
<dd>Set the command to be executed after download aborted due to error. See Event Hook for more details about COMMAND. See also <b>--on-download-stop</b> option. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--on-download-pause=&lt;COMMAND&gt;</b></dt> 
<dd>Set the command to be executed after download was paused. See Event Hook for more details about COMMAND. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--on-download-start=&lt;COMMAND&gt;</b></dt> 
<dd>Set the command to be executed after download got started. See Event Hook for more details about COMMAND. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--on-download-stop=&lt;COMMAND&gt;</b></dt> 
<dd>Set the command to be executed after download stopped. You can override the command to be executed for particular download result using <b>--on-download-complete</b> and <b>--on-download-error</b>. If they are specified, command specified in this option is not executed. See Event Hook for more details about COMMAND. Possible Values: <b>/path/to/command</b></dd>
</dl><dl> 
<dt><b>--optimize-concurrent-downloads [true|false|&lt;A&gt;:&lt;B&gt;]</b></dt> 
<dd>Optimizes the number of concurrent downloads according to the bandwidth available. aria2 uses the download speed observed in the previous downloads to adapt the number of downloads launched in parallel according to the rule N = A + B Log10(speed in Mbps). The coefficients A and B can be customized in the option arguments with A and B separated by a colon. The default values (A=5, B=25) lead to using typically 5 parallel downloads on 1Mbps networks and above 50 on 100Mbps networks. The number of parallel downloads remains constrained under the maximum defined by the <b>--max-concurrent-downloads</b> parameter. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--piece-length=&lt;LENGTH&gt;</b></dt> 
<dd>Set a piece length for HTTP/FTP downloads. This is the boundary when aria2 splits a file. All splits occur at multiple of this length. This option will be ignored in BitTorrent downloads. It will be also ignored if Metalink file contains piece hashes. Default: <b>1M</b> <p><b>Note:</b></p> </dd>
</dl> <p>The possible use case of <b>--piece-length</b> option is change the request range in one HTTP pipelined request. To enable HTTP pipelining use <b>--enable-http-pipelining</b>.</p><dl> 
<dt><b>--show-console-readout [true|false]</b></dt> 
<dd>Show console readout. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--stderr [true|false]</b></dt> 
<dd>Redirect all console output that would be otherwise printed in stdout to stderr. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--summary-interval=&lt;SEC&gt;</b></dt> 
<dd>Set interval in seconds to output download progress summary. Setting <b>0</b> suppresses the output. Default: <b>60</b></dd>
</dl><dl> 
<dt><b>-Z, --force-sequential [true|false]</b></dt> 
<dd>Fetch URIs in the command-line sequentially and download each URI in a separate session, like the usual command-line download utilities. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--max-overall-download-limit=&lt;SPEED&gt;</b></dt> 
<dd>Set max overall download speed in bytes/sec. <b>0</b> means unrestricted. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). To limit the download speed per download, use <b>--max-download-limit</b> option. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--max-download-limit=&lt;SPEED&gt;</b></dt> 
<dd>Set max download speed per each download in bytes/sec. <b>0</b> means unrestricted. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). To limit the overall download speed, use <b>--max-overall-download-limit</b> option. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--no-conf [true|false]</b></dt> 
<dd>Disable loading aria2.conf file.</dd>
</dl><dl> 
<dt><b>--no-file-allocation-limit=&lt;SIZE&gt;</b></dt> 
<dd>No file allocation is made for files whose size is smaller than SIZE. You can append <b>K</b> or <b>M</b> (1K = 1024, 1M = 1024K). Default: <b>5M</b></dd>
</dl><dl> 
<dt><b>-P, --parameterized-uri [true|false]</b></dt> 
<dd>Enable parameterized URI support. You can specify set of parts: <b>http://{sv1,sv2,sv3}/foo.iso</b>. Also you can specify numeric sequences with step counter: <b>http://host/image[000-100:2].img</b>. A step counter can be omitted. If all URIs do not point to the same file, such as the second example above, -Z option is required. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>-q, --quiet [true|false]</b></dt> 
<dd>Make aria2 quiet (no console output). Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--realtime-chunk-checksum [true|false]</b></dt> 
<dd>Validate chunk of data by calculating checksum while downloading a file if chunk checksums are provided. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>--remove-control-file [true|false]</b></dt> 
<dd>Remove control file before download. Using with <b>--allow-overwrite=true,</b> download always starts from scratch. This will be useful for users behind proxy server which disables resume.</dd>
</dl><dl> 
<dt><b>--save-session=&lt;FILE&gt;</b></dt> 
<dd>Save error/unfinished downloads to FILE on exit. You can pass this output file to aria2c with <b>--input-file</b> option on restart. If you like the output to be gzipped append a .gz extension to the file name. Please note that downloads added by <b>aria2.addTorrent()</b> and <b>aria2.addMetalink()</b> RPC method and whose metadata could not be saved as a file are not saved. Downloads removed using <b>aria2.remove()</b> and <b>aria2.forceRemove()</b> will not be saved. GID is also saved with <b>gid</b>, but there are some restrictions, see below. <p><b>Note:</b></p> </dd>
</dl> <p>Normally, GID of the download itself is saved. But some downloads use metadata (e.g., BitTorrent and Metalink). In this case, there are some restrictions.</p>
<dl> 
<dt><b>magnet URI, and followed by torrent download</b></dt> 
<dd>GID of BitTorrent metadata download is saved.</dd> 
<dt><b>URI to torrent file, and followed by torrent download</b></dt> 
<dd>GID of torrent file download is saved.</dd> 
<dt><b>URI to metalink file, and followed by file downloads described in metalink file</b></dt> 
<dd>GID of metalink file download is saved.</dd> 
<dt><b>local torrent file</b></dt> 
<dd>GID of torrent download is saved.</dd> 
<dt><b>local metalink file</b></dt> 
<dd>Any meaningful GID is not saved.</dd>
</dl>
<dl> 
<dt><b>--save-session-interval=&lt;SEC&gt;</b></dt> 
<dd>Save error/unfinished downloads to a file specified by <b>--save-session</b> option every SEC seconds. If <b>0</b> is given, file will be saved only when aria2 exits. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--socket-recv-buffer-size=&lt;SIZE&gt;</b></dt> 
<dd>Set the maximum socket receive buffer in bytes. Specifying <b>0</b> will disable this option. This value will be set to socket file descriptor using <b>SO_RCVBUF</b> socket option with <b>setsockopt()</b> call. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--stop=&lt;SEC&gt;</b></dt> 
<dd>Stop application after SEC seconds has passed. If <b>0</b> is given, this feature is disabled. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--stop-with-process=&lt;PID&gt;</b></dt> 
<dd>Stop application when process PID is not running. This is useful if aria2 process is forked from a parent process. The parent process can fork aria2 with its own pid and when parent process exits for some reason, aria2 can detect it and shutdown itself.</dd>
</dl><dl> 
<dt><b>--truncate-console-readout [true|false]</b></dt> 
<dd>Truncate console readout to fit in a single line. Default: <b>true</b></dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version number, copyright and the configuration information and exit.</dd>
</dl><h3>Notes for Options</h3> <h3>Optional arguments</h3>
<p>The options that have its argument surrounded by square brackets([]) take an optional argument. Usually omitting the argument is evaluated to <b>true</b>. If you use short form of these options(such as <b>-V</b>) and give an argument, then the option name and its argument should be concatenated(e.g. <b>-Vfalse</b>). If any spaces are inserted between the option name and the argument, the argument will be treated as URI and usually this is not what you expect.</p> <h3>Units (K and M)</h3>
<p>Some options takes <b>K</b> and <b>M</b> to conveniently represent 1024 and 1048576 respectively. aria2 detects these characters in case-insensitive way. In other words, <b>k</b> and <b>m</b> can be used as well as <b>K</b> and <b>M</b> respectively.</p> <h3>URI, MAGNET, TORRENT_FILE, METALINK_FILE</h3>
<p>You can specify multiple URIs in command-line. Unless you specify <b>--force-sequential</b> option, all URIs must point to the same file or downloading will fail.</p>
<p>You can specify arbitrary number of BitTorrent Magnet URI. Please note that they are always treated as a separate download. Both hex encoded 40 characters Info Hash and Base32 encoded 32 characters Info Hash are supported. The multiple <b>tr</b> parameters are supported. Because BitTorrent Magnet URI is likely to contain <b>&amp;</b> character, it is highly recommended to always quote URI with single(<b>'</b>) or double(<b>&quot;</b>) quotation. It is strongly recommended to enable DHT especially when <b>tr</b> parameter is missing. See &lt;http://www.bittorrent.org/beps/bep_0009.html&gt; for more details about BitTorrent Magnet URI.</p>
<p>You can also specify arbitrary number of torrent files and Metalink documents stored on a local drive. Please note that they are always treated as a separate download. Both Metalink4 and Metalink version 3.0 are supported.</p>
<p>You can specify both torrent file with -T option and URIs. By doing this, you can download a file from both torrent swarm and HTTP(S)/FTP/SFTP server at the same time, while the data from HTTP(S)/FTP/SFTP are uploaded to the torrent swarm. For single file torrents, URI can be a complete URI pointing to the resource or if URI ends with /, name in torrent file in torrent is added. For multi-file torrents, name and path are added to form a URI for each file.</p>
<p><b>Note:</b></p> <p>Make sure that URI is quoted with single(<b>'</b>) or double(<b>&quot;</b>) quotation if it contains <b>&amp;</b> or any characters that have special meaning in shell.</p><h3>Resuming Download</h3>
<p>Usually, you can resume transfer by just issuing same command (aria2c URI) if the previous transfer is made by aria2.</p>
<p>If the previous transfer is made by a browser or wget like sequential download manager, then use <b>--continue</b> option to continue the transfer.</p> <h3>Event Hook</h3>
<p>aria2 provides options to specify arbitrary command after specific event occurred. Currently following options are available: <b>--on-bt-download-complete</b>, <b>--on-download-pause</b>, <b>--on-download-complete</b>. <b>--on-download-start</b>, <b>--on-download-error</b>, <b>--on-download-stop</b>.</p>
<p>aria2 passes 3 arguments to specified command when it is executed. These arguments are: GID, the number of files and file path. For HTTP, FTP, and SFTP downloads, usually the number of files is 1. BitTorrent download can contain multiple files. If number of files is more than one, file path is first one. In other words, this is the value of path key of first struct whose selected key is true in the response of <b>aria2.getFiles()</b> RPC method. If you want to get all file paths, consider to use JSON-RPC/XML-RPC. Please note that file path may change during download in HTTP because of redirection or Content-Disposition header.</p>
<p>Let's see an example of how arguments are passed to command:</p> 
<pre>$ cat hook.sh
#!/bin/sh
echo &quot;Called with [$1] [$2] [$3]&quot;
$ aria2c --on-download-complete hook.sh http://example.org/file.iso
Called with [1] [1] [/path/to/file.iso]
</pre>
<h2>EXIT STATUS</h2>
<p>Because aria2 can handle multiple downloads at once, it encounters lots of errors in a session. aria2 returns the following exit status based on the last error encountered.</p> <dl> 
<dt><b>0</b></dt> 
<dd>If all downloads were successful.</dd> 
<dt><b>1</b></dt> 
<dd>If an unknown error occurred.</dd> 
<dt><b>2</b></dt> 
<dd>If time out occurred.</dd> 
<dt><b>3</b></dt> 
<dd>If a resource was not found.</dd> 
<dt><b>4</b></dt> 
<dd>If aria2 saw the specified number of &quot;resource not found&quot; error. See <b>--max-file-not-found</b> option.</dd> 
<dt><b>5</b></dt> 
<dd>If a download aborted because download speed was too slow. See <b>--lowest-speed-limit</b> option.</dd> 
<dt><b>6</b></dt> 
<dd>If network problem occurred.</dd> 
<dt><b>7</b></dt> 
<dd>If there were unfinished downloads. This error is only reported if all finished downloads were successful and there were unfinished downloads in a queue when aria2 exited by pressing <b>Ctrl</b>-<b>C</b> by an user or sending TERM or INT signal.</dd> 
<dt><b>8</b></dt> 
<dd>If remote server did not support resume when resume was required to complete download.</dd> 
<dt><b>9</b></dt> 
<dd>If there was not enough disk space available.</dd> 
<dt><b>10</b></dt> 
<dd>If piece length was different from one in .aria2 control file. See <b>--allow-piece-length-change</b> option.</dd> 
<dt><b>11</b></dt> 
<dd>If aria2 was downloading same file at that moment.</dd> 
<dt><b>12</b></dt> 
<dd>If aria2 was downloading same info hash torrent at that moment.</dd> 
<dt><b>13</b></dt> 
<dd>If file already existed. See <b>--allow-overwrite</b> option.</dd> 
<dt><b>14</b></dt> 
<dd>If renaming file failed. See <b>--auto-file-renaming</b> option.</dd> 
<dt><b>15</b></dt> 
<dd>If aria2 could not open existing file.</dd> 
<dt><b>16</b></dt> 
<dd>If aria2 could not create new file or truncate existing file.</dd> 
<dt><b>17</b></dt> 
<dd>If file I/O error occurred.</dd> 
<dt><b>18</b></dt> 
<dd>If aria2 could not create directory.</dd> 
<dt><b>19</b></dt> 
<dd>If name resolution failed.</dd> 
<dt><b>20</b></dt> 
<dd>If aria2 could not parse Metalink document.</dd> 
<dt><b>21</b></dt> 
<dd>If FTP command failed.</dd> 
<dt><b>22</b></dt> 
<dd>If HTTP response header was bad or unexpected.</dd> 
<dt><b>23</b></dt> 
<dd>If too many redirects occurred.</dd> 
<dt><b>24</b></dt> 
<dd>If HTTP authorization failed.</dd> 
<dt><b>25</b></dt> 
<dd>If aria2 could not parse bencoded file (usually &quot;.torrent&quot; file).</dd> 
<dt><b>26</b></dt> 
<dd>If &quot;.torrent&quot; file was corrupted or missing information that aria2 needed.</dd> 
<dt><b>27</b></dt> 
<dd>If Magnet URI was bad.</dd> 
<dt><b>28</b></dt> 
<dd>If bad/unrecognized option was given or unexpected option argument was given.</dd> 
<dt><b>29</b></dt> 
<dd>If the remote server was unable to handle the request due to a temporary overloading or maintenance.</dd> 
<dt><b>30</b></dt> 
<dd>If aria2 could not parse JSON-RPC request.</dd> 
<dt><b>31</b></dt> 
<dd>Reserved. Not used.</dd> 
<dt><b>32</b></dt> 
<dd>If checksum validation failed.</dd>
</dl><p><b>Note:</b></p> <p>An error occurred in a finished download will not be reported as exit status.</p><h2>ENVIRONMENT</h2>
<p>aria2 recognizes the following environment variables.</p> <dl> 
<dt><b><b>http_proxy [http://][USER:PASSWORD@]HOST[:PORT]</b></b></dt> 
<dd>Specify proxy server for use in HTTP. Overrides http-proxy value in configuration file. The command-line option <b>--http-proxy</b> overrides this value.</dd> 
<dt><b><b>https_proxy [http://][USER:PASSWORD@]HOST[:PORT]</b></b></dt> 
<dd>Specify proxy server for use in HTTPS. Overrides https-proxy value in configuration file. The command-line option <b>--https-proxy</b> overrides this value.</dd> 
<dt><b><b>ftp_proxy [http://][USER:PASSWORD@]HOST[:PORT]</b></b></dt> 
<dd>Specify proxy server for use in FTP. Overrides ftp-proxy value in configuration file. The command-line option <b>--ftp-proxy</b> overrides this value.</dd> 
<dt><b><b>all_proxy [http://][USER:PASSWORD@]HOST[:PORT]</b></b></dt> 
<dd>Specify proxy server for use if no protocol-specific proxy is specified. Overrides all-proxy value in configuration file. The command-line option <b>--all-proxy</b> overrides this value.</dd>
</dl><p><b>Note:</b></p> <p>Although aria2 accepts <b>ftp://</b> and <b>https://</b> scheme in proxy URI, it simply assumes that <b>http://</b> is specified and does not change its behavior based on the specified scheme.</p><dl> 
<dt><b><b>no_proxy [DOMAIN,...]</b></b></dt> 
<dd>Specify a comma-separated list of host names, domains and network addresses with or without a subnet mask where no proxy should be used. Overrides the <i>no-proxy</i> value in configuration file. The command-line option <b>--no-proxy</b> overrides this value.</dd>
</dl><h2>FILES</h2> <h3>aria2.conf</h3>
<p>By default, aria2 checks whether the legacy path <b>$HOME/.aria2/aria2.conf</b> is present, otherwise it parses <b>$XDG_CONFIG_HOME/aria2/aria2.conf</b> as its configuration file. You can specify the path to configuration file using <b>--conf-path</b> option. If you don't want to use the configuration file, use <b>--no-conf</b> option.</p>
<p>The configuration file is a text file and has 1 option per each line. In each line, you can specify name-value pair in the format: <b>NAME=VALUE</b>, where name is the long command-line option name without <b>--</b> prefix. You can use same syntax for the command-line option. The lines beginning <b>#</b> are treated as comments:</p> 
<pre># sample configuration file for aria2c
listen-port=60000
dht-listen-port=60000
seed-ratio=1.0
max-upload-limit=50K
ftp-pasv=true
</pre>
<p><b>Note:</b></p> <p>The confidential information such as user/password might be included in the configuration file. It is recommended to change file mode bits of the configuration file (e.g., <b>chmod 600 aria2.conf</b>), so that other user cannot see the contents of the file.</p><p>The environment variables, such as <b>${HOME}</b>, are expanded by shell. This means that those variables used in configuration file are not expanded. However, it is useful to <b>${HOME}</b> to refer user's home directory in configuration file to specify file paths. Therefore, aria2 expands <b>${HOME}</b> found in the following option values to user's home directory:</p> <ul> <li><b>ca-certificate</b></li> <li><b>certificate</b></li> <li><b>dht-file-path</b></li> <li><b>dht-file-path6</b></li> <li><b>dir</b></li> <li><b>input-file</b></li> <li><b>load-cookies</b></li> <li><b>log</b></li> <li><b>metalink-file</b></li> <li><b>netrc-path</b></li> <li><b>on-bt-download-complete</b></li> <li><b>on-download-complete</b></li> <li><b>on-download-error</b></li> <li><b>on-download-start</b></li> <li><b>on-download-stop</b></li> <li><b>on-download-pause</b></li> <li><b>out</b></li> <li><b>private-key</b></li> <li><b>rpc-certificate</b></li> <li><b>rpc-private-key</b></li> <li><b>save-cookies</b></li> <li><b>save-session</b></li> <li><b>server-stat-if</b></li> <li><b>server-stat-of</b></li> <li><b>torrent-file</b></li>
</ul><p>Note that this expansion occurs even if the above options are used in the command-line. This means that expansion may occur 2 times: first, shell and then aria2c.</p> <h3>dht.dat</h3>
<p>Unless the legacy file paths <b>$HOME/.aria2/dht.dat</b> and <b>$HOME/.aria2/dht6.dat</b> are pointing to existing files, the routing table of IPv4 DHT is saved to the path <b>$XDG_CACHE_HOME/aria2/dht.dat</b> and the routing table of IPv6 DHT is saved to the path <b>$XDG_CACHE_HOME/aria2/dht6.dat</b>.</p> <h3>Netrc</h3>
<p>Netrc support is enabled by default for HTTP(S)/FTP/SFTP. To disable netrc support, specify <b>--no-netrc</b> option. Your .netrc file should have correct permissions(600).</p>
<p>If machine name starts <b>.</b>, aria2 performs domain-match instead of exact match. This is an extension of aria2. For example of domain match, imagine the following .netrc entry:</p> 
<pre>machine .example.org login myid password mypasswd
</pre>
<p><b>aria2.example.org</b> domain-matches <b>.example.org</b> and uses <b>myid</b> and <b>mypasswd</b>.</p>
<p>Some domain-match example follow: <b>example.net</b> does not domain-match <b>.example.org</b>. <b>example.org</b> does not domain-match <b>.example.org</b> because of preceding <b>.</b>. If you want to match <b>example.org</b>, specify <b>example.org</b>.</p> <h3>Control File</h3>
<p>aria2 uses a control file to track the progress of a download. A control file is placed in the same directory as the downloading file and its file name is the file name of downloading file with <b>.aria2</b> appended. For example, if you are downloading file.zip, then the control file should be file.zip.aria2. (There is a exception for this naming convention. If you are downloading a multi torrent, its control file is the &quot;top directory&quot; name of the torrent with <b>.aria2</b> appended. The &quot;top directory&quot; name is a value of &quot;name&quot; key in &quot;info&quot; directory in a torrent file.)</p>
<p>Usually a control file is deleted once download completed. If aria2 decides that download cannot be resumed(for example, when downloading a file from a HTTP server which doesn't support resume), a control file is not created.</p>
<p>Normally if you lose a control file, you cannot resume download. But if you have a torrent or metalink with chunk checksums for the file, you can resume the download without a control file by giving -V option to aria2c in command-line.</p> <h3>Input File</h3>
<p>The input file can contain a list of URIs for aria2 to download. You can specify multiple URIs for a single entity: separate URIs on a single line using the TAB character.</p>
<p>Each line is treated as if it is provided in command-line argument. Therefore they are affected by <b>--force-sequential</b> and <b>--parameterized-uri</b> options.</p>
<p>Since URIs in the input file are directly read by aria2, they must not be quoted with single(<b>'</b>) or double(<b>&quot;</b>) quotation.</p>
<p>Lines starting with <b>#</b> are treated as comments and skipped.</p>
<p>Additionally, the following options can be specified after each line of URIs. These optional lines must start with white space(s).</p> <ul> <li><b>all-proxy</b></li> <li><b>all-proxy-passwd</b></li> <li><b>all-proxy-user</b></li> <li><b>allow-overwrite</b></li> <li><b>allow-piece-length-change</b></li> <li><b>always-resume</b></li> <li><b>async-dns</b></li> <li><b>auto-file-renaming</b></li> <li><b>bt-enable-hook-after-hash-check</b></li> <li><b>bt-enable-lpd</b></li> <li><b>bt-exclude-tracker</b></li> <li><b>bt-external-ip</b></li> <li><b>bt-force-encryption</b></li> <li><b>bt-hash-check-seed</b></li> <li><b>bt-load-saved-metadata</b></li> <li><b>bt-max-peers</b></li> <li><b>bt-metadata-only</b></li> <li><b>bt-min-crypto-level</b></li> <li><b>bt-prioritize-piece</b></li> <li><b>bt-remove-unselected-file</b></li> <li><b>bt-request-peer-speed-limit</b></li> <li><b>bt-require-crypto</b></li> <li><b>bt-save-metadata</b></li> <li><b>bt-seed-unverified</b></li> <li><b>bt-stop-timeout</b></li> <li><b>bt-tracker</b></li> <li><b>bt-tracker-connect-timeout</b></li> <li><b>bt-tracker-interval</b></li> <li><b>bt-tracker-timeout</b></li> <li><b>check-integrity</b></li> <li><b>checksum</b></li> <li><b>conditional-get</b></li> <li><b>connect-timeout</b></li> <li><b>content-disposition-default-utf8</b></li> <li><b>continue</b></li> <li><b>dir</b></li> <li><b>dry-run</b></li>
</ul>

<ul> <li><b>enable-http-keep-alive</b></li> <li><b>enable-http-pipelining</b></li> <li><b>enable-mmap</b></li> <li><b>enable-peer-exchange</b></li> <li><b>file-allocation</b></li> <li><b>follow-metalink</b></li> <li><b>follow-torrent</b></li> <li><b>force-save</b></li> <li><b>ftp-passwd</b></li> <li><b>ftp-pasv</b></li> <li><b>ftp-proxy</b></li> <li><b>ftp-proxy-passwd</b></li> <li><b>ftp-proxy-user</b></li> <li><b>ftp-reuse-connection</b></li> <li><b>ftp-type</b></li> <li><b>ftp-user</b></li> <li><b>gid</b></li> <li><b>hash-check-only</b></li> <li><b>header</b></li> <li><b>http-accept-gzip</b></li> <li><b>http-auth-challenge</b></li> <li><b>http-no-cache</b></li> <li><b>http-passwd</b></li> <li><b>http-proxy</b></li> <li><b>http-proxy-passwd</b></li> <li><b>http-proxy-user</b></li> <li><b>http-user</b></li> <li><b>https-proxy</b></li> <li><b>https-proxy-passwd</b></li> <li><b>https-proxy-user</b></li> <li><b>index-out</b></li> <li><b>lowest-speed-limit</b></li> <li><b>max-connection-per-server</b></li> <li><b>max-download-limit</b></li> <li><b>max-file-not-found</b></li> <li><b>max-mmap-limit</b></li> <li><b>max-resume-failure-tries</b></li>
</ul>

<ul> <li><b>max-tries</b></li> <li><b>max-upload-limit</b></li> <li><b>metalink-base-uri</b></li> <li><b>metalink-enable-unique-protocol</b></li> <li><b>metalink-language</b></li> <li><b>metalink-location</b></li> <li><b>metalink-os</b></li> <li><b>metalink-preferred-protocol</b></li> <li><b>metalink-version</b></li> <li><b>min-split-size</b></li> <li><b>no-file-allocation-limit</b></li> <li><b>no-netrc</b></li> <li><b>no-proxy</b></li> <li><b>out</b></li> <li><b>parameterized-uri</b></li> <li><b>pause</b></li> <li><b>pause-metadata</b></li> <li><b>piece-length</b></li> <li><b>proxy-method</b></li> <li><b>realtime-chunk-checksum</b></li> <li><b>referer</b></li> <li><b>remote-time</b></li> <li><b>remove-control-file</b></li> <li><b>retry-wait</b></li> <li><b>reuse-uri</b></li> <li><b>rpc-save-upload-metadata</b></li> <li><b>seed-ratio</b></li> <li><b>seed-time</b></li> <li><b>select-file</b></li> <li><b>split</b></li> <li><b>ssh-host-key-md</b></li> <li><b>stream-piece-selector</b></li> <li><b>timeout</b></li> <li><b>uri-selector</b></li> <li><b>use-head</b></li> <li><b>user-agent</b></li>
</ul>
<p>These options have exactly same meaning of the ones in the command-line options, but it just applies to the URIs it belongs to. Please note that for options in input file <b>--</b> prefix must be stripped.</p>
<p>For example, the content of uri.txt is:</p> 
<pre>http://server/file.iso http://mirror/file.iso
  dir=/iso_images
  out=file.img
http://foo/bar
</pre>
<p>If aria2 is executed with <b>-i uri.txt -d /tmp</b> options, then <b>file.iso</b> is saved as <b>/iso_images/file.img</b> and it is downloaded from <b>http://server/file.iso</b> and <b>http://mirror/file.iso</b>. The file <b>bar</b> is downloaded from <b>http://foo/bar</b> and saved as <b>/tmp/bar</b>.</p>
<p>In some cases, <b>out</b> parameter has no effect. See note of <b>--out</b> option for the restrictions.</p> <h3>Server Performance Profile</h3>
<p>This section describes the format of server performance profile. The file is plain text and each line has several <b>NAME=VALUE</b> pair, delimited by comma. Currently following NAMEs are recognized:</p> <dl> 
<dt><b><b>host</b></b></dt> 
<dd>Host name of the server. Required.</dd> 
<dt><b><b>protocol</b></b></dt> 
<dd>Protocol for this profile, such as ftp, http. Required.</dd> 
<dt><b><b>dl_speed</b></b></dt> 
<dd>The average download speed observed in the previous download in bytes per sec. Required.</dd> 
<dt><b><b>sc_avg_speed</b></b></dt> 
<dd>The average download speed observed in the previous download in bytes per sec. This value is only updated if the download is done in single connection environment and only used by AdaptiveURISelector. Optional.</dd> 
<dt><b><b>mc_avg_speed</b></b></dt> 
<dd>The average download speed observed in the previous download in bytes per sec. This value is only updated if the download is done in multi connection environment and only used by AdaptiveURISelector. Optional.</dd> 
<dt><b><b>counter</b></b></dt> 
<dd>How many times the server is used. Currently this value is only used by AdaptiveURISelector. Optional.</dd> 
<dt><b><b>last_updated</b></b></dt> 
<dd>Last contact time in GMT with this server, specified in the seconds since the Epoch(00:00:00 on January 1, 1970, UTC). Required.</dd> 
<dt><b><b>status</b></b></dt> 
<dd>ERROR is set when server cannot be reached or out-of-service or timeout occurred. Otherwise, OK is set.</dd>
</dl><p>Those fields must exist in one line. The order of the fields is not significant. You can put pairs other than the above; they are simply ignored.</p>
<p>An example follows:</p> 
<pre>host=localhost, protocol=http, dl_speed=32000, last_updated=1222491640, status=OK
host=localhost, protocol=ftp, dl_speed=0, last_updated=1222491632, status=ERROR
</pre>
<h2>RPC INTERFACE</h2>
<p>aria2 provides JSON-RPC over HTTP and XML-RPC over HTTP interfaces that offer basically the same functionality. aria2 also provides JSON-RPC over WebSocket. JSON-RPC over WebSocket uses the same method signatures and response format as JSON-RPC over HTTP, but additionally provides server-initiated notifications. See JSON-RPC over WebSocket section for more information.</p>
<p>The request path of the JSON-RPC interface (for both over HTTP and over WebSocket) is <b>/jsonrpc</b>. The request path of the XML-RPC interface is <b>/rpc</b>.</p>
<p>The WebSocket URI for JSON-RPC over WebSocket is <b>ws://HOST:PORT/jsonrpc</b>. If you enabled SSL/TLS encryption, use <b>wss://HOST:PORT/jsonrpc</b> instead.</p>
<p>The implemented JSON-RPC is based on JSON-RPC 2.0 &lt;&lt;http://jsonrpc.org/specification&gt;&gt;, and supports HTTP POST and GET (JSONP). The WebSocket transport is an aria2 extension.</p>
<p>The JSON-RPC interface does not support notifications over HTTP, but the RPC server will send notifications over WebSocket. It also does not support floating point numbers. The character encoding must be UTF-8.</p>
<p>When reading the following documentation for JSON-RPC, interpret structs as JSON objects.</p> <h3>Terminology</h3>
<p>GID</p> <p>The GID (or gid) is a key to manage each download. Each download will be assigned a unique GID. The GID is stored as 64-bit binary value in aria2. For RPC access, it is represented as a hex string of 16 characters (e.g., <b>2089b05ecca3d829</b>). Normally, aria2 generates this GID for each download, but the user can specify GIDs manually using the <b>--gid</b> option. When querying downloads by GID, you can specify only the prefix of a GID as long as it is unique among others.</p><h3>RPC authorization secret token</h3>
<p>As of 1.18.4, in addition to HTTP basic authorization, aria2 provides RPC method-level authorization. In a future release, HTTP basic authorization will be removed and RPC method-level authorization will become mandatory.</p>
<p>To use RPC method-level authorization, the user has to specify an RPC secret authorization token using the <b>--rpc-secret</b> option. For each RPC method call, the caller has to include the token prefixed with <b>token:</b>. Even when the <b>--rpc-secret</b> option is not used, if the first parameter in the RPC method is a string and starts with <b>token:</b>, it will removed from the parameter list before the request is being processed.</p>
<p>For example, if the RPC secret authorization token is <b>$$secret$$</b>, calling <i>aria2.addUri</i> RPC method would have to look like this:</p> 
<pre>aria2.addUri(&quot;token:$$secret$$&quot;, [&quot;http://example.org/file&quot;])
</pre>
<p>The <i>system.multicall</i> RPC method is treated specially. Since the XML-RPC specification only allows a single array as a parameter for this method, we don't specify the token in the call. Instead, each nested method call has to provide the token as the first parameter as described above.</p>
<p><b>Note:</b></p> <p>The secret token validation in aria2 is designed to take at least a certain amount of time to mitigate brute-force/dictionary attacks against the RPC interface. Therefore it is recommended to prefer Batch or <i>system.multicall</i> requests when appropriate.</p><p><i>system.listMethods</i> and <i>system.listNotifications</i> can be executed without token. Since they just return available methods/notifications, they do not alter anything, they're safe without secret token.</p>
<h3>Methods</h3>
<p>All code examples are compatible with the Python 2.7 interpreter. For information on the <i>secret</i> parameter, see RPC authorization secret token.</p> <dl> 
<dt><b>aria2.addUri([secret], uris[, options[, position]])</b></dt> 
<dd>This method adds a new download. <i>uris</i> is an array of HTTP/FTP/SFTP/BitTorrent URIs (strings) pointing to the same resource. If you mix URIs pointing to different resources, then the download may fail or be corrupted without aria2 complaining. When adding BitTorrent Magnet URIs, <i>uris</i> must have only one element and it should be BitTorrent Magnet URI. <i>options</i> is a struct and its members are pairs of option name and value. See Options below for more details. If <i>position</i> is given, it must be an integer starting from 0. The new download will be inserted at <i>position</i> in the waiting queue. If <i>position</i> is omitted or <i>position</i> is larger than the current size of the queue, the new download is appended to the end of the queue. This method returns the GID of the newly registered download. <p><b>JSON-RPC Example</b></p> <p>The following example adds <b>http://example.org/file</b>:</p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.addUri',
...                       'params':[['http://example.org/file']]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; c.read()
'{&quot;id&quot;:&quot;qwer&quot;,&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;result&quot;:&quot;2089b05ecca3d829&quot;}'
</pre>
<p><b>XML-RPC Example</b></p>
<p>The following example adds <b>http://example.org/file</b>:</p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.addUri(['http://example.org/file'])
'2089b05ecca3d829'
</pre>
<p>The following example adds a new download with two sources and some options:</p> 
<pre>&gt;&gt;&gt; s.aria2.addUri(['http://example.org/file', 'http://mirror/file'],
                    dict(dir=&quot;/tmp&quot;))
'd2703803b52216d1'
</pre>
<p>The following example adds a download and inserts it to the front of the queue:</p> 
<pre>&gt;&gt;&gt; s.aria2.addUri(['http://example.org/file'], {}, 0)
'ca3d829cee549a4d'
</pre>
<dl> 
<dt><b>aria2.addTorrent([secret], torrent[, uris[, options[, position]]])</b></dt> 
<dd>This method adds a BitTorrent download by uploading a &quot;.torrent&quot; file. If you want to add a BitTorrent Magnet URI, use the <b>aria2.addUri()</b> method instead. <i>torrent</i> must be a base64-encoded string containing the contents of the &quot;.torrent&quot; file. <i>uris</i> is an array of URIs (string). <i>uris</i> is used for Web-seeding. For single file torrents, the URI can be a complete URI pointing to the resource; if URI ends with /, name in torrent file is added. For multi-file torrents, name and path in torrent are added to form a URI for each file. <i>options</i> is a struct and its members are pairs of option name and value. See Options below for more details. If <i>position</i> is given, it must be an integer starting from 0. The new download will be inserted at <i>position</i> in the waiting queue. If <i>position</i> is omitted or <i>position</i> is larger than the current size of the queue, the new download is appended to the end of the queue. This method returns the GID of the newly registered download. If <b>--rpc-save-upload-metadata</b> is <b>true</b>, the uploaded data is saved as a file named as the hex string of SHA-1 hash of data plus &quot;.torrent&quot; in the directory specified by <b>--dir</b> option. E.g. a file name might be <b>0a3893293e27ac0490424c06de4d09242215f0a6.torrent</b>. If a file with the same name already exists, it is overwritten! If the file cannot be saved successfully or <b>--rpc-save-upload-metadata</b> is <b>false</b>, the downloads added by this method are not saved by <b>--save-session</b>. <p>The following examples add local file <b>file.torrent</b>.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json, base64
&gt;&gt;&gt; torrent = base64.b64encode(open('file.torrent').read())
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'asdf',
...                       'method':'aria2.addTorrent', 'params':[torrent]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; c.read()
'{&quot;id&quot;:&quot;asdf&quot;,&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;result&quot;:&quot;2089b05ecca3d829&quot;}'
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.addTorrent(xmlrpclib.Binary(open('file.torrent', mode='rb').read()))
'2089b05ecca3d829'
</pre>
<dl> 
<dt><b>aria2.addMetalink([secret], metalink[, options[, position]])</b></dt> 
<dd>This method adds a Metalink download by uploading a &quot;.metalink&quot; file. <i>metalink</i> is a base64-encoded string which contains the contents of the &quot;.metalink&quot; file. <i>options</i> is a struct and its members are pairs of option name and value. See Options below for more details. If <i>position</i> is given, it must be an integer starting from 0. The new download will be inserted at <i>position</i> in the waiting queue. If <i>position</i> is omitted or <i>position</i> is larger than the current size of the queue, the new download is appended to the end of the queue. This method returns an array of GIDs of newly registered downloads. If <b>--rpc-save-upload-metadata</b> is <b>true</b>, the uploaded data is saved as a file named hex string of SHA-1 hash of data plus &quot;.metalink&quot; in the directory specified by <b>--dir</b> option. E.g. a file name might be <b>0a3893293e27ac0490424c06de4d09242215f0a6.metalink</b>. If a file with the same name already exists, it is overwritten! If the file cannot be saved successfully or <b>--rpc-save-upload-metadata</b> is <b>false</b>, the downloads added by this method are not saved by <b>--save-session</b>. <p>The following examples add local file file.meta4.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json, base64
&gt;&gt;&gt; metalink = base64.b64encode(open('file.meta4').read())
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.addMetalink',
...                       'params':[metalink]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; c.read()
'{&quot;id&quot;:&quot;qwer&quot;,&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;result&quot;:[&quot;2089b05ecca3d829&quot;]}'
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.addMetalink(xmlrpclib.Binary(open('file.meta4', mode='rb').read()))
['2089b05ecca3d829']
</pre>
<dl> 
<dt><b>aria2.remove([secret], gid)</b></dt> 
<dd>This method removes the download denoted by <i>gid</i> (string). If the specified download is in progress, it is first stopped. The status of the removed download becomes <b>removed</b>. This method returns GID of removed download. <p>The following examples remove a download with GID#2089b05ecca3d829.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.remove',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; c.read()
'{&quot;id&quot;:&quot;qwer&quot;,&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;result&quot;:&quot;2089b05ecca3d829&quot;}'
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.remove('2089b05ecca3d829')
'2089b05ecca3d829'
</pre>
<dl> 
<dt><b>aria2.forceRemove([secret], gid)</b></dt> 
<dd>This method removes the download denoted by <i>gid</i>. This method behaves just like <b>aria2.remove()</b> except that this method removes the download without performing any actions which take time, such as contacting BitTorrent trackers to unregister the download first.</dd>
</dl><dl> 
<dt><b>aria2.pause([secret], gid)</b></dt> 
<dd>This method pauses the download denoted by <i>gid</i> (string). The status of paused download becomes <b>paused</b>. If the download was active, the download is placed in the front of waiting queue. While the status is <b>paused</b>, the download is not started. To change status to <b>waiting</b>, use the <b>aria2.unpause()</b> method. This method returns GID of paused download.</dd>
</dl><dl> 
<dt><b>aria2.pauseAll([secret])</b></dt> 
<dd>This method is equal to calling <b>aria2.pause()</b> for every active/waiting download. This methods returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.forcePause([secret], gid)</b></dt> 
<dd>This method pauses the download denoted by <i>gid</i>. This method behaves just like <b>aria2.pause()</b> except that this method pauses downloads without performing any actions which take time, such as contacting BitTorrent trackers to unregister the download first.</dd>
</dl><dl> 
<dt><b>aria2.forcePauseAll([secret])</b></dt> 
<dd>This method is equal to calling <b>aria2.forcePause()</b> for every active/waiting download. This methods returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.unpause([secret], gid)</b></dt> 
<dd>This method changes the status of the download denoted by <i>gid</i> (string) from <b>paused</b> to <b>waiting</b>, making the download eligible to be restarted. This method returns the GID of the unpaused download.</dd>
</dl><dl> 
<dt><b>aria2.unpauseAll([secret])</b></dt> 
<dd>This method is equal to calling <b>aria2.unpause()</b> for every paused download. This methods returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.tellStatus([secret], gid[, keys])</b></dt> 
<dd>This method returns the progress of the download denoted by <i>gid</i> (string). <i>keys</i> is an array of strings. If specified, the response contains only keys in the <i>keys</i> array. If <i>keys</i> is empty or omitted, the response contains all keys. This is useful when you just want specific keys and avoid unnecessary transfers. For example, <b>aria2.tellStatus(&quot;2089b05ecca3d829&quot;, [&quot;gid&quot;, &quot;status&quot;])</b> returns the <i>gid</i> and <i>status</i> keys only. The response is a struct and contains following keys. Values are strings.</dd>
</dl> <dl> 
<dt><b><b>gid</b></b></dt> 
<dd>GID of the download.</dd> 
<dt><b><b>status</b></b></dt> 
<dd><b>active</b> for currently downloading/seeding downloads. <b>waiting</b> for downloads in the queue; download is not started. <b>paused</b> for paused downloads. <b>error</b> for downloads that were stopped because of error. <b>complete</b> for stopped and completed downloads. <b>removed</b> for the downloads removed by user.</dd> 
<dt><b><b>totalLength</b></b></dt> 
<dd>Total length of the download in bytes.</dd> 
<dt><b><b>completedLength</b></b></dt> 
<dd>Completed length of the download in bytes.</dd> 
<dt><b><b>uploadLength</b></b></dt> 
<dd>Uploaded length of the download in bytes.</dd> 
<dt><b><b>bitfield</b></b></dt> 
<dd>Hexadecimal representation of the download progress. The highest bit corresponds to the piece at index 0. Any set bits indicate loaded pieces, while unset bits indicate not yet loaded and/or missing pieces. Any overflow bits at the end are set to zero. When the download was not started yet, this key will not be included in the response.</dd> 
<dt><b><b>downloadSpeed</b></b></dt> 
<dd>Download speed of this download measured in bytes/sec.</dd> 
<dt><b><b>uploadSpeed</b></b></dt> 
<dd>Upload speed of this download measured in bytes/sec.</dd> 
<dt><b><b>infoHash</b></b></dt> 
<dd>InfoHash. BitTorrent only.</dd> 
<dt><b><b>numSeeders</b></b></dt> 
<dd>The number of seeders aria2 has connected to. BitTorrent only.</dd> 
<dt><b><b>seeder</b></b></dt> 
<dd><b>true</b> if the local endpoint is a seeder. Otherwise <b>false</b>. BitTorrent only.</dd> 
<dt><b><b>pieceLength</b></b></dt> 
<dd>Piece length in bytes.</dd> 
<dt><b><b>numPieces</b></b></dt> 
<dd>The number of pieces.</dd> 
<dt><b><b>connections</b></b></dt> 
<dd>The number of peers/servers aria2 has connected to.</dd> 
<dt><b><b>errorCode</b></b></dt> 
<dd>The code of the last error for this item, if any. The value is a string. The error codes are defined in the EXIT STATUS section. This value is only available for stopped/completed downloads.</dd> 
<dt><b><b>errorMessage</b></b></dt> 
<dd>The (hopefully) human readable error message associated to <b>errorCode</b>.</dd> 
<dt><b><b>followedBy</b></b></dt> 
<dd>List of GIDs which are generated as the result of this download. For example, when aria2 downloads a Metalink file, it generates downloads described in the Metalink (see the <b>--follow-metalink</b> option). This value is useful to track auto-generated downloads. If there are no such downloads, this key will not be included in the response.</dd> 
<dt><b><b>following</b></b></dt> 
<dd>The reverse link for <b>followedBy</b>. A download included in <b>followedBy</b> has this object's GID in its <b>following</b> value.</dd> 
<dt><b><b>belongsTo</b></b></dt> 
<dd>GID of a parent download. Some downloads are a part of another download. For example, if a file in a Metalink has BitTorrent resources, the downloads of &quot;.torrent&quot; files are parts of that parent. If this download has no parent, this key will not be included in the response.</dd> 
<dt><b><b>dir</b></b></dt> 
<dd>Directory to save files.</dd> 
<dt><b><b>files</b></b></dt> 
<dd>Returns the list of files. The elements of this list are the same structs used in <b>aria2.getFiles()</b> method.</dd> 
<dt><b><b>bittorrent</b></b></dt> 
<dd>Struct which contains information retrieved from the .torrent (file). BitTorrent only. It contains following keys.</dd>
</dl> <dl> 
<dt><b><b>announceList</b></b></dt> 
<dd>List of lists of announce URIs. If the torrent contains <b>announce</b> and no <b>announce-list</b>, <b>announce</b> is converted to the <b>announce-list</b> format.</dd> 
<dt><b><b>comment</b></b></dt> 
<dd>The comment of the torrent. <b>comment.utf-8</b> is used if available.</dd> 
<dt><b><b>creationDate</b></b></dt> 
<dd>The creation time of the torrent. The value is an integer since the epoch, measured in seconds.</dd> 
<dt><b><b>mode</b></b></dt> 
<dd>File mode of the torrent. The value is either <b>single</b> or <b>multi</b>.</dd> 
<dt><b><b>info</b></b></dt> 
<dd>Struct which contains data from Info dictionary. It contains following keys.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>name in info dictionary. <b>name.utf-8</b> is used if available.</dd>
</dl>
<dl> 
<dt><b><b>verifiedLength</b></b></dt> 
<dd>The number of verified number of bytes while the files are being hash checked. This key exists only when this download is being hash checked.</dd> 
<dt><b><b>verifyIntegrityPending</b></b></dt> 
<dd><b>true</b> if this download is waiting for the hash check in a queue. This key exists only when this download is in the queue.</dd>
</dl>
<p><b>JSON-RPC Example</b></p>
<p>The following example gets information about a download with GID#2089b05ecca3d829:</p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.tellStatus',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'bitfield': u'0000000000',
             u'completedLength': u'901120',
             u'connections': u'1',
             u'dir': u'/downloads',
             u'downloadSpeed': u'15158',
             u'files': [{u'index': u'1',
                         u'length': u'34896138',
                         u'completedLength': u'34896138',
                         u'path': u'/downloads/file',
                         u'selected': u'true',
                         u'uris': [{u'status': u'used',
                                    u'uri': u'http://example.org/file'}]}],
             u'gid': u'2089b05ecca3d829',
             u'numPieces': u'34',
             u'pieceLength': u'1048576',
             u'status': u'active',
             u'totalLength': u'34896138',
             u'uploadLength': u'0',
             u'uploadSpeed': u'0'}}
</pre>
<p>The following example gets only specific keys:</p> 
<pre>&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.tellStatus',
...                       'params':['2089b05ecca3d829',
...                                 ['gid',
...                                  'totalLength',
...                                  'completedLength']]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'completedLength': u'5701632',
             u'gid': u'2089b05ecca3d829',
             u'totalLength': u'34896138'}}
</pre>
<p><b>XML-RPC Example</b></p>
<p>The following example gets information about a download with GID#2089b05ecca3d829:</p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.tellStatus('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
{'bitfield': 'ffff80',
 'completedLength': '34896138',
 'connections': '0',
 'dir': '/downloads',
 'downloadSpeed': '0',
 'errorCode': '0',
 'files': [{'index': '1',
            'length': '34896138',
            'completedLength': '34896138',
            'path': '/downloads/file',
            'selected': 'true',
            'uris': [{'status': 'used',
                      'uri': 'http://example.org/file'}]}],
 'gid': '2089b05ecca3d829',
 'numPieces': '17',
 'pieceLength': '2097152',
 'status': 'complete',
 'totalLength': '34896138',
 'uploadLength': '0',
 'uploadSpeed': '0'}
</pre>
<p>The following example gets only specific keys:</p> 
<pre>&gt;&gt;&gt; r = s.aria2.tellStatus('2089b05ecca3d829', ['gid', 'totalLength', 'completedLength'])
&gt;&gt;&gt; pprint(r)
{'completedLength': '34896138', 'gid': '2089b05ecca3d829', 'totalLength': '34896138'}
</pre>
<dl> 
<dt><b>aria2.getUris([secret], gid)</b></dt> 
<dd>This method returns the URIs used in the download denoted by <i>gid</i> (string). The response is an array of structs and it contains following keys. Values are string.</dd>
</dl> <dl> 
<dt><b><b>uri</b></b></dt> 
<dd>URI</dd> 
<dt><b><b>status</b></b></dt> 
<dd>'used' if the URI is in use. 'waiting' if the URI is still waiting in the queue.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getUris',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [{u'status': u'used',
              u'uri': u'http://example.org/file'}]}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getUris('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
[{'status': 'used', 'uri': 'http://example.org/file'}]
</pre>
<dl> 
<dt><b>aria2.getFiles([secret], gid)</b></dt> 
<dd>This method returns the file list of the download denoted by <i>gid</i> (string). The response is an array of structs which contain following keys. Values are strings.</dd>
</dl> <dl> 
<dt><b><b>index</b></b></dt> 
<dd>Index of the file, starting at 1, in the same order as files appear in the multi-file torrent.</dd> 
<dt><b><b>path</b></b></dt> 
<dd>File path.</dd> 
<dt><b><b>length</b></b></dt> 
<dd>File size in bytes.</dd> 
<dt><b><b>completedLength</b></b></dt> 
<dd>Completed length of this file in bytes. Please note that it is possible that sum of <b>completedLength</b> is less than the <b>completedLength</b> returned by the <b>aria2.tellStatus()</b> method. This is because <b>completedLength</b> in <b>aria2.getFiles()</b> only includes completed pieces. On the other hand, <b>completedLength</b> in <b>aria2.tellStatus()</b> also includes partially completed pieces.</dd> 
<dt><b><b>selected</b></b></dt> 
<dd><b>true</b> if this file is selected by <b>--select-file</b> option. If <b>--select-file</b> is not specified or this is single-file torrent or not a torrent download at all, this value is always <b>true</b>. Otherwise <b>false</b>.</dd> 
<dt><b><b>uris</b></b></dt> 
<dd>Returns a list of URIs for this file. The element type is the same struct used in the <b>aria2.getUris()</b> method.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getFiles',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [{u'index': u'1',
              u'length': u'34896138',
              u'completedLength': u'34896138',
              u'path': u'/downloads/file',
              u'selected': u'true',
              u'uris': [{u'status': u'used',
                         u'uri': u'http://example.org/file'}]}]}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getFiles('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
[{'index': '1',
  'length': '34896138',
  'completedLength': '34896138',
  'path': '/downloads/file',
  'selected': 'true',
  'uris': [{'status': 'used',
            'uri': 'http://example.org/file'}]}]
</pre>
<dl> 
<dt><b>aria2.getPeers([secret], gid)</b></dt> 
<dd>This method returns a list peers of the download denoted by <i>gid</i> (string). This method is for BitTorrent only. The response is an array of structs and contains the following keys. Values are strings.</dd>
</dl> <dl> 
<dt><b><b>peerId</b></b></dt> 
<dd>Percent-encoded peer ID.</dd> 
<dt><b><b>ip</b></b></dt> 
<dd>IP address of the peer.</dd> 
<dt><b><b>port</b></b></dt> 
<dd>Port number of the peer.</dd> 
<dt><b><b>bitfield</b></b></dt> 
<dd>Hexadecimal representation of the download progress of the peer. The highest bit corresponds to the piece at index 0. Set bits indicate the piece is available and unset bits indicate the piece is missing. Any spare bits at the end are set to zero.</dd> 
<dt><b><b>amChoking</b></b></dt> 
<dd><b>true</b> if aria2 is choking the peer. Otherwise <b>false</b>.</dd> 
<dt><b><b>peerChoking</b></b></dt> 
<dd><b>true</b> if the peer is choking aria2. Otherwise <b>false</b>.</dd> 
<dt><b><b>downloadSpeed</b></b></dt> 
<dd>Download speed (byte/sec) that this client obtains from the peer.</dd> 
<dt><b><b>uploadSpeed</b></b></dt> 
<dd>Upload speed(byte/sec) that this client uploads to the peer.</dd> 
<dt><b><b>seeder</b></b></dt> 
<dd><b>true</b> if this peer is a seeder. Otherwise <b>false</b>.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getPeers',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [{u'amChoking': u'true',
              u'bitfield': u'ffffffffffffffffffffffffffffffffffffffff',
              u'downloadSpeed': u'10602',
              u'ip': u'10.0.0.9',
              u'peerChoking': u'false',
              u'peerId': u'aria2%2F1%2E10%2E5%2D%87%2A%EDz%2F%F7%E6',
              u'port': u'6881',
              u'seeder': u'true',
              u'uploadSpeed': u'0'},
             {u'amChoking': u'false',
              u'bitfield': u'ffffeff0fffffffbfffffff9fffffcfff7f4ffff',
              u'downloadSpeed': u'8654',
              u'ip': u'10.0.0.30',
              u'peerChoking': u'false',
              u'peerId': u'bittorrent client758',
              u'port': u'37842',
              u'seeder': u'false',
              u'uploadSpeed': u'6890'}]}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getPeers('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
[{'amChoking': 'true',
  'bitfield': 'ffffffffffffffffffffffffffffffffffffffff',
  'downloadSpeed': '10602',
  'ip': '10.0.0.9',
  'peerChoking': 'false',
  'peerId': 'aria2%2F1%2E10%2E5%2D%87%2A%EDz%2F%F7%E6',
  'port': '6881',
  'seeder': 'true',
  'uploadSpeed': '0'},
 {'amChoking': 'false',
  'bitfield': 'ffffeff0fffffffbfffffff9fffffcfff7f4ffff',
  'downloadSpeed': '8654',
  'ip': '10.0.0.30',
  'peerChoking': 'false',
  'peerId': 'bittorrent client758',
  'port': '37842',
  'seeder': 'false,
  'uploadSpeed': '6890'}]
</pre>
<dl> 
<dt><b>aria2.getServers([secret], gid)</b></dt> 
<dd>This method returns currently connected HTTP(S)/FTP/SFTP servers of the download denoted by <i>gid</i> (string). The response is an array of structs and contains the following keys. Values are strings.</dd>
</dl> <dl> 
<dt><b><b>index</b></b></dt> 
<dd>Index of the file, starting at 1, in the same order as files appear in the multi-file metalink.</dd> 
<dt><b><b>servers</b></b></dt> 
<dd>A list of structs which contain the following keys.</dd>
</dl> <dl> 
<dt><b><b>uri</b></b></dt> 
<dd>Original URI.</dd> 
<dt><b><b>currentUri</b></b></dt> 
<dd>This is the URI currently used for downloading. If redirection is involved, currentUri and uri may differ.</dd> 
<dt><b><b>downloadSpeed</b></b></dt> 
<dd>Download speed (byte/sec)</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getServers',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [{u'index': u'1',
              u'servers': [{u'currentUri': u'http://example.org/file',
                            u'downloadSpeed': u'10467',
                            u'uri': u'http://example.org/file'}]}]}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getServers('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
[{'index': '1',
  'servers': [{'currentUri': 'http://example.org/dl/file',
               'downloadSpeed': '20285',
               'uri': 'http://example.org/file'}]}]
</pre>
<dl> 
<dt><b>aria2.tellActive([secret][, keys])</b></dt> 
<dd>This method returns a list of active downloads. The response is an array of the same structs as returned by the <b>aria2.tellStatus()</b> method. For the <i>keys</i> parameter, please refer to the <b>aria2.tellStatus()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.tellWaiting([secret], offset, num[, keys])</b></dt> 
<dd>This method returns a list of waiting downloads, including paused ones. <i>offset</i> is an integer and specifies the offset from the download waiting at the front. <i>num</i> is an integer and specifies the max. number of downloads to be returned. For the <i>keys</i> parameter, please refer to the <b>aria2.tellStatus()</b> method. <p>If <i>offset</i> is a positive integer, this method returns downloads in the range of [<i>offset</i>, <i>offset</i> + <i>num</i>).</p> <p><i>offset</i> can be a negative integer. <i>offset</i> == -1 points last download in the waiting queue and <i>offset</i> == -2 points the download before the last download, and so on. Downloads in the response are in reversed order then.</p> <p>For example, imagine three downloads &quot;A&quot;,&quot;B&quot; and &quot;C&quot; are waiting in this order. <b>aria2.tellWaiting(0, 1)</b> returns <b>[&quot;A&quot;]</b>. <b>aria2.tellWaiting(1, 2)</b> returns <b>[&quot;B&quot;, &quot;C&quot;]</b>. <b>aria2.tellWaiting(-1, 2)</b> returns <b>[&quot;C&quot;, &quot;B&quot;]</b>.</p> <p>The response is an array of the same structs as returned by <b>aria2.tellStatus()</b> method.</p> </dd>
</dl><dl> 
<dt><b>aria2.tellStopped([secret], offset, num[, keys])</b></dt> 
<dd>This method returns a list of stopped downloads. <i>offset</i> is an integer and specifies the offset from the least recently stopped download. <i>num</i> is an integer and specifies the max. number of downloads to be returned. For the <i>keys</i> parameter, please refer to the <b>aria2.tellStatus()</b> method. <p><i>offset</i> and <i>num</i> have the same semantics as described in the <b>aria2.tellWaiting()</b> method.</p> <p>The response is an array of the same structs as returned by the <b>aria2.tellStatus()</b> method.</p> </dd>
</dl><dl> 
<dt><b>aria2.changePosition([secret], gid, pos, how)</b></dt> 
<dd>This method changes the position of the download denoted by <i>gid</i> in the queue. <i>pos</i> is an integer. <i>how</i> is a string. If <i>how</i> is <b>POS_SET</b>, it moves the download to a position relative to the beginning of the queue. If <i>how</i> is <b>POS_CUR</b>, it moves the download to a position relative to the current position. If <i>how</i> is <b>POS_END</b>, it moves the download to a position relative to the end of the queue. If the destination position is less than 0 or beyond the end of the queue, it moves the download to the beginning or the end of the queue respectively. The response is an integer denoting the resulting position. <p>For example, if GID#2089b05ecca3d829 is currently in position 3, <b>aria2.changePosition('2089b05ecca3d829', -1, 'POS_CUR')</b> will change its position to 2. Additionally <b>aria2.changePosition('2089b05ecca3d829', 0, 'POS_SET')</b> will change its position to 0 (the beginning of the queue).</p> <p>The following examples move the download GID#2089b05ecca3d829 to the front of the queue.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.changePosition',
...                       'params':['2089b05ecca3d829', 0, 'POS_SET']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': 0}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.changePosition('2089b05ecca3d829', 0, 'POS_SET')
0
</pre>
<dl> 
<dt><b>aria2.changeUri([secret], gid, fileIndex, delUris, addUris[, position])</b></dt> 
<dd>This method removes the URIs in <i>delUris</i> from and appends the URIs in <i>addUris</i> to download denoted by <i>gid</i>. <i>delUris</i> and <i>addUris</i> are lists of strings. A download can contain multiple files and URIs are attached to each file. <i>fileIndex</i> is used to select which file to remove/attach given URIs. <i>fileIndex</i> is 1-based. <i>position</i> is used to specify where URIs are inserted in the existing waiting URI list. <i>position</i> is 0-based. When <i>position</i> is omitted, URIs are appended to the back of the list. This method first executes the removal and then the addition. <i>position</i> is the position after URIs are removed, not the position when this method is called. When removing an URI, if the same URIs exist in download, only one of them is removed for each URI in <i>delUris</i>. In other words, if there are three URIs <b>http://example.org/aria2</b> and you want remove them all, you have to specify (at least) 3 <b>http://example.org/aria2</b> in <i>delUris</i>. This method returns a list which contains two integers. The first integer is the number of URIs deleted. The second integer is the number of URIs added. <p>The following examples add the URI <b>http://example.org/file</b> to the file whose index is <b>1</b> and belongs to the download GID#2089b05ecca3d829.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.changeUri',
...                       'params':['2089b05ecca3d829', 1, [],
                                    ['http://example.org/file']]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': [0, 1]}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.changeUri('2089b05ecca3d829', 1, [],
                      ['http://example.org/file'])
[0, 1]
</pre>
<dl> 
<dt><b>aria2.getOption([secret], gid)</b></dt> 
<dd>This method returns options of the download denoted by <i>gid</i>. The response is a struct where keys are the names of options. The values are strings. Note that this method does not return options which have no default value and have not been set on the command-line, in configuration files or RPC methods. <p>The following examples get options of the download GID#2089b05ecca3d829.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getOption',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'allow-overwrite': u'false',
             u'allow-piece-length-change': u'false',
             u'always-resume': u'true',
             u'async-dns': u'true',
 ...
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getOption('2089b05ecca3d829')
&gt;&gt;&gt; pprint(r)
{'allow-overwrite': 'false',
 'allow-piece-length-change': 'false',
 'always-resume': 'true',
 'async-dns': 'true',
 ....
</pre>
<dl> 
<dt><b>aria2.changeOption([secret], gid, options)</b></dt> 
<dd>This method changes options of the download denoted by <i>gid</i> (string) dynamically. <i>options</i> is a struct. The options listed in Input File subsection are available, <b>except</b> for following options:</dd>
</dl> <ul> <li><b>dry-run</b></li> <li><b>metalink-base-uri</b></li> <li><b>parameterized-uri</b></li> <li><b>pause</b></li> <li><b>piece-length</b></li> <li><b>rpc-save-upload-metadata</b></li>
</ul>
<p>Except for the following options, changing the other options of active download makes it restart (restart itself is managed by aria2, and no user intervention is required):</p> <ul> <li><b>bt-max-peers</b></li> <li><b>bt-request-peer-speed-limit</b></li> <li><b>bt-remove-unselected-file</b></li> <li><b>force-save</b></li> <li><b>max-download-limit</b></li> <li><b>max-upload-limit</b></li>
</ul>
<p>This method returns <b>OK</b> for success.</p>
<p>The following examples set the <b>max-download-limit</b> option to <b>20K</b> for the download GID#2089b05ecca3d829.</p>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.changeOption',
...                       'params':['2089b05ecca3d829',
...                                 {'max-download-limit':'10K'}]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': u'OK'}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.changeOption('2089b05ecca3d829', {'max-download-limit':'20K'})
'OK'
</pre>
<dl> 
<dt><b>aria2.getGlobalOption([secret])</b></dt> 
<dd>This method returns the global options. The response is a struct. Its keys are the names of options. Values are strings. Note that this method does not return options which have no default value and have not been set on the command-line, in configuration files or RPC methods. Because global options are used as a template for the options of newly added downloads, the response contains keys returned by the <b>aria2.getOption()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.changeGlobalOption([secret], options)</b></dt> 
<dd>This method changes global options dynamically. <i>options</i> is a struct. The following options are available:</dd>
</dl> <ul> <li><b>bt-max-open-files</b></li> <li><b>download-result</b></li> <li><b>keep-unfinished-download-result</b></li> <li><b>log</b></li> <li><b>log-level</b></li> <li><b>max-concurrent-downloads</b></li> <li><b>max-download-result</b></li> <li><b>max-overall-download-limit</b></li> <li><b>max-overall-upload-limit</b></li> <li><b>optimize-concurrent-downloads</b></li> <li><b>save-cookies</b></li> <li><b>save-session</b></li> <li><b>server-stat-of</b></li>
</ul>
<p>In addition, options listed in the Input File subsection are available, <b>except</b> for following options: <b>checksum</b>, <b>index-out</b>, <b>out</b>, <b>pause</b> and <b>select-file</b>.</p>
<p>With the <b>log</b> option, you can dynamically start logging or change log file. To stop logging, specify an empty string(&quot;&quot;) as the parameter value. Note that log file is always opened in append mode. This method returns <b>OK</b> for success.</p><dl> 
<dt><b>aria2.getGlobalStat([secret])</b></dt> 
<dd>This method returns global statistics such as the overall download and upload speeds. The response is a struct and contains the following keys. Values are strings.</dd>
</dl> <dl> 
<dt><b><b>downloadSpeed</b></b></dt> 
<dd>Overall download speed (byte/sec).</dd> 
<dt><b><b>uploadSpeed</b></b></dt> 
<dd>Overall upload speed(byte/sec).</dd> 
<dt><b><b>numActive</b></b></dt> 
<dd>The number of active downloads.</dd> 
<dt><b><b>numWaiting</b></b></dt> 
<dd>The number of waiting downloads.</dd> 
<dt><b><b>numStopped</b></b></dt> 
<dd>The number of stopped downloads in the current session. This value is capped by the <b>--max-download-result</b> option.</dd> 
<dt><b><b>numStoppedTotal</b></b></dt> 
<dd>The number of stopped downloads in the current session and <i>not</i> capped by the <b>--max-download-result</b> option.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getGlobalStat'})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'downloadSpeed': u'21846',
             u'numActive': u'2',
             u'numStopped': u'0',
             u'numWaiting': u'0',
             u'uploadSpeed': u'0'}}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getGlobalStat()
&gt;&gt;&gt; pprint(r)
{'downloadSpeed': '23136',
 'numActive': '2',
 'numStopped': '0',
 'numWaiting': '0',
 'uploadSpeed': '0'}
</pre>
<dl> 
<dt><b>aria2.purgeDownloadResult([secret])</b></dt> 
<dd>This method purges completed/error/removed downloads to free memory. This method returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.removeDownloadResult([secret], gid)</b></dt> 
<dd>This method removes a completed/error/removed download denoted by <i>gid</i> from memory. This method returns <b>OK</b> for success. <p>The following examples remove the download result of the download GID#2089b05ecca3d829.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.removeDownloadResult',
...                       'params':['2089b05ecca3d829']})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': u'OK'}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.removeDownloadResult('2089b05ecca3d829')
'OK'
</pre>
<dl> 
<dt><b>aria2.getVersion([secret])</b></dt> 
<dd>This method returns the version of aria2 and the list of enabled features. The response is a struct and contains following keys.</dd>
</dl> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>Version number of aria2 as a string.</dd> 
<dt><b><b>enabledFeatures</b></b></dt> 
<dd>List of enabled features. Each feature is given as a string.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getVersion'})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'enabledFeatures': [u'Async DNS',
                                  u'BitTorrent',
                                  u'Firefox3 Cookie',
                                  u'GZip',
                                  u'HTTPS',
                                  u'Message Digest',
                                  u'Metalink',
                                  u'XML-RPC'],
             u'version': u'1.11.0'}}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; r = s.aria2.getVersion()
&gt;&gt;&gt; pprint(r)
{'enabledFeatures': ['Async DNS',
                     'BitTorrent',
                     'Firefox3 Cookie',
                     'GZip',
                     'HTTPS',
                     'Message Digest',
                     'Metalink',
                     'XML-RPC'],
 'version': '1.11.0'}
</pre>
<dl> 
<dt><b>aria2.getSessionInfo([secret])</b></dt> 
<dd>This method returns session information. The response is a struct and contains following key.</dd>
</dl> <dl> 
<dt><b><b>sessionId</b></b></dt> 
<dd>Session ID, which is generated each time when aria2 is invoked.</dd>
</dl>
<p><b>JSON-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'aria2.getSessionInfo'})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': {u'sessionId': u'cd6a3bc6a1de28eb5bfa181e5f6b916d44af31a9'}}
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.aria2.getSessionInfo()
{'sessionId': 'cd6a3bc6a1de28eb5bfa181e5f6b916d44af31a9'}
</pre>
<dl> 
<dt><b>aria2.shutdown([secret])</b></dt> 
<dd>This method shuts down aria2. This method returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.forceShutdown([secret])</b></dt> 
<dd>This method shuts down <b>aria2()</b>. This method behaves like :func:'aria2.shutdown` without performing any actions which take time, such as contacting BitTorrent trackers to unregister downloads first. This method returns <b>OK</b>.</dd>
</dl><dl> 
<dt><b>aria2.saveSession([secret])</b></dt> 
<dd>This method saves the current session to a file specified by the <b>--save-session</b> option. This method returns <b>OK</b> if it succeeds.</dd>
</dl><dl> 
<dt><b>system.multicall(methods)</b></dt> 
<dd>This methods encapsulates multiple method calls in a single request. <i>methods</i> is an array of structs. The structs contain two keys: <b>methodName</b> and <b>params</b>. <b>methodName</b> is the method name to call and <b>params</b> is array containing parameters to the method call. This method returns an array of responses. The elements will be either a one-item array containing the return value of the method call or a struct of fault element if an encapsulated method call fails. <p>In the following examples, we add 2 downloads. The first one is <b>http://example.org/file</b> and the second one is <b>file.torrent</b>.</p> <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json, base64
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'system.multicall',
...                       'params':[[{'methodName':'aria2.addUri',
...                                   'params':[['http://example.org']]},
...                                  {'methodName':'aria2.addTorrent',
...                                   'params':[base64.b64encode(open('file.torrent').read())]}]]})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': [[u'2089b05ecca3d829'], [u'd2703803b52216d1']]}
</pre>
<p>JSON-RPC additionally supports Batch requests as described in the JSON-RPC 2.0 Specification:</p> 
<pre>&gt;&gt;&gt; jsonreq = json.dumps([{'jsonrpc':'2.0', 'id':'qwer',
...                        'method':'aria2.addUri',
...                        'params':[['http://example.org']]},
...                       {'jsonrpc':'2.0', 'id':'asdf',
...                        'method':'aria2.addTorrent',
...                        'params':[base64.b64encode(open('file.torrent').read())]}])
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
[{u'id': u'qwer', u'jsonrpc': u'2.0', u'result': u'2089b05ecca3d829'},
 {u'id': u'asdf', u'jsonrpc': u'2.0', u'result': u'd2703803b52216d1'}]
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; mc = xmlrpclib.MultiCall(s)
&gt;&gt;&gt; mc.aria2.addUri(['http://example.org/file'])
&gt;&gt;&gt; mc.aria2.addTorrent(xmlrpclib.Binary(open('file.torrent', mode='rb').read()))
&gt;&gt;&gt; r = mc()
&gt;&gt;&gt; tuple(r)
('2089b05ecca3d829', 'd2703803b52216d1')
</pre>
<dl> 
<dt><b>system.listMethods()</b></dt> 
<dd>This method returns all the available RPC methods in an array of string. Unlike other methods, this method does not require secret token. This is safe because this method just returns the available method names. <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'system.listMethods'})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [u'aria2.addUri',
             u'aria2.addTorrent',
...
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.system.listMethods()
['aria2.addUri', 'aria2.addTorrent', ...
</pre>
<dl> 
<dt><b>system.listNotifications()</b></dt> 
<dd>This method returns all the available RPC notifications in an array of string. Unlike other methods, this method does not require secret token. This is safe because this method just returns the available notifications names. <p><b>JSON-RPC Example</b></p> </dd>
</dl> 
<pre>&gt;&gt;&gt; import urllib2, json
&gt;&gt;&gt; from pprint import pprint
&gt;&gt;&gt; jsonreq = json.dumps({'jsonrpc':'2.0', 'id':'qwer',
...                       'method':'system.listNotifications'})
&gt;&gt;&gt; c = urllib2.urlopen('http://localhost:6800/jsonrpc', jsonreq)
&gt;&gt;&gt; pprint(json.loads(c.read()))
{u'id': u'qwer',
 u'jsonrpc': u'2.0',
 u'result': [u'aria2.onDownloadStart',
             u'aria2.onDownloadPause',
...
</pre>
<p><b>XML-RPC Example</b></p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; s.system.listNotifications()
['aria2.onDownloadStart', 'aria2.onDownloadPause', ...
</pre>
<h3>Error Handling</h3>
<p>Over JSON-RPC, aria2 returns a JSON object which contains an error code in <b>code</b> and the error message in <b>message</b>.</p>
<p>Over XML-RPC, aria2 returns <b>faultCode=1</b> and the error message in <b>faultString</b>.</p> <h3>Options</h3>
<p>The same options as for <b>--input-file</b> are available. See the Input File subsection for a complete list of options.</p>
<p>In the option struct, the name element is the option name (without the preceding <b>--</b>) and the value element is the argument as a string.</p> <h3>JSON-RPC Example</h3> 
<pre>{'split':'1', 'http-proxy':'http://proxy/'}
</pre>
<h3>XML-RPC Example</h3> 
<pre>&lt;struct&gt;
  &lt;member&gt;
    &lt;name&gt;split&lt;/name&gt;
    &lt;value&gt;&lt;string&gt;1&lt;/string&gt;&lt;/value&gt;
  &lt;/member&gt;
  &lt;member&gt;
    &lt;name&gt;http-proxy&lt;/name&gt;
    &lt;value&gt;&lt;string&gt;http://proxy/&lt;/string&gt;&lt;/value&gt;
  &lt;/member&gt;
&lt;/struct&gt;
</pre>
<p>The <b>header</b> and <b>index-out</b> options are allowed multiple times on the command-line. Since the name should be unique in a struct (many XML-RPC library implementations use a hash or dict for struct), a single string is not enough. To overcome this limitation, you may use an array as the value as well as a string.</p> <h3>JSON-RPC Example</h3> 
<pre>{'header':['Accept-Language: ja', 'Accept-Charset: utf-8']}
</pre>
<h3>XML-RPC Example</h3> 
<pre>&lt;struct&gt;
  &lt;member&gt;
    &lt;name&gt;header&lt;/name&gt;
    &lt;value&gt;
      &lt;array&gt;
        &lt;data&gt;
          &lt;value&gt;&lt;string&gt;Accept-Language: ja&lt;/string&gt;&lt;/value&gt;
          &lt;value&gt;&lt;string&gt;Accept-Charset: utf-8&lt;/string&gt;&lt;/value&gt;
        &lt;/data&gt;
      &lt;/array&gt;
    &lt;/value&gt;
  &lt;/member&gt;
&lt;/struct&gt;
</pre>
<p>The following example adds a download with two options: <b>dir</b> and <b>header</b>. The <b>header</b> option requires two values, so it uses a list:</p> 
<pre>&gt;&gt;&gt; import xmlrpclib
&gt;&gt;&gt; s = xmlrpclib.ServerProxy('http://localhost:6800/rpc')
&gt;&gt;&gt; opts = dict(dir='/tmp',
...             header=['Accept-Language: ja',
...                     'Accept-Charset: utf-8'])
&gt;&gt;&gt; s.aria2.addUri(['http://example.org/file'], opts)
'1'
</pre>
<h3>JSON-RPC using HTTP GET</h3>
<p>The JSON-RPC interface also supports requests via HTTP GET. The encoding scheme in GET parameters is based on JSON-RPC over HTTP Specification [2008-1-15(RC1)]. The encoding of GET parameters are follows:</p> 
<pre>/jsonrpc?method=METHOD_NAME&amp;id=ID&amp;params=BASE64_ENCODED_PARAMS
</pre>
<p>The <b>method</b> and <b>id</b> are always treated as JSON string and their encoding must be UTF-8.</p>
<p>For example, The encoded string of <b>aria2.tellStatus('2089b05ecca3d829')</b> with <b>id='foo'</b> looks like this:</p> 
<pre>/jsonrpc?method=aria2.tellStatus&amp;id=foo&amp;params=WyIyMDg5YjA1ZWNjYTNkODI5Il0%3D
</pre>
<p>The <b>params</b> parameter is Base64-encoded JSON array which usually appears in <b>params</b> attribute in JSON-RPC request object. In the above example, the params is <b>[&quot;2089b05ecca3d829&quot;]</b>, therefore:</p> 
<pre>[&quot;2089b05ecca3d829&quot;] --(Base64)--&gt; WyIyMDg5YjA1ZWNjYTNkODI5Il0=
             --(Percent Encode)--&gt; WyIyMDg5YjA1ZWNjYTNkODI5Il0%3D
</pre>
<p>The JSON-RPC interface also supports JSONP. You can specify the callback function in the <b>jsoncallback</b> parameter:</p> 
<pre>/jsonrpc?method=aria2.tellStatus&amp;id=foo&amp;params=WyIyMDg5YjA1ZWNjYTNkODI5Il0%3D&amp;jsoncallback=cb
</pre>
<p>For Batch requests, the <b>method</b> and <b>id</b> parameters must not be specified. The whole request must be specified in the <b>params</b> parameter. For example, a Batch request:</p> 
<pre>[{'jsonrpc':'2.0', 'id':'qwer', 'method':'aria2.getVersion'},
 {'jsonrpc':'2.0', 'id':'asdf', 'method':'aria2.tellActive'}]
</pre>
<p>must be encoded like this:</p> 
<pre>/jsonrpc?params=W3sianNvbnJwYyI6ICIyLjAiLCAiaWQiOiAicXdlciIsICJtZXRob2QiOiAiYXJpYTIuZ2V0VmVyc2lvbiJ9LCB7Impzb25ycGMiOiAiMi4wIiwgImlkIjogImFzZGYiLCAibWV0aG9kIjogImFyaWEyLnRlbGxBY3RpdmUifV0%3D
</pre>
<h3>JSON-RPC over WebSocket</h3>
<p>JSON-RPC over WebSocket uses same method signatures and response format as JSON-RPC over HTTP. The supported WebSocket version is 13 which is detailed in <b>RFC 6455</b> &lt;https://datatracker.ietf.org/doc/html/rfc6455.html&gt;.</p>
<p>To send a RPC request to the RPC server, send a serialized JSON string in a Text frame. The response from the RPC server is delivered also in a Text frame.</p> <h3>Notifications</h3>
<p>The RPC server might send notifications to the client. Notifications is unidirectional, therefore the client which receives the notification must not respond to it. The method signature of a notification is much like a normal method request but lacks the id key. The value of the params key is the data which this notification carries. The format of the value varies depending on the notification method. Following notification methods are defined.</p> <dl> 
<dt><b>aria2.onDownloadStart(event)</b></dt> 
<dd>This notification will be sent when a download is started. The <i>event</i> is of type struct and it contains following keys. The value type is string.</dd>
</dl> <dl> 
<dt><b><b>gid</b></b></dt> 
<dd>GID of the download.</dd>
</dl>
<dl> 
<dt><b>aria2.onDownloadPause(event)</b></dt> 
<dd>This notification will be sent when a download is paused. The <i>event</i> is the same struct as the <i>event</i> argument of <b>aria2.onDownloadStart()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.onDownloadStop(event)</b></dt> 
<dd>This notification will be sent when a download is stopped by the user. The <i>event</i> is the same struct as the <i>event</i> argument of <b>aria2.onDownloadStart()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.onDownloadComplete(event)</b></dt> 
<dd>This notification will be sent when a download is complete. For BitTorrent downloads, this notification is sent when the download is complete and seeding is over. The <i>event</i> is the same struct of the <i>event</i> argument of <b>aria2.onDownloadStart()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.onDownloadError(event)</b></dt> 
<dd>This notification will be sent when a download is stopped due to an error. The <i>event</i> is the same struct as the <i>event</i> argument of <b>aria2.onDownloadStart()</b> method.</dd>
</dl><dl> 
<dt><b>aria2.onBtDownloadComplete(event)</b></dt> 
<dd>This notification will be sent when a torrent download is complete but seeding is still going on. The <i>event</i> is the same struct as the <i>event</i> argument of <b>aria2.onDownloadStart()</b> method.</dd>
</dl><h3>Sample XML-RPC Client Code</h3>
<p>The following Ruby script adds <b>http://localhost/aria2.tar.bz2</b> to aria2c (running on localhost) with option <b>--dir=/downloads</b> and prints the RPC response:</p> 
<pre>#!/usr/bin/env ruby
require 'xmlrpc/client'
require 'pp'
client=XMLRPC::Client.new2(&quot;http://localhost:6800/rpc&quot;)
options={ &quot;dir&quot; =&gt; &quot;/downloads&quot; }
result=client.call(&quot;aria2.addUri&quot;, [ &quot;http://localhost/aria2.tar.bz2&quot; ], options)
pp result
</pre>
<p>If you are a Python lover, you can use xmlrpclib (Python3 uses xmlrpc.client instead) to interact with aria2:</p> 
<pre>import xmlrpclib
from pprint import pprint
s = xmlrpclib.ServerProxy(&quot;http://localhost:6800/rpc&quot;)
r = s.aria2.addUri([&quot;http://localhost/aria2.tar.bz2&quot;], {&quot;dir&quot;:&quot;/downloads&quot;})
pprint(r)
</pre>
<h2>MISC</h2> <h3>Console Readout</h3>
<p>While downloading files, aria2 prints a readout to the console to show the progress of the downloads. The console readout looks like this:</p> 
<pre>[#2089b0 400.0KiB/33.2MiB(1%) CN:1 DL:115.7KiB ETA:4m51s]
</pre>
<p>This section describes what these numbers and strings mean.</p> <dl> 
<dt><b><b>#NNNNNN</b></b></dt> 
<dd>The first 6 characters of the GID as a hex string. The GID is an unique ID for each download, internal to aria2. The GID is particularly useful when interacting with aria2 using the RPC interface.</dd> 
<dt><b><b>X/Y(Z%)</b></b></dt> 
<dd>Completed length, the total file length and its progress. If <b>--select-file</b> is used, this is the sum of selected files.</dd> 
<dt><b><b>SEED</b></b></dt> 
<dd>Share ratio when the aria2 is seeding a finished torrent.</dd> 
<dt><b><b>CN</b></b></dt> 
<dd>The number of connections aria2 has established.</dd> 
<dt><b><b>SD</b></b></dt> 
<dd>The number of seeders aria2 is connected to.</dd> 
<dt><b><b>DL</b></b></dt> 
<dd>Download speed (bytes per second).</dd> 
<dt><b><b>UL</b></b></dt> 
<dd>Upload speed (bytes per second) and the number of uploaded bytes.</dd> 
<dt><b><b>ETA</b></b></dt> 
<dd>Expected time to finish the download.</dd>
</dl><p>When more than one download is in progress, some of the information described above will be omitted in order to show information for several downloads. And the overall download and upload speeds are shown at the beginning of the line.</p>
<p>When aria2 is allocating file space or validating checksums, it additionally prints the progress of these operations:</p> <dl> 
<dt><b>FileAlloc</b></dt> 
<dd>GID, already allocated length and total length in bytes.</dd> 
<dt><b>Checksum</b></dt> 
<dd>GID, already validated length and total length in bytes.</dd>
</dl><h2>EXAMPLE</h2> <h3>HTTP/FTP Segmented Downloads</h3> <h3>Download a file</h3> 
<pre>$ aria2c &quot;http://host/file.zip&quot;
</pre>
<p><b>Note:</b></p> <p>To stop a download, press <b>Ctrl</b>-<b>C</b>. You can resume the transfer by running aria2c with the same argument in the same directory. You can change URIs as long as they are pointing to the same file.</p><h3>Download a file from two different HTTP servers</h3> 
<pre>$ aria2c &quot;http://host/file.zip&quot; &quot;http://mirror/file.zip&quot;
</pre>
<h3>Download a file from one host using multiple connections</h3> 
<pre>$ aria2c -x2 -k1M &quot;http://host/file.zip&quot;
</pre>
<p><b>Note:</b></p> <p>The -x option specified the number of allowed connections, while the -k option specified the size of chunks.</p><h3>Download a file from HTTP and FTP servers at the same time</h3> 
<pre>$ aria2c &quot;http://host1/file.zip&quot; &quot;ftp://host2/file.zip&quot;
</pre>
<h3>Download files listed in a text file concurrently</h3> 
<pre>$ aria2c -ifiles.txt -j2
</pre>
<p><b>Note:</b></p> <p>-j option specifies the number of parallel downloads.</p><h3>Using a proxy</h3>
<p>For HTTP:</p> 
<pre>$ aria2c --http-proxy=&quot;http://proxy:8080&quot; &quot;http://host/file&quot;
</pre>

<pre>$ aria2c --http-proxy=&quot;http://proxy:8080&quot; --no-proxy=&quot;localhost,127.0.0.1,192.168.0.0/16&quot; &quot;http://host/file&quot;
</pre>
<p>For FTP:</p> 
<pre>$ aria2c --ftp-proxy=&quot;http://proxy:8080&quot; &quot;ftp://host/file&quot;
</pre>
<p><b>Note:</b></p> <p>See <b>--http-proxy</b>, <b>--https-proxy</b>, <b>--ftp-proxy</b>, <b>--all-proxy</b> and <b>--no-proxy</b> for details. You can specify proxy in the environment variables. See ENVIRONMENT section.</p><h3>Using a Proxy with authorization</h3> 
<pre>$ aria2c --http-proxy=&quot;http://username:password@proxy:8080&quot; &quot;http://host/file&quot;
</pre>

<pre>$ aria2c --http-proxy=&quot;http://proxy:8080&quot; --http-proxy-user=&quot;username&quot; --http-proxy-passwd=&quot;password&quot; &quot;http://host/file&quot;
</pre>
<h3>Metalink Download</h3> <h3>Download files with remote Metalink</h3> 
<pre>$ aria2c --follow-metalink=mem &quot;http://host/file.metalink&quot;
</pre>
<h3>Download using a local metalink file</h3> 
<pre>$ aria2c -p --lowest-speed-limit=4000 file.metalink
</pre>
<p><b>Note:</b></p> <p>To stop a download, press <b>Ctrl</b>-<b>C</b>. You can resume the transfer by running aria2c with the same argument in the same directory.</p><h3>Download several local metalink files</h3> 
<pre>$ aria2c -j2 file1.metalink file2.metalink
</pre>
<h3>Download only selected files</h3> 
<pre>$ aria2c --select-file=1-4,8 file.metalink
</pre>
<p><b>Note:</b></p> <p>The index is printed to the console using -S option.</p><h3>Download a file using a local metalink file with user preference</h3> 
<pre>$ aria2c --metalink-location=jp,us --metalink-version=1.1 --metalink-language=en-US file.metalink
</pre>
<h3>BitTorrent Download</h3> <h3>Download files using a remote BitTorrent file</h3> 
<pre>$ aria2c --follow-torrent=mem &quot;http://host/file.torrent&quot;
</pre>
<h3>Download using a local torrent file</h3> 
<pre>$ aria2c --max-upload-limit=40K file.torrent
</pre>
<p><b>Note:</b></p> <p>--max-upload-limit specifies the max of upload rate.</p><p><b>Note:</b></p> <p>To stop a download, press <b>Ctrl</b>-<b>C</b>. You can resume the transfer later by running aria2c with the same argument in the same directory.</p><h3>Download using BitTorrent Magnet URI</h3> 
<pre>$ aria2c &quot;magnet:?xt=urn:btih:248D0A1CD08284299DE78D5C1ED359BB46717D8C&amp;dn=aria2&quot;
</pre>
<p><b>Note:</b></p> <p>Don't forget to quote BitTorrent Magnet URIs which include <b>&amp;</b> characters with single(<b>'</b>) or double(<b>&quot;</b>) quotes when specifying URIs on the command-line.</p><h3>Download 2 torrents</h3> 
<pre>$ aria2c -j2 file1.torrent file2.torrent
</pre>
<h3>Download a file via torrent and HTTP/FTP server in parallel</h3> 
<pre>$ aria2c -Ttest.torrent &quot;http://host1/file&quot; &quot;ftp://host2/file&quot;
</pre>
<h3>Only download specific files (usually called &quot;selected download&quot;)</h3> 
<pre>$ aria2c --select-file=1-4,8 file.torrent
</pre>
<p><b>Note:</b></p> <p>The index is printed to the console using -S option.</p><h3>Download a .torrent file, but do not download the torrent</h3> 
<pre>$ aria2c --follow-torrent=false &quot;http://host/file.torrent&quot;
</pre>
<h3>Specify the output file name</h3>
<p>To specify the output file name for BitTorrent downloads, you need to know the index of file in the torrent (see <b>--show-files</b>). For example, the output looks like this:</p> 
<pre>idx|path/length
===+======================
  1|dist/base-2.6.18.iso
   |99.9MiB
---+----------------------
  2|dist/driver-2.6.18.iso
   |169.0MiB
---+----------------------
</pre>
<p>To save 'dist/base-2.6.18.iso' in '/tmp/mydir/base.iso' and 'dist/driver-2.6.18.iso' in '/tmp/dir/driver.iso', use the following command:</p> 
<pre>$ aria2c --dir=/tmp --index-out=1=mydir/base.iso --index-out=2=dir/driver.iso file.torrent
</pre>
<h3>Change the listening ports for incoming peer connections</h3> 
<pre>$ aria2c --listen-port=7000-7001,8000 file.torrent
</pre>
<p><b>Note:</b></p> <p>Since aria2 doesn't configure firewalls or routers for port forwarding, it's up to you to do so manually.</p><h3>Specify conditions to stop seeding after torrent downloads finish</h3> 
<pre>$ aria2c --seed-time=120 --seed-ratio=1.0 file.torrent
</pre>
<p><b>Note:</b></p> <p>In the above example, the program stops seeding after 120 minutes since download completed or seed ratio reaches 1.0.</p><h3>Throttle upload speed</h3> 
<pre>$ aria2c --max-upload-limit=100K file.torrent
</pre>
<h3>Enable IPv4 DHT</h3> 
<pre>$ aria2c --enable-dht --dht-listen-port=6881 file.torrent
</pre>
<p><b>Note:</b></p> <p>DHT uses UDP. Since aria2 doesn't configure firewalls or routers for port forwarding, it's up to you to do it manually.</p><h3>Enable IPv6 DHT</h3> 
<pre>$ aria2c --enable-dht6 --dht-listen-port=6881 --dht-listen-addr6=YOUR_GLOBAL_UNICAST_IPV6_ADDR
</pre>
<p><b>Note:</b></p> <p>aria2 uses the same ports as IPv4 for IPv6.</p><h3>Add and remove tracker URIs</h3>
<p>Ignore all tracker announce URIs defined in file.torrent and use <b>http://tracker1/announce</b> and <b>http://tracker2/announce</b> instead:</p> 
<pre>$ aria2c --bt-exclude-tracker=&quot;*&quot; --bt-tracker=&quot;http://tracker1/announce,http://tracker2/announce&quot; file.torrent
</pre>
<h3>More advanced HTTP features</h3> <h3>Load cookies</h3> 
<pre>$ aria2c --load-cookies=cookies.txt &quot;http://host/file.zip&quot;
</pre>
<p><b>Note:</b></p> <p>You can use Firefox/Mozilla/Chromium's cookie files without modification.</p><h3>Resume download started by web browsers or other programs</h3> 
<pre>$ aria2c -c -s2 &quot;http://host/partiallydownloadedfile.zip&quot;
</pre>
<p><b>Note:</b></p> <p>This will only work when the initial download was not multi-segmented.</p><h3>Client certificate authorization for SSL/TLS</h3>
<p>Specify a PKCS12 file as follows:</p> 
<pre>$ aria2c --certificate=/path/to/mycert.p12
</pre>
<p><b>Note:</b></p> <p>The file specified in <b>--certificate</b> must be contain one PKCS12 encoded certificate and key. The password must be blank.</p><p>Alternatively, if PEM files are supported, use a command like the following:</p> 
<pre>$ aria2c --certificate=/path/to/mycert.pem --private-key=/path/to/mykey.pem https://host/file
</pre>
<p><b>Note:</b></p> <p>The file specified in <b>--private-key</b> must be decrypted; an encrypted key may cause undefined behavior.</p><h3>Verify SSL/TLS servers using given CA certificates</h3> 
<pre>$ aria2c --ca-certificate=/path/to/ca-certificates.crt --check-certificate https://host/file
</pre>
<p><b>Note:</b></p> <p>This option is only available when aria2 was compiled against GnuTLS or OpenSSL. WinTLS and AppleTLS will always use the system certificate store. Instead of <b>`--ca-certificate</b> install the certificate in that store.</p><h3>RPC</h3> <h3>Encrypt RPC traffic with SSL/TLS</h3>
<p>Specify a server PKC12 file:</p> 
<pre>$ aria2c --enable-rpc --rpc-certificate=/path/to/server.p12 --rpc-secure
</pre>
<p><b>Note:</b></p> <p>The file specified in <b>--rpc-certificate</b> must be contain one PKCS12 encoded certificate and key. The password must be blank.</p><p>Alternatively, when PEM files are supported (GnuTLS and OpenSSL), specify the server certificate file and private key file as follows:</p> 
<pre>$ aria2c --enable-rpc --rpc-certificate=/path/to/server.crt --rpc-private-key=/path/to/server.key --rpc-secure
</pre>
<h3>And more advanced features</h3> <h3>Throttle the download speed</h3>
<p>Per-download:</p> 
<pre>$ aria2c --max-download-limit=100K file.metalink
</pre>
<p>Overall:</p> 
<pre>$ aria2c --max-overall-download-limit=100K file.metalink
</pre>
<h3>Repair a damaged download</h3> 
<pre>$ aria2c -V file.metalink
</pre>
<p><b>Note:</b></p> <p>Repairing damaged downloads can be done efficiently when used with BitTorrent or Metalink with chunk checksums.</p><h3>Drop connections if download speed is lower than a specified limit</h3> 
<pre>$ aria2c --lowest-speed-limit=10K file.metalink
</pre>
<h3>Parameterized URI support</h3>
<p>You can specify set of parts:</p> 
<pre>$ aria2c -P &quot;http://{host1,host2,host3}/file.iso&quot;
</pre>
<p>You can specify numeric sequence:</p> 
<pre>$ aria2c -Z -P &quot;http://host/image[000-100].png&quot;
</pre>
<p><b>Note:</b></p> <p>The -Z option is required if the URIs don't point to the same file, such as in the above example.</p><p>You can specify step counter:</p> 
<pre>$ aria2c -Z -P &quot;http://host/image[A-Z:2].png&quot;
</pre>
<h3>Verifying checksums</h3> 
<pre>$ aria2c --checksum=sha-1=0192ba11326fe2298c8cb4de616f4d4140213837 http://example.org/file
</pre>
<h3>Parallel downloads of an arbitrary number of URIs, metalink, torrent</h3> 
<pre>$ aria2c -j3 -Z &quot;http://host/file1&quot; file2.torrent file3.metalink
</pre>
<h3>BitTorrent Encryption</h3>
<p>Encrypt the whole payload using ARC4 (obfuscation):</p> 
<pre>$ aria2c --bt-min-crypto-level=arc4 --bt-require-crypto=true file.torrent
</pre>
<h2>SEE ALSO</h2>
<p>Project Web Site: &lt;https://aria2.github.io/&gt;</p>
<p>Metalink Homepage: &lt;http://www.metalinker.org/&gt;</p>
<p>The Metalink Download Description Format: <b>RFC 5854</b> &lt;https://datatracker.ietf.org/doc/html/rfc5854.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2015 Tatsuhiro Tsujikawa</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
<p>In addition, as a special exception, the copyright holders give permission to link the code of portions of this program with the OpenSSL library under certain conditions as described in each individual source file, and distribute linked combinations including the two. You must obey the GNU General Public License in all respects for all of the code used other than OpenSSL. If you modify file(s) with this exception, you may extend this exception to your version of the file(s), but you are not obligated to do so. If you do not wish to do so, delete this exception statement from your version. If you delete this exception statement from all source files in the program, then also delete it here.</p>
