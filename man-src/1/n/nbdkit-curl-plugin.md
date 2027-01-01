---
title: "nbdkit-curl-plugin(1)"
name: "nbdkit-curl-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-curl-plugin/"
description: "nbdkit-curl-plugin – nbdkit curl plugin (HTTP, FTP and other protocols)"
---

<p>nbdkit-curl-plugin – nbdkit curl plugin (HTTP, FTP and other protocols)</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit -r curl [url=]http://example.com/disk.img</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-curl-plugin&quot; is a plugin for <b>nbdkit</b>(1) which turns content served over HTTP, FTP, and more, into a Network Block Device. It uses a library called libcurl (also known as cURL) to read data from URLs. The exact list of protocols that libcurl can handle depends on how it was compiled, but most versions will handle HTTP, HTTPS, FTP, FTPS and more (see: &quot;curl -V&quot;).</p>
<p><b>Note:</b> This plugin supports writes. However for HTTP, you may not want nbdkit to issue PUT requests to the remote server (which probably doesn't understand them). To force nbdkit to use a readonly connection, pass the <i>-r</i> flag. Using the <i>-r</i> flag also enables NBD multi-conn, which usually performs much better (if the client supports it).</p>
<p>Although this plugin can access SFTP (ie. SSH) servers, it is much better to use <b>nbdkit-ssh-plugin</b>(1). This plugin can be used to access &quot;file:///&quot; URLs, but you should use <b>nbdkit-file-plugin</b>(1) instead.</p> <h2>EXAMPLE</h2>
<pre> nbdkit -r curl http://example.com/disk.img
</pre>
<p>serves the remote disk image as NBD on TCP port 10809 (to control ports and protocols used to serve NBD see <b>nbdkit</b>(1)).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>cainfo=</b>FILENAME</dt> 
<dd>(nbdkit ≥ 1.18) <p>Configure CA bundle for libcurl. See <b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3) for details.</p> <p>Pass empty string in order to not use the default certificate store that libcurl is compiled with.</p> </dd> 
<dt><b>capath=</b>PATH</dt> 
<dd>(nbdkit ≥ 1.18) <p>Set CA certificates directory location for libcurl. See <b><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a></b>(3) for more information.</p> </dd> 
<dt><b>connections=</b>N</dt> 
<dd>(nbdkit ≥ 1.34) <p>Open up to &quot;N&quot; connections to the web server. The default is 16. Connections are shared between all NBD clients, so you may wish to increase this if you expect many simultaneous NBD clients (or a single client using many multi-conn connections).</p> <p>See &quot;NBD CONNECTIONS AND CURL HANDLES&quot; below.</p> </dd> 
<dt><b>cookie=</b>COOKIE</dt> 
 
<dt><b>cookie=+</b>FILENAME</dt> 
 
<dt><b>cookie=-</b></dt> 
 
<dt><b>cookie=-</b>FD</dt> 
<dd>(nbdkit ≥ 1.12) <p>Set a cookie in the request header when connecting to the remote server.</p> <p>A typical example is:</p>  <pre> cookie='vmware_soap_session=&quot;52a01262-bf93-ccce-d379-8dabb3e55560&quot;'
    </pre> <p>This option can be used at most once. It only works for HTTP and HTTPS transports. To set multiple cookies you must concatenate them yourself, eg:</p>  <pre> cookie='name1=content1; name2=content2'
    </pre> <p>See <b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3) for more information about this. The format is quite strict and must consist of &quot;key=value&quot;, each cookie separated by exactly &quot;; &quot; (semicolon and space).</p> <p>If the cookie is used for authentication then passing it on the command line is not secure on shared machines. Use the alternate &quot;+FILENAME&quot; syntax to pass it in a file, &quot;-&quot; to read the cookie interactively, or &quot;-FD&quot; to read it from a file descriptor.</p> </dd> 
