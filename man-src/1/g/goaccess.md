---

title: "goaccess(1)"
name: "goaccess"
section: "1"
letter: "g"
url: "/docs/linux/man/1-goaccess/"
description: "goaccess – fast web log analyzer and interactive viewer."
---

<p>goaccess – fast web log analyzer and interactive viewer.</p> <h2>SYNOPSIS</h2>
<pre><code>goaccess [filename] [options...] [-c][-M][-H][-q][-d][...]</code></pre><h2>DESCRIPTION</h2>
<p><b>goaccess</b> is an open source, real-time log analyzer and interactive viewer that runs in a <i>terminal</i> on *nix systems or directly in your <i>browser.</i> Designed with system administrators, DevOps engineers, and security professionals in mind, it delivers fast, actionable HTTP statistics and visual server reports on the fly. GoAccess parses your web server logs in real time and presents the data directly in the terminal or via a live HTML dashboard, making it easy to monitor traffic, detect anomalies, and troubleshoot issues instantly.</p>

<dl> 
<dt>General Statistics:</dt> 
<dd>This panel gives a summary of several metrics, such as the number of valid and invalid requests, time taken to analyze the dataset, unique visitors, requested files, static files (CSS, ICO, JPG, etc) HTTP referrers, 404s, size of the parsed log file and bandwidth consumption.</dd> 
<dt>Unique visitors</dt> 
<dd>This panel shows metrics such as hits, unique visitors and cumulative bandwidth per date. HTTP requests containing the same IP, the same date, and the same user agent are considered a unique visitor. By default, it includes web crawlers/spiders.</dd> 
 
<dd>Optionally, date specificity can be set to the hour level using <i>--date-spec=hr</i> which will display dates such as 05/Jun/2016:16, or to the minute level producing 05/Jun/2016:16:59. This is great if you want to track your daily traffic at the hour or minute level.</dd> 
<dt>Requested files</dt> 
<dd>This panel displays the most requested (non-static) files on your web server. It shows hits, unique visitors, and percentage, along with the cumulative bandwidth, protocol, and the request method used.</dd> 
<dt>Requested static files</dt> 
<dd>Lists the most frequently static files such as: JPG, CSS, SWF, JS, GIF, and PNG file types, along with the same metrics as the last panel. Additional static files can be added to the configuration file.</dd> 
<dt>404 or Not Found</dt> 
<dd>Displays the same metrics as the previous request panels, however, its data contains all pages that were not found on the server, or commonly known as 404 status code.</dd> 
<dt>Hosts</dt> 
<dd>This panel has detailed information on the hosts themselves. This is great for spotting aggressive crawlers and identifying who's eating your bandwidth. <p>Expanding the panel can display more information such as host's reverse DNS lookup result, country of origin and city. If the <i>-a</i> argument is enabled, a list of user agents can be displayed by selecting the desired IP address, and then pressing ENTER.</p> </dd> 
<dt>Operating Systems</dt> 
<dd>This panel will report which operating system the host used when it hit the server. It attempts to provide the most specific version of each operating system.</dd> 
<dt>Browsers</dt> 
<dd>This panel will report which browser the host used when it hit the server. It attempts to provide the most specific version of each browser.</dd> 
<dt>Visit Times</dt> 
<dd>This panel will display an hourly report. This option displays 24 data points, one for each hour of the day.</dd> 
 
<dd>Optionally, hour specificity can be set to the tenth of an hour level using <i>--hour-spec=min</i> which will display hours as 16:4 This is great if you want to spot peaks of traffic on your server.</dd> 
<dt>Virtual Hosts</dt> 
<dd>This panel will display all the different virtual hosts parsed from the access log. This panel is displayed if <i>%v</i> is used within the log-format string.</dd> 
<dt>Referrers URLs</dt> 
<dd>If the host in question accessed the site via another resource, or was linked/diverted to you from another host, the URL they were referred from will be provided in this panel. See `--ignore-panel` in your configuration file to enable it. <i>disabled</i> by default.</dd> 
<dt>Referring Sites</dt> 
<dd>This panel will display only the host part but not the whole URL. The URL where the request came from.</dd> 
<dt>Keyphrases</dt> 
<dd>It reports keyphrases used on Google search, Google cache, and Google translate that have lead to your web server. At present, it only supports Google search queries via HTTP. See `--ignore-panel` in your configuration file to enable it. <i>disabled</i> by default.</dd> 
<dt>Geo Location</dt> 
<dd>Determines where an IP address is geographically located. Statistics are broken down by continent and country, and when city-level GeoIP data is available it also lists the individual cities for each hit. It needs to be compiled with GeoLocation support.</dd> 
<dt>HTTP Status Codes</dt> 
<dd>The values of the numeric status code to HTTP requests.</dd> 
<dt>ASN</dt> 
<dd>This panel displays ASN (Autonomous System Numbers) data for GeoIP2 and legacy databases. Great for detecting malicious traffic and blocking accordingly.</dd> 
<dt>Remote User (HTTP authentication)</dt> 
<dd>This is the userid of the person requesting the document as determined by HTTP authentication. If the document is not password protected, this part will be &quot;-&quot; just like the previous one. This panel is not enabled unless <i>%e</i> is given within the log-format variable.</dd> 
<dt>Cache Status</dt> 
<dd>If you are using caching on your server, you may be at the point where you want to know if your request is being cached and served from the cache. This panel shows the cache status of the object the server served. This panel is not enabled unless <i>%C</i> is given within the log-format variable. The status can be either <br/> `MISS`, `BYPASS`, `EXPIRED`, `STALE`, `UPDATING`, `REVALIDATED` or `HIT`</dd> 
<dt>MIME Types</dt> 
<dd>This panel specifies Media Types (formerly known as MIME types) and Media Subtypes which will be assigned and listed underneath. This panel is not enabled unless <i>%M</i> is given within the log-format variable. See https://www.iana.org/assignments/media-types/media-types.xhtml for more details.</dd> 
<dt>Encryption Settings</dt> 
<dd>This panel shows the SSL/TLS protocol used along the Cipher Suites. This panel is not enabled unless <i>%K</i> is given within the log-format variable.  </dd>
</dl>
<p>GoAccess panels can be reordered and their subitems expanded or collapsed from the terminal interface, keeping the most important metrics front and center. Chart metrics and scales are also adjustable on the fly via the interactive menu described below.</p>

<p><i>NOTE:</i> Optionally and if configured, all panels can display the average time taken to serve the request.</p>
 <h2>STORAGE</h2>
<p>There are three storage options that can be used with GoAccess. Choosing one will depend on your environment and needs.</p>
<dl> 
<dt>Default Hash Tables</dt> 
<dd>In-memory storage provides better performance at the cost of limiting the dataset size to the amount of available physical memory. GoAccess uses in-memory hash tables. It has very good memory usage and pretty good performance. This storage has support for on-disk persistence.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Multiple options can be used to configure GoAccess. For a complete up-to-date list of configure options, run <i>./configure --help</i></p>
<dl> 
<dt><b>--enable-debug</b></dt> 
<dd>Compile with debugging symbols and turn off compiler optimizations.</dd> 
<dt><b>--enable-utf8</b></dt> 
<dd>Compile with wide character support. Ncursesw is required.</dd> 
<dt><b>--enable-geoip=&lt;legacy|mmdb&gt;</b></dt> 
<dd>Compile with GeoLocation support. MaxMind's GeoIP is required. <i>legacy</i> will utilize the original GeoIP databases. <i>mmdb</i> will utilize the enhanced GeoIP2 databases.</dd> 
<dt><b>--with-getline</b></dt> 
<dd>Dynamically expands line buffer in order to parse full line requests instead of using a fixed size buffer of 4096.</dd> 
<dt><b>--with-zlib</b></dt> 
<dd>Build with zlib support for reading gzipped logs. Disabled by default.</dd> 
<dt><b>--with-openssl</b></dt> 
<dd>Compile GoAccess with OpenSSL support for its WebSocket server. <b>--with-zlib</b> <b>Enables optional zlib support to allow parsing of compressed log files</b> <b>(e.g., .gz) directly without manual decompression.</b></dd>
</dl> <h2>OPTIONS</h2>
<p>The following options can be supplied to the command or specified in the configuration file. If specified in the configuration file, long options need to be used without prepending -- and without using the equal sign =.</p> <h3>LOG/DATE/TIME FORMAT</h3>
<dl> 
<dt><b>--time-format=&lt;timeformat&gt;</b></dt> 
<dd>The time-format variable followed by a space, specifies the log format time containing either a name of a predefined format (see options below) or any combination of regular characters and special format specifiers.</dd>
<dd>They all begin with a percentage (%) sign. See `man strftime`. <i>%T or %H:%M:%S.</i></dd> 
 
