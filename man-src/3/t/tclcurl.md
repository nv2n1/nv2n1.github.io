---
title: "tclcurl(3)"
name: "tclcurl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclcurl/"
description: "TclCurl – Transfer data to and from URLs using FTP, FTPS, HTTP, HTTPS, SCP, SFTP, TFTP, TELNET, DICT, FILE, LDAP, LDAPS, IMAP, IMAPS, POP, POP3, SMTP, SMTPS, and GOPHER."
---

<p>TclCurl – Transfer data to and from URLs using FTP, FTPS, HTTP, HTTPS, SCP, SFTP, TFTP, TELNET, DICT, FILE, LDAP, LDAPS, IMAP, IMAPS, POP, POP3, SMTP, SMTPS, and GOPHER.</p> <h2>SYNOPSIS</h2>
<pre><code>curl::init
curl::transfer ?options?
curl::version
curl::escape url
curl::unescape url
curl::curlConfig option
curl::versioninfo option
curl::easystrerror errorCode
curlHandle configure ?options?
curlHandle perform
curlHandle getinfo curlinfo_option
curlHandle cleanup
curlHandle reset
curlHandle duphandle
curlHandle pause
curlHandle resume</code></pre><h2>DESCRIPTION</h2>
<p>The TclCurl extension gives Tcl programmers access to the libcurl library written by <b>Daniel Stenberg</b>. With TclCurl, you can download from URLs, upload to them, and perform many other network transfer operations. For more information, see <a href="http://curl.haxx.se">http://curl.haxx.se</a>.</p> <h2>curl::init</h2>
<p>This procedure must be called first. It returns a curlHandle, which you use to invoke TclCurl procedures. Calling init initializes TclCurl, and each call to init MUST have a corresponding call to cleanup when the operation is complete.</p>
<p>You should perform all sequential file transfers using the same curlHandle. This allows TclCurl to reuse persistent connections when possible.</p>
<p><b>RETURN VALUE</b></p>
<p>The curlHandle to use.</p> <h2>curlHandle configure ?OPTIONS?</h2>
<p><b>configure</b></p>
<p>is used to set the options for a transfer. Most operations in TclCurl have default behavior, and you can change that behavior by setting the appropriate options as documented. Each option is specified as the <i>option</i> followed by a parameter.</p>
<p><b>Notes:</b></p>
<p>The options set with this procedure apply to subsequent data transfers performed when you invoke perform.</p>
<p>The options are not reset between transfers (except where noted), so if you want subsequent transfers with different options, you must change them between the transfers. You can optionally reset all options back to the internal default with <b>curlHandle reset</b>.</p>
<p>curlHandle is the value returned by the curl::init call.</p>
<p><b>OPTIONS</b></p> <h2>BEHAVIOUR OPTIONS</h2>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>Set this option to 1 to make the library display detailed information about its operations. This option is useful when debugging libcurl and protocol-related problems.</dd>
<dd>You will rarely want to enable this in production, but it is often helpful when debugging or reporting problems. Another useful debugging option is</dd> 
 
<dd><b>-debugproc</b></dd></dl>
<dl> 
<dt><b>-header</b></dt> 
<dd>Set this option to 1 to include headers in the body output. This is relevant only for protocols that actually send headers before the data, such as HTTP.</dd> 
<dt><b>-noprogress</b></dt> 
<dd>Set this option to 1 to disable the progress meter completely. It also prevents <i>progressproc</i> from being called.</dd> 
<dt><b>-nosignal</b></dt> 
<dd>Set this option to 1 to make TclCurl avoid functions that install signal handlers or cause signals to be sent to the process. This option exists mainly so that multi-threaded Unix applications can still use timeout options without risking signal-related side effects.</dd>
<dd>If this option is set and libcurl has been built with the standard name resolver, timeouts will not occur while name resolution is in progress. Consider building libcurl with c-ares support to enable asynchronous DNS lookups, which allows proper timeouts for name resolution without signals.</dd> 
 
<dd>Setting <i>nosignal</i> to 1 makes libcurl stop asking the system to ignore SIGPIPE signals. Such signals may otherwise be sent by the system when data is written to a socket that has been closed by the peer. libcurl tries to avoid triggering SIGPIPE, but some operating systems provide no reliable way to prevent it, and even on those that do, some corner cases remain. In addition, using <i>ntlm_Wb</i> authentication may cause a SIGCHLD signal to be raised.</dd></dl>
<dl> 
<dt><b>-wildcard</b></dt> 
<dd>Set this option to 1 to transfer multiple files that match a file name pattern. The pattern can be specified as part of the <b>-url</b> option, using an fnmatch-like pattern (shell pattern matching) in the last part of the URL, that is, the file name.</dd>
<dd>By default, TclCurl uses its internal wildcard matching implementation. You can provide your own matching function with the <b>-fnmatchproc</b> option.</dd> 
 
<dd>At present, this feature is supported only for FTP downloads.</dd> 
 
<dd>A brief introduction of its syntax follows:</dd></dl> <dl> 
<dt>•</dt> 
<dd>* - ASTERISK</dd>
<dd>ftp://example.com/some/path/***.txt** (for all .txt files from the root directory) - ? - QUESTION MARK</dd> 
 
<dd>The question mark matches any single character.</dd> 
 
<dd>ftp://example.com/some/path/**photo?.jpeg** - [ - BRACKET EXPRESSION</dd> 
 
<dd>The left bracket opens a bracket expression. The question mark and asterisk have no special meaning in a bracket expression. Each bracket expression ends by the right bracket and matches exactly one character. Some examples follow:</dd> 
 
<dd><b>[a-zA-Z0-9]</b> or <b>[f-gF-G]</b> - character interval</dd> 
 
<dd><b>[abc]</b> - character enumeration</dd> 
 
<dd><b>[^abc]</b> or <b>[!abc]</b> - negation</dd> 
 
<dd><b>[[:</b><i>name</i><b>:]]</b> class expression. Supported classes are <b>alnum</b>,<b>lower</b>, <b>space</b>, <b>alpha</b>, <b>digit</b>, <b>print</b>, <b>upper</b>, <b>blank</b>, <b>graph</b>, <b>xdigit</b>.</dd> 
 