<dt><b>cookiefile=</b></dt> 
<dd>(nbdkit ≥ 1.26) <p>Enable cookie processing (eg. when following redirects), starting with an empty list of cookies. This is equivalent to calling <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3) with an empty string.</p> </dd> 
<dt><b>cookiefile=</b>FILENAME</dt> 
<dd>(nbdkit ≥ 1.26) <p>Enable cookie processing (eg. when following redirects), prepopulating cookies from the given file. The file can contain cookies in any format supported by curl, see <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3). Cookies sent by the server are not saved when nbdkit exits.</p> </dd> 
<dt><b>cookiejar=</b>FILENAME</dt> 
<dd>(nbdkit ≥ 1.26) <p>Enable cookie processing (eg. when following redirects), prepopulating cookies from the given file, and writing server cookies back to the file when the NBD handle is closed. The file can contain cookies in any format supported by curl, see <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3).</p> <p>There is some advice on the internet telling you to set this to <i>/dev/null</i>, but you <b>should not</b> do this because it can corrupt <i>/dev/null</i>. If you don't want a cookiejar, omit this option. If you want to enable cookie processing without updating a permanent cookiejar, use the &quot;cookiefile=&quot; option instead.</p> </dd> 
<dt><b>cookie-script=</b>SCRIPT</dt> 
 
<dt><b>cookie-script-renew=</b>SECS</dt> 
<dd>(nbdkit ≥ 1.22, not Windows) <p>Run &quot;SCRIPT&quot; (a command or shell script fragment) to generate the HTTP/HTTPS cookies. &quot;cookie-script&quot; cannot be used with &quot;cookie&quot;. See &quot;HEADER AND COOKIE SCRIPTS&quot; below.</p> </dd> 
<dt><b>followlocation=false</b></dt> 
<dd>(nbdkit ≥ 1.26) <p>Do not follow redirects from the server. The default is true (follow redirects).</p> <p>You can follow redirects but avoid redirecting to a less secure protocol (eg. HTTPS redirecting to FTP) by using the &quot;protocols&quot; parameter instead.</p> </dd> 
<dt><b>header=</b>HEADER</dt> 
<dd>(nbdkit ≥ 1.22) <p>For HTTP/HTTPS, send a custom header, or remove a header that curl has added. To add a custom header:</p>  <pre> header='X-My-Name: John Doe'
    </pre> <p>To remove a header that curl has added, add the header followed by a colon and no value:</p>  <pre> header='User-Agent:'
    </pre> <p>To add a custom header that has no value, you have to use a semicolon instead of colon. This adds an &quot;X-Empty:&quot; header with no value:</p>  <pre> header='X-Empty;'
    </pre> <p>See <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3). You can use this option multiple times in order to add several headers. Note this sends the header in all requests, even when following a redirect, which can cause headers (eg. containing sensitive authorization information) to be sent to hosts other than the one originally requested.</p> </dd> 
<dt><b>header-script=</b>SCRIPT</dt> 
 
<dt><b>header-script-renew=</b>SECS</dt> 
<dd>(nbdkit ≥ 1.22, not Windows) <p>Run &quot;SCRIPT&quot; (a command or shell script fragment) to generate the HTTP/HTTPS headers. &quot;header-script&quot; cannot be used with &quot;header&quot;. See &quot;HEADER AND COOKIE SCRIPTS&quot; below.</p> </dd> 
<dt><b>http-version=none</b></dt> 
 
<dt><b>http-version=1.0</b></dt> 
 
<dt><b>http-version=1.1</b></dt> 
 
<dt><b>http-version=2.0</b></dt> 
 
<dt><b>http-version=2TLS</b></dt> 
 
<dt><b>http-version=2-prior-knowledge</b></dt> 
 
<dt><b>http-version=3</b></dt> 
 
<dt><b>http-version=3only</b></dt> 
<dd>(nbdkit ≥ 1.34) <p>Force curl to use a particular HTTP protocol. The default is &quot;none&quot; meaning curl will negotiate the best protocol with the server. The other settings are mainly for testing. See <b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3) for details.</p> </dd> 
<dt><b>ipresolve=any</b></dt> 
 
