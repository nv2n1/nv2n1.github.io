---
title: "cha-cgi(5)"
name: "cha-cgi"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cha-cgi/"
description: "cha-cgi"
---

<h2>Local CGI support in Chawan</h2>
<p>Chawan supports the invocation of CGI scripts placed in a directory specified in the external.cgi-dir configuration option. By default, this is set to $CHA_DIR/cgi-bin (i.e. ~/.chawan/cgi-bin or ~/.config/chawan/cgi-bin, depending on config.toml’s location) and /usr/local/libexec/chawan/cgi-bin.</p>
<p>A CGI script in one of these directories can be executed by visiting the URL cgi-bin:script-name. $PATH_INFO and $QUERY_STRING are set as normal, i.e. cgi-bin:script-name/abcd?defgh=ijkl will set $PATH_INFO to /abcd, and $QUERY_STRING to defgh=ijkl.</p>
<p>Further notes on processing CGI paths:</p>
<ul> <li>The URL must be opaque, so you must not add a double slash after the scheme. e.g. cgi-bin://script-name will NOT work, only cgi-bin:script-name.</li> <li>Paths beginning with /cgi-bin/ or /$LIB/ are stripped of this segment automatically. So e.g. cgi-bin:/cgi-bin/script-name becomes cgi-bin:script-name.</li> <li>If external.w3m-cgi-compat is true, file: URLs are converted to cgi-bin: URLs if the path name starts with /cgi-bin/, /$LIB/, or the path of a local CGI script. Note: this is unsafe, please do not use it unless you must.</li> <li>Absolute paths are accepted as e.g. cgi-bin:/path/to/cgi/dir/script-name. Note however, that this only works if /path/to/cgi/dir has already been specified as a CGI directory in external.cgi-dir.</li>
</ul> <h3>Headers</h3>
<p>Local CGI scripts may send some headers that Chawan will interpret specially (and thus will not pass forward to e.g. the fetch API, etc):</p>
<ul> <li>Status: interpreted as the HTTP status code.</li> <li>Cha-Control: special header, see below.</li>
</ul>
<p>These headers <b>must</b> be sent before any regular headers. Headers received after a regular header or a Cha-Control: ControlDone header will be treated as regular headers.</p>
<p>The Cha-Control header’s value is parsed as follows:</p>
<dl> 
 
<dd> <pre>Cha-Control-Value = Command *Parameter
Command = ALPHA *ALPHA
Parameter = SPACE *CHAR
    </pre> </dd>