<dd>Note that if a timestamp is given in microseconds, <i>%f</i> must be used as time-format. If the timestamp is given in milliseconds <i>%*</i> must be used as time-format.</dd></dl>
<dl> 
<dt><b>--date-format=&lt;dateformat&gt;</b></dt> 
<dd>The date-format variable followed by a space, specifies the log format time containing either a name of a predefined format (see options below) or any combination of regular characters and special format specifiers.</dd>
<dd>They all begin with a percentage (%) sign. See `man strftime`. <i>%Y-%m-%d.</i></dd> 
 
<dd>Note that if a timestamp is given in microseconds, <i>%f</i> must be used as date-format. If the timestamp is given in milliseconds <i>%*</i> must be used as date-format.</dd></dl>
<dl> 
<dt><b>--datetime-format=&lt;date_time_format&gt;</b></dt> 
<dd>The date and time format combines the two variables into a single option. This gives the ability to get the timezone from a request and convert it to another timezone for output. See <i>--tz=&lt;timezone&gt;</i></dd>
<dd>They all begin with a percentage (%) sign. See `man strftime`. e.g., <i>%d/%b/%Y:%H:%M:%S %z.</i></dd> 
 
<dd>Note that if --datetime-format is used, <i>%x</i> must be passed in the log-format variable to represent the date and time field.</dd></dl>
<dl> 
<dt><b>--log-format=&lt;logformat&gt;</b></dt> 
<dd>The log-format variable followed by a space or <i>\t</i> for tab-delimited, specifies the log format string. <p>Note that if there are spaces within the format, the string needs to be enclosed in single/double quotes. Inner quotes need to be escaped.</p> </dd>
<dd>In addition to specifying the raw log/date/time formats, for simplicity, any of the following predefined log format names can be supplied to the log/date/time-format variables. GoAccess can also handle one predefined name in one variable and another predefined name in another variable.</dd> 
 
<dd>COMBINED - Combined Log Format, <br/> VCOMBINED - Combined Log Format with Virtual Host, <br/> COMMON - Common Log Format, <br/> VCOMMON - Common Log Format with Virtual Host, <br/> W3C - W3C Extended Log File Format, <br/> SQUID - Native Squid Log Format, <br/> CLOUDFRONT - Amazon CloudFront Web Distribution, <br/> CLOUDSTORAGE - Google Cloud Storage, <br/> AWSELB - Amazon Elastic Load Balancing, <br/> AWSS3 - Amazon Simple Storage Service (S3) <br/> AWSALB - Amazon Application Load Balancer <br/> CADDY - Caddy's JSON Structured format (local/info format) <br/> TRAEFIKCLF - Traefik's CLF flavor</dd> 
 
<dd><i>Note:</i> Generally, you need quotes around values that include white spaces, commas, pipes, quotes, and/or brackets. Inner quotes must be escaped.</dd> 
 
<dd><i>Note:</i> Piping data into GoAccess won't prompt a log/date/time configuration dialog, you will need to previously define it in your configuration file or in the command line.</dd> 
 
<dd><i>Note:</i> The default GoAccess format for CADDY is the 'local/info' format. Nevertheless, if needed, you have the option to utilize a custom GoAccess log format to match your particular configuration.</dd></dl> <h3>USER INTERFACE OPTIONS</h3>
<dl> 
<dt><b>-c --config-dialog</b></dt> 
<dd>Prompt log/time/date configuration window on program start. Only when curses is initialized.</dd> 
<dt><b>-i --hl-header</b></dt> 
<dd>Color highlight active terminal panel.</dd> 
<dt><b>-m --with-mouse</b></dt> 
<dd>Enable mouse support on main terminal dashboard.</dd> 
<dt><b>---color=&lt;fg:bg[attrs, PANEL]&gt;</b></dt> 
<dd>Specify custom colors for the terminal output. <p><i>Color Syntax</i> <br/> DEFINITION space/tab colorFG#:colorBG# [attributes,PANEL]</p> <p> <br/> FG# = foreground color [-1...255] (-1 = default term color) <br/> BG# = background color [-1...255] (-1 = default term color)</p> <p>Optionally, it is possible to apply color attributes (multiple attributes are comma separated), such as: <i>bold,</i> <i>underline,</i> <i>normal,</i> <i>reverse,</i> <i>blink</i></p> <p>If desired, it is possible to apply custom colors per panel, that is, a metric in the REQUESTS panel can be of color A, while the same metric in the BROWSERS panel can be of color B.</p> <p><i>Available color definitions:</i> <br/> COLOR_MTRC_HITS <br/> COLOR_MTRC_VISITORS <br/> COLOR_MTRC_DATA <br/> COLOR_MTRC_BW <br/> COLOR_MTRC_AVGTS <br/> COLOR_MTRC_CUMTS <br/> COLOR_MTRC_MAXTS <br/> COLOR_MTRC_PROT <br/> COLOR_MTRC_MTHD <br/> COLOR_MTRC_HITS_PERC <br/> COLOR_MTRC_HITS_PERC_MAX <br/> COLOR_MTRC_VISITORS_PERC <br/> COLOR_MTRC_VISITORS_PERC_MAX <br/> COLOR_PANEL_COLS <br/> COLOR_BARS <br/> COLOR_ERROR <br/> COLOR_SELECTED <br/> COLOR_PANEL_ACTIVE <br/> COLOR_PANEL_HEADER <br/> COLOR_PANEL_DESC <br/> COLOR_OVERALL_LBLS <br/> COLOR_OVERALL_VALS <br/> COLOR_OVERALL_PATH <br/> COLOR_ACTIVE_LABEL <br/> COLOR_BG <br/> COLOR_DEFAULT <br/> COLOR_PROGRESS</p> <p>See configuration file for a sample color scheme.</p> </dd> 
<dt><b>--color-scheme=&lt;1|2|3&gt;</b></dt> 
<dd>Choose among color schemes. <i>1</i> for the default grey scheme. <i>2</i> for the green scheme. <i>3</i> for the Monokai scheme (shown only if terminal supports 256 colors).</dd> 
<dt><b>--crawlers-only</b></dt> 
<dd>Parse and display only crawlers (bots).</dd> 
<dt><b>--html-custom-css=&lt;path/custom.css&gt;</b></dt> 
<dd>Specifies a custom CSS file path to load in the HTML report.</dd> 
<dt><b>--html-custom-js=&lt;path/custom.js&gt;</b></dt> 
<dd>Specifies a custom JS file path to load in the HTML report.</dd> 
<dt><b>--html-report-title=&lt;title&gt;</b></dt> 
<dd>Set HTML report page title and header.</dd> 
<dt><b>--html-refresh=&lt;secs&gt;</b></dt> 
<dd>Refresh the HTML report every X seconds. The value has to be between 1 and 60 seconds. The default is set to refresh the HTML report every 1 second.</dd> 
<dt><b>--html-prefs=&lt;JSON&gt;</b></dt> 
<dd>Set HTML report default preferences. Supply a valid JSON object containing the HTML preferences. It allows the ability to customize each panel plot. See example below.</dd>
<dd><i>Note:</i> The JSON object passed needs to be a one line JSON string. For instance,</dd> 
 