<dt><b>ipresolve=v4</b></dt> 
 
<dt><b>ipresolve=v6</b></dt> 
<dd>(nbdkit ≥ 1.36) <p>Force curl to use only IPv4 (&quot;ipresolve=v4&quot;), only IPv6 (&quot;ipresolve=v6&quot;) or any IP version supported by your system (&quot;ipresolve=any&quot;). The default is &quot;any&quot;. See <b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3).</p> </dd> 
<dt><b>password=</b>PASSWORD</dt> 
<dd>Set the password to use when connecting to the remote server. <p>Note that passing this on the command line is not secure on shared machines.</p> </dd> 
<dt><b>password=-</b></dt> 
<dd>Ask for the password (interactively) when nbdkit starts up.</dd> 
<dt><b>password=+</b>FILENAME</dt> 
<dd>Read the password from the named file. This is a secure method to supply a password, as long as you set the permissions on the file appropriately.</dd> 
<dt><b>password=-</b>FD</dt> 
<dd>Read the password from file descriptor number &quot;FD&quot;, inherited from the parent process when nbdkit starts up. This is also a secure method to supply a password.</dd> 
<dt><b>protocols=</b>PROTO,PROTO,...</dt> 
<dd>(nbdkit ≥ 1.12) <p>Limit the protocols that are allowed in the URL. Use this option for extra security if the URL comes from an untrusted source and you want to avoid security issues in the more obscure protocols that curl supports. (See qemu CVE-2013-0249 for an example of a security bug introduced by allowing unrestricted protocols).</p> <p>For example if you only intend HTTP and HTTPS URLs to be used, then add this parameter: &quot;protocols=http,https&quot;</p> <p>This restriction also applies if the plugin follows a redirect to another protocol (eg. you start with an &quot;https://&quot; URL which the server redirects to &quot;ftp://&quot;). To prevent redirects altogether see the &quot;followlocation&quot; parameter.</p> <p>The value of this parameter is a comma-separated list of protocols, for example &quot;protocols=https&quot;, or &quot;protocols=http,https&quot;, or &quot;protocols=file,ftp,gopher&quot;. For a list of known protocols, see the libcurl manual (<b><a href="/docs/linux/man/3-curlopt_protocols_str/">CURLOPT_PROTOCOLS_STR</a></b>(3)), and in nbdkit ≥ 1.40 the output of:</p>  <pre> nbdkit curl --dump-plugin
    </pre> <p>The default is to allow any protocol.</p> </dd> 
<dt><b>proxy=</b>PROXY</dt> 
<dd>(nbdkit ≥ 1.20) <p>Set the proxy. See <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3).</p> </dd> 
<dt><b>proxy-cainfo=</b>FILENAME</dt> 
 
<dt><b>proxy-capath=</b>PATH</dt> 
<dd>(nbdkit ≥ 1.44) <p>Set the CA bundle and CA certificates directory location for the proxy. See <b><a href="/docs/linux/man/3-curlopt_proxy_cainfo/">CURLOPT_PROXY_CAINFO</a></b>(3) and <b><a href="/docs/linux/man/3-curlopt_proxy_capath/">CURLOPT_PROXY_CAPATH</a></b>(3) for more information.</p> </dd> 
<dt><b>proxy-password=</b>PASSWORD</dt> 
 
<dt><b>proxy-password=-</b></dt> 
 
<dt><b>proxy-password=+</b>FILENAME</dt> 
 
<dt><b>proxy-password=-</b>FD</dt> 
 
<dt><b>proxy-user=</b>USERNAME</dt> 
<dd>(nbdkit ≥ 1.12) <p>Set the proxy username and password.</p> </dd> 
<dt><b>resolve=</b>HOST<b>:</b>PORT<b>:</b>ADDRESS</dt> 
<dd>Provide custom host name to IP address resolution. You can supply this option as many times as needed. See <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3) for the full details of this option.</dd> 
<dt><b>sslverify=false</b></dt> 
<dd>Don't verify the SSL certificate of the remote host.</dd> 
<dt><b>ssl-cipher-list=</b>CIPHER[:CIPHER...]</dt> 
 