<dd><b>[][-!^]</b> - special case - matches only ‘-’, ‘]’, ‘[‘, ‘!’ or ‘^’. These characters have no special purpose.</dd> 
 
<dd><b>[\[\]\\]</b> - escape syntax. Matches ‘[‘, ‘]’ or ‘\‘.</dd> 
 
<dd>Using the rules above, a file name pattern can be constructed:</dd> 
 
<dd>ftp://example.com/some/path/**[a-z[:upper:]\\\\].jpeg**</dd></dl> <h2>CALLBACK OPTIONS</h2>
<dl> 
<dt><b>-writeproc</b></dt> 
<dd>Sets a Tcl procedure that TclCurl invokes whenever received data is available to be handled. The callback procedure must have a single argument. When the procedure is invoked, that argument refers to the contents of a data buffer managed by libcurl.</dd>
<dd>NOTE: The amount of data passed on each invocation is not fixed. The callback may be invoked with an empty buffer, or with a buffer containing a large amount of data.</dd></dl>
<dl> 
<dt><b>-file</b></dt> 
<dd>File in which the transferred data will be saved.</dd> 
<dt><b>-readproc</b></dt> 
<dd>Sets a Tcl procedure that TclCurl calls whenever it needs to read data to send to the peer. The procedure must take one parameter, which contains the maximum number of bytes to read. It should return the actual number of bytes read, or 0 if you want to stop the transfer.</dd>
<dd>If you stop the current transfer by returning 0 prematurely, for example after indicating that you would upload <i>N</i> bytes but uploading fewer than <i>N</i>, the server may appear to hang while waiting for the remaining data.</dd> 
 
<dd>When doing TFTP uploads, you must return exactly the amount of data requested by the callback. Otherwise, the server may treat it as the final packet and end the transfer.</dd></dl>
<dl> 
<dt><b>-infile</b></dt> 
<dd>File from which the data will be transferred.</dd> 
<dt><b>-progressproc</b></dt> 
<dd>Name of the Tcl procedure that TclCurl invokes at regular intervals during an operation, roughly once per second or more often, whether or not data is currently being transferred. Unknown or unused argument values passed to the callback are set to zero. For example, if you only download data, the upload size remains 0. The procedure must have the following prototype:</dd>
<dd><b>proc ProgressCallback {dltotal dlnow ultotal ulnow}</b></dd> 
 
<dd>For this option to work, you must set the <b>-noprogress</b> option to 0. Setting this option to the empty string restores the original progress function.</dd> 
 
<dd>If you transfer data with the multi interface, this procedure will not be called during periods of idleness unless you call the appropriate procedure that performs transfers.</dd> 
 
<dd>You can pause and resume a transfer from within this procedure using the <b>pause</b> and <b>resume</b> commands.</dd></dl>
<dl> 
<dt><b>-writeheader</b></dt> 
<dd>Pass the file name to which the header part of the received data will be written. Headers are written to this file one by one, and only complete lines are written. This makes header parsing straightforward.</dd>
<dd>See also the <b>-headervar</b> option to get the headers into an array.</dd></dl>
<dl> 
<dt><b>-debugproc</b></dt> 
<dd>Name of the procedure that receives the debug data produced by the <b>-verbose</b> option. The callback procedure must have two arguments:</dd>
<dd><b>debugProc {infoType data}</b></dd> 
 
<dd>The <b>infoType</b> argument identifies the kind of debug information: 0 text, 1 incoming header, 2 outgoing header, 3 incoming data, 4 outgoing data, 5 incoming SSL data, and 6 outgoing SSL data. The <b>data</b> argument contains the corresponding data buffer.</dd></dl>
<dl> 
<dt><b>-chunkbgnproc</b></dt> 
<dd>Name of the procedure that is called before a file is transferred by FTP. The callback procedure must have one argument:</dd>
<dd><b>ChunkBgnProc {remains}</b></dd> 
 
<dd>The <i>remains</i> argument is the number of files left to be transferred or skipped.</dd> 
 
<dd>This callback makes sense only when using the <b>-wildcard</b> option.</dd></dl>
<dl> 
<dt><b>-chunkbgnvar</b></dt> 
<dd>Name of the variable in the global scope that will contain the data for the file about to be transferred. If you do not use this option, ::fileData is used.</dd>
<dd>The available data is: filename, filetype (file, directory, symlink, device block, device char, named pipe, socket, door, or error if it could not be identified), time, perm, uid, gid, size, hardlinks, and flags.</dd></dl>
<dl> 
<dt><b>-chunkendproc</b></dt> 
<dd>Name of the procedure that is called after a file has been transferred or skipped by FTP. The callback procedure takes no arguments:</dd>
<dd><b>ChunkEndProc {}</b></dd> 
 
<dd>It should return 0 if everything is fine and 1 if an error occurred.</dd></dl>
<dl> 
<dt><b>-fnmatchProc</b></dt> 
<dd>Name of the procedure that is called instead of the internal wildcard matching function. The callback procedure must have two arguments:</dd>
<dd><b>FnMatchProc {pattern string}</b></dd> 
 
<dd>The <i>pattern</i> argument contains the pattern to be matched. The <i>string</i> argument contains the candidate string. The procedure must return 0 if the string matches the pattern and 1 otherwise.</dd></dl> <h2>ERROR OPTIONS</h2>
<dl> 
<dt><b>-errorbuffer</b></dt> 
<dd>Pass the name of a variable in which TclCurl may store human-readable error messages. This can provide more information than the command return code alone.</dd> 
<dt><b>-stderr</b></dt> 
<dd>Pass a file name. TclCurl uses this stream instead of stderr when reporting errors.</dd> 
<dt><b>-failonerror</b></dt> 
<dd>Set this option to 1 to make the transfer fail if the returned HTTP status code is 400 or greater. By default, TclCurl returns the page normally and does not treat such status codes as transfer errors.</dd>
<dd>This behavior is not fail-safe, and in some cases non-successful response codes may still pass through, especially when authentication is involved, as with status codes 401 and 407.</dd> 
 
<dd>Some header data may be transferred before this condition is detected. For example, a 100-continue response may be received for a POST or PUT request before a subsequent 401 or 407 response is returned.</dd></dl> <h2>NETWORK OPTIONS</h2>
<dl> 
<dt><b>-url</b></dt> 
<dd>The URL to use for the transfer.</dd>
<dd>If the URL does not include a protocol part, such as http:// or ftp://, TclCurl attempts to guess the protocol from the host name. If the protocol specified in the URL is not supported, TclCurl returns the <b>unsupported protocol</b> error when you call <b>perform</b>. Use <b>curl::versioninfo</b> for detailed information about the supported protocols.</dd> 
 
<dd>Starting with version 7.22.0, the fragment part of the URI is no longer sent as part of the path, unlike earlier versions.</dd> 
 
<dd><b>NOTE</b>: This is the only option that must be set before <b>perform</b> is called.</dd></dl>
<dl> 
<dt><b>-protocols</b></dt> 
<dd>Pass a lowercase list of protocols to limit which protocols TclCurl may use for the transfer. This allows a TclCurl build that supports a wide range of protocols to be restricted for specific transfers to a subset of them.</dd>
<dd>Accepted protocols are http, https, ftp, ftps, scp, sftp, telnet, ldap, ldaps, dict, file, tftp, imap, imaps, pop, pop3, smtp, smtps, gopher, and all.</dd></dl>
<dl> 
<dt><b>-redirprotocols</b></dt> 
<dd>Pass a lowercase list of accepted protocols to limit which protocols TclCurl may use when following a redirect with <b>-followlocation</b> enabled. This allows specific transfers to be restricted to a subset of protocols for redirections.</dd>
<dd>By default, TclCurl allows all protocols except FILE and SCP. This differs from versions before 7.19.4, which would follow redirects to all supported protocols unconditionally.</dd></dl>
<dl> 
<dt><b>-proxy</b></dt> 
<dd>If you need to use an HTTP proxy, set the proxy string with this option. To specify a port number in the string, append :[port] to the end of the host name. The proxy string may be prefixed with [protocol]://, although such a prefix is ignored unless noted otherwise below.</dd>
<dd>When you configure an HTTP proxy, TclCurl transparently converts operations to HTTP even if you specify an FTP URL or another protocol. This may affect which library features are available. For example, <b>quote</b> and similar FTP-specific features do not work unless you tunnel through the HTTP proxy. Such tunneling is enabled with <b>-proxytunnel</b>.</dd> 
 
<dd>TclCurl respects the environment variables http_proxy, ftp_proxy, all_proxy, and others of the same kind, if they are set. Using this option overrides any such environment variables.</dd> 
 
<dd>Setting the proxy string to &quot;&quot; explicitly disables proxy use, even if a corresponding environment variable is set.</dd> 
 
<dd>The proxy host string can be specified in the same way as the proxy environment variables, including a protocol prefix such as http:// and embedded user name and password information.</dd> 
 
<dd>Since 7.22.0, the proxy string may include a protocol:// prefix to specify alternative proxy protocols. Use socks4://, socks4a://, socks5://, or socks5h:// to request a specific SOCKS version. The last form enables SOCKS5 and asks the proxy to perform name resolution. If no protocol is specified, and for http:// and all other prefixes, the proxy is treated as an HTTP proxy.</dd></dl>
<dl> 
<dt><b>-proxyport</b></dt> 
<dd>Use this option to set the proxy port unless it is already specified in the proxy string passed with <b>-proxy</b>. If not specified, TclCurl uses port 1080 by default.</dd> 
<dt><b>-proxytype</b></dt> 
<dd>Pass the proxy type. Available values are http, http1.0, socks4, socks4a, socks5, and socks5h. The default is http.</dd>
<dd>If you set it to <i>http1.0</i>, it will only affect how libcurl speaks to a proxy when CONNECT is used. The HTTP version used for ordinary HTTP requests is instead controlled by <i>httpversion</i>.</dd></dl>
<dl> 
<dt><b>-noproxy</b></dt> 
<dd>Pass a string containing a comma-separated list of hosts that should not use a proxy, if one is specified. The only wildcard is a single * character, which matches all hosts and effectively disables the proxy. Each name in this list is matched either as a domain containing the host name, or as the host name itself. For example, local.com matches local.com, local.com:80, and www.local.com, but not www.notlocal.com.</dd> 
<dt><b>-httpproxytunnel</b></dt> 
<dd>Set this option to 1 to tunnel all non-HTTP operations through the given HTTP proxy. Using a proxy and tunneling through a proxy are different behaviors. This option should be enabled only when that distinction is required.</dd> 
<dt><b>-socks5gssapiservice</b></dt> 
<dd>Pass the service name. The default service name for a SOCKS5 server is rcmd/server-fqdn. This option allows you to change it.</dd> 
<dt><b>-socks5gssapinec</b></dt> 
<dd>Pass 1 to enable this option or 0 to disable it. As part of the GSSAPI negotiation, a protection mode is negotiated. RFC 1961 specifies in sections 4.3 and 4.4 that this exchange should be protected, but the NEC reference implementation does not do so. When enabled, this option allows the protection mode negotiation to be exchanged unprotected.</dd> 
<dt><b>-interface</b></dt> 
<dd>Pass the interface name to use as the outgoing network interface. The name may be an interface name, an IP address, or a host name.</dd> 
<dt><b>-localport</b></dt> 
<dd>Sets the local port number of the socket used for the connection. This can be used together with <b>-interface</b>, and it is recommended to use <b>-localportrange</b> as well when this option is set. Valid port numbers are 1 through 65535.</dd> 
<dt><b>-localportrange</b></dt> 
<dd>Number of attempts TclCurl should make to find a working local port number. It starts with the port specified by <b>-localport</b> and increments it by one for each retry. Setting this value to 1 or less makes TclCurl try only one port number. Because port numbers are a limited resource and may already be in use, setting this value too low may cause unnecessary connection setup failures.</dd> 
<dt><b>-dnscachetimeout</b></dt> 
<dd>Pass the timeout in seconds. Name resolution results are kept in memory for this number of seconds. Set this option to 0 to disable caching completely, or to -1 to keep cached entries indefinitely. By default, TclCurl caches this information for 60 seconds.</dd>
<dd>The name resolution functions in various libc implementations do not re-read name server information unless explicitly told to do so, for example by calling <i><a href="/docs/linux/man/3-res_init/">res_init</a>(3)</i>. As a result, TclCurl may continue to use older server information even after DHCP has updated it, which may appear to be a DNS cache issue.</dd></dl>
<dl> 
<dt><b>-dnsuseglobalcache</b></dt> 
<dd>If this option is set to 1, TclCurl uses a global DNS cache that survives the creation and deletion of curl handles. This is not thread-safe because it relies on a global variable. <i>This option was</i> <i>deprecated in libcurl v7.11.1 and is disabled by default in the TclCurl</i> <i>build. See </i><i>README.md</i><i> for instructions on how to re-enable it.</i></dd>
<dd><b>WARNING:</b> This option is obsolete. Use the share interface instead. See <i>tclcurl_share</i>.</dd></dl>
<dl> 
<dt><b>-buffersize</b></dt> 
<dd>Pass the preferred size for the TclCurl receive buffer. A smaller buffer may cause the write callback to be invoked more often with smaller chunks. This value is treated as a request, not as a guarantee.</dd> 
<dt><b>-port</b></dt> 
<dd>Pass the remote port number to connect to instead of the port specified in the URL or the default port for the protocol in use.</dd> 
<dt><b>-tcpnodelay</b></dt> 
<dd>Pass a number to specify whether the TCP_NODELAY option should be set or cleared (1 = set, 0 = clear). This option is cleared by default. It has no effect after the connection has been established.</dd>
<dd>Setting this option will disable TCP’s Nagle algorithm. The purpose of this algorithm is to try to minimize the number of small packets on the network (where “small packets” means TCP segments less than the Maximum Segment Size (MSS) for the network).</dd> 
 
<dd>Maximizing the amount of data sent per TCP segment is good because it amortizes the overhead of the send. However, in some cases (most notably telnet or rlogin) small segments may need to be sent without delay. This is less efficient than sending larger amounts of data at a time, and can contribute to congestion on the network if overdone.</dd></dl>
<dl> 
<dt><b>-addressscope</b></dt> 
<dd>Pass a number specifying the scope_id value to use when connecting to IPv6 link-local or site-local addresses.</dd>
</dl> <h2>NAMES AND PASSWORDS OPTIONS</h2>
<dl> 
<dt><b>-netrc</b></dt> 
<dd>Set this option to make TclCurl scan your <b>~/.netrc</b> file for the user name and password of the remote site you are about to access. TclCurl does not verify that the file has the correct properties set, as the standard Unix ftp client does. Only machine name, user name, and password are taken into account; init macros and similar entries are not supported.</dd>
<dd>Accepted values:</dd></dl> <dl> 
<dt>optional</dt> 
<dd>Use of <b>~/.netrc</b> is optional, and information in the URL takes precedence. The file is searched using the host and user name, to find the password only, or using the host name alone, to find the first user name and password for that machine, depending on which information is not specified in the URL.</dd>
<dd>Undefined values for this option have the same effect.</dd></dl> <dl> 
<dt>ignored</dt> 
<dd>TclCurl ignores the file and uses only the information in the URL. This is the default.</dd> 
<dt>required</dt> 
<dd>TclCurl requires use of the file, ignores the information in the URL, and searches the file using the host name only.</dd>
</dl> <dl> 
<dt><b>-netrcfile</b></dt> 
<dd>Pass a string containing the full path name of the file to use as the .netrc file. For this option to work, you must set <b>-netrc</b> to <b>required</b>. If this option is omitted and <b>-netrc</b> is set, TclCurl attempts to find a .netrc file in the current user’s home directory.</dd> 
<dt><b>-userpwd</b></dt> 
<dd>Pass a string in the form [username]:[password] to use for the connection. Use <b>-httpauth</b> to select the authentication method.</dd>
<dd>When using NTLM, you can specify a domain by prepending it to the user name and separating the domain and name with a forward slash (/) or backward slash (\\), for example domain/user:password or domain\\user:password. Some HTTP servers on Windows also support this form for Basic authentication.</dd> 
 
<dd>When using HTTP and <b>-followlocation</b>, TclCurl might perform several requests to possibly different hosts. TclCurl will only send this user and password information to hosts using the initial host name (unless <b>-unrestrictedauth</b> is set), so if TclCurl follows locations to other hosts it will not send the user and password to those. This is enforced to prevent accidental information leakage.</dd></dl>
<dl> 
<dt><b>-proxyuserpwd</b></dt> 
<dd>Pass a string in the form [username]:[password] to use for the connection to the HTTP proxy.</dd> 
<dt><b>-username</b></dt> 
<dd>Pass a string containing the user name to use for the transfer. It sets the user name used in protocol authentication. This option should not be used together with the older <b>-userpwd</b> option.</dd>
<dd>To specify the password to use together with the user name, use the <b>-password</b> option.</dd></dl>
<dl> 
<dt><b>-password</b></dt> 
<dd>Pass a string containing the password to use for the transfer.</dd>
<dd>This option should be used together with <b>-username</b>.</dd></dl>
<dl> 
<dt><b>-proxyusername</b></dt> 
<dd>Pass a string containing the user name to use for the transfer while connecting to the proxy.</dd>
<dd>This option is used in the same way as <b>-proxyuserpwd</b>, except that it allows the user name to contain a colon, as in sip:user@example.com.</dd> 
 
<dd><b>-proxyusername</b> is an alternative way to set the user name while connecting to the proxy. It should not be used together with <b>-proxyuserpwd</b>.</dd></dl>
<dl> 
<dt><b>-proxypassword</b></dt> 
<dd>Pass a string containing the password to use for the transfer while connecting to the proxy. This option is intended to be used together with <b>-proxyusername</b>.</dd> 
<dt><b>-httpauth</b></dt> 
<dd>Set this option to the authentication method to use. Accepted values are:</dd>
</dl> <dl> 
<dt>basic</dt> 
<dd>HTTP Basic authentication. This is the default choice and the only method in widespread use that is supported almost everywhere. It sends the user name and password over the network in plain text.</dd> 
<dt>digest</dt> 
<dd>HTTP Digest authentication. Over public networks, this is generally more secure than Basic authentication.</dd> 
<dt>digestie</dt> 
<dd>HTTP Digest authentication with an Internet Explorer-specific variant. TclCurl uses a compatibility behavior known to have been used by Internet Explorer before version 7 and still required by some servers.</dd> 
<dt>gssnegotiate</dt> 
<dd>HTTP GSS-Negotiate authentication. This method, also known simply as Negotiate, was designed by Microsoft and is used in Microsoft web applications. It is primarily intended to support Kerberos 5 authentication, but it may also be used with other authentication methods.</dd> 
<dt>ntlm</dt> 
<dd>HTTP NTLM authentication. This is a proprietary protocol developed and used by Microsoft. It uses a challenge-response mechanism and hashing, similar to Digest, to avoid sending the password in clear text.</dd> 
<dt>ntlmwb</dt> 
<dd>NTLM delegated to the winbind helper. Authentication is performed by a separate binary application that is executed when needed. The name of that application is specified when libcurl is built, but it is typically /usr/bin/ntlm_auth.</dd>
<dd>Note that libcurl will fork when necessary to run the winbind application and kill it when complete, calling waitpid() to await its exit when done. On POSIX operating systems, killing the process will cause a SIGCHLD signal to be raised (regardless of whether <b>-nosignal</b> is set). This behavior is subject to change in future versions of libcurl.</dd></dl> <dl> 
<dt>any</dt> 
<dd>TclCurl automatically selects the method it considers the most secure.</dd> 
<dt>anysafe</dt> 
<dd>TclCurl may use any method except Basic and automatically selects the one it considers the most secure.</dd>
</dl> <dl> 
<dt><b>-tlsauthtype</b></dt> 
<dd>Selects the authentication method to use for TLS authentication.</dd>
<dd>Accepted values:</dd></dl> <dl> 
<dt>tlsauthsrp</dt> 
<dd>Uses TLS-SRP authentication. Secure Remote Password authentication for TLS is defined in RFC 5054 and provides mutual authentication if both sides share a secret. To use this value, you must also set <b>-tlsauthusername</b> and <b>-tlsauthpassword</b>.</dd>
<dd>libcurl must be built with GnuTLS or with OpenSSL support for TLS-SRP for this to work.</dd></dl>
<dl> 
<dt><b>-tlsauthusername</b></dt> 
<dd>Pass a string containing the user name to use for the TLS authentication method specified with <b>-tlsauthtype</b>. This option requires <b>-tlsauthpassword</b> to be set as well.</dd> 
<dt><b>-tlsauthpassword</b></dt> 
<dd>Pass a string containing the password to use for the TLS authentication method specified with <b>-tlsauthtype</b>. This option requires <b>-tlsauthusername</b> to be set as well.</dd> 
<dt><b>-proxyauth</b></dt> 
<dd>Use this option to tell TclCurl which authentication method to use for proxy authentication. For some methods, this causes an extra network round trip. Set the actual user name and password with <b>-proxyuserpwd</b>.</dd>
<dd>The methods are those listed above for the <b>httpauth</b> option. As of this writing, only Basic and NTLM work.</dd></dl> <h2>HTTP OPTIONS</h2>
<dl> 
<dt><b>-autoreferer</b></dt> 
<dd>Set this option to 1 to enable automatic updates of the Referer: header when TclCurl follows a Location: redirect.</dd> 
<dt><b>-encoding</b></dt> 
<dd>Sets the contents of the Accept-Encoding: header sent in an HTTP request, and enables decoding of a response when a Content-Encoding: header is received.</dd>
<dd>Accepted values:</dd></dl> <dl> 
<dt>identity</dt> 
<dd>Requests no encoding.</dd> 
<dt>deflate</dt> 
<dd>Requests compression using the zlib algorithm.</dd> 
<dt>gzip</dt> 
<dd>Requests gzip compression.</dd> 
<dt>all</dt> 
<dd>Sends an Accept-Encoding: header containing all supported encodings.</dd>
<dd>This is a request, not a requirement; the server may or may not honor it. This option must be set or any unsolicited encoding used by the server is ignored. See lib/README.encoding in the libcurl documentation for details.</dd></dl>
<dl> 
<dt><b>-transferencoding</b></dt> 
<dd>Adds a request for compressed Transfer-Encoding in the outgoing HTTP request. If the server supports this and chooses to use it, the response may use a compressed Transfer-Encoding, which TclCurl then decompresses automatically when receiving the data.</dd>
<dd>Transfer-Encoding differs from the Content-Encoding requested with <b>-encoding</b> in that Transfer-Encoding applies strictly to the transfer and therefore must be decoded before the data reaches the client. Traditionally, Transfer-Encoding has been used less widely and is less consistently supported by HTTP clients and servers.</dd></dl>
<dl> 
<dt><b>-followlocation</b></dt> 
<dd>Set this option to 1 to make TclCurl follow any</dd>
<dd>Location: header</dd> 
 
<dd>sent by the server as part of an HTTP response.</dd> 
 
<dd>TclCurl resends the request to the new location and continues to follow further Location: headers until no more are returned. Use <b>-maxredirs</b> to limit the number of redirects TclCurl follows.</dd> 
 
<dd>Since 7.19.4, TclCurl can also restrict which protocols it follows automatically. The accepted protocols are set with <b>-redirprotocols</b>. By default, the FILE protocol is excluded.</dd></dl>
<dl> 
<dt><b>-unrestrictedauth</b></dt> 
<dd>Set this option to 1 to allow TclCurl to continue sending authentication credentials when following redirects, even if the host name changes. This option is meaningful only when <b>-followlocation</b> is enabled.</dd> 
<dt><b>-maxredirs</b></dt> 
<dd>Sets the redirection limit. After that many redirects have been followed, the next redirect causes an error. This option is meaningful only when <b>-followlocation</b> is enabled. Set the limit to 0 to refuse all redirects. Set it to -1 for an unlimited number of redirects, which is the default.</dd> 
<dt>-postredir</dt> 
<dd>Controls how TclCurl acts on redirects after POST requests that receive a 301, 302, or 303 response. Accepted values are 301, 302, 303, and all. The values 301, 302, and 303 make TclCurl preserve the POST request method for the corresponding redirect status code. The value all enables all three behaviors.</dd>
<dd>The non-RFC behavior is common in web browsers, so TclCurl performs this conversion by default to maintain consistency. However, a server may require a POST to remain a POST after such a redirection.</dd> 
 
<dd>This option is meaningful only when <b>-followlocation</b> is enabled.</dd> 
 
<dd>The legacy alias <b>-post301</b> is accepted for compatibility and uses the same values.</dd></dl>
<dl> 
<dt><b>-put</b></dt> 
<dd>Set this option to 1 to make TclCurl upload a file using HTTP PUT. The file to upload must be specified with <b>-infile</b> and <b>-infilesize</b>.</dd>
<dd>This option is deprecated as of version 0.12.1. Use <b>-upload</b>.</dd> 
 
<dd>This option does not limit how much data TclCurl will actually send, as that is controlled entirely by what the read callback returns.</dd></dl>
<dl> 
<dt><b>-post</b></dt> 
<dd>Set this option to 1 to make TclCurl perform a regular HTTP POST request using the application/x-www-form-urlencoded format commonly used by HTML forms. Use <b>-postfields</b> to specify the data to post and <b>-postfieldsize</b> to specify its size.</dd>
<dd>Use the <b>-postfields</b> option to specify what data to post and <b>-postfieldsize</b> to set the data size. Optionally, you can also provide POST data using <b>-readproc</b>.</dd> 
 
<dd>You can override the default POST Content-Type: header by setting your own with <b>-httpheader</b>.</dd> 
 
<dd>Using POST with HTTP 1.1 implies the use of an Expect: 100-continue header. You can disable this header with <b>-httpheader</b> as usual.</dd> 
 
<dd>If you use POST with an HTTP 1.1 server, you can send data without knowing the size in advance by using chunked encoding. Enable this by adding a header such as Transfer-Encoding: chunked with <b>-httpheader</b>. With HTTP 1.0, or without chunked transfer encoding, you must specify the size in the request.</dd> 
 
<dd>Setting <b>-post</b> to 1 also sets <b>-nobody</b> to 0.</dd> 
 
<dd><b>NOTE:</b> If you have issued a POST request and later want to make a HEAD or GET request instead, you must explicitly select the new request type with <b>-nobody</b>, <b>-httpget</b>, or a similar option.</dd></dl>
<dl> 
<dt><b>-postfields</b></dt> 
<dd>Pass a string containing the complete data to send in an HTTP POST request. You must ensure that the data is formatted exactly as you want the server to receive it. TclCurl does not convert or encode it for you. Most web servers assume this data is URL-encoded.</dd>
<dd>This is the normal application/x-www-form-urlencoded form, which is the most commonly used one by HTML forms.</dd> 
 
<dd>If you want to do a zero-byte POST, you need to set <b>-postfieldsize</b> explicitly to zero, because setting <b>-postfields</b> to NULL or &quot;&quot; effectively disables sending the specified string. TclCurl then assumes that the POST data is supplied through the read callback.</dd> 
 
<dd>Using POST with HTTP 1.1 implies the use of an Expect: 100-continue header. You can disable this header with <b>-httpheader</b> as usual.</dd> 
 
<dd><b>NOTE:</b> To make multipart/form-data posts, see <b>-httppost</b>.</dd></dl>
<dl> 
<dt><b>-postfieldsize</b></dt> 
<dd>Use this option to post data without letting TclCurl call strlen() to determine the data size. This is also required if you want to post fully binary data, which would otherwise likely fail. If this size is set to zero, the library uses strlen() to determine the data size.</dd> 
<dt><b>-httppost</b></dt> 
<dd>Makes TclCurl perform an HTTP multipart/form-data POST request. The data to send is described through a Tcl list.</dd>
<dd><b>This is the only case where the data is reset after a transfer.</b></dd> 
 
<dd>Each part consists of at least a <b>NAME</b> and a <b>CONTENTS</b> part. If the part is used for file upload, it may also contain <b>CONTENT-TYPE</b> and <b>FILENAME</b> information.</dd> 
 
<dd>The list must contain a <b>‘name’</b> tag followed by the section name. The section value can then be described with <b>‘value’</b>, followed by a string containing the data to post, <b>‘file’</b>, followed by the name of the file to post, or <b>‘contenttype’</b>, followed by the content type (text/plain, image/jpg, and so on). You can also supply an alternate file name with <b>‘filename’</b>. This is useful if the server checks whether the provided file name is valid, or if you want to include the full path of the file being posted. You can also post the contents of a variable as if it were a file by using <b>‘bufferName’</b> and <b>‘buffer’</b>, or use <b>‘filecontent’</b> followed by a file name to read that file and use its contents as data.</dd> 
 
<dd>To specify additional headers for a form section, use <b>‘contentheader’</b> followed by a list of headers.</dd> 
 
<dd>See httpPost.tcl and httpBufferPost.tcl for examples.</dd> 
 
<dd>Return values:</dd></dl> <dl> 
<dt>1</dt> 
<dd>If the memory allocation fails.</dd> 
<dt>2</dt> 
<dd>If one option is given twice for one form.</dd> 
<dt>3</dt> 
<dd>If an empty string was given.</dd> 
<dt>4</dt> 
<dd>If an unknown option was used.</dd> 
<dt>5</dt> 
<dd>If some form information is incomplete or invalid.</dd> 
<dt>6</dt> 
<dd>If an illegal option is used in an array.</dd> 
<dt>7</dt> 
<dd>If TclCurl has no HTTP support.</dd>
</dl> <dl> 
<dt><b>-referer</b></dt> 
<dd>Pass a string to set the Referer: header in the HTTP request sent to the remote server.</dd>
<dd>The Referer: header identifies the resource from which the target URI was obtained. Servers may use it for logging, analytics, backlink generation, caching decisions, or request-flow checks.</dd> 
 
<dd>This option is useful when a scripted client must reproduce the request context normally sent by a web browser, or when a server expects a specific referring URI.</dd> 
 
<dd>The header value should normally be a URI identifying the referring resource. Fragments and userinfo components are not part of a valid Referer: field value.</dd> 
 
<dd>The field name Referer is a historical misspelling of referrer, but the misspelled form is the standardized HTTP header name.</dd> 
 
<dd>Because this header may reveal navigation context or sensitive URI data, it should be set with care. It should not be relied upon as a secure means of authentication or access control.</dd> 
 
<dd>You can also set this header through <b>-httpheader</b>.</dd></dl>
<dl> 
<dt><b>-useragent</b></dt> 
<dd>Pass a string to set the User-Agent: header in the HTTP request sent to the remote server. You can also set custom headers with <b>-httpheader</b>.</dd> 
<dt><b>-httpheader</b></dt> 
<dd>Pass a list of HTTP headers to send in the request. If you add a header that TclCurl would otherwise generate internally, your header is used instead. If you add a header with no value, such as Accept:, the internal header is disabled. This option can therefore be used to add, replace, or remove internal headers.</dd>
<dd>This option is useful when the request must include headers not exposed by dedicated TclCurl options, or when you need exact control over the final HTTP request. Common uses include setting custom authentication-related headers, API-specific headers, cache-control directives, or overriding headers such as Content-Type: or Accept:.</dd> 
 
<dd>The headers in the list must not be CRLF-terminated, because TclCurl adds CRLF after each header item. If you include CRLF yourself, the server will likely ignore part of the headers you specified.</dd> 
 
<dd>The first line of a request, containing the method, usually GET or POST, is not a header and cannot be replaced with this option. Only the lines following the request line are headers. Adding the method line to this list causes an invalid header to be sent.</dd> 
 
<dd><b>NOTE:</b> The most commonly replaced headers have dedicated shortcut options: <b>-cookie</b>, <b>-useragent</b>, and <b>-referer</b>.</dd></dl>
<dl> 
<dt><b>-http200aliases</b></dt> 
<dd>Pass a list of aliases to be treated as valid HTTP 200 responses. Some servers return a custom response line. For example, IceCast servers may return ICY 200 OK. If you include such a string in the list, it is treated as a valid HTTP status line such as HTTP/1.0 200 OK.</dd>
<dd><b>NOTE:</b> The alias itself is not parsed for a version string. Before version 7.16.3, TclCurl used the value set by <b>-httpversion</b>, but since 7.16.3 the protocol is assumed to match HTTP 1.0 when an alias matches.</dd></dl>
<dl> 
<dt><b>-cookie</b></dt> 
<dd>Pass a string to set a cookie in the HTTP request. The string should use the format [NAME]=[CONTENTS];, where NAME is the cookie name and CONTENTS is the cookie value.</dd>
<dd>If you need to set multiple cookies, you must set them all in a single option value by concatenating them into one string, for example name1=content1; name2=content2;.</dd> 
 
<dd>This option sets the cookie header explicitly in the outgoing request(s). If multiple requests are performed because of authentication, redirects, or similar causes, they all receive this cookie header.</dd> 
 
<dd>If this option is used multiple times, only the last value is kept.</dd></dl>
<dl> 
<dt><b>-cookiefile</b></dt> 
<dd>Pass the name of a file containing cookie data. The cookie data may be in Netscape cookie file format or in regular HTTP-style headers written to a file.</dd>
<dd>If the file is empty or does not exist, this option still enables cookies for the handle, causing TclCurl to parse received cookies and use matching cookies in later requests.</dd> 
 
<dd>If you use this option multiple times, each use adds another file to read.</dd></dl>
<dl> 
<dt><b>-cookiejar</b></dt> 
<dd>Pass a file name to which TclCurl writes all internally known cookies when <b>curlHandle cleanup</b> is called. If no cookies are known, no file is created. Specify - to write the cookies to standard output.</dd>
<dd>Using this option also enables cookies for the session, so matching cookies are sent on later requests, including those caused by redirects.</dd> 
 
<dd>TclCurl cannot report an error if writing the cookie jar fails. If <b>-verbose</b> is enabled, a warning is displayed, but that is the only visible feedback in this case.</dd></dl>
<dl> 
<dt><b>-cookiesession</b></dt> 
<dd>Set this option to 1 to mark the current run as a new cookie session. This makes TclCurl ignore session cookies loaded from a previous session. By default, TclCurl stores and loads all cookies, including session cookies. Session cookies are cookies without an expiry date and are meant to exist only for the current session.</dd> 
<dt><b>-cookielist</b></dt> 
<dd>Pass a string containing a cookie. The cookie may be in Netscape/Mozilla format or in regular HTTP-style header form, such as Set-Cookie: .... If the cookie engine is not enabled, it is enabled automatically.</dd>
<dd>Special values are ALL, which erases all known cookies, and FLUSH, which writes all known cookies to the file specified by <b>-cookiejar</b>.</dd></dl>
<dl> 
<dt><b>-httpget</b></dt> 
<dd>Set this option to 1 to force the HTTP request method back to GET. This is useful if POST, PUT, or a custom request has previously been used with the same handle.</dd>
<dd>Setting <b>-httpget</b> to 1 also sets <b>-nobody</b> to 0.</dd></dl>
<dl> 
<dt><b>-httpversion</b></dt> 
<dd>Selects the HTTP version to use. This option should be used only when it is necessary to override the default behavior because of server-side requirements.</dd>
<dd>Accepted values:</dd></dl> <dl> 
<dt>none</dt> 
<dd>Lets TclCurl use the HTTP version it considers appropriate.</dd> 
<dt>1.0</dt> 
<dd>Enforce HTTP 1.0 requests.</dd> 
<dt>1.1</dt> 
<dd>Enforce HTTP 1.1 requests.</dd> 
<dt>2.0</dt> 
<dd>Enforce HTTP version 2 requests.</dd> 
<dt>2TLS</dt> 
<dd>Enforce version 2 requests for HTTPS, version 1.1 for HTTP.</dd> 
<dt>2_PRIOR_KNOWLEDGE</dt> 
<dd>Enforce HTTP 2 requests without performing an HTTP/1.1 Upgrade first.</dd>
</dl> <dl> 
<dt><b>-ignorecontentlength</b></dt> 
<dd>Ignores the Content-Length header. This is useful for Apache 1.x and similar servers, which may report an incorrect content length for files larger than 2 gigabytes. If this option is used, TclCurl cannot report progress accurately and stops the download only when the server closes the connection.</dd> 
<dt><b>-httpcontentdecoding</b></dt> 
<dd>Set this option to 0 to disable content decoding, or to 1 to enable it. TclCurl does not enable content decoding by default; for that, you must also use <b>-encoding</b>.</dd> 
<dt><b>-httptransferencoding</b></dt> 
<dd>Set this option to 0 to disable transfer decoding, or to 1 to enable it. The default is 1. TclCurl performs chunked transfer decoding by default unless this option is disabled.</dd>
</dl> <h2>SMTP OPTIONS</h2>
<dl> 
<dt><b>-mailfrom</b></dt> 
<dd>Pass a string specifying the sender address to use in the SMTP envelope.</dd>
<dd>This option controls the envelope sender used at the SMTP protocol level. It does not set or modify the From: header field in the message body.</dd></dl>
<dl> 
<dt><b>-mailrcpt</b></dt> 
<dd>Pass a list of recipient addresses to use in the SMTP envelope.</dd>
<dd>This option controls the envelope recipients used at the SMTP protocol level. It does not set or modify message header fields such as To:, Cc:, or Bcc:.</dd> 
 
<dd>In SMTP, recipients are specified with angle brackets (&lt;&gt;). If a recipient value does not begin with an angle bracket, TclCurl assumes that it is a plain email address and adds the angle brackets automatically.</dd></dl> <h2>TFTP OPTION</h2>
<dl> 
<dt><b>-tftpblksize</b></dt> 
<dd>Specifies the block size to use for TFTP data transmission. According to RFC 2348, valid values range from 8 to 65464 bytes. If this option is not specified, the default block size is 512 bytes.</dd>
<dd>The requested block size is used only if the remote server supports it. If the server does not return an option acknowledgment, or if it returns an acknowledgment without a block size value, the default of 512 bytes is used.</dd></dl> <h2>FTP OPTIONS</h2>
<dl> 
<dt><b>-ftpport</b></dt> 
<dd>Pass a string identifying the address to use for the FTP PORT instruction. The PORT instruction tells the remote server to connect to the specified client address. The string may be a plain IP address, a host name, a network interface name on Unix, or simply - to let the library use the system’s default IP address. By default, FTP transfers are passive, so PORT is not used.</dd>
<dd>The address can be followed by : and a port number, optionally followed by - and a port range. If the port specified is 0, the operating system chooses a free port. If a range is provided and no port in that range is available, libcurl reports CURLE_FTP_PORT_FAILED for the handle. Invalid port or port-range settings are ignored. IPv6 addresses followed by a port or port range must be enclosed in brackets. IPv6 addresses without a port or port range may also be enclosed in brackets.</dd> 
 
<dd>Examples:</dd> 
 
<dd>eth0:0 192.168.1.2:32000-33000 curl.se:32123 [::1]:1234-4567</dd> 
 
<dd>To disable PORT and return to passive mode, set this option to the empty string.</dd></dl>
<dl> 
<dt><b>-quote</b></dt> 
<dd>Pass a list of FTP or SFTP commands to send to the server before the FTP transfer request. These commands are sent before any other FTP commands, including CWD. If you do not want to transfer any files, set <b>-nobody</b> to 1 and <b>-header</b> to 0.</dd>
<dd>Prefix a command with an asterisk (*) to make TclCurl continue even if that command fails. By default, a failure stops the transfer.</dd> 
 
<dd>To disable this option, set it to the empty string.</dd> 
 
<dd>The commands must be raw FTP commands. For example, to create a directory you must send mkd Test, not mkdir Test.</dd> 
 
<dd>Valid SFTP commands are chgrp, chmod, chown, ln, mkdir, pwd, rename, rm, rmdir, and symlink.</dd></dl>
<dl> 
<dt><b>-postquote</b></dt> 
<dd>Pass a list of FTP commands to send to the server after the FTP transfer request. If you do not want to transfer any files, set <b>-nobody</b> to 1 and <b>-header</b> to 0.</dd> 
<dt><b>-prequote</b></dt> 
<dd>Pass a list of FTP or SFTP commands to send to the server after the transfer type has been set.</dd> 
<dt><b>-dirlistonly</b></dt> 
<dd>Set this option to 1 to list only file names in a directory instead of requesting a full directory listing with file sizes, dates, and similar information. This option works with both FTP and SFTP URLs.</dd>
<dd>For FTP, this causes an NLST command to be sent. Some FTP servers return only files in response to NLST, and may omit subdirectories and symbolic links.</dd> 
 
<dd>Setting this option to 1 also implies a directory listing even if the URL does not end with a slash, which would otherwise be required.</dd> 
 
<dd>Do not use this option together with <b>-wildcardmatch</b>, as it effectively disables that feature.</dd></dl>
<dl> 
<dt><b>-append</b></dt> 
<dd>Set this option to 1 to append to the remote file instead of overwriting it. This is useful only when uploading to an FTP site.</dd> 
<dt><b>-ftpuseeprt</b></dt> 
<dd>Set this option to 1 to make TclCurl use the EPRT and LPRT commands for active FTP transfers, which are enabled with <b>-ftpport</b>. When this option is enabled, TclCurl first attempts EPRT, then LPRT, and only then falls back to PORT. If this option is set to 0, only PORT is used.</dd> 
<dt><b>-ftpuseepsv</b></dt> 
<dd>Set this option to 1 to make TclCurl use the EPSV command for passive FTP transfers. This is the default behavior. When enabled, TclCurl first attempts EPSV before using PASV. If this option is set to 0, TclCurl uses only PASV.</dd> 
<dt><b>-ftpusepret</b></dt> 
<dd>Set this option to 1 to make TclCurl send a PRET command before PASV or EPSV. Some FTP servers, especially drftpd, require this non-standard command for directory listings and uploads or downloads in passive mode. This option has no effect for active FTP transfers.</dd> 
<dt><b>-ftpcreatemissingdirs</b></dt> 
<dd>Controls whether TclCurl should attempt to create a remote directory when the transfer requires that directory to exist, but a CWD command shows that it does not yet exist or cannot yet be entered.</dd>
<dd>This setting also applies to SFTP connections. TclCurl attempts to create the remote directory if it cannot obtain a handle to the target location. Creation fails if a file with the same name already exists, or if permissions do not allow directory creation.</dd> 
 
<dd>Accepted values:</dd></dl> <dl> 
<dt>1</dt> 
<dd>After a failed CWD, TclCurl attempts to create the missing remote directory and then continues with the transfer.</dd> 
<dt>2</dt> 
<dd>After a failed CWD, TclCurl attempts to create the missing remote directory. If the subsequent MKD command fails, TclCurl retries the CWD command before giving up. This is useful when multiple simultaneous connections target the same server and another connection may have created the directory in the meantime.</dd>
</dl> <dl> 
<dt><b>-ftpresponsetimeout</b></dt> 
<dd>Sets a timeout, in seconds, for how long the server may take to return a response to an FTP command before the session is considered hung. While TclCurl is waiting for such a response, this value overrides <b>-timeout</b>. If both options are used, <b>-ftpresponsetimeout</b> should normally be set to a value smaller than <b>-timeout</b>.</dd> 
<dt><b>-ftpalternativetouser</b></dt> 
<dd>Pass a string to use for authentication if the usual FTP USER user and PASS password negotiation fails. This is known to be required in some cases when connecting to Tumbleweed Secure Transport FTPS servers that use client-certificate authentication.</dd> 
<dt><b>-ftpskippasvip</b></dt> 
<dd>Set this option to 1 to make TclCurl ignore the IP address suggested by the server in its 227 response to TclCurl’s PASV command when opening the data connection. TclCurl instead reuses the same IP address already in use for the control connection, while still using the port number from the 227 response.</dd>
<dd>This option has no effect if PORT, EPRT, or EPSV is used instead of PASV.</dd></dl>
<dl> 
<dt><b>-ftpsslauth</b></dt> 
<dd>Selects how TclCurl issues AUTH TLS or AUTH SSL when FTP over SSL is enabled with <b>-ftpssl</b>.</dd>
<dd>This option may be needed for servers such as BSDFTPD-SSL, which do not handle AUTH SSL correctly and require AUTH TLS instead.</dd> 
 
<dd>Accepted values:</dd></dl> <dl> 
<dt>default</dt> 
<dd>Lets TclCurl choose.</dd> 
<dt>ssl</dt> 
<dd>Tries AUTH SSL first, and tries AUTH TLS only if that fails.</dd> 
<dt>tls</dt> 
<dd>Tries AUTH TLS first, and tries AUTH SSL only if that fails.</dd>
</dl> <dl> 
<dt><b>-ftpsslccc</b></dt> 
<dd>Controls use of CCC (Clear Command Channel). CCC shuts down the SSL/TLS layer after authentication, so the remainder of the control channel is unencrypted. This can allow NAT routers to inspect the FTP control channel.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>none</dt> 
<dd>Do not attempt to use CCC.</dd> 
<dt>passive</dt> 
<dd>Do not initiate the shutdown. Wait for the server to do so, and do not send a reply.</dd> 
<dt>active</dt> 
<dd>Initiate the shutdown and wait for a reply.</dd>
</dl> <dl> 
<dt><b>-ftpaccount</b></dt> 
<dd>Pass a string containing account data, or &quot;&quot; to disable it. If an FTP server requests account data after the user name and password have been provided, TclCurl sends this value with the ACCT command.</dd> 
<dt><b>-ftpfilemethod</b></dt> 
<dd>Selects how TclCurl navigates FTP paths. Accepted values are:</dd>
</dl> <dl> 
<dt>multicwd</dt> 
<dd>The default. TclCurl performs one CWD operation for each path component in the URL. For deep hierarchies this may require many commands. This is the method described by RFC 1738.</dd> 
<dt>nocwd</dt> 
<dd>TclCurl does not perform CWD at all. Instead it sends commands such as SIZE, RETR, and STOR with the full path.</dd> 
<dt>singlecwd</dt> 
<dd>TclCurl performs one CWD to the full target directory and then operates on the file normally. This is somewhat more standards compliant than nocwd, without the full overhead of multicwd.</dd>
</dl> <h2>PROTOCOL OPTIONS</h2>
<dl> 
<dt><b>-transfertext</b></dt> 
<dd>Set this option to 1 to use ASCII mode for FTP transfers instead of the default binary transfer mode. On Win32 systems, this does not set stdout to binary mode. This option can be useful when transferring text data between systems that treat characters such as newlines differently.</dd>
<dd><b>NOTE:</b> TclCurl does not perform full ASCII conversion during ASCII FTP transfers. It simply sets the transfer mode to ASCII and performs a normal transfer.</dd></dl>
<dl> 
<dt><b>-proxytransfermode</b></dt> 
<dd>Set this option to 1 to make TclCurl set the transfer mode, binary or ASCII, for FTP transfers performed through an HTTP proxy by appending ;type=a or ;type=i to the URL. If this option is omitted or set to 0, <b>-transfertext</b> has no effect for FTP transfers performed through an HTTP proxy. Not all proxies support this feature.</dd> 
<dt><b>-crlf</b></dt> 
<dd>Set this option to 1 to make TclCurl convert Unix newlines to CRLF newlines during transfers. Set it to 0 to disable this behavior.</dd> 
<dt><b>-range</b></dt> 
<dd>Pass a string specifying the requested range. The format is X-Y, where either X or Y may be omitted. HTTP transfers also support multiple ranges separated by commas, as in X-Y,N-M. When multiple ranges are requested over HTTP, the server returns the response document in pieces using standard MIME separation rules.</dd>
<dd>Range requests are supported only for HTTP, FTP, and FILE transfers.</dd></dl>
<dl> 
<dt><b>-resumefrom</b></dt> 
<dd>Pass the offset, in bytes, at which the transfer should start. Set this option to 0 to start the transfer from the beginning, which disables resume behavior.</dd>
<dd>For FTP, set this option to -1 to start from the end of the target file, which is useful when continuing an interrupted upload.</dd> 
 
<dd>For FTP uploads, the resume position specifies where in the local source file TclCurl should resume reading. The data read from that point is then appended to the remote target file.</dd></dl>
<dl> 
<dt><b>-customrequest</b></dt> 
<dd>Pass a string containing the request method to use instead of the default method, such as GET or HEAD, when making an HTTP request. This is useful for methods such as DELETE and other less common HTTP requests. Use this option only when the server is known to support the specified method.</dd>
<dd>TclCurl still behaves internally according to the type of request it would otherwise have used. As a result, changing the request method with this option can produce inconsistent behavior if the corresponding request type is not selected through the usual dedicated option. For example, to make a proper HEAD request, use <b>-nobody</b>. To make a proper POST request, use <b>-post</b> or <b>-postfields</b>.</dd></dl>
<dl> 
<dt><b>-filetime</b></dt> 
<dd>Set this option to 1 to make TclCurl attempt to obtain the modification time of the remote document during the transfer. This requires the remote server either to send the time directly or to support a command for querying it. After the transfer, the filetime value can be retrieved with the getinfo procedure.</dd>
<dd>For FTP transfers, this typically means that the server must support a command for querying the remote file modification time, such as MDTM. If the server does not provide this information, the transfer can still succeed, but the retrieved filetime value remains unknown.</dd></dl>
<dl> 
<dt><b>-nobody</b></dt> 
<dd>Set this option to 1 to omit the body from the output. This is relevant only for protocols that distinguish between a header part and a body part. For HTTP and HTTPS, this causes TclCurl to issue a HEAD request.</dd>
<dd>To change the request back to GET, use <b>-httpget</b>. To switch to POST, use <b>-post</b> or a related option.</dd></dl>
<dl> 
<dt><b>-infilesize</b></dt> 
<dd>Use this option when uploading a file to specify the expected size of the input file.</dd>
<dd>This option is mandatory for uploads performed with SCP.</dd></dl>
<dl> 
<dt><b>-upload</b></dt> 
<dd>Set this option to 1 to prepare for an upload. The <b>-infile</b> and <b>-infilesize</b> options are also relevant for uploads. If the protocol is HTTP, uploading means using the PUT request unless you tell TclCurl otherwise.</dd>
<dd>Using PUT with HTTP 1.1 implies the use of a “Expect: 100-continue” header. You can disable this header with <b>-httpheader</b> as usual.</dd> 
 
<dd>If you use PUT to a HTTP 1.1 server, you can upload data without knowing the size before starting the transfer if you use chunked encoding. You enable this by adding a header like “Transfer-Encoding: chunked” with <b>-httpheader</b>. With HTTP 1.0 or without chunked transfer, you must specify the size.</dd></dl>
<dl> 
<dt>-maxfilesize</dt> 
<dd>This allows you to specify the maximum size (in bytes) of a file to download. If the file requested is larger than this value, the transfer will not start and error ‘filesize exceeded’ (63) will be returned.</dd>
<dd>NOTE: The file size is not always known prior to download, and for such files this option has no effect even if the file transfer ends up being larger than this given limit. This concerns both FTP and HTTP transfers.</dd></dl>
<dl> 
<dt>-timecondition</dt> 
<dd>Defines how the <b>timevalue</b> value is treated. Accepted values are ifmodsince and ifunmodsince. This feature applies to HTTP, FTP, and FILE.</dd> 
<dt>-timevalue</dt> 
<dd>This should be the time in seconds since 1 jan 1970, and the time will be used in a condition as specified with <b>timecondition</b>.</dd>
</dl> <h2>CONNECTION OPTIONS</h2>
<dl> 
<dt><b>-timeout</b></dt> 
<dd>Pass the maximum time, in seconds, that a TclCurl transfer operation may take. Name resolution alone may take a noticeable amount of time, so setting this value too low can abort otherwise normal operations.</dd>
<dd>This option may cause libcurl to use SIGALRM to interrupt blocking system calls. On Unix-like systems, signals may therefore be used unless <b>-nosignal</b> is enabled.</dd></dl>
<dl> 
<dt><b>-timeoutms</b></dt> 
<dd>Like <b>-timeout</b>, but takes a value in milliseconds. If libcurl is built to use the standard system name resolver, name resolution still uses full-second timeout granularity.</dd> 
<dt><b>-lowspeedlimit</b></dt> 
<dd>Pass the speed, in bytes per second, below which the transfer rate must remain during <b>-lowspeedtime</b> seconds before TclCurl considers the transfer too slow and aborts it.</dd> 
<dt><b>-lowspeedtime</b></dt> 
<dd>Pass the number of seconds during which the transfer speed must stay below <b>-lowspeedlimit</b> before TclCurl considers the transfer too slow and aborts it.</dd> 
<dt><b>-maxsendspeed</b></dt> 
<dd>Pass a speed in bytes per second. If an upload exceeds this average speed during the transfer, TclCurl pauses the transfer as needed to keep the average rate less than or equal to the specified value. The default is unlimited speed.</dd> 
<dt><b>-maxrecvspeed</b></dt> 
<dd>Pass a speed in bytes per second. If a download exceeds this average speed during the transfer, TclCurl pauses the transfer as needed to keep the average rate less than or equal to the specified value. The default is unlimited speed.</dd> 
<dt><b>-maxconnects</b></dt> 
<dd>Sets the size of the persistent connection cache for protocols that support persistent connections. This value is the maximum number of simultaneous connections TclCurl may cache in the easy handle. The default is 5.</dd>
<dd>When the maximum is reached, TclCurl closes the oldest cached connection to prevent the number of open connections from increasing further.</dd> 
 
<dd><b>NOTE:</b> If transfers have already been performed with this easy handle, reducing <b>-maxconnects</b> may cause existing open connections to be closed earlier than expected.</dd> 
 
<dd>If this easy handle is added to a multi handle, this setting is ignored. In that case, configure the corresponding <b>maxconnects</b> option on the multi handle instead.</dd></dl>
<dl> 
<dt><b>-connecttimeout</b></dt> 
<dd>Pass the maximum time, in seconds, that the connection phase may take. This limits only the time required to establish the connection. Once the connection has been established, this option no longer applies. Set it to 0 to disable the connection timeout.</dd>
<dd>On Unix-like systems, signals may be used unless <b>-nosignal</b> is enabled.</dd></dl>
<dl> 
<dt><b>-connecttimeoutms</b></dt> 
<dd>Like <b>-connecttimeout</b>, but takes a value in milliseconds. If libcurl is built to use the standard system name resolver, name resolution still uses full-second timeout granularity.</dd> 
<dt><b>-ipresolve</b></dt> 
<dd>Selects which IP address families may be used when resolving host names. This option is relevant only when a host name resolves to more than one IP version.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>whatever</dt> 
<dd>The default. Resolves addresses using all IP versions supported by the system.</dd> 
<dt>v4</dt> 
<dd>Resolves only IPv4 addresses.</dd> 
<dt>v6</dt> 
<dd>Resolves only IPv6 addresses.</dd>
</dl> <dl> 
<dt><b>-resolve</b></dt> 
<dd>Pass a list of host name resolution entries to use for requests made with this handle.</dd>
<dd>Each entry must use the format HOST:PORT:ADDRESS, where HOST is the name TclCurl tries to resolve, PORT is the destination service port, and ADDRESS is the numeric IP address to use. If libcurl supports IPv6, ADDRESS may be either an IPv4 or an IPv6 address.</dd> 
 
<dd>This option effectively pre-populates the DNS cache with entries for a given HOST:PORT pair, so redirects and other requests to the same HOST:PORT use the supplied ADDRESS.</dd> 
 
<dd>To remove an entry from the DNS cache, include a string in the form -HOST:PORT. The host name must be prefixed with a dash, and both the host name and port must exactly match an entry added earlier.</dd></dl>
<dl> 
<dt><b>-usessl</b></dt> 
<dd>Selects the desired level of SSL or TLS use for the transfer. This option is relevant for protocols such as FTP, SMTP, POP3, and IMAP.</dd>
<dd>You can also use ftps:// URLs to enable SSL/TLS explicitly for both the control connection and the data connection.</dd> 
 
<dd>Accepted values:</dd></dl> <dl> 
<dt>nope</dt> 
<dd>Do not attempt to use SSL.</dd> 
<dt>try</dt> 
<dd>Attempt to use SSL, but continue even if it cannot be negotiated.</dd> 
<dt>control</dt> 
<dd>Use SSL for the control connection, or fail with use ssl failed (64).</dd> 
<dt>all</dt> 
<dd>Use SSL for all communication, or fail with use ssl failed (64).</dd>
</dl> <h2>SSL AND SECURITY OPTIONS</h2>
<dl> 
<dt><b>-sslcert</b></dt> 
<dd>Pass a string containing the file name of the certificate to use. The default format is PEM, and it can be changed with <b>-sslcerttype</b>.</dd>
<dd>When libcurl is built against NSS, this value is the nickname of the certificate to use for authentication. To use a file in the current directory in that case, prefix it with ./ to avoid confusion with a nickname.</dd></dl>
<dl> 
<dt><b>-sslcerttype</b></dt> 
<dd>Pass a string specifying the format of the certificate given with <b>-sslcert</b>.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>PEM</dt> 
<dd>PEM format.</dd> 
<dt>DER</dt> 
<dd>DER format.</dd>
</dl> <dl> 
<dt><b>-sslkey</b></dt> 
<dd>Pass a string containing the file name of the private key to use. The default format is PEM, and it can be changed with <b>-sslkeytype</b>.</dd> 
<dt><b>-sslkeytype</b></dt> 
<dd>Pass a string specifying the format of the private key given with <b>-sslkey</b>.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>PEM</dt> 
<dd>PEM format.</dd> 
<dt>DER</dt> 
<dd>DER format.</dd> 
<dt>ENG</dt> 
<dd>Uses a crypto engine. In this case <b>-sslkey</b> is interpreted as an identifier passed to the engine, and <b>-sslengine</b> must also be set.</dd>
<dd><b>NOTE:</b> The DER private-key format may not work with some OpenSSL versions because of upstream limitations.</dd></dl>
<dl> 
<dt><b>-keypasswd</b></dt> 
<dd>Pass a string containing the passphrase required to use the private key specified with <b>-sslkey</b> or <b>-sshprivatekeyfile</b>.</dd>
<dd>A passphrase is not needed to load a certificate itself, but it may be needed to load the corresponding private key.</dd> 
 
<dd>This option was formerly known as <b>-sslkeypasswd</b> and <b>-sslcertpasswd</b>.</dd></dl>
<dl> 
<dt><b>-sslengine</b></dt> 
<dd>Pass a string containing the identifier of the crypto engine to use for private-key operations.</dd>
<dd><b>NOTE:</b> If the crypto engine cannot be loaded, TclCurl returns an error.</dd></dl>
<dl> 
<dt><b>-sslenginedefault</b></dt> 
<dd>Set this option to 1 to make the selected crypto engine the default for asymmetric cryptographic operations.</dd>
<dd><b>NOTE:</b> If the crypto engine cannot be made the default, TclCurl returns an error.</dd></dl>
<dl> 
<dt><b>-sslversion</b></dt> 
<dd>Selects the SSL or TLS protocol version to use.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>default</dt> 
<dd>Uses the default behavior. TclCurl attempts to negotiate an appropriate protocol version with the remote server.</dd> 
<dt>tlsv1</dt> 
<dd>Requires TLSv1 or later.</dd> 
<dt>sslv2</dt> 
<dd>Requires SSLv2.</dd> 
<dt>sslv3</dt> 
<dd>Requires SSLv3.</dd> 
<dt>tlsv1_0</dt> 
<dd>Requires TLSv1.0 or later.</dd> 
<dt>tlsv1_1</dt> 
<dd>Requires TLSv1.1 or later.</dd> 
<dt>tlsv1_2</dt> 
<dd>Requires TLSv1.2 or later.</dd> 
<dt>tlsv1_3</dt> 
<dd>Requires TLSv1.3 or later.</dd> 
<dt>maxdefault</dt> 
<dd>Uses the maximum TLS version supported by libcurl or by the SSL backend’s default configuration.</dd> 
<dt>maxtlsv1_0</dt> 
<dd>Sets the maximum supported TLS version to TLSv1.0.</dd> 
<dt>maxtlsv1_1</dt> 
<dd>Sets the maximum supported TLS version to TLSv1.1.</dd> 
<dt>maxtlsv1_2</dt> 
<dd>Sets the maximum supported TLS version to TLSv1.2.</dd> 
<dt>maxtlsv1_3</dt> 
<dd>Sets the maximum supported TLS version to TLSv1.3.</dd>
</dl> <dl> 
<dt><b>-sslverifypeer</b></dt> 
<dd>Controls whether TclCurl verifies the authenticity of the peer certificate. Set this option to 1 to enable verification or to 0 to disable it. The default is 1.</dd>
<dd>During the SSL or TLS handshake, the server sends a certificate declaring its identity. TclCurl verifies that certificate against a chain of trust rooted in one or more certification authority (CA) certificates.</dd> 
 
<dd>TclCurl uses the default CA bundle provided by libcurl, but you can specify alternate certificates with <b>-cainfo</b> or <b>-capath</b>.</dd> 
 
<dd>If <b>-sslverifypeer</b> is nonzero and verification fails, the connection fails. If this option is 0, peer-certificate verification is skipped.</dd> 
 
<dd>Certificate verification alone does not confirm that the peer is the specific host you intended to contact. Use <b>-sslverifyhost</b> to control host-name verification.</dd></dl>
<dl> 
<dt><b>-cainfo</b></dt> 
<dd>Pass the name of a file containing one or more CA certificates used to verify the peer certificate.</dd>
<dd>This option is meaningful primarily together with <b>-sslverifypeer</b>. If peer verification is disabled, <b>-cainfo</b> does not need to name an accessible file.</dd> 
 
<dd>By default, this option is set to the system path of libcurl’s CA bundle, as determined when libcurl was built.</dd> 
 
<dd>When libcurl is built against NSS, this value refers to the directory containing the NSS certificate database.</dd></dl>
<dl> 
<dt><b>-issuercert</b></dt> 
<dd>Pass the name of a file containing a CA certificate in PEM format. If this option is set, an additional check is performed to verify that the peer certificate was issued by the CA certificate provided here.</dd>
<dd>This is useful in multi-level PKI environments where the peer certificate must be constrained to a specific branch of the certificate hierarchy.</dd> 
 
<dd>This option is meaningful only when used together with <b>-sslverifypeer</b>. Otherwise, failure of this additional check is not treated as a connection failure.</dd></dl>
<dl> 
<dt><b>-capath</b></dt> 
<dd>Pass the name of a directory containing multiple CA certificates to use when verifying the peer certificate.</dd>
<dd>When libcurl is built against OpenSSL, this directory must be prepared with the openssl c_rehash utility. This option is meaningful primarily together with <b>-sslverifypeer</b>. If peer verification is disabled, <b>-capath</b> does not need to name an accessible directory.</dd> 
 
<dd>This option is OpenSSL-specific and has no effect when libcurl is built against GnuTLS. NSS-based libcurl provides it only for backward compatibility.</dd> 
 
<dd>On Windows, this option may not work because of OpenSSL limitations.</dd></dl>
<dl> 
<dt><b>-crlfile</b></dt> 
<dd>Pass the name of a file containing one or more certificate revocation lists in PEM format to use during certificate validation.</dd>
<dd>When libcurl is built against NSS or GnuTLS, there is no supported way to influence revocation checking with this option. When libcurl is built with OpenSSL support, both X509_V_FLAG_CRL_CHECK and X509_V_FLAG_CRL_CHECK_ALL are enabled if a CRL file is provided, so CRL checking is applied throughout the certificate chain.</dd> 
 
<dd>This option is meaningful only when used together with <b>-sslverifypeer</b>.</dd> 
 
<dd>If the CRL file cannot be loaded, the SSL exchange fails with the specific error code CURLE_SSL_CRL_BADFILE. A certificate-verification failure caused by revocation information in the CRL does not produce that specific error code.</dd></dl>
<dl> 
<dt><b>-sslverifyhost</b></dt> 
<dd>Controls whether TclCurl verifies that the server certificate matches the host name you intended to contact.</dd>
<dd>During the SSL or TLS handshake, the server sends a certificate declaring its identity.</dd> 
 
<dd>When <b>-sslverifyhost</b> is set to 2, the certificate must identify the intended server or the connection fails. TclCurl considers the server to match when the Common Name field or a Subject Alternative Name field in the certificate matches the host name in the URL.</dd> 
 
<dd>When this option is set to 1, the certificate must contain a Common Name field, but the specific name is not checked. This setting is generally not useful.</dd> 
 
<dd>When this option is set to 0, the connection succeeds regardless of the names contained in the certificate.</dd> 
 
<dd>The default value is 2.</dd> 
 
<dd>This option verifies the host identity claimed by the certificate. To verify that the certificate itself is trusted, use <b>-sslverifypeer</b>. If libcurl is built against NSS and <b>-sslverifypeer</b> is 0, <b>-sslverifyhost</b> is ignored.</dd></dl>
<dl> 
<dt><b>-certinfo</b></dt> 
<dd>Set this option to 1 to enable collection of certificate-chain information. When enabled, TclCurl, if built against OpenSSL, extracts certificate details from the chain used in the SSL connection.</dd>
<dd>That information can be retrieved after the transfer with the <b>getinfo</b> command and its certinfo option.</dd></dl>
<dl> 
<dt><b>-randomfile</b></dt> 
<dd>Pass a file name. TclCurl uses this file as a source of randomness for the SSL random engine. <i>This option was deprecated in libcurl v7.84 and is</i> <i>disabled by default in the TclCurl build. See </i><i>README.md</i><i> for instructions</i> <i>on how to re-enable it.</i></dd> 
<dt><b>-egdsocket</b></dt> 
<dd>Pass the path name of an Entropy Gathering Daemon socket. TclCurl uses it as a source of randomness for the SSL random engine. <i>This option was</i> <i>deprecated in libcurl v7.84 and is disabled by default in the TclCurl</i> <i>build. See </i><i>README.md</i><i> for instructions on how to re-enable it.</i></dd> 
<dt><b>-sslcipherlist</b></dt> 
<dd>Pass a string containing the cipher list to use for the SSL or TLS connection. The list consists of one or more cipher strings separated normally by colons, although commas or spaces are also accepted. The characters !, -, and + may also be used as operators.</dd>
<dd>With OpenSSL and GnuTLS, valid examples include RC4-SHA, SHA1+DES, TLSv1, and DEFAULT. The default list is usually defined by the SSL backend at build time.</dd> 
 
<dd>With NSS, valid examples include rsa_rc4_128_md5 and rsa_aes_128_sha. NSS does not support incremental add or remove semantics for ciphers. If this option is used, all known ciphers are disabled and only the ciphers listed here are enabled.</dd> 
 
<dd>For details about cipher-list syntax, see: <a href="http://www.openssl.org/docs/apps/ciphers.html">http://www.openssl.org/docs/apps/ciphers.html</a></dd> 
 
<dd>For NSS-specific cipher-list details, see: <a href="http://directory.fedora.redhat.com/docs/mod_nss.html">http://directory.fedora.redhat.com/docs/mod_nss.html</a></dd></dl>
<dl> 
<dt><b>-sslsessionidcache</b></dt> 
<dd>Set this option to 0 to disable TclCurl’s use of SSL session-ID caching, or to 1 to enable it. The default is 1.</dd>
<dd>In normal circumstances, reusing SSL session IDs is harmless and may improve performance. However, some broken SSL implementations may require this option to be disabled.</dd></dl>
<dl> 
<dt><b>-krblevel</b></dt> 
<dd>Selects the Kerberos security level for FTP and thereby also enables Kerberos awareness.</dd>
<dd>Accepted values are clear, safe, confidential, and private. If the string does not match one of these values, private is used.</dd> 
 
<dd>Set the string to NULL to disable Kerberos 4. Set it to &quot;&quot; to disable Kerberos support for FTP.</dd></dl>
<dl> 
<dt><b>-gssapidelegation</b></dt> 
<dd>Selects the GSSAPI credential delegation mode.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>flag</dt> 
<dd>Allows unconditional delegation.</dd> 
<dt>policyflag</dt> 
<dd>Delegates only if the OK-AS-DELEGATE flag is set in the service ticket, provided that this feature is supported by the GSSAPI implementation and that GSS_C_DELEG_POLICY_FLAG was available at compile time.</dd>
<dd>Delegation is disabled by default since 7.21.7.</dd></dl> <h2>SSH OPTIONS</h2>
<dl> 
<dt><b>-sshauthtypes</b></dt> 
<dd>Selects the allowed SSH authentication types.</dd>
<dd>Accepted values are:</dd></dl> <dl> 
<dt>publickey</dt> 
<dd>Use public-key authentication.</dd> 
<dt>password</dt> 
<dd>Use password authentication.</dd> 
<dt>host</dt> 
<dd>Use host-based authentication.</dd> 
<dt>keyboard</dt> 
<dd>Use keyboard-interactive authentication.</dd> 
<dt>any</dt> 
<dd>Let TclCurl select an authentication method automatically.</dd>
</dl> <dl> 
<dt><b>-sshhostpublickeymd5</b></dt> 
<dd>Pass a string containing 32 hexadecimal digits. The string must be the 128-bit MD5 checksum of the remote host public key. TclCurl rejects the connection unless the checksum matches.</dd>
<dd>This option applies only to SCP and SFTP transfers.</dd></dl>
<dl> 
<dt><b>-sshpublickeyfile</b></dt> 
<dd>Pass the file name of the public key to use.</dd>
<dd>If this option is not used, TclCurl defaults to $HOME/.ssh/id_dsa.pub when the HOME environment variable is set, and to id_dsa.pub in the current directory otherwise.</dd></dl>
<dl> 
<dt><b>-sshprivatekeyfile</b></dt> 
<dd>Pass the file name of the private key to use.</dd>
<dd>If this option is not used, TclCurl defaults to $HOME/.ssh/id_dsa when the HOME environment variable is set, and to id_dsa in the current directory otherwise.</dd> 
 
<dd>If the private key is passphrase-protected, use <b>-keypasswd</b> to specify the passphrase.</dd></dl>
<dl> 
<dt><b>-sshknownhosts</b></dt> 
<dd>Pass a string containing the file name of the known_hosts file to use. The file must use the OpenSSH known_hosts format supported by libssh2.</dd>
<dd>If this option is set, TclCurl accepts connections only to hosts that are present in that file with a matching public key. Use <b>-sshkeyproc</b> to override the default behavior for host and key matching.</dd></dl>
<dl> 
<dt><b>-sshkeyproc</b></dt> 
<dd>Pass the name of a callback procedure that TclCurl invokes after known_hosts matching has been performed, so that the application can decide how the connection should proceed.</dd>
<dd>The callback is invoked only if <b>-sshknownhosts</b> is also set.</dd> 
 
<dd>The callback receives a list with three elements:</dd></dl> <dl> 
<dt>1.</dt> 
<dd>A list containing the key type from the known_hosts file and the key itself.  </dd> 
<dt>2.</dt> 
<dd>A list containing the key type presented by the remote host and the key itself.  </dd> 
<dt>3.</dt> 
<dd>A value describing TclCurl’s matching result.</dd>
<dd>Possible key-type values are rsa, rsa1, dss, and unknown.</dd> 
 
<dd>Possible match-result values are match, mismatch, missing, and error.</dd> 
 
<dd>Return values:</dd></dl> <dl> 
<dt>0</dt> 
<dd>Accept the host and key. TclCurl appends the host and key to the known_hosts file before continuing with the connection. If the host and key are not already present in the in-memory known-hosts pool, TclCurl also adds them there. Updating the file is done by replacing it with a new copy, so the file permissions must allow that.</dd> 
<dt>1</dt> 
<dd>Accept the host and key, and continue with the connection. If the host and key are not already present in the in-memory known-hosts pool, TclCurl also adds them there.</dd> 
<dt>2</dt> 
<dd>Reject the host and key. TclCurl closes the connection.</dd> 
<dt>3</dt> 
<dd>Reject the host and key, but keep the SSH connection alive. This can be useful if the application needs to inspect the host or key state and then retry without incurring the full setup cost again.</dd>
<dd>Any other return value causes TclCurl to close the connection.</dd></dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-headervar</b></dt> 
<dd>Name of the Tcl array variable in which TclCurl stores the headers returned by the server.</dd> 
<dt><b>-bodyvar</b></dt> 
<dd>Name of the Tcl variable in which TclCurl stores the requested file contents. The stored data may be either text or binary data.</dd> 
<dt><b>-canceltransvarname</b></dt> 
<dd>Name of a Tcl variable used together with <b>-progressproc</b>. If the progress callback sets this variable to 1, the transfer is canceled.</dd> 
<dt><b>-command</b></dt> 
<dd>Executes the given command after the transfer has completed.</dd>
<dd>This option works only with blocking transfers and therefore has limited practical use.</dd></dl>
<dl> 
<dt><b>-share</b></dt> 
<dd>Pass a share handle. The share handle must have been created previously by calling <b>curl::shareinit</b>.</dd>
<dd>Setting this option causes the easy handle to use data from the shared handle instead of keeping its own separate copy. See <i>tclcurl_share</i> for details.</dd></dl>
<dl> 
<dt><b>-newfileperms</b></dt> 
<dd>Pass a numeric value specifying the permissions assigned to newly created files on the remote server. The default value is 0644, but any valid value may be used.</dd>
<dd>This option applies only to sftp://, scp://, and file:// transfers.</dd></dl>
<dl> 
<dt><b>-newdirectoryperms</b></dt> 
<dd>Pass a numeric value specifying the permissions assigned to newly created directories on the remote server. The default value is 0755, but any valid value may be used.</dd>
<dd>This option applies only to sftp://, scp://, and file:// transfers.</dd></dl> <h2>TELNET OPTIONS</h2>
<dl> 
<dt>-telnetoptions</dt> 
<dd>Pass a list with variables to pass to the telnet negotiations. The variables should be in the format . TclCurl supports the options ‘TTYPE’, ‘XDISPLOC’ and ‘NEW_ENV’. See the TELNET standard for details.</dd>
</dl> <h2>NOT SUPPORTED</h2>
<p>Some of the options libcurl offers are not supported, I don’t think them worth supporting in TclCurl but if you need one of them don’t forget to complain:</p>
<p><b>CURLOPT</b><b><i>FRESH</i></b><b>CONNECT, CURLOPT</b><b><i>FORBID</i></b><b>REUSE, CURLOPT_PRIVATE,</b></p>
<p><b>CURLOPT</b><b><i>SSL</i></b><b>CTX</b><b><i>FUNCTION, CURLOPT</i></b><b>SSL</b><b><i>CTX</i></b><b>DATA, CURLOPT</b><b><i>SSL</i></b><b>CTX_FUNCTION and</b></p>
<p><b>CURLOPT</b><b><i>CONNECT</i></b><b>ONLY, CURLOPT</b><b><i>OPENSOCKETFUNCTION, CURLOPT</i></b><b>OPENSOCKETDATA.</b></p> <h2>curlHandle perform</h2>
<p>This procedure is called after the</p>
<p><b>init</b></p>
<p>and all the</p>
<p><b>configure</b></p>
<p>calls are made, and will perform the transfer as described in the options.</p>
<p>It must be called with the same <i>curlHandle</i> <b>curl::init</b> call returned. You can do any amount of calls to perform while using the same handle. If you intend to transfer more than one file, you are even encouraged to do so. TclCurl will then attempt to re-use the same connection for the following transfers, thus making the operations faster, less CPU intense and using less network resources. Just note that you will have to use configure between the invokes to set options for the following perform.</p>
<p>You must never call this procedure simultaneously from two places using the same handle. Let it return first before invoking it another time. If you want parallel transfers, you must use several curl handles.</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>0 if all went well, non-zero if it didn’t. In case of error, if the errorbuffer was set with configure there will be a readable error message. The error codes are:</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>Unsupported protocol. This build of TclCurl has no support for this protocol.</dd> 
<dt><b>2</b></dt> 
<dd>Very early initialization code failed. This is likely to be and internal error or a resource problem where something fundamental couldn’t get done at init time.</dd> 
<dt><b>3</b></dt> 
<dd>URL malformat. The syntax was not correct.</dd> 
<dt><b>4</b></dt> 
<dd>A requested feature, protocol or option was not found built-in in this libcurl due to a build-time decision. This means that a feature or option was not enabled or explicitly disabled when libcurl was built and in order to get it to function you have to get a rebuilt libcurl.</dd> 
<dt><b>5</b></dt> 
<dd>Couldn’t resolve proxy. The given proxy host could not be resolved.</dd> 
<dt><b>6</b></dt> 
<dd>Couldn’t resolve host. The given remote host was not resolved.</dd> 
<dt><b>7</b></dt> 
<dd>Failed to connect to host or proxy.</dd> 
<dt><b>8</b></dt> 
<dd>FTP weird server reply. The server sent data TclCurl couldn’t parse. The given remote server is probably not an OK FTP server.</dd> 
<dt><b>9</b></dt> 
<dd>We were denied access to the resource given in the URL. For FTP, this occurs while trying to change to the remote directory.</dd> 
<dt><b>11</b></dt> 
<dd>FTP weird PASS reply. TclCurl couldn’t parse the reply sent to the PASS request.</dd> 
<dt><b>13</b></dt> 
<dd>FTP weird PASV reply, TclCurl couldn’t parse the reply sent to the PASV or EPSV request.</dd> 
<dt><b>14</b></dt> 
<dd>FTP weird 227 format. TclCurl couldn’t parse the 227-line the server sent.</dd> 
<dt><b>15</b></dt> 
<dd>FTP can’t get host. Couldn’t resolve the host IP we got in the 227-line.</dd> 
<dt><b>17</b></dt> 
<dd>FTP couldn’t set type. Couldn’t change transfer method to either binary or ascii.</dd> 
<dt><b>18</b></dt> 
<dd>Partial file. Only a part of the file was transferred, this happens when the server first reports an expected transfer size and then delivers data that doesn’t match the given size.</dd> 
<dt><b>19</b></dt> 
<dd>FTP couldn’t RETR file, we either got a weird reply to a ‘RETR’ command or a zero byte transfer.</dd> 
<dt><b>21</b></dt> 
<dd>Quote error. A custom ‘QUOTE’ returned error code 400 or higher (for FTP) or otherwise indicated unsuccessful completion of the command.</dd> 
<dt><b>22</b></dt> 
<dd>HTTP returned error. This return code only appears if <b>-failonerror</b> is used and the HTTP server returns an error code that is 400 or higher.</dd> 
<dt><b>23</b></dt> 
<dd>Write error. TclCurl couldn’t write data to a local filesystem or an error was returned from a write callback.</dd> 
<dt><b>25</b></dt> 
<dd>Failed upload failed. For FTP, the server typcially denied the STOR command. The error buffer usually contains the server’s explanation to this.</dd> 
<dt><b>26</b></dt> 
<dd>Read error. There was a problem reading from a local file or an error was returned from the read callback.</dd> 
<dt><b>27</b></dt> 
<dd>Out of memory. A memory allocation request failed. This should never happen unless something weird is going on in your computer.</dd> 
<dt><b>28</b></dt> 
<dd>Operation timeout. The specified time-out period was reached according to the conditions.</dd> 
<dt><b>30</b></dt> 
<dd>The FTP PORT command failed, not all FTP servers support the PORT command, try doing a transfer using PASV instead!.</dd> 
<dt><b>31</b></dt> 
<dd>FTP couldn’t use REST. This command is used for resumed FTP transfers.</dd> 
<dt><b>33</b></dt> 
<dd>Range error. The server doesn’t support or accept range requests.</dd> 
<dt><b>34</b></dt> 
<dd>HTTP post error. Internal post-request generation error.</dd> 
<dt><b>35</b></dt> 
<dd>SSL connect error. The SSL handshaking failed, the error buffer may have a clue to the reason, could be certificates, passwords, …</dd> 
<dt><b>36</b></dt> 
<dd>The download could not be resumed because the specified offset was out of the file boundary.</dd> 
<dt><b>37</b></dt> 
<dd>A file given with FILE:// couldn’t be read. Did you checked the permissions?</dd> 
<dt><b>38</b></dt> 
<dd>LDAP cannot bind. LDAP bind operation failed.</dd> 
<dt><b>39</b></dt> 
<dd>LDAP search failed.</dd> 
<dt><b>41</b></dt> 
<dd>A required zlib function was not found.</dd> 
<dt><b>42</b></dt> 
<dd>Aborted by callback. An application told TclCurl to abort the operation.</dd> 
<dt><b>43</b></dt> 
<dd>Internal error. A function was called with a bad parameter.</dd> 
<dt><b>45</b></dt> 
<dd>Interface error. A specified outgoing interface could not be used.</dd> 
<dt><b>47</b></dt> 
<dd>Too many redirects. When following redirects, TclCurl hit the maximum amount, set your limit with –maxredirs</dd> 
<dt><b>48</b></dt> 
<dd>An option passed to TclCurl is not recognized/known. Refer to the appropriate documentation. This is most likely a problem in the program that uses TclCurl. The error buffer might contain more specific information about which exact option it concerns.</dd> 
<dt><b>49</b></dt> 
<dd>A telnet option string was illegally formatted.</dd> 
<dt><b>51</b></dt> 
<dd>The remote peer’s SSL certificate or SSH md5 fingerprint wasn’t ok</dd> 
<dt><b>52</b></dt> 
<dd>The server didn’t reply anything, which here is considered an error.</dd> 
<dt><b>53</b></dt> 
<dd>The specified crypto engine wasn’t found.</dd> 
<dt><b>54</b></dt> 
<dd>Failed setting the selected SSL crypto engine as default!</dd> 
<dt><b>55</b></dt> 
<dd>Failed sending network data.</dd> 
<dt><b>56</b></dt> 
<dd>Failure with receiving network data.</dd> 
<dt><b>58</b></dt> 
<dd>Problem with the local client certificate.</dd> 
<dt><b>59</b></dt> 
<dd>Couldn’t use specified SSL cipher.</dd> 
<dt><b>60</b></dt> 
<dd>Peer certificate cannot be authenticated with known CA certificates.</dd> 
<dt><b>61</b></dt> 
<dd>Unrecognized transfer encoding.</dd> 
<dt><b>62</b></dt> 
<dd>Invalid LDAP URL.</dd> 
<dt><b>63</b></dt> 
<dd>Maximum file size exceeded.</dd> 
<dt><b>64</b></dt> 
<dd>SSL use failed.</dd> 
<dt><b>65</b></dt> 
<dd>Sending the data requires a rewind that failed, since TclCurl should take care of it for you, it means you found a bug.</dd> 
<dt><b>66</b></dt> 
<dd>Failed to initialise ssl engine.</dd> 
<dt><b>67</b></dt> 
<dd>Failed to login, user password or similar was not accepted.</dd> 
<dt><b>68</b></dt> 
<dd>File not found on TFTP server.</dd> 
<dt><b>69</b></dt> 
<dd>There is a permission problem with the TFTP request.</dd> 
<dt><b>70</b></dt> 
<dd>The remote server has run out of space.</dd> 
<dt><b>71</b></dt> 
<dd>Illegal TFTP operation.</dd> 
<dt><b>72</b></dt> 
<dd>Unknown transfer ID.</dd> 
<dt><b>73</b></dt> 
<dd>TFTP file already exists and will not be overwritten.</dd> 
<dt><b>74</b></dt> 
<dd>No such user in the TFTP server and good behaving TFTP servers should never return this.</dd> 
<dt><b>75</b></dt> 
<dd>Character conversion failed.</dd> 
<dt><b>77</b></dt> 
<dd>Problem with reading the SSL CA cert (path? access rights?).</dd> 
<dt><b>78</b></dt> 
<dd>Remote file not found</dd> 
<dt><b>79</b></dt> 
<dd>Error from the SSH layer</dd> 
<dt><b>80</b></dt> 
<dd>Failed to shut down the SSL connection</dd> 
<dt><b>82</b></dt> 
<dd>Failed to load CRL file</dd> 
<dt><b>83</b></dt> 
<dd>Issuer check failed</dd> 
<dt><b>84</b></dt> 
<dd>The FTP server does not understand the PRET command at all or does not support the given argument. Be careful when using <b>-customrequest</b>, a custom LIST command will be sent with PRET CMD before PASV as well.</dd> 
<dt><b>85</b></dt> 
<dd>Mismatch of RTSP CSeq numbers.</dd> 
<dt><b>86</b></dt> 
<dd>Mismatch of RTSP Session Identifiers.</dd> 
<dt><b>87</b></dt> 
<dd>Unable to parse FTP file list (during FTP wildcard downloading).</dd> 
<dt><b>88</b></dt> 
<dd>Chunk callback reported error.</dd>
</dl> <h2>curlHandle getinfo OPTION</h2>
<p>Request internal information from the curl session with this procedure. This procedure is intended to get used <i>AFTER</i> a performed transfer, and can be relied upon only if the <b>perform</b> returns 0. Use this function AFTER a performed transfer if you want to get transfer-oriented data.</p>
<p>The following information can be extracted:</p>
<dl> 
<dt>effectiveurl</dt> 
<dd>Returns the last used effective URL.</dd> 
<dt>responsecode</dt> 
<dd>Returns the last received HTTP or FTP code. This will be zero if no server response code has been received. Note that a proxy’s CONNECT response should be read with <b>httpconnectcode</b> and not this.</dd> 
<dt>httpconnectcode</dt> 
<dd>Returns the last received proxy response code to a CONNECT request.</dd> 
<dt>filetime</dt> 
<dd>Returns the remote time of the retrieved document (in number of seconds since 1 jan 1970 in the GMT/UTC time zone). If you get -1, it can be because of many reasons (unknown, the server hides it or the server doesn’t support the command that tells document time etc) and the time of the document is unknown.</dd>
<dd>In order for this to work you have to set the <b>-filetime</b> option before the transfer.</dd></dl>
<dl> 
<dt>namelookuptime</dt> 
<dd>Returns the time, in seconds, it took from the start until the name resolving was completed.</dd> 
<dt>connecttime</dt> 
<dd>Returns the time, in seconds, it took from the start until the connect to the remote host (or proxy) was completed.</dd> 
<dt>appconnecttime</dt> 
<dd>Returns the time, in seconds, it took from the start until the SSL/SSH connect/handshake to the remote host was completed. This time is most often very near to the PRETRANSFER time, except for cases such as HTTP pippelining where the pretransfer time can be delayed due to waits in line for the pipeline and more.</dd> 
<dt>pretransfertime</dt> 
<dd>Returns the time, in seconds, it took from the start until the file transfer is just about to begin. This includes all pre-transfer commands and negotiations that are specific to the particular protocol(s) involved.</dd> 
<dt>starttransfertime</dt> 
<dd>Returns the time, in seconds, it took from the start until the first byte is just about to be transferred. This includes the <b>pretransfertime</b>, and also the time the server needs to calculate the result.</dd> 
<dt>totaltime</dt> 
<dd>Returns the total transaction time, in seconds, for the previous transfer, including name resolving, TCP connect etc.</dd> 
<dt>redirecturl</dt> 
<dd>Returns the URL a redirect would take you to if you enable <b>followlocation</b>. This can come very handy if you think using the built-in libcurl redirect logic isn’t good enough for you but you would still prefer to avoid implementing all the magic of figuring out the new URL.</dd> 
<dt>redirecttime</dt> 
<dd>Returns the total time, in seconds, it took for all redirection steps including name lookup, connect, pretransfer and transfer before the final transaction was started, it returns the complete execution time for multiple redirections, so it returns zero if no redirections were needed.</dd> 
<dt>redirectcount</dt> 
<dd>Returns the total number of redirections that were actually followed.</dd> 
<dt>numconnects</dt> 
<dd>Returns how many new connections TclCurl had to create to achieve the previous transfer (only the successful connects are counted). Combined with <b>redirectcount</b> you are able to know how many times TclCurl successfully reused existing connection(s) or not. See the Connection Options of <b>setopt</b> to see how TclCurl tries to make persistent connections to save time.</dd> 
<dt>primaryip</dt> 
<dd>Returns the IP address of the most recent connection done with this handle. This string may be IPv6 if that’s enabled.</dd> 
<dt>primaryport</dt> 
<dd>Returns the destination port of the most recent connection done with this handle.</dd> 
<dt>localip</dt> 
<dd>Returns the local (source) IP address of the most recent connection done with this handle. This string may be IPv6 if that’s enabled.</dd> 
<dt>localport</dt> 
<dd>Returns the local (source) port of the most recent connection done with this handle.</dd> 
<dt>sizeupload</dt> 
<dd>Returns the total amount of bytes that were uploaded.</dd> 
<dt>sizedownload</dt> 
<dd>Returns the total amount of bytes that were downloaded. The amount is only for the latest transfer and will be reset again for each new transfer.</dd> 
<dt>speeddownload</dt> 
<dd>Returns the average download speed, measured in bytes/second, for the complete download.</dd> 
<dt>speedupload</dt> 
<dd>Returns the average upload speed, measured in bytes/second, for the complete upload.</dd> 
<dt>headersize</dt> 
<dd>Returns the total size in bytes of all the headers received.</dd> 
<dt>requestsize</dt> 
<dd>Returns the total size of the issued requests. This is so far only for HTTP requests. Note that this may be more than one request if followLocation is true.</dd> 
<dt>sslverifyresult</dt> 
<dd>Returns the result of the certification verification that was requested (using the -sslverifypeer option to configure).</dd> 
<dt>sslengines</dt> 
<dd>Returns a <b>list</b> of the OpenSSL crypto-engines supported. Note that engines are normally implemented in separate dynamic libraries. Hence not all the returned engines may be available at run-time.</dd> 
<dt>contentlengthdownload</dt> 
<dd>Returns the content-length of the download. This is the value read from the <b>Content-Length:</b> field. If the size isn’t known, it returns -1.</dd> 
<dt>contentlengthupload</dt> 
<dd>Returns the specified size of the upload.</dd> 
<dt>contenttype</dt> 
<dd>Returns the content-type of the downloaded object. This is the value read from the Content-Type: field. If you get an empty string, it means the server didn’t send a valid Content-Type header or that the protocol used doesn’t support this.</dd> 
<dt>httpauthavail</dt> 
<dd>Returns a list with the authentication method(s) available.</dd> 
<dt>proxyauthavail</dt> 
<dd>Returns a list with the authentication method(s) available for your proxy athentication.</dd> 
<dt>oserrno</dt> 
<dd>Returns the errno value from a connect failure. This value is only set on failure, it is no reset after a successful operation.</dd> 
<dt>cookielist</dt> 
<dd>Returns a list of all cookies TclCurl knows (expired ones, too). If there are no cookies (cookies for the handle have not been enabled or simply none have been received) the list will be empty.</dd> 
<dt>ftpentrypath</dt> 
<dd>Returns a string holding the path of the entry path. That is the initial path TclCurl ended up in when logging on to the remote FTP server. Returns an empty string if something is wrong.</dd> 
<dt>certinfo</dt> 
<dd>Returns list with information about the certificate chain, assuming you had the <b>-certinfo</b> option enabled when the previous request was done. The list first item reports how many certs it found and then you can extract info for each of those certs by following the list. The info chain is provided in a series of data in the format “name:content” where the content is for the specific named data.</dd>
<dd>NOTE: this option is only available in libcurl built with OpenSSL support.</dd></dl>
<dl> 
<dt>conditionunmet</dt> 
<dd>Returns the number 1 if the condition provided in the previous request didn’t match (see <i>timecondition</i>), you will get a zero if the condition instead was met.</dd>
</dl> <h2>curlHandle cleanup</h2>
<p>This procedure must be the last one to call for a curl session. It is the opposite of the curl::init procedure and must be called with the same curlhandle as input as the curl::init call returned. This will effectively close all connections TclCurl has used and possibly has kept open until now. Don’t call this procedure if you intend to transfer more files.</p> <h2>curlHandle reset</h2>
<p>Re-initializes all options previously set on a specified handle to the default values.</p>
<p>This puts back the handle to the same state as it was in when it was just created with curl::init.</p>
<p>It does not change the following information kept in the handle: live connections, the Session ID cache, the DNS cache, the cookies and shares.</p> <h2>curlHandle duphandle</h2>
<p>This procedure will return a new curl handle, a duplicate, using all the options previously set in the input curl handle. Both handles can subsequently be used independently and they must both be freed with <b>cleanup</b>.</p>
<p>The new handle will not inherit any state information, connections, SSL sessions or cookies.</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>A new curl handle or an error message if the copy fails.</dd>
</dl> <h2>curlHandle pause</h2>
<p>You can use this command from within a progress callback procedure to pause the transfer.</p> <h2>curlHandle resume</h2>
<p>Resumes a transfer paused with <b>curlhandle pause</b></p> <h2>curl::transfer</h2>
<p>In case you do not want to use persistent connections you can use this command, it takes the same arguments as the <i>curlHandle</i> <b>configure</b> and will init, configure, perform and cleanup a connection for you.</p>
<p>You can also get the <i>getinfo</i> information by using <i>-infooption variable</i> pairs, after the transfer <i>variable</i> will contain the value that would have been returned by <i>$curlHandle getinfo option</i>.</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>The same error code <b>perform</b> would return.</dd>
</dl> <h2>curl::version</h2>
<p>Returns a string with the version number of tclcurl, libcurl and some of its important components (like OpenSSL version).</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>The string with the version info.</dd>
</dl> <h2>curl::escape URL</h2>
<p>This procedure will convert the given input string to an URL encoded string and return that. All input characters that are not a-z, A-Z or 0-9 will be converted to their “URL escaped” version (%NN where NN is a two-digit hexadecimal number)</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>The converted string.</dd>
</dl> <h2>curl::unescape URL</h2>
<p>This procedure will convert the given URL encoded input string to a “plain string” and return that. All input characters that are URL encoded (%XX where XX is a two-digit hexadecimal number) will be converted to their plain text versions.</p>
<dl> 
<dt>RETURN VALUE</dt> 
<dd>The string unencoded.</dd>
</dl> <h2>curl::curlConfig OPTION</h2>
<p>Returns some information about how you have <b>cURL</b> installed.</p>
<dl> 
<dt>-prefix</dt> 
<dd>Returns the directory root where you installed <b>cURL</b>.</dd> 
<dt>-feature</dt> 
<dd>Returns a list containing particular main features the installed <b>libcurl</b> was built with. The list may include SSL, KRB4 or IPv6, do not assume any particular order.</dd> 
<dt>-vernum</dt> 
<dd>Outputs version information about the installed libcurl, in numerical mode. This outputs the version number, in hexadecimal, with 8 bits for each part; major, minor, patch. So that libcurl 7.7.4 would appear as 070704 and libcurl 12.13.14 would appear as 0c0d0e…</dd>
</dl> <h2>curl::versioninfo OPTION</h2>
<p>Returns information about various run-time features in TclCurl.</p>
<p>Applications should use this information to judge if things are possible to do or not, instead of using compile-time checks, as dynamic/DLL libraries can be changed independent of applications.</p>
<dl> 
<dt>-version</dt> 
<dd>Returns the version of libcurl we are using.</dd> 
<dt>-versionnum</dt> 
<dd>Returns the version of libcurl we are using in hexadecimal with 8 bits for each part; major, minor, patch. So that libcurl 7.7.4 would appear as 070704 and libcurl 12.13.14 would appear as 0c0d0e… Note that the initial zero might be omitted.</dd> 
<dt>-host</dt> 
<dd>Returns a string with the host information as discovered by a configure script or set by the build environment.</dd> 
<dt>-features</dt> 
<dd>Returns a list with the features compiled into libcurl, the possible elements are:</dd> 
<dt>ASYNCHDNS</dt> 
<dd>Libcurl was built with support for asynchronous name lookups, which allows more exact timeouts (even on Windows) and less blocking when using the multi interface.</dd> 
<dt>CONV</dt> 
<dd>Libcurl was built with support for character conversions.</dd> 
<dt>DEBUG</dt> 
<dd>Libcurl was built with extra debug capabilities built-in. This is mainly of interest for libcurl hackers.</dd> 
<dt>GSSNEGOTIATE</dt> 
<dd>Supports HTTP GSS-Negotiate.</dd> 
<dt>IDN</dt> 
<dd>Supports IDNA, domain names with international letters.</dd> 
<dt>IPV6</dt> 
<dd>Supports IPv6.</dd> 
<dt>KERBEROS4</dt> 
<dd>Supports kerberos4 (when using FTP).</dd> 
<dt>LARGEFILE</dt> 
<dd>Libcurl was built with support for large files.</dd> 
<dt>LIBZ</dt> 
<dd>Supports HTTP deflate using libz.</dd> 
<dt>NTML</dt> 
<dd>Supports HTTP NTLM</dd> 
<dt>SPNEGO</dt> 
<dd>Libcurl was built with support for SPNEGO authentication (Simple and Protected GSS-API Negotiation Mechanism, defined in RFC 2478)</dd> 
<dt>SSL</dt> 
<dd>Supports SSL (HTTPS/FTPS)</dd> 
<dt>SSPI</dt> 
<dd>Libcurl was built with support for SSPI. This is only available on Windows and makes libcurl use Windows-provided functions for NTLM authentication. It also allows libcurl to use the current user and the current user’s password without the app having to pass them on.</dd> 
<dt>TLSAUTH_SRP</dt> 
<dd>Libcurl was built with support for TLS-SRP.</dd>
<dd><b>NTLM_WB</b></dd> 
 
<dd>Libcurl was built with support for NTLM delegation to a winbind helper.</dd> 
 
<dd>Do not assume any particular order.</dd></dl>
<dl> 
<dt>-sslversion</dt> 
<dd>Returns a string with the OpenSSL version used, like OpenSSL/0.9.6b.</dd> 
<dt>-sslversionnum</dt> 
<dd>Returns the numerical OpenSSL version value as defined by the OpenSSL project. If libcurl has no SSL support, this is 0.</dd> 
<dt>-libzversion</dt> 
<dd>Returns a string, there is no numerical version, for example: 1.1.3.</dd> 
<dt>-protocols</dt> 
<dd>Lists what particular protocols the installed TclCurl was built to support. At the time of writing, this list may include HTTP, HTTPS, FTP, FTPS, FILE, TELNET, LDAP, DICT. Do not assume any particular order. The protocols will be listed using uppercase. There may be none, one or several protocols in the list.</dd>
</dl> <h2>curl::easystrerror errorCode</h2>
<p>This procedure returns a string describing the error code passed in the argument.</p> <h2>EXAMPLES</h2>
<p>The examples in this section assume you are running from the root of the TclCurl source tree.</p>
<p>To start the local HTTP test server used in the examples, run:</p>

<pre>tclsh testservers/testserver.tcl
</pre>
<p>By default, this starts an HTTP server on http://127.0.0.1:8990/.</p>
<p>The path http://127.0.0.1:8990/tclcurl-man returns the HTML version of this manual page from doc/tclcurl.html, which makes it a convenient target for a basic GET example.</p> <h2>BASIC HTTP GET</h2>
<p>The file examples/http_get.tcl contains a minimal HTTP GET example. It performs a simple request, stores the response body in a Tcl variable, and prints both the HTTP response code and the size of the returned document.</p>
<p>If the request succeeds, rc is 0, responsecode is 200, and body contains the HTML document returned by the server.</p> <h2>AUTHORS</h2>
<p>Andres Garcia Garcia</p>
<p>Massimo Manghi</p> <h2>SEE ALSO</h2>
<p>curl, The art of HTTP scripting (at <a href="http://curl.haxx.se)">http://curl.haxx.se)</a>, RFC 2396,</p>