<dd> <pre>--html-prefs='{&quot;theme&quot;:&quot;bright&quot;,&quot;perPage&quot;:5,&quot;layout&quot;:&quot;horizontal&quot;,&quot;showTables&quot;:true,&quot;visitors&quot;:{&quot;plot&quot;:{&quot;chartType&quot;:&quot;bar&quot;}}}'</pre> </dd></dl>
<dl> 
<dt><b>--json-pretty-print</b></dt> 
<dd>Format JSON output using tabs and newlines.</dd>
<dd><i>Note:</i> This is not recommended when outputting a real-time HTML report since the WebSocket payload will much much larger.</dd></dl>
<dl> 
<dt><b>--max-items=&lt;number&gt;</b></dt> 
<dd>The maximum number of items to display per panel. The maximum can be a number between 1 and n.</dd>
<dd><i>Note:</i> Only the CSV and JSON output allow a maximum number greater than the default value of 366 (or 50 in the real-time HTML output) items per panel.</dd></dl>
<dl> 
<dt><b>--no-color</b></dt> 
<dd>Turn off colored output. This is the default output on terminals that do not support colors.</dd> 
<dt><b>--no-csv-summary</b></dt> 
<dd>Disable summary metrics on the CSV output.</dd> 
<dt><b>--no-progress</b></dt> 
<dd>Disable progress metrics [total requests/requests per second].</dd> 
<dt><b>--no-tab-scroll</b></dt> 
<dd>Disable scrolling through panels when TAB is pressed or when a panel is selected using a numeric key.</dd> 
<dt><b>--no-html-last-updated</b></dt> 
<dd>Do not show the last updated field displayed in the HTML generated report.</dd> 
<dt><b>--no-parsing-spinner</b></dt> 
<dd>Do now show the progress metrics and parsing spinner.</dd> 
<dt><b>--tz=&lt;timezone&gt;</b></dt> 
<dd>Outputs the report date/time data in the given timezone. Note that it uses the canonical timezone name. e.g., <i>Europe/Berlin</i> or <i>America/Chicago</i> or <i>Africa/Cairo</i> If an invalid timezone name is given, the output will be in GMT. See <i>--datetime-format</i> in order to properly specify a timezone in the date/time format.</dd>
</dl> <h3>SERVER OPTIONS</h3>
<p><i>Note</i> This is just a WebSocket server to provide the raw real-time data. It is not a WebServer itself. To access your reports html file, you will still need your own HTTP server, place the generated report in it's document root dir and open the html file in your browser. The browser will then open another WebSocket-connection to the ws-server you may setup here, to keep the dashboard up-to-date.</p>
<dl> 
<dt><b>--addr</b></dt> 
<dd>Specify IP address to bind the server to. Otherwise it binds to 0.0.0.0.</dd>
<dd>Usually there is no need to specify the address, unless you intentionally would like to bind the server to a different address within your server.</dd></dl>
<dl> 
<dt><b>--daemonize</b></dt> 
<dd>Run GoAccess as daemon (only if <b>--real-time-html enabled).</b></dd>
<dd>Note: It's important to make use of absolute paths across GoAccess' configuration.</dd></dl>
<dl> 
<dt><b>--user-name=&lt;username&gt;</b></dt> 
<dd>Run GoAccess as the specified user.</dd>
<dd>Note: It's important to ensure the user or the users' group can access the input and output files as well as any other files needed. Other groups the user belongs to will be ignored. As such it's advised to run GoAccess behind a SSL proxy as it's unlikely this user can access the SSL certificates.</dd></dl>
<dl> 
<dt><b>--origin=&lt;url&gt;</b></dt> 
<dd>Ensure clients send the specified origin header upon the WebSocket handshake.</dd> 
<dt><b>--pid-file=&lt;path/goaccess.pid&gt;</b></dt> 
<dd>Write the daemon PID to a file when used along the --daemonize option.</dd> 
<dt><b>--port=&lt;port&gt;</b></dt> 
<dd>Specify the port to use. By default GoAccess' WebSocket server listens on port 7890.</dd> 
<dt><b>--real-time-html</b></dt> 
<dd>Enable real-time HTML output.</dd>
<dd>GoAccess uses its own WebSocket server to push the data from the server to the client. See http://gwsocket.io for more details how the WebSocket server works.  </dd></dl>
<dl> 
<dt><b>--ws-auth=&lt;jwt[:secret]&gt; | jwt:verify:secret</b></dt> 
<dd>Enable WebSocket authentication using a JSON Web Token (JWT). This option supports two formats depending on whether the JWT is locally generated or externally fetched and verified:</dd>
<dd><b>&lt;jwt[:secret]&gt;</b>: Specifies a static JWT for WebSocket authentication, with an optional secret for local generation or validation. If only &quot;jwt&quot; is provided (e.g., <b>--ws-auth=jwt</b>), GoAccess generates a JWT using a secret sourced from the environment variable <b>GOACCESS_WSAUTH_SECRET</b> or a default HS256-compatible secret if unset. If a secret is included (e.g., <b>--ws-auth=jwt:mysecret</b>), it's used directly as the HS256 signing key or read from a file if the value is a valid path (e.g., <b>--ws-auth=jwt:/path/to/secret.key</b>).</dd> 
 
<dd><b>jwt:verify:secret</b>: Enables verification of an externally fetched JWT (e.g., via <b>--ws-auth-url</b>). The &quot;verify&quot; keyword indicates that the JWT is provided by an external source, and the secret must be specified for validation. The secret can be a direct HS256 key (e.g., <b>--ws-auth=jwt:verify:mysecret</b>), a file path (e.g., <b>--ws-auth=jwt:verify:/path/to/secret.key</b>), or an environment variable name (e.g., <b>--ws-auth=jwt:verify:$JWT_SECRET</b>). This format is required when using <b>--ws-auth-url</b> and optionally <b>--ws-auth-refresh-url</b> to fetch and verify JWTs from external endpoints.</dd> 
 
<dd>When this option is used, the HTML report will not bootstrap the initial parsed data. Instead, it will only display the report if authentication succeeds, ensuring secure access to real-time data.</dd> 
 
<dd>The system processes this option as follows:</dd> 
 
<dd>For <b>&lt;jwt[:secret]&gt;</b>: If no secret is provided, GoAccess generates a JWT locally using the <b>GOACCESS_WSAUTH_SECRET</b> environment variable or a default secret. If a secret is specified, it's used to sign the JWT (either directly or from a file).</dd> 
 
<dd>For <b>jwt:verify:secret</b>: The secret is mandatory and used to verify externally fetched JWTs. It must match the signing key used by the external authentication server (e.g., at <b>--ws-auth-url</b>).</dd> 
 
<dd>Requires to build GoAccess with <i>--with-openssl.</i></dd></dl>
<dl> 
<dt><b>--ws-auth-expire=&lt;secs&gt;</b></dt> 
<dd>Set the time after which the JWT expires. Defaults to 8 hours (28800 seconds) if not specified.</dd>
<dd><i>Only</i> available for locally generated JWT.</dd> 
 
<dd>Users can specify the expiration time in various formats. The value is converted to seconds for JWT expiration validation. Supported formats:</dd></dl> <ul> <li>&quot;3600&quot; -&gt; 3600 seconds</li> <li>&quot;120s&quot; -&gt; 2 minutes</li> <li>&quot;24h&quot; -&gt; 24 hours = 86,400 seconds</li> <li>&quot;10m&quot; -&gt; 10 minutes = 600 seconds</li> <li>&quot;10d&quot; -&gt; 10 days = 864,000 seconds</li>
</ul> <dl> 
 
<dd>The expiration time controls how long the JWT remains valid after issuance, ensuring secure WebSocket connections.</dd>
</dl>
<dl> 
<dt><b>--ws-auth-url=&lt;url&gt;</b></dt> 
<dd>Specifies the URL where GoAccess fetches the initial JWT to authenticate the WebSocket connection.</dd>
<dd>When this option is used, GoAccess sends a GET request to the specified URL to fetch an initial JWT. The response must be a JSON object containing <b>status</b>, <b>access_token</b>, <b>refresh_token</b>, and <b>expires_in</b> fields.</dd> 
 