<dt><b>ssl-version=default</b></dt> 
 
<dt><b>ssl-version=tlsv1</b></dt> 
 
<dt><b>ssl-version=sslv2</b></dt> 
 
<dt><b>ssl-version=sslv3</b></dt> 
 
<dt><b>ssl-version=tlsv1.0</b></dt> 
 
<dt><b>ssl-version=tlsv1.1</b></dt> 
 
<dt><b>ssl-version=tlsv1.2</b></dt> 
 
<dt><b>ssl-version=tlsv1.3</b></dt> 
 
<dt><b>ssl-version=max-default</b></dt> 
 
<dt><b>ssl-version=max-tlsv1.0</b></dt> 
 
<dt><b>ssl-version=max-tlsv1.1</b></dt> 
 
<dt><b>ssl-version=max-tlsv1.2</b></dt> 
 
<dt><b>ssl-version=max-tlsv1.3</b></dt> 
<dd>Set the SSL ciphers and TLS version. For further information see <b><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a></b>(3) and <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3).</dd> 
<dt><b>tcp-keepalive=true</b></dt> 
<dd>(nbdkit ≥ 1.20) <p>Enable TCP keepalives.</p> </dd> 
<dt><b>tcp-nodelay=false</b></dt> 
<dd>(nbdkit ≥ 1.20) <p>Enable Nagle’s algorithm. Small writes on the network socket will not be sent immediately but will be held in a local buffer and coalesced if possible. This is more efficient for the network but can cause increased latency.</p> <p>The default (in libcurl ≥ 7.50.2) is that Nagle’s algorithm is disabled for better latency at the expense of network efficiency.</p> <p>See <b><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a></b>(3).</p> </dd> 
<dt><b>timeout=</b>SECS</dt> 
<dd>Set the timeout for requests.</dd> 
<dt><b>timeout=0</b></dt> 
<dd>Use the default libcurl timeout for requests.</dd> 
<dt><b>tls13-ciphers=</b>CIPHER[:CIPHER...]</dt> 
<dd>Select TLSv1.3 ciphers available. See <b><a href="/docs/linux/man/3-curlopt_tls13_ciphers/">CURLOPT_TLS13_CIPHERS</a></b>(3) and https://curl.se/docs/ssl-ciphers.html</dd> 
<dt><b>unix-socket-path=</b>PATH</dt> 
<dd>(nbdkit ≥ 1.10) <p>Instead of using a TCP connection, connect to the server over the named Unix domain socket. See <b><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a></b>(3).</p> </dd> 
<dt>[<b>url=</b>]URL</dt> 
<dd>The URL of the remote disk image. This is passed to libcurl directly via <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3). <p>This parameter is required.</p> <p>&quot;url=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>user=</b>USERNAME</dt> 
<dd>Set the username to use when connecting to the remote server. This may also be set in the URL (eg. &quot;http://foo@example.com/disk.img&quot;)</dd> 
<dt><b>user-agent=</b>USER-AGENT</dt> 
<dd>(nbdkit ≥ 1.22) <p>Send user-agent header when using HTTP or HTTPS. The default is no user-agent header.</p> </dd>
</dl> <h2>NBD CONNECTIONS AND CURL HANDLES</h2>
<p>nbdkit ≤ 1.32 used a simple model where a new NBD connection would create a new libcurl handle. Since a libcurl handle maintains a small cache of connections, this meant that the number of HTTP connections would be a small multiple of the number of incoming NBD connections and the total would not be limited (assuming &quot;http:&quot; or &quot;https:&quot; URL).</p>
<p>nbdkit 1.34 changed to using a fixed pool of libcurl handles shared across all NBD connections. You can control the maximum number of curl handles in the pool with the &quot;connections&quot; parameter (default 4). Since each curl handle maintains a small cache of connections, this meant that the number of HTTP connections would be a small multiple of the &quot;connections&quot; parameter. If there are more than 4 incoming NBD connections, they will contend for the libcurl handles, unless you adjust &quot;connections&quot;.</p>
<p>nbdkit ≥ 1.36 changed again to use a curl multi handle (<b><a href="/docs/linux/man/3-libcurl-multi/">libcurl-multi</a></b>(3)). Now the &quot;connections&quot; parameter controls the maximum number of HTTP connections made to the remote server (<b><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a></b>(3)). This is more efficient especially with HTTP/2 and HTTP/3, where each HTTP connection can contain a very large number of streams (typically up to 100) multiplexed over one connection. The default for &quot;connections&quot; was raised to 16.</p> <h2>HEADER AND COOKIE SCRIPTS</h2>
<p>While the &quot;header&quot; and &quot;cookie&quot; parameters can be used to specify static headers and cookies which are used in every HTTP/HTTPS request, the alternate &quot;header-script&quot; and &quot;cookie-script&quot; parameters can be used to run an external script or program to generate headers and/or cookies. This is particularly useful to access services which require an authorization token. In addition the &quot;header-script-renew&quot; and &quot;cookie-script-renew&quot; parameters allow you to renew the authorization token by rerunning the script periodically.</p>
<p>&quot;header-script&quot; is incompatible with &quot;header&quot;, and &quot;cookie-script&quot; is incompatible with &quot;cookie&quot;.</p> <h3>Header script</h3>
<p>The header script should print zero or more HTTP headers, each line of output in the same format as the &quot;header&quot; parameter. The headers printed by the script are passed to <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3).</p>
<p>In the following example, an imaginary web service requires authentication using a token fetched from a separate login server. The token expires after 60 seconds, so we also tell the plugin that it must renew the token (by re-running the script) if more than 50 seconds have elapsed since the last request:</p>

