---

title: "https(1)"
name: "https"
section: "1"
letter: "h"
url: "/docs/linux/man/1-https/"
description: "https"
---

<p>https</p> <h2>SYNOPSIS</h2>
<pre><code>https [METHOD] URL [REQUEST_ITEM ...]</code></pre><h2>DESCRIPTION</h2>
<p>HTTPie: modern, user-friendly command-line HTTP client for the API era. &lt;https://httpie.io&gt;</p> <h2>Positional arguments</h2>
<p>These arguments come after any flags and in the order they are listed here. Only URL is required.</p>

<dl> 
<dt><b>METHOD</b></dt> 
<dd>  <p>The HTTP method to be used for the request (GET, POST, PUT, DELETE, ...).</p> <p>This argument can be omitted in which case HTTPie will use POST if there is some data to be sent, otherwise GET:</p> <p> <br/> $ http example.org # =&gt; GET <br/> $ http example.org hello=world # =&gt; POST</p>    </dd> 
<dt><b>URL</b></dt> 
<dd>  <p>The request URL. Scheme defaults to 'http://' if the URL does not include one. (You can override this with: <b>--default-scheme</b>=http/https)</p> <p>You can also use a shorthand for localhost</p> <p> <br/> $ http :3000 # =&gt; http://localhost:3000 <br/> $ http :/foo # =&gt; http://localhost/foo</p>    </dd> 
<dt><b>REQUEST_ITEM</b></dt> 
<dd>  <p>Optional key-value pairs to be included in the request. The separator used determines the type:</p> <p>':' HTTP headers:</p> <p> <br/> Referer:https://httpie.io Cookie:foo=bar User-Agent:bacon/1.0</p> <p>'==' URL parameters to be appended to the request URI:</p> <p> <br/> search==httpie</p> <p>'=' Data fields to be serialized into a JSON object (with <b>--json</b>, <b>-j</b>) <br/> or form data (with <b>--form</b>, <b>-f</b>):</p> <p> <br/> name=HTTPie language=Python description='CLI HTTP client'</p> <p>':=' Non-string JSON data fields (only with <b>--json</b>, <b>-j</b>):</p> <p> <br/> awesome:=true amount:=42 colors:='[&quot;red&quot;, &quot;green&quot;, &quot;blue&quot;]'</p> <p>'@' Form file fields (only with <b>--form</b> or <b>--multipart</b>):</p> <p> <br/> cv@~/Documents/CV.pdf <br/> cv@'~/Documents/CV.pdf;type=application/pdf'</p> <p>'=@' A data field like '=', but takes a file path and embeds its content:</p> <p> <br/> essay=@Documents/essay.txt</p> <p>':=@' A raw JSON field like ':=', but takes a file path and embeds its content:</p> <p> <br/> package:=@./package.json</p> <p>You can use a backslash to escape a colliding separator in the field name:</p> <p> <br/> field-name-with\:colon=value</p>    </dd>
</dl> <h2>Predefined content types</h2>
<dl> 
<dt><b>--json</b>, <b>-j</b></dt> 
<dd>  <p>(default) Data items from the command line are serialized as a JSON object. The Content-Type and Accept headers are set to application/json (if not specified).</p>    </dd> 
<dt><b>--form</b>, <b>-f</b></dt> 
<dd>  <p>Data items from the command line are serialized as form fields.</p> <p>The Content-Type is set to application/x-www-form-urlencoded (if not specified). The presence of any file fields results in a multipart/form-data request.</p>    </dd> 
<dt><b>--multipart</b></dt> 
<dd>  <p>Similar to <b>--form</b>, but always sends a multipart/form-data request (i.e., even without files).</p>   </dd> 
<dt><b>--boundary</b></dt> 
<dd>  <p>Specify a custom boundary string for multipart/form-data requests. Only has effect only together with <b>--form</b>.</p>   </dd> 
<dt><b>--raw</b></dt> 
<dd>  <p>This option allows you to pass raw request data without extra processing (as opposed to the structured request items syntax):</p> <p> <br/> $ http <b>--raw</b>='data' pie.dev/post</p> <p>You can achieve the same by piping the data via stdin:</p> <p> <br/> $ echo data | http pie.dev/post</p> <p>Or have HTTPie load the raw data from a file:</p> <p> <br/> $ http pie.dev/post @data.txt</p>     </dd>
</dl> <h2>Content processing options</h2>
<dl> 
<dt><b>--compress</b>, <b>-x</b></dt> 
<dd>  <p>Content compressed (encoded) with Deflate algorithm. The Content-Encoding header is set to deflate.</p> <p>Compression is skipped if it appears that compression ratio is negative. Compression can be forced by repeating the argument.</p>    </dd>
</dl> <h2>Output processing</h2>
<dl> 
<dt><b>--pretty</b></dt> 
<dd>  <p>Controls output processing. The value can be &quot;none&quot; to not prettify the output (default for redirected output), &quot;all&quot; to apply both colors and formatting (default for terminal output), &quot;colors&quot;, or &quot;format&quot;.</p>    </dd> 
<dt><b>--style</b>, <b>-s</b> <i>STYLE</i></dt> 
<dd>  <p>Output coloring style (default is &quot;auto&quot;). It can be one of:</p> <p> <br/> auto, pie, pie-dark, pie-light, solarized</p>  <p>For finding out all available styles in your system, try:</p> <p>$ http <b>--style</b></p> <p>The &quot;auto&quot; style follows your terminal's ANSI color styles. For non-auto styles to work properly, please make sure that the $TERM environment variable is set to &quot;xterm-256color&quot; or similar (e.g., via `export TERM=xterm-256color' in your ~/.bashrc).</p>  </dd> 
<dt><b>--unsorted</b></dt> 
<dd>  <p>Disables all sorting while formatting output. It is a shortcut for:</p> <p> <br/> <b>--format-options</b>=headers.sort:false,json.sort_keys:false</p>    </dd> 
<dt><b>--sorted</b></dt> 
<dd>  <p>Re-enables all sorting options while formatting output. It is a shortcut for:</p> <p> <br/> <b>--format-options</b>=headers.sort:true,json.sort_keys:true</p>    </dd> 
<dt><b>--response-charset</b> <i>ENCODING</i></dt> 
<dd>  <p>Override the response encoding for terminal display purposes, e.g.:</p> <p> <br/> <b>--response-charset</b>=utf8 <br/> <b>--response-charset</b>=big5</p>    </dd> 
<dt><b>--response-mime</b> <i>MIME_TYPE</i></dt> 
<dd>  <p>Override the response mime type for coloring and formatting for the terminal, e.g.:</p> <p> <br/> <b>--response-mime</b>=application/json <br/> <b>--response-mime</b>=text/xml</p>    </dd> 
<dt><b>--format-options</b></dt> 
<dd>  <p>Controls output formatting. Only relevant when formatting is enabled through (explicit or implied) <b>--pretty</b>=all or <b>--pretty</b>=format. The following are the default options:</p> <p> <br/> headers.sort:true <br/> json.format:true <br/> json.indent:4 <br/> json.sort_keys:true <br/> xml.format:true <br/> xml.indent:2</p> <p>You may use this option multiple times, as well as specify multiple comma-separated options at the same time. For example, this modifies the settings to disable the sorting of JSON keys, and sets the indent size to 2:</p> <p> <br/> <b>--format-options</b> json.sort_keys:false,json.indent:2</p> <p>This is something you will typically put into your config file.</p>    </dd>
</dl> <h2>Output options</h2>
<dl> 
<dt><b>--print</b>, <b>-p</b> <i>WHAT</i></dt> 
<dd>  <p>String specifying what the output should contain:</p> <p> <br/> 'H' request headers <br/> 'B' request body <br/> 'h' response headers <br/> 'b' response body <br/> 'm' response metadata</p> <p>The default behaviour is 'hb' (i.e., the response headers and body is printed), if standard output is not redirected. If the output is piped to another program or to a file, then only the response body is printed by default.</p>    </dd> 
<dt><b>--headers</b>, <b>-h</b></dt> 
<dd>  <p>Print only the response headers. Shortcut for <b>--print</b>=h.</p>    </dd> 
<dt><b>--meta</b>, <b>-m</b></dt> 
<dd>  <p>Print only the response metadata. Shortcut for <b>--print</b>=m.</p>    </dd> 
<dt><b>--body</b>, <b>-b</b></dt> 
<dd>  <p>Print only the response body. Shortcut for <b>--print</b>=b.</p>    </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>  <p>Verbose output. For the level one (with single `<b>-v</b>`/`<b>--verbose</b>`), print the whole request as well as the response. Also print any intermediary requests/responses (such as redirects). For the second level and higher, print these as well as the response metadata.</p> <p>Level one is a shortcut for: <b>--all</b> <b>--print</b>=BHbh Level two is a shortcut for: <b>--all</b> <b>--print</b>=BHbhm</p>   </dd> 
<dt><b>--all</b></dt> 
<dd>  <p>By default, only the final request/response is shown. Use this flag to show any intermediary requests/responses as well. Intermediary requests include followed redirects (with <b>--follow</b>), the first unauthorized request when Digest auth is used (<b>--auth</b>=digest), etc.</p>    </dd> 
<dt><b>--stream</b>, <b>-S</b></dt> 
<dd>  <p>Always stream the response body by line, i.e., behave like `tail <b>-f</b>'.</p> <p>Without <b>--stream</b> and with <b>--pretty</b> (either set or implied), HTTPie fetches the whole response before it outputs the processed data.</p> <p>Set this option when you want to continuously display a prettified long-lived response, such as one from the Twitter streaming API.</p> <p>It is useful also without <b>--pretty</b>: It ensures that the output is flushed more often and in smaller chunks.</p>    </dd> 
<dt><b>--output</b>, <b>-o</b> <i>FILE</i></dt> 
<dd>  <p>Save output to FILE instead of stdout. If <b>--download</b> is also set, then only the response body is saved to FILE. Other parts of the HTTP exchange are printed to stderr.</p>    </dd> 
<dt><b>--download</b>, <b>-d</b></dt> 
<dd>  <p>Do not print the response body to stdout. Rather, download it and store it in a file. The filename is guessed unless specified with <b>--output</b> [filename]. This action is similar to the default behaviour of wget.</p>    </dd> 
<dt><b>--continue</b>, <b>-c</b></dt> 
<dd>  <p>Resume an interrupted download. Note that the <b>--output</b> option needs to be specified as well.</p>    </dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>  <p>Do not print to stdout or stderr, except for errors and warnings when provided once. Provide twice to suppress warnings as well. stdout is still redirected if <b>--output</b> is specified. Flag doesn't affect behaviour of download beyond not printing to terminal.</p>    </dd>
</dl> <h2>Sessions</h2>
<dl> 
<dt><b>--session</b> <i>SESSION_NAME_OR_PATH</i></dt> 
<dd>  <p>Create, or reuse and update a session. Within a session, custom headers, auth credential, as well as any cookies sent by the server persist between requests.</p> <p>Session files are stored in:</p> <p> <br/> [HTTPIE_CONFIG_DIR]/&lt;HOST&gt;/&lt;SESSION_NAME&gt;.json.</p> <p>See the following page to find out your default HTTPIE_CONFIG_DIR:</p> <p> <br/> https://httpie.io/docs/cli/config-file-directory</p>   </dd> 
<dt><b>--session-read-only</b> <i>SESSION_NAME_OR_PATH</i></dt> 
<dd>  <p>Create or read a session without updating it form the request/response exchange.</p>    </dd>
</dl> <h2>Authentication</h2>
<dl> 
<dt><b>--auth</b>, <b>-a</b> <i>USER[:PASS] | TOKEN</i></dt> 
<dd>  <p>For username/password based authentication mechanisms (e.g basic auth or digest auth) if only the username is provided (<b>-a</b> username), HTTPie will prompt for the password.</p>    </dd> 
<dt><b>--auth-type</b>, <b>-A</b></dt> 
<dd>  <p>The authentication mechanism to be used. Defaults to &quot;basic&quot;.</p> <p>&quot;basic&quot;: Basic HTTP auth</p> <p>&quot;digest&quot;: Digest HTTP auth</p> <p>&quot;bearer&quot;: Bearer HTTP Auth</p> <p>To see all available auth types on your system, including ones installed via plugins, run:</p> <p>$ http <b>--auth-type</b></p>  </dd> 
<dt><b>--ignore-netrc</b></dt> 
<dd>  <p>Ignore credentials from .netrc.</p>   </dd>
</dl> <h2>Network</h2>
<dl> 
<dt><b>--offline</b></dt> 
<dd>  <p>Build the request and print it but don`t actually send it.</p>   </dd> 
<dt><b>--proxy</b> <i>PROTOCOL:PROXY_URL</i></dt> 
<dd>  <p>String mapping protocol to the URL of the proxy (e.g. http:http://foo.bar:3128). You can specify multiple proxies with different protocols. The environment variables $ALL_PROXY, $HTTP_PROXY, and $HTTPS_proxy are supported as well.</p>    </dd> 
<dt><b>--follow</b>, <b>-F</b></dt> 
<dd>  <p>Follow 30x Location redirects.</p>   </dd> 
<dt><b>--max-redirects</b></dt> 
<dd>  <p>By default, requests have a limit of 30 redirects (works with <b>--follow</b>).</p>    </dd> 
<dt><b>--max-headers</b></dt> 
<dd>  <p>The maximum number of response headers to be read before giving up (default 0, i.e., no limit).</p>   </dd> 
<dt><b>--timeout</b> <i>SECONDS</i></dt> 
<dd>  <p>The connection timeout of the request in seconds. The default value is 0, i.e., there is no timeout limit. This is not a time limit on the entire response download; rather, an error is reported if the server has not issued a response for timeout seconds (more precisely, if no bytes have been received on the underlying socket for timeout seconds).</p>    </dd> 
<dt><b>--check-status</b></dt> 
<dd>  <p>By default, HTTPie exits with 0 when no network or other fatal errors occur. This flag instructs HTTPie to also check the HTTP status code and exit with an error if the status indicates one.</p> <p>When the server replies with a 4xx (Client Error) or 5xx (Server Error) status code, HTTPie exits with 4 or 5 respectively. If the response is a 3xx (Redirect) and <b>--follow</b> hasn't been set, then the exit status is 3. Also an error message is written to stderr if stdout is redirected.</p>    </dd> 
<dt><b>--path-as-is</b></dt> 
<dd>  <p>Bypass dot segment (/../ or /./) URL squashing.</p>   </dd> 
<dt><b>--chunked</b></dt> 
<dd>  <p>Enable streaming via chunked transfer encoding. The Transfer-Encoding header is set to chunked.</p>   </dd>
</dl> <h2>SSL</h2>
<dl> 
<dt><b>--verify</b></dt> 
<dd>  <p>Set to &quot;no&quot; (or &quot;false&quot;) to skip checking the host's SSL certificate. Defaults to &quot;yes&quot; (&quot;true&quot;). You can also pass the path to a CA_BUNDLE file for private certs. (Or you can set the REQUESTS_CA_BUNDLE environment variable instead.)</p>   </dd> 
<dt><b>--ssl</b></dt> 
<dd>  <p>The desired protocol version to use. This will default to SSL v2.3 which will negotiate the highest protocol that both the server and your installation of OpenSSL support. Available protocols may vary depending on OpenSSL installation (only the supported ones are shown here).</p>    </dd> 
<dt><b>--ciphers</b></dt> 
<dd>   <p>A string in the OpenSSL cipher list format.</p>  <p>See `http <b>--help</b>` for the default ciphers list on you system.</p>      </dd> 
<dt><b>--cert</b></dt> 
<dd>  <p>You can specify a local cert to use as client side SSL certificate. This file may either contain both private key and certificate or you may specify <b>--cert-key</b> separately.</p>    </dd> 
<dt><b>--cert-key</b></dt> 
<dd>  <p>The private key to use with SSL. Only needed if <b>--cert</b> is given and the certificate file does not contain the private key.</p>    </dd> 
<dt><b>--cert-key-pass</b></dt> 
<dd>  <p>The passphrase to be used to with the given private key. Only needed if <b>--cert-key</b> is given and the key file requires a passphrase. If not provided, you`ll be prompted interactively.</p>   </dd>
</dl> <h2>Troubleshooting</h2>
<dl> 
<dt><b>--ignore-stdin</b>, <b>-I</b></dt> 
<dd>  <p>Do not attempt to read stdin</p>   </dd> 
<dt><b>--help</b></dt> 
<dd>  <p>Show this help message and exit.</p>   </dd> 
<dt><b>--manual</b></dt> 
<dd>  <p>Show the full manual.</p>   </dd> 
<dt><b>--version</b></dt> 
<dd>  <p>Show version and exit.</p>   </dd> 
<dt><b>--traceback</b></dt> 
<dd>  <p>Prints the exception traceback should one occur.</p>   </dd> 
<dt><b>--default-scheme</b></dt> 
<dd>  <p>The default scheme to use if not specified in the URL.</p>   </dd> 
<dt><b>--debug</b></dt> 
<dd>  <p>Prints the exception traceback should one occur, as well as other information useful for debugging HTTPie itself and for reporting bugs.</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p>For every <b>--OPTION</b> there is also a <b>--no-OPTION</b> that reverts OPTION to its default value.</p>
<p>Suggestions and bug reports are greatly appreciated: https://github.com/httpie/cli/issues</p>
