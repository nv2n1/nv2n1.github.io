---
title: "libcurl-env(3)"
name: "libcurl-env"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-env/"
description: "libcurl-env – environment variables libcurl understands"
---

<p>libcurl-env – environment variables libcurl understands</p> <h2>DESCRIPTION</h2>
<p>libcurl reads and understands a set of environment variables that if set controls and changes behaviors. This is the full list of variables to set and description of what they do. Also note that curl, the command line tool, supports a set of additional environment variables independently of this.</p>
<dl> 
<dt>[scheme]_proxy</dt> 
<dd>When libcurl is given a URL to use in a transfer, it first extracts the scheme part from the URL and checks if there is a given proxy set for that in its corresponding environment variable. A URL like https://example.com makes libcurl use the <b>http_proxy</b> variable, while a URL like ftp://example.com uses the <b>ftp_proxy</b> variable. <p>These proxy variables are also checked for in their uppercase versions, except the <b>http_proxy</b> one which is only used lowercase. Note also that some systems actually have a case insensitive handling of environment variables and then of course <b>HTTP_PROXY</b> still works.</p> <p>An exception exists for the WebSocket <b>ws</b> and <b>wss</b> URL schemes, where libcurl first checks <b>ws_proxy</b> or <b>wss_proxy</b> but if they are not set, it falls back and tries the http and https versions instead if set.</p> </dd> 
<dt>ALL_PROXY</dt> 
<dd>This is a setting to set proxy for all URLs, independently of what scheme is being used. Note that the scheme specific variables overrides this one if set.</dd> 
<dt>CURL_SSL_BACKEND</dt> 
<dd>When libcurl is built to support multiple SSL backends, it selects a specific backend at first use. If no selection is done by the program using libcurl, this variable's selection is used. Setting a name that is not a built-in alternative makes libcurl stay with the default. <p>SSL backend names (case-insensitive): GnuTLS, mbedTLS, OpenSSL, Rustls, Schannel, wolfSSL</p> </dd> 
<dt>HOME</dt> 
<dd>When the netrc feature is used (<i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i>), this variable is checked as the primary way to find the &quot;current&quot; home directory in which the .netrc file is likely to exist.</dd> 
<dt>USERPROFILE</dt> 
<dd>When the netrc feature is used (<i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i>), this variable is checked as the secondary way to find the &quot;current&quot; home directory (on Windows only) in which the .netrc file is likely to exist.</dd> 
<dt>NETRC</dt> 
<dd>The filename used as netrc file when <i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i> is used without <i><a href="/docs/linux/man/3-curlopt_netrc_file/">CURLOPT_NETRC_FILE</a>(3)</i>. (Added in 8.16.0)</dd> 
<dt>NO_PROXY</dt> 
<dd>This has the same functionality as the <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i> option: it gives libcurl a comma-separated list of hostname patterns for which libcurl should not use a proxy.</dd> 
<dt>SSLKEYLOGFILE</dt> 
<dd>When set and libcurl runs with an SSL backend that supports this feature, libcurl saves SSL secrets into the given filename. Using those SSL secrets, other tools (such as Wireshark) can decrypt the SSL communication and analyze/view the traffic. <p>These secrets and this file might be sensitive. Users are advised to take precautions so that they are not stolen or otherwise inadvertently revealed.</p> </dd>
</dl> <h2>Debug Variables</h2>
<p>Debug variables are intended for internal use and are documented in <i>libcurl-env-dbg(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>libcurl-env-dbg</b>(3)</p>