<pre> nbdkit curl https://service.example.com/disk.img \
        header-script='
          printf &quot;Authorization: Bearer &quot;
          curl -s -X POST https://auth.example.com/login |
               jq -r .token
        ' \
        header-script-renew=50
</pre> <h3>Cookie script</h3>
<p>The cookie script should print a single line in the same format as the &quot;cookie&quot; parameter. This is passed to <b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3).</p> <h3>Header and cookie script shell variables</h3>
<p>Within the &quot;header-script&quot; and &quot;cookie-script&quot; the following shell variables are available:</p>
<dl> 
<dt>$iteration</dt> 
<dd>The number of times that the script has been called. The first time the script is called this contains 0.</dd> 
<dt>$url</dt> 
<dd>The URL as passed to the plugin.</dd>
</dl> <h3>Example: VMware ESXi cookies</h3>
<p>VMware ESXi’s web server can expose both VMDK and raw format disk images, but requires you to log in using HTTP Basic Authentication. While you can use the &quot;user&quot; and &quot;password&quot; parameters to send HTTP Basic Authentication headers in every request, tests have shown that it is faster to accept the cookie which the server returns and send that instead. (It is not clear why it is faster, but one theory is that VMware has to do a more expensive username and password check each time.)</p>
<p>The web server can be accessed as below. Since the cookie expires after a certain period of time, we use &quot;cookie-script-renew&quot;, and because the server uses a self-signed certificate we must use <i>--insecure</i> and &quot;sslverify=false&quot;.</p>

<pre> SERVER=esx.example.com
 DCPATH=data
 DS=datastore1
 GUEST=guest-name
 URL=&quot;https://$SERVER/folder/$GUEST/$GUEST-flat.vmdk?dcPath=$DCPATH&amp;dsName=$DS&quot;
 nbdkit curl &quot;$URL&quot; \
        cookie-script='
            curl --head -s --insecure -u root:password &quot;$url&quot; |
                 sed -ne &quot;{ s/^Set-Cookie: \([^;]*\);.*/\1/ip }&quot;
        ' \
        cookie-script-renew=500 \
        sslverify=false