<dd>Example: <b>--ws-auth-url=https://site.com/api/get-auth-token</b></dd> 
 
<dd>When fetching the token, GoAccess uses <i>{ credentials: 'include' }</i> as part of the request to securely retrieve the access token based on the user’s existing authentication session in your system, ensuring token retrieval is safe as long as your users are authenticated.</dd> 
 
<dd>This option allows you to integrate your existing authentication system with the GoAccess dashboard, using token retrieval endpoints.</dd></dl>
<dl> 
<dt><b>--ws-auth-refresh-url=&lt;url&gt;</b></dt> 
<dd>Specifies the URL where GoAccess fetches a new JWT when the current one is about to expire.</dd>
<dd>GoAccess proactively refreshes the JWT 60 seconds before expiration by sending a POST request with the refresh_token to this URL. If not provided, it defaults to the same URL as <b>--ws-auth-url</b>.</dd> 
 
<dd>Example: <b>--ws-auth-refresh-url=https://site.com/api/refresh-token</b></dd> 
 
<dd>The response format should match that of the initial authentication URL.</dd></dl> <h3>WebSocket Authentication Flow</h3>
<dl> 
 
<dd>GoAccess offers flexible authentication options, supporting both stateless and stateful approaches. In the stateless approach, the refresh token is obtained without cookies or CSRF protection; your backend validates the refresh token’s signature and issues a new access token. Alternatively, the stateful approach allows the initial fetch to issue JWTs along with a `csrf_token`, which is stored in the session. The subsequent refresh request (POST) then performs a CSRF check, requiring the `X-CSRF-TOKEN` header to match the session’s token.</dd> 
 
<dd><b>Initial Authentication:</b></dd>
</dl> <ul> <li>When started with <b>--ws-auth-url=&lt;url&gt;</b>, GoAccess sends a GET request to fetch an initial JWT.</li> <li>The expected successful response format:</li>
</ul>
<dl> 
 
<dd>{ <br/> &quot;status&quot; : &quot;success&quot;, <br/> &quot;access_token&quot; : &quot;eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...&quot;, <br/> &quot;csrf_token&quot; : &quot;3RRjNeR4RTXHmrV1cECkyUmmKeRxm4lzkI0eq41o&quot;, <br/> &quot;refresh_token&quot; : &quot;refresh123xyz&quot;, <br/> &quot;expires_in&quot; : 3600 <br/> }</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If authentication fails, the endpoint should return:</dd>
<dd>{ <br/> &quot;status&quot;: &quot;error&quot;, <br/> &quot;message&quot;: &quot;User not authenticated&quot; <br/> }</dd><dd><b>Token Refreshing:</b></dd></dl> <dl> 
<dt>•</dt> 
<dd>GoAccess refreshes the JWT 60 seconds before expiration by sending a POST request to the specified URL (defaults to <b>--ws-auth-url</b> if <b>--ws-auth-refresh-url</b> is not set):</dd>
<dd>{ &quot;refresh_token&quot;: &quot;refresh123xyz&quot; }</dd> 
 
<dd>GoAccess supports both stateless and stateful authentication. For stateless, no cookies or CSRF are required; your backend validates the refresh token signature. For stateful, include a <b>csrf_token</b> in the initial response; GoAccess sends it as <b>X-CSRF-TOKEN</b> in the refresh request, which your backend must validate against the session.</dd><dd><b>Periodic Token Validation:</b></dd></dl> <dl> 
<dt>•</dt> 
<dd>After refreshing, GoAccess confirms the updated JWT’s validity with the WebSocket server by sending:</dd>
<dd>{ &quot;action&quot;: &quot;validate_token&quot;, &quot;token&quot;: &quot;current-jwt&quot; }</dd><dd><b>Important Note:</b> For these options to function, you must specify <b>--ws-auth=jwt:verify:&lt;secret&gt;</b> where &lt;secret&gt; can be:</dd></dl> <ul> <li>A path to a file containing the secret key (e.g., /path/to/secret.key)</li> <li>An environment variable name that holds the secret (e.g., $JWT_SECRET)</li> <li>The actual HS256 secret key as a string (e.g., mysecretkey123)</li>
</ul> <dl> 
 