</dl>
<p>In other words, it is Command [Param1] [Param2] ....</p>
<p>Currently available commands are:</p>
<ul> <li>Connected: Takes no parameters. Must be the first reported header; it means that connection to the server has been successfully established, but no data has been received yet. When any other header is sent first, Chawan will act as if a Cha-Control: Connected header had been implicitly sent before that.</li> <li>ConnectionError: Must be the first reported header. Parameter 1 is the error code, see below. If any following parameters are given, they are concatenated to form a custom error message.</li>
</ul> <p>Note: short but descriptive error messages are preferred, messages that do not fit on the screen are currently truncated.</p> <dl> 
<dt>•</dt> 
<dd>ControlDone: Signals that no more special headers will be sent; this means that Cha-Control and Status headers sent after this must be interpreted as regular headers (and thus e.g. will be available for JS code calling the script using the fetch API).</dd>
</dl> <p>WARNING: this header must be sent before any non-hardcoded headers that take external input. For example, an HTTP client would have to send Cha-Control: ControlDone before returning the retrieved headers.</p> <p>Following is a list of error codes and their string counterparts. CGI scripts may use either (but not both) in a ConnectionError header.</p>
<ul> <li>1 InternalError: An internal error prevented the script from retrieving the requested resource. CGI scripts can also use this to signal that they have no information on what went wrong.</li> <li>2 InvalidMethod: The client requested data using a method not supported by this protocol.</li> <li>3 InvalidURL: The request URL could not be interpreted as a valid URL for this format.</li> <li>4 FileNotFound: No file was found at the requested address, so the request is meaningless. Note: this should only be used by protocols that do not rely on a client-server architecture, e.g. local file access, local databases, or peer-to-peer file retrieval mechanisms. A server responding with “no file found” is NOT a connection error, and is better represented as a response with a 404 status code.</li> <li>5 ConnectionRefused: The server refused to establish a connection.</li> <li>6 ProxyRefusedToConnect: The proxy refused to establish a connection.</li> <li>7 FailedToResolveHost: The hostname could not be resolved.</li> <li>8 FailedToResolveProxy: The proxy could not be resolved.</li> <li>9 ProxyAuthFail: The proxy refused the provided username/password.</li> <li>10 InvalidResponse: The server’s response deviates from the specification so badly that it cannot be meaningfully processed.</li> <li>11 ProxyInvalidResponse: The proxy’s response deviates from the specification so badly that it cannot be meaningfully processed.</li>
</ul> <h3>Environment variables</h3>
<p>Chawan sets the following environment variables:</p>
<ul> <li>SERVER_SOFTWARE=&quot;Chawan&quot;</li> <li>SERVER_PROTOCOL=&quot;HTTP/1.0&quot;</li> <li>SERVER_NAME=&quot;localhost&quot;</li> <li>SERVER_PORT=&quot;80&quot;</li> <li>REMOTE_HOST=&quot;localhost&quot;</li> <li>REMOTE_ADDR=&quot;127.0.0.1&quot;</li> <li>GATEWAY_INTERFACE=&quot;CGI/1.1&quot;</li> <li>SCRIPT_NAME=&quot;/cgi-bin/script-name&quot; if called with a relative path, and &quot;/path/to/script/script-name&quot; if called with an absolute path.</li> <li>SCRIPT_FILENAME=&quot;/path/to/script/script-name&quot;</li> <li>QUERY_STRING= the query string (i.e. URL.search). This variable is percent-encoded.</li> <li>PATH_INFO= everything after the script’s path name, e.g. for cgi-bin:script-name/abcd/efgh &quot;/abcd/efgh&quot;. This variable is NOT percent-encoded.</li> <li>REQUEST_URI=&quot;$SCRIPT_NAME/$PATH_INFO?$QUERY_STRING</li> <li>REQUEST_METHOD= HTTP method used for making the request, e.g. GET or POST</li> <li>REQUEST_HEADERS= A newline-separated list of all headers for this request.</li> <li>CHA_LIBEXEC_DIR= The libexec directory Chawan was configured to use at compile time. See the tools section below for details on why this is useful.</li> <li>CONTENT_TYPE= for POST requests, the Content-Type header. Not set for other request types (e.g. GET).</li> <li>CONTENT_LENGTH= the content length, if $CONTENT_TYPE has been set.</li> <li>ALL_PROXY= if a proxy has been set, the proxy URL. WARNING: for security reasons, this <b>must</b> be respected when making external connections. If a CGI script does not support proxies, it must never make any external connections when the ALL_PROXY variable is set, but rather return an error message.</li> <li>HTTP_COOKIE= if set, the Cookie header.</li> <li>HTTP_REFERER= if set, the Referer header.</li> <li>CHA_TMP_DIR= directory used for storing temporary files.</li> <li>CHA_DIR= location of the config file.</li>
</ul>
<p>For requests originating from a urimethodmap rewrite, Chawan will also set the parsed URL’s parts as environment variables. Use of these is highly encouraged, to avoid exploits originating from double-parsing of URLs.</p>
<p>If example://username:password@example.org:1234/path/name.html?example is the original URL, then:</p>
<ul> <li>MAPPED_URI_SCHEME= the scheme of the original URL, in this case example.</li> <li>MAPPED_URI_USERNAME= the username part, in this case username. If no username was specified, the variable is set to the empty string.</li> <li>MAPPED_URI_PASSWORD= the password part, in this case password. If no password was specified, the variable is set to the empty string.</li> <li>MAPPED_URI_HOST= the host part, in this case host.org If no host was specified, the variable is set to the empty string. (An example of a URL with no host: about:blank, here blank is the path name.)</li> <li>MAPPED_URI_PORT= the port, in this case 1234. If no port was specified, the variable is set to the empty string. (In this case, the CGI script is expected to use the default port for the scheme, if any.)</li> <li>MAPPED_URI_PATH= the path name, in this case /path/name.html?example. If no path was specified, the variable is set to the empty string. The path name is percent-encoded.</li> <li>MAPPED_URI_QUERY= the query string, in this case example. Unlike in JavaScript, no question mark is prepended to the string. The query string is percent-encoded as well.</li>
</ul>
<p>The fragment part is omitted intentionally.</p> <h3>Request body</h3>
<p>If the request body is not empty, it is streamed into the program through the standard input.</p>
<p>Note that this may be both an application/x-www-form-urlencoded or a multipart/form-data request; CONTENT_TYPE stores information about the request type, and in case of a multipart request, the boundary as well.</p> <h3>Tools</h3>
<p>Chawan provides certain helper binaries that may be useful for CGI scripts. These can be portably accessed by executing &quot;$CHA_LIBEXEC_DIR&quot;/[program].</p>
<p>Currently, the following tools are available:</p>
<ul> <li>urldec: percent-decode strings passed on standard input.</li> <li>urlenc: percent-encode strings passed on standard input, taking a percent-encode set as the first parameter.</li>
</ul> <h3>Troubleshooting</h3>
<p>Note that standard error is redirected to the browser console (by default, M-cM-c). This makes it easy to debug a misbehaving CGI script, but may also slow down the browser in case of excessive logging. If this is not the desired behavior, wrap your script into a shell script that redirects stderr to /dev/null.</p> <h3>My script is returning a “Failed to execute script” error message.</h3>
<p>This means the execl call to the script failed. Make sure that your CGI script’s executable bit is set, i.e. run chmod +x /path/to/cgi/script.</p> <h3>My script is returning an “invalid CGI path” error message.</h3>
<p>Make sure that you did not include leading slashes. Reminder: cgi-bin://script-name does not work, use cgi-bin:script-name.</p> <h3>My script is returning a “CGI file not found” error message.</h3>
<p>Double check that your CGI script is in the correct location. Also, make sure that you are not accidentally calling the script with an absolute path via cgi-bin:/script-name (instead of the correct cgi-bin:script-name).</p>
<p>It is also possible that external.cgi-dir is not really set to the directory your script is in. Note that by default, this depends on the binary’s path, so e.g. if your binary is in ~/src/chawan/target/release/bin/cha, but you put your CGI script to /usr/local/libexec/chawan/cgi-bin, then it will not work.</p> <h3>My script is returning a “failed to set up CGI script” error message.</h3>
<p>This means that either pipe or fork failed. Maybe you are running out of memory?</p> <h3>See also</h3>
<p><b>cha</b>(1) <b>cha-urimethodmap</b>(5)</p>