</pre> <h3>Example: Docker Hub authorization tokens</h3>
<p>Accessing objects like container layers from Docker Hub requires that you first fetch an authorization token, even for anonymous access. These tokens expire after about 5 minutes (300 seconds) so must be periodically renewed.</p>
<p>You will need this authorization script (<i>/tmp/auth.sh</i>):</p>

<pre> #!/bin/sh -
 IMAGE=library/fedora
 curl -s &quot;https://auth.docker.io/token?service=registry.docker.io&amp;scope=repository:$IMAGE:pull&quot; |
      jq -r .token
</pre>
<p>You will also need this script to get the blobSum of the layer (<i>/tmp/blobsum.sh</i>):</p>

<pre> #!/bin/sh -
 TOKEN=`/tmp/auth.sh`
 IMAGE=library/fedora
 curl -s -X GET -H &quot;Authorization: Bearer $TOKEN&quot; \
      &quot;https://registry-1.docker.io/v2/$IMAGE/manifests/latest&quot; |
      jq -r '.fsLayers[0].blobSum'
</pre>
<p>Both scripts must be executable, and both can be run on their own to check they are working. To run nbdkit:</p>

<pre> IMAGE=library/fedora
 BLOBSUM=`/tmp/blobsum.sh`
 URL=&quot;https://registry-1.docker.io/v2/$IMAGE/blobs/$BLOBSUM&quot;
 nbdkit curl &quot;$URL&quot; \
        header-script=' printf &quot;Authorization: Bearer &quot;; /tmp/auth.sh ' \
        header-script-renew=200 \
        --filter=gzip
</pre>
<p>Note that this exposes a tar file over NBD. See also <b>nbdkit-tar-filter</b>(1).</p> <h2>DEBUG FLAGS</h2>
<dl> 
<dt><b>-D curl.scripts=1</b></dt> 
<dd>This prints out the headers and cookies generated by the &quot;header-script&quot; and &quot;cookie-script&quot; options, which can be useful when debugging these scripts.</dd> 
<dt><b>-D curl.times=1</b></dt> 
<dd>This prints out additional information about the total time taken to do name resolution, connect to the remote server, etc. The information is printed in the debug output before nbdkit exits. The output will look like:  <pre> nbdkit: debug: times (-D curl.times=1):
 nbdkit: debug: name resolution               :    0.128442 s
 nbdkit: debug: connection                    :    4.945213 s
 nbdkit: debug: SSL negotiation               :    4.291362 s
 nbdkit: debug: pretransfer                   :    0.104137 s
 nbdkit: debug: first byte received           :   56.115269 s
 nbdkit: debug: data transfer                 :  222.633831 s
 nbdkit: debug: redirection time              :    0.000000 s
    </pre> <p>The cumulative time taken to perform each step is shown (summed across all HTTP connections). The redirection time is the total time taken doing HTTP redirections. For further information see &quot;TIMES&quot; in <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3).</p> </dd> 
<dt><b>-D curl.verbose=1</b></dt> 
<dd>This enables very verbose curl debugging. See <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3). This is mainly useful if you suspect there is a bug inside libcurl itself.</dd> 
<dt><b>-D curl.verbose.ids=1</b></dt> 
<dd>This enhances &quot;-D curl.verbose=1&quot; by printing connection and transfer IDs next to each debug message. As this has some overhead it is not enabled by default.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-curl-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-curl-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy_cainfo/">CURLOPT_PROXY_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy_capath/">CURLOPT_PROXY_CAPATH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_tls13_ciphers/">CURLOPT_TLS13_CIPHERS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_useragent/">CURLOPT_USERAGENT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b>nbdkit</b>(1), <b>nbdkit-extentlist-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-nfs-plugin</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-retry-request-filter</b>(1), <b>nbdkit-ssh-plugin</b>(1), <b>nbdkit-torrent-plugin</b>(1), <b>nbdkit-plugin</b>(3), http://curl.haxx.se, https://curl.se/docs/ssl-ciphers.html</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p>
<p>Parts derived from Alexander Graf's &quot;QEMU Block driver for CURL images&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