<dd>Example: <b>--ws-auth=jwt:verify:/path/to/secret.key</b></dd>
</dl>
<dl> 
<dt><b>--ws-url=&lt;[scheme://]url[:port]&gt;</b></dt> 
<dd>URL to which the WebSocket server responds. This is the URL supplied to the WebSocket constructor on the client side.</dd>
<dd>Optionally, it is possible to specify the WebSocket URI scheme, such as <i>ws://</i> or <i>wss://</i> for unencrypted and encrypted connections. e.g., <i>wss://goaccess.io</i></dd> 
 
<dd>If GoAccess is running behind a proxy, you could set the client side to connect to a different port by specifying the host followed by a colon and the port. e.g., <i>goaccess.io:9999</i></dd> 
 
<dd>By default, it will attempt to connect to the generated report's hostname. If GoAccess is running on a remote server, the host of the remote server should be specified here. Also, make sure it is a valid host and NOT an http address.</dd></dl>
<dl> 
<dt><b>--ping-interval=&lt;secs&gt;</b></dt> 
<dd>Enable WebSocket ping with specified interval in seconds. This helps prevent idle connections getting disconnected.</dd> 
<dt><b>--fifo-in=&lt;path/file&gt;</b></dt> 
<dd>Creates a named pipe (FIFO) that reads from on the given path/file.</dd> 
<dt><b>--fifo-out=&lt;path/file&gt;</b></dt> 
<dd>Creates a named pipe (FIFO) that writes to the given path/file.</dd> 
<dt><b>--ssl-cert=&lt;cert.crt&gt;</b></dt> 
<dd>Path to TLS/SSL certificate. In order to enable TLS/SSL support, GoAccess requires that --ssl-cert and --ssl-key are used. <p>Only if configured using --with-openssl</p> </dd> 
<dt><b>--ssl-key=&lt;priv.key&gt;</b></dt> 
<dd>Path to TLS/SSL private key. In order to enable TLS/SSL support, GoAccess requires that --ssl-cert and --ssl-key are used. <p>Only if configured using --with-openssl</p> </dd>
</dl> <h3>FILE OPTIONS</h3>
<dl> 
<dt><b>-</b></dt> 
<dd>The log file to parse is read from stdin.</dd> 
<dt><b>-f --log-file=&lt;logfile&gt;</b></dt> 
<dd>Specify the path to the input log file. If set in the config file, it will take priority over -f from the command line.</dd> 
<dt><b>-S --log-size=&lt;bytes&gt;</b></dt> 
<dd>Specify the log size in bytes. This is useful when piping in logs for processing in which the log size can be explicitly set.</dd> 
<dt><b>-l --debug-file=&lt;debugfile&gt;</b></dt> 
<dd>Send all debug messages to the specified file.</dd> 
<dt><b>-p --config-file=&lt;configfile&gt;</b></dt> 
<dd>Specify a custom configuration file to use. If set, it will take priority over the global configuration file (if any).</dd> 
<dt><b>--external-assets</b></dt> 
<dd>Output HTML assets to external JS/CSS files. Great if you are setting up Content Security Policy (CSP). This will create two separate files, <i>goaccess.js</i> and <i>goaccess.css</i> , in the same directory as your report.html file.</dd> 
<dt><b>--invalid-requests=&lt;filename&gt;</b></dt> 
<dd>Log invalid requests to the specified file.</dd> 
<dt><b>--unknowns-log=&lt;filename&gt;</b></dt> 
<dd>Log unknown browsers and OSs to the specified file.</dd> 
<dt><b>--no-global-config</b></dt> 
<dd>Do not load the global configuration file. This directory should normally be /usr/local/etc, unless specified with <i>--sysconfdir=/dir.</i> See --dcf option for finding the default configuration file.</dd>
</dl> <h3>PARSE OPTIONS</h3>
<dl> 
<dt><b>-a --agent-list</b></dt> 
<dd>Enable a list of user-agents by host. For faster parsing, do not enable this flag.</dd> 
<dt><b>-d --with-output-resolver</b></dt> 
<dd>Enable IP resolver on HTML|JSON output.</dd> 
<dt><b>-e --exclude-ip=&lt;IP|IP-range&gt;</b></dt> 
<dd>Exclude an IPv4 or IPv6 from being counted. Applicable solely during access log data processing, it does not exclude persisted data. Ranges can be included as well using a dash in between the IPs (start-end).</dd>
<dd><i>Examples:</i> <br/> exclude-ip 127.0.0.1 <br/> exclude-ip 192.168.0.1-192.168.0.100 <br/> exclude-ip ::1 <br/> exclude-ip 0:0:0:0:0:ffff:808:804-0:0:0:0:0:ffff:808:808</dd></dl>
<dl> 
<dt><b>-j --jobs=&lt;1-6&gt;</b></dt> 
<dd>This specifies the number of parallel processing threads to be used during the execution of the program. It determines the degree of concurrency when analyzing log data, allowing for parallel processing of multiple tasks simultaneously. It defaults to 1 thread. It's common to set the number of jobs based on the available hardware resources, such as the number of CPU cores.</dd> 
<dt><b>-H --http-protocol=&lt;yes|no&gt;</b></dt> 
<dd>Set/unset HTTP request protocol. This will create a request key containing the request protocol + the actual request.</dd> 
<dt><b>-M --http-method=&lt;yes|no&gt;</b></dt> 
<dd>Set/unset HTTP request method. This will create a request key containing the request method + the actual request.</dd> 
<dt><b>-o --output=&lt;path/file.[json|csv|html]&gt;</b></dt> 
<dd>Write output to stdout given one of the following files and the corresponding extension for the output format:</dd>
<dd>/path/file.csv - Comma-separated values (CSV) <br/> /path/file.json - JSON (JavaScript Object Notation) <br/> /path/file.html - HTML</dd></dl>
<dl> 
<dt><b>-q --no-query-string</b></dt> 
<dd>Ignore request's query string. i.e., www.google.com/page.htm?query =&gt; www.google.com/page.htm.</dd>
<dd><i>Note:</i> Removing the query string can greatly decrease memory consumption, especially on timestamped requests.</dd></dl>
<dl> 
<dt><b>-r --no-term-resolver</b></dt> 
<dd>Disable IP resolver on terminal output.</dd> 
<dt><b>--444-as-404</b></dt> 
<dd>Treat non-standard status code 444 as 404.</dd> 
<dt><b>--4xx-to-unique-count</b></dt> 
<dd>Add 4xx client errors to the unique visitors count.</dd> 
<dt><b>--anonymize-ip</b></dt> 
<dd>Anonymize the client IP address. The IP anonymization option sets the last octet of IPv4 user IP addresses and the last 80 bits of IPv6 addresses to zeros. e.g., 192.168.20.100 =&gt; 192.168.20.0 e.g., 2a03:2880:2110:df07:face:b00c::1 =&gt; 2a03:2880:2110:df07::</dd>
<dd><i>Note:</i> This deactivates -a.</dd></dl>
<dl> 
<dt><b>--chunk-size=&lt;256-32768&gt;</b></dt> 
<dd>This determines the number of lines that form a chunk. This parameter influences the size of the data processed concurrently by each thread, allowing for parallelization of the file reading and processing tasks. The value of chunk-size affects the efficiency of the parallel processing and can be adjusted based on factors such as system resources and the characteristics of the input data.  </dd>
<dd>Low Values: If chunk-size is set too low, it might result in inefficient processing. For instance, if each chunk contains a very small number of lines, the overhead of managing and coordinating parallel processing might outweigh the benefits.  </dd> 
 
<dd>Large Values: Conversely, if chunk-size is set too high, it could lead to resource exhaustion. Each chunk represents a portion of data that a thread processes in parallel. Setting chunk-size to an excessively large value might cause memory issues, particularly if there are many parallel threads running simultaneously.</dd></dl>
<dl> 
<dt><b>--anonymize-level</b></dt> 
<dd>Specifies the anonymization levels: 1 =&gt; default, 2 =&gt; strong, 3 =&gt; pedantic. <table border="1" style="border-style: solid;"> <tr> <td><b>Bits-hidden</b></td> <td><b>Level 1</b></td> <td><b>Level 2</b></td> <td><b>Level 3</b></td> </tr> <tr> <td>IPv4</td> <td>8</td> <td>16</td> <td>24</td> </tr> <tr> <td>IPv6</td> <td>64</td> <td>80</td> <td>96</td> </tr> </table>  </dd> 
<dt><b>--all-static-files</b></dt> 
<dd>Include static files that contain a query string. e.g., /fonts/fontawesome-webfont.woff?v=4.0.3</dd> 
<dt><b>--browsers-file=&lt;path&gt;</b></dt> 
<dd>By default GoAccess parses an &quot;essential/basic&quot; curated list of browsers &amp; crawlers. If you need to add additional browsers, use this option. Include an additional delimited list of browsers/crawlers/feeds etc. See config/browsers.list for an example or https://raw.githubusercontent.com/allinurl/goaccess/master/config/browsers.list</dd> 
<dt><b>--date-spec=&lt;date|hr|min&gt;</b></dt> 
<dd>Set the date specificity to either date (default), hr to display hours or min to display minutes appended to the date.</dd>
<dd>This is used in the visitors panel. It's useful for tracking visitors at the hour level. For instance, an hour specificity would yield to display traffic as 18/Dec/2010:19 or minute specificity 18/Dec/2010:19:59.</dd></dl>
<dl> 
<dt><b>--double-decode</b></dt> 
<dd>Decode double-encoded values. This includes, user-agent, request, and referrer.</dd> 
<dt><b>--enable-panel=&lt;PANEL&gt;</b></dt> 
<dd>Enable parsing and displaying the given panel.</dd>
<dd><i>Available panels:</i> <br/> VISITORS <br/> REQUESTS <br/> REQUESTS_STATIC <br/> NOT_FOUND <br/> HOSTS <br/> OS <br/> BROWSERS <br/> VISIT_TIMES <br/> VIRTUAL_HOSTS <br/> REFERRERS <br/> REFERRING_SITES <br/> KEYPHRASES <br/> STATUS_CODES <br/> REMOTE_USER <br/> CACHE_STATUS <br/> GEO_LOCATION <br/> MIME_TYPE <br/> TLS_TYPE</dd></dl>
<dl> 
<dt><b>--fname-as-vhost=&lt;regex&gt;</b></dt> 
<dd>Use log filename(s) as virtual host(s). POSIX regex is passed to extract the virtual host from the filename. e.g., <i>--fname-as-vhost='[a-z]*.[a-z]*'</i> can be used to extract awesome.com.log =&gt; awesome.com.</dd> 
<dt><b>--hide-referrer=&lt;NEEDLE&gt;</b></dt> 
<dd>Hide a referrer but still count it. Wild cards are allowed in the needle. i.e., *.bing.com.</dd> 
<dt><b>--hour-spec=&lt;hr|min&gt;</b></dt> 
<dd>Set the time specificity to either hour (default) or min to display the tenth of an hour appended to the hour.</dd>
<dd>This is used in the time distribution panel. It's useful for tracking peaks of traffic on your server at specific times.</dd></dl>
<dl> 
<dt><b>--ignore-crawlers</b></dt> 
<dd>Ignore crawlers from being counted.</dd> 
<dt><b>--unknowns-as-crawlers</b></dt> 
<dd>Classify unknown OS and browsers as crawlers.</dd> 
<dt><b>--ignore-panel=&lt;PANEL&gt;</b></dt> 
<dd>Ignore parsing and displaying the given panel.</dd>
<dd><i>Available panels:</i> <br/> VISITORS <br/> REQUESTS <br/> REQUESTS_STATIC <br/> NOT_FOUND <br/> HOSTS <br/> OS <br/> BROWSERS <br/> VISIT_TIMES <br/> VIRTUAL_HOSTS <br/> REFERRERS <br/> REFERRING_SITES <br/> KEYPHRASES <br/> STATUS_CODES <br/> REMOTE_USER <br/> CACHE_STATUS <br/> GEO_LOCATION <br/> MIME_TYPE <br/> TLS_TYPE</dd></dl>
<dl> 
<dt><b>--ignore-referrer=&lt;referrer&gt;</b></dt> 
<dd>Ignore referrers from being counted. Wildcards allowed. e.g., <i>*.domain.com</i> <i>ww?.domain.*</i></dd> 
<dt><b>--ignore-statics=&lt;req|panel&gt;</b></dt> 
<dd>Ignore static file requests. <p><i>req</i> <br/> Only ignore request from valid requests</p> <p><i>panels</i> <br/> Ignore request from panels.</p> <p> <br/> Note that it will count them towards the total number of requests</p> </dd> 
<dt><b>--ignore-status=&lt;CODE&gt;</b></dt> 
<dd>Ignore parsing and displaying one or multiple status code(s). For multiple status codes, use this option multiple times.</dd> 
<dt><b>--keep-last=&lt;num_days&gt;</b></dt> 
<dd>Keep the last specified number of days in storage. This will recycle the storage tables. e.g., keep &amp; show only the last 7 days.</dd> 
<dt><b>--no-ip-validation</b></dt> 
<dd>Disable client IP validation. Useful if IP addresses have been obfuscated before being logged. The log still needs to contain a placeholder for <i>%h</i> usually it's a resolved IP. e.g. <i>ord37s19-in-f14.1e100.net.</i></dd> 
<dt><b>--no-strict-status</b></dt> 
<dd>Disable HTTP status code validation. Some servers would record this value only if a connection was established to the target and the target sent a response. Otherwise, it could be recorded as -.</dd> 
<dt><b>--num-tests=&lt;number&gt;</b></dt> 
<dd>Number of lines from the access log to test against the provided log/date/time format. By default, the parser is set to test 10 lines. If set to 0, the parser won't test any lines and will parse the whole access log. If a line matches the given log/date/time format before it reaches <i>&lt;number&gt;,</i> the parser will consider the log to be valid, otherwise GoAccess will return EXIT_FAILURE and display the relevant error messages.</dd> 
<dt><b>--process-and-exit</b></dt> 
<dd>Parse log and exit without outputting data. Useful if we are looking to only add new data to the on-disk database without outputting to a file or a terminal.</dd> 
<dt><b>--real-os</b></dt> 
<dd>Display real OS names. e.g, Windows XP, Snow Leopard.</dd> 
<dt><b>--sort-panel=&lt;PANEL,FIELD,ORDER&gt;</b></dt> 
<dd>Sort panel on initial load. Sort options are separated by comma. Options are in the form: PANEL,METRIC,ORDER</dd>
<dd><i>Available metrics:</i> <br/> BY_HITS - Sort by hits <br/> BY_VISITORS - Sort by unique visitors <br/> BY_DATA - Sort by data <br/> BY_BW - Sort by bandwidth <br/> BY_AVGTS - Sort by average time served <br/> BY_CUMTS - Sort by cumulative time served <br/> BY_MAXTS - Sort by maximum time served <br/> BY_PROT - Sort by http protocol <br/> BY_MTHD - Sort by http method</dd> 
 
<dd><i>Available orders:</i> <br/> ASC <br/> DESC</dd></dl>
<dl> 
<dt><b>--static-file=&lt;extension&gt;</b></dt> 
<dd>Add static file extension. e.g.: <i>.mp3</i> Extensions are case sensitive.</dd>
</dl> <h3>GEOLOCATION OPTIONS</h3>
<dl> 
<dt><b>-g --std-geoip</b></dt> 
<dd>Standard GeoIP database for less memory usage.</dd> 
<dt><b>--geoip-database=&lt;geofile&gt;</b></dt> 
<dd>Specify path to GeoIP database file. i.e., GeoLiteCity.dat. <p>If using GeoIP2, you will need to download the GeoLite2 City or Country database from MaxMind.com and use the option --geoip-database to specify the database. You can also get updated database files for GeoIP legacy, you can find these as GeoLite Legacy Databases from MaxMind.com. IPv4 and IPv6 files are supported as well. For updated DB URLs, please see the default GoAccess configuration file.</p> <p><i>Note:</i> --geoip-city-data is an alias of --geoip-database.</p> </dd>
</dl> <h3>OTHER OPTIONS</h3>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>The help.</dd> 
<dt><b>-s --storage</b></dt> 
<dd>Display current storage method. i.e., B+ Tree, Hash.</dd> 
<dt><b>-V --version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>--dcf</b></dt> 
<dd>Display the path of the default config file when `-p` is not used.</dd>
</dl> <h3>PERSISTENCE STORAGE OPTIONS</h3>
<dl> 
<dt><b>--persist</b></dt> 
<dd>Persist parsed data into disk. If database files exist, files will be overwritten. This should be set to the first dataset. See examples below.</dd> 
<dt><b>--restore</b></dt> 
<dd>Load previously stored data from disk. If reading persisted data only, the database files need to exist. See <i>--persist</i> and examples below.</dd> 
<dt><b>--db-path=&lt;dir&gt;</b></dt> 
<dd>Path where the on-disk database files are stored. The default value is the <i>/tmp</i> directory.  </dd>
</dl> <h2>CUSTOM LOG/DATE FORMAT</h2>
<p>GoAccess can parse virtually any web log format.</p>
<p>Predefined options include, Common Log Format (CLF), Combined Log Format (XLF/ELF), including virtual host, Amazon CloudFront (Download Distribution), Google Cloud Storage and W3C format (IIS).</p>
<p>GoAccess allows any custom format string as well.</p>
<p>There are two ways to configure the log format. The easiest is to run GoAccess with <i>-c</i> to prompt a configuration window. Otherwise, it can be configured under ~/.goaccessrc or the %sysconfdir%.</p>
<dl> 
<dt>time-format</dt> 
<dd>The <i>time-format</i> variable followed by a space, specifies the log format time containing any combination of regular characters and special format specifiers. They all begin with a percentage (%) sign. See `man strftime`. <i>%T or %H:%M:%S.</i></dd> 
 
<dd><i>Note:</i> If a timestamp is given in microseconds, <i>%f</i> must be used as <i>time-format</i> or <i>%*</i> if the timestamp is given in milliseconds.</dd> 
<dt>date-format</dt> 
<dd>The <i>date-format</i> variable followed by a space, specifies the log format date containing any combination of regular characters and special format specifiers. They all begin with a percentage (%) sign. See `man strftime`. e.g., <i>%Y-%m-%d.</i></dd> 
 
<dd><i>Note:</i> If a timestamp is given in microseconds, <i>%f</i> must be used as <i>date-format</i> or <i>%*</i> if the timestamp is given in milliseconds.</dd> 
<dt>log-format</dt> 
<dd>The <i>log-format</i> variable followed by a space or <i>\t</i> , specifies the log format string.</dd> 
<dt>%x</dt> 
<dd>A date and time field matching the <i>time-format</i> and <i>date-format</i> variables. This is used when given a timestamp or the date &amp; time are concatenated as a single string (e.g., 1501647332 or 20170801235000) instead of the date and time being in two separated variables.</dd> 
<dt>%t</dt> 
<dd>time field matching the <i>time-format</i> variable.</dd> 
<dt>%d</dt> 
<dd>date field matching the <i>date-format</i> variable.</dd> 
<dt>%v</dt> 
<dd>The canonical Server Name of the server serving the request (Virtual Host).</dd> 
<dt>%e</dt> 
<dd>This is the userid of the person requesting the document as determined by HTTP authentication.</dd> 
<dt>%C</dt> 
<dd>The cache status of the object the server served.</dd> 
<dt>%h</dt> 
<dd>host (the client IP address, either IPv4 or IPv6)</dd> 
<dt>%r</dt> 
<dd>The request line from the client. This requires specific delimiters around the request (as single quotes, double quotes, or anything else) to be parsable. If not, we have to use a combination of special format specifiers as %m %U %H.</dd> 
<dt>%q</dt> 
<dd>The query string.</dd> 
<dt>%m</dt> 
<dd>The request method.</dd> 
<dt>%U</dt> 
<dd>The URL path requested. <p><i>Note:</i> If the query string is in %U, there is no need to use <i>%q.</i> However, if the URL path, does not include any query string, you may use <i>%q</i> and the query string will be appended to the request.</p> </dd> 
<dt>%H</dt> 
<dd>The request protocol.</dd> 
<dt>%s</dt> 
<dd>The status code that the server sends back to the client.</dd> 
<dt>%b</dt> 
<dd>The size of the object returned to the client.</dd> 
<dt>%R</dt> 
<dd>The &quot;Referrer&quot; HTTP request header.</dd> 
<dt>%u</dt> 
<dd>The user-agent HTTP request header.</dd> 
<dt>%K</dt> 
<dd>The TLS encryption settings chosen for the connection. (In Apache LogFormat: %{SSL_PROTOCOL}x)</dd> 
<dt>%k</dt> 
<dd>The TLS encryption settings chosen for the connection. (In Apache LogFormat: %{SSL_CIPHER}x)</dd> 
<dt>%M</dt> 
<dd>The MIME-type of the requested resource. (In Apache LogFormat: %{Content-Type}o)</dd> 
<dt>%D</dt> 
<dd>The time taken to serve the request, in microseconds as a decimal number.</dd> 
<dt>%T</dt> 
<dd>The time taken to serve the request, in seconds with milliseconds resolution.</dd> 
<dt>%L</dt> 
<dd>The time taken to serve the request, in milliseconds as a decimal number.</dd> 
<dt>%n</dt> 
<dd>The time taken to serve the request, in nanoseconds.</dd> 
<dt>%^</dt> 
<dd>Ignore this field.</dd> 
<dt>%~</dt> 
<dd>Move forward through the log string until a non-space (!isspace) char is found.</dd> 
<dt>~h</dt> 
<dd>The host (the client IP address, either IPv4 or IPv6) in a X-Forwarded-For (XFF) field. <p>It uses a special specifier which consists of a tilde before the host specifier, followed by the character(s) that delimit the XFF field, which are enclosed by curly braces. i.e., &quot;~h{, }</p> <p>For example, &quot;~h{, }&quot; is used in order to parse &quot;11.25.11.53, 17.68.33.17&quot; field which is delimited by a comma and a space (enclosed by double quotes).</p>  <table border="1" style="border-style: solid;"> <tr> <td><b>XFF field</b></td> <td><b>specifier</b></td> </tr> <tr> <td>&quot;192.1.2.3,  192.68.33.17, 192.1.1.2&quot;</td> <td>&quot;~h{, }&quot;</td> </tr> <tr> <td>&quot;192.1.2.12&quot;, &quot;192.68.33.17&quot;</td> <td>~h{&quot;, }</td> </tr> <tr> <td>192.1.2.12, 192.68.33.17</td> <td>~h{, }</td> </tr> <tr> <td>192.1.2.14 192.68.33.17 192.1.1.2</td> <td>~h{ }</td> </tr> </table>   </dd>
</dl>
<p><i>Note:</i> In order to get the average, cumulative and maximum time served in GoAccess, you will need to start logging response times in your web server. In Nginx you can add <i>$request_time</i> to your log format, or <i>%D</i> in Apache.</p>
<p><i>Important:</i> If multiple time served specifiers are used at the same time, the first option specified in the format string will take priority over the other specifiers.</p>
<p>GoAccess <i>requires</i> the following fields:</p>
<dl> 
 
<dd><i>%h</i> a valid IPv4/6</dd> 
 
<dd><i>%d</i> a valid date</dd> 
 
<dd><i>%r</i> the request</dd>
</dl> <h2>INTERACTIVE MENU</h2>
<dl> 
<dt>F1 or h</dt> 
<dd>Main help.</dd> 
<dt>F5</dt> 
<dd>Redraw main window.</dd> 
<dt>q</dt> 
<dd>Quit the program, current window or collapse active module</dd> 
<dt>o or ENTER</dt> 
<dd>Expand selected module or open window</dd> 
<dt>+</dt> 
<dd>Expand the selected item's children when a module is already expanded.</dd> 
<dt>-</dt> 
<dd>Collapse the selected item's children when a module is already expanded.</dd> 
<dt>0-9 and Shift + 0</dt> 
<dd>Set selected module to active</dd> 
<dt>p</dt> 
<dd>Reorder the dashboard panels interactively (press `p` or `P`).</dd> 
<dt>j</dt> 
<dd>Scroll down within expanded module</dd> 
<dt>k</dt> 
<dd>Scroll up within expanded module</dd> 
<dt>c</dt> 
<dd>Set or change scheme color.</dd> 
<dt>r</dt> 
<dd>Toggle reverse order of chart bars for the active module.</dd> 
<dt>m</dt> 
<dd>Cycle chart metric forward for the active module (hits, visitors, bandwidth).</dd> 
<dt>M</dt> 
<dd>Cycle chart metric backward for the active module.</dd> 
<dt>l</dt> 
<dd>Toggle logarithmic scale for chart bars in the active module.</dd> 
<dt>TAB</dt> 
<dd>Forward iteration of modules. Starts from current active module.</dd> 
<dt>SHIFT + TAB</dt> 
<dd>Backward iteration of modules. Starts from current active module.</dd> 
<dt>^f</dt> 
<dd>Scroll forward one screen within an active module.</dd> 
<dt>^b</dt> 
<dd>Scroll backward one screen within an active module.</dd> 
<dt>s</dt> 
<dd>Sort options for active module</dd> 
<dt>/</dt> 
<dd>Search across all modules (regex allowed)</dd> 
<dt>n</dt> 
<dd>Find the position of the next occurrence across all modules.</dd> 
<dt>g</dt> 
<dd>Move to the first item or top of screen.</dd> 
<dt>G</dt> 
<dd>Move to the last item or bottom of screen.</dd>
</dl> <h2>EXAMPLES</h2>
<p><i>Note:</i> Piping data into GoAccess won't prompt a log/date/time configuration dialog, you will need to previously define it in your configuration file or in the command line.</p>
 <h3>DIFFERENT OUTPUTS</h3>
<p>To output to a terminal and generate an interactive report:</p>
<dl> 
 
<dd># goaccess access.log</dd>
</dl>
<p>To generate an HTML report:</p>
<dl> 
 
<dd># goaccess access.log -a -o report.html</dd>
</dl>
<p>To generate a JSON report:</p>
<dl> 
 
<dd># goaccess access.log -a -d -o report.json</dd>
</dl>
<p>To generate a CSV file:</p>
<dl> 
 
<dd># goaccess access.log --no-csv-summary -o report.csv</dd>
</dl>
<p>GoAccess also allows real-time monitoring from stdin:</p>
<dl> 
 
<dd># tail -f access.log | goaccess -</dd>
</dl>
<p>To filter while keeping the pipe open for real-time analysis:</p>
<dl> 
 
<dd># tail -f access.log | grep -i --line-buffered 'firefox' | goaccess --log-format=COMBINED -</dd>
</dl>
<p>Parse from the beginning of the file while maintaining the pipe:</p>
<dl> 
 
<dd># tail -f -n +0 access.log | grep -i --line-buffered 'firefox' | goaccess --log-format=COMBINED -o report.html --real-time-html -</dd>
</dl>
<p>Convert log date timezone to Europe/Berlin:</p>
<dl> 
 
<dd># goaccess access.log --log-format='%h %^[%x] &quot;%r&quot; %s %b &quot;%R&quot; &quot;%u&quot;' --datetime-format='%d/%b/%Y:%H:%M:%S %z' --tz=Europe/Berlin --date-spec=min  </dd>
</dl> <h3>MULTIPLE LOG FILES</h3>
<p>Parse multiple logs by passing them to the command line:</p>
<dl> 
 
<dd># goaccess access.log access.log.1</dd>
</dl>
<p>Parse from a pipe while also reading regular files (append <b>-</b> for stdin):</p>
<dl> 
 
<dd># cat access.log.2 | goaccess access.log access.log.1 -</dd>
</dl>
<p><i>Note</i> that the single dash is appended to the command line to let GoAccess know that it should read from the pipe.</p>
<p>Process all compressed log files plus the current log:</p>
<dl> 
 
<dd># zcat access.log.*.gz | goaccess access.log -</dd>
</dl>
<p><i>Note:</i> On macOS, use <b>gunzip -c</b> instead of <b>zcat</b>. <i>Note:</i> If GoAccess was built with <b>--with-zlib</b>, it can parse <b>.gz</b> files directly without external decompression:</p>
<dl> 
 
<dd># goaccess access.log access.log.1.gz access.log.2.gz  </dd>
</dl> <h3>REAL-TIME HTML OUTPUT</h3>
<p>Generate a real-time HTML report:</p>
<dl> 
 
<dd># goaccess access.log -o /usr/share/nginx/html/site/report.html --real-time-html</dd>
</dl>
<p>Specify the WebSocket URL explicitly:</p>
<dl> 
 
<dd># goaccess access.log -o report.html --real-time-html --ws-url=goaccess.io</dd>
</dl>
<p>Use a custom port:</p>
<dl> 
 
<dd># goaccess access.log -o report.html --real-time-html --port=9870</dd>
</dl>
<p>Bind WebSocket to a specific address:</p>
<dl> 
 
<dd># goaccess access.log -o report.html --real-time-html --addr=127.0.0.1</dd>
</dl>
<p><i>Note:</i> For TLS/SSL real-time output, use <b>--ssl-cert=&lt;cert.crt&gt;</b> and <b>--ssl-key=&lt;priv.key&gt;</b>. If GoAccess is running behind a reverse proxy, set the WebSocket URL to include the proxy path and port, e.g.:</p>
<dl> 
 
<dd># goaccess access.log -o report.html --real-time-html --ws-url=goaccess.io:8080/ws  </dd>
</dl> <h3>WORKING WITH DATES</h3>
<p>All requests from a specific date to end of file:</p>
<dl> 
 
<dd># sed -n '/05Dec2010/,$ p' access.log | goaccess -a -</dd>
</dl>
<p>Using a relative date (one week ago):</p>
<dl> 
 
<dd># sed -n '/'$(date '+%d%b%Y' -d '1 week ago')'/,$ p' access.log | goaccess -a -</dd>
</dl>
<p>Parse a specific date range:</p>
<dl> 
 
<dd># sed -n '/5Nov2010/,/5Dec2010/ p' access.log | goaccess -a -</dd>
</dl>
<p>Keep only the last 5 days of data:</p>
<dl> 
 
<dd># goaccess access.log --keep-last=5  </dd>
</dl> <h3>VIRTUAL HOSTS</h3>
<p>Use <b>--concat-vhost-req</b> to prepend the virtual host or server block (%v) to the request field.</p>
<p>Append virtual host manually:</p>
<dl> 
 
<dd># awk '$8=$1$8' access.log | goaccess -a -</dd>
</dl>
<p>Exclude a list of virtual hosts:</p>
<dl> 
 
<dd># grep -v &quot;`cat exclude_vhost_list_file`&quot; vhost_access.log | goaccess -  </dd>
</dl> <h3>FILES, STATUS CODES &amp; BOTS</h3>
<p>Parse only specific page types (html, htm, php):</p>
<dl> 
 
<dd># awk '$7~/.html|.htm|.php/' access.log | goaccess -</dd>
</dl>
<p>Parse page views without extensions:</p>
<dl> 
 
<dd># awk '$7!~/..*$/' access.log | goaccess -</dd>
</dl>
<p>Filter by a single status code (e.g., 500):</p>
<dl> 
 
<dd># awk '$9~/500/' access.log | goaccess -</dd>
</dl>
<p>Filter by multiple status codes (3xx or 5xx):</p>
<dl> 
 
<dd># tail -f -n +0 access.log | awk '$9~/3[0-9]{2}|5[0-9]{2}/' | goaccess -o out.html -</dd>
</dl>
<p>Estimate bot traffic:</p>
<dl> 
 
<dd># tail -F -n +0 access.log | grep -i --line-buffered 'bot' | goaccess -  </dd>
</dl> <h3>SERVER</h3>
<p>Run GoAccess at lower CPU priority:</p>
<dl> 
 
<dd># nice -n 19 goaccess -f access.log -a</dd>
</dl>
<p>Pipe logs from a remote server:</p>
<dl> 
 
<dd># ssh -n root@server 'tail -f /var/log/apache2/access.log' | goaccess -</dd>
</dl>
<p><i>Note:</i> SSH requires <b>-n</b> so GoAccess can read from stdin. Use SSH keys for authentication.</p>
 <h3>INCREMENTAL LOG PROCESSING</h3>
<p>GoAccess can process logs incrementally by persisting data to disk, then restoring it and appending new data. GoAccess tracks inodes, the last line parsed, and the last timestamp per file.</p>
<p><i>Note:</i> If the inode doesn't match, all lines are parsed. If it matches, remaining lines are read and the count/timestamp updated. Log lines with a timestamp ≤ the stored timestamp are skipped. Piped data works off the timestamp of the last line read.</p>
<p><i>Warning:</i> Piped data may produce duplicate entries since multiple consecutive lines can share the same timestamp. Best practice is to parse directly with GoAccess rather than piping for incremental processing.</p>
<p>Persist last month's log:</p>
<dl> 
 
<dd># goaccess access.log.1 --persist</dd>
</dl>
<p>Append this month's log and preserve:</p>
<dl> 
 
<dd># goaccess access.log --restore --persist</dd>
</dl>
<p>Read persisted data only:</p>
<dl> 
 
<dd># goaccess --restore  </dd>
</dl>
<p>NOTES</p>
<p>GoAccess keeps track of inodes of all the files processed (assuming files will stay on the same partition), in addition, it extracts a snippet of data from the log along with the last line parsed of each file and the timestamp of the last line parsed. e.g., inode:29627417|line:20012|ts:20171231235059</p>
<p>First it compares if the snippet matches the log being parsed, if it does, it assumes the log hasn't changed dramatically, e.g., hasn't been truncated. If the inode does not match the current file, it parses all lines. If the current file matches the inode, it then reads the remaining lines and updates the count of lines parsed and the timestamp. As an extra precaution, it won't parse log lines with a timestamp ≤ than the one stored.</p>
<p>Piped data works based off the timestamp of the last line read. For instance, it will parse and discard all incoming entries until it finds a timestamp &gt;= than the one stored.</p>

<p>For instance:</p>
<dl> 
 
<dd>// last month access log <br/> # goaccess access.log.1 --persist</dd>
</dl>
<p>then, load it with</p>
<dl> 
 
<dd>// append this month access log, and preserve new data <br/> # goaccess access.log --restore --persist</dd>
</dl>
<p>To read persisted data only (without parsing new data)</p>
<dl> 
 
<dd># goaccess --restore</dd>
</dl> <h2>NOTES</h2>
<p>Each active panel has a total of 366 items or 50 in the real-time HTML report. The number of items is customizable using <i>max-items</i> Note that HTML, CSV and JSON output allow a maximum number greater than the default value of 366 items per panel.</p>
<p>A hit is a request (line in the access log), e.g., 10 requests = 10 hits. HTTP requests with the same IP, date, and user agent are considered a unique visit.</p>
<p>If you want to enable dual-stack support, please use <i>--addr=::</i> instead of the default <i>--addr=0.0.0.0.</i></p>
<p>The generated report will attempt to reconnect to the WebSocket server after 1 second with exponential backoff. It will attempt to connect 20 times.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please send me an email to <i>goaccess@prosoftcorp.com</i> or use the issue tracker in https://github.com/allinurl/goaccess/issues</p> <h2>AUTHOR</h2>
<p>Gerardo Orellana &lt;hello@goaccess.io&gt; For more details about it, or new releases, please visit https://goaccess.io</p>
