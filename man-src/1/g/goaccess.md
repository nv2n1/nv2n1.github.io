---

title: "goaccess(1)"
name: "goaccess"
section: "1"
letter: "g"
url: "/docs/linux/man/1-goaccess/"
description: "goaccess – fast web log analyzer and interactive viewer."
---

<p> goaccess &#8211; fast web log analyzer and interactive viewer.</p>
<h2>SYNOPSIS</h2>
<p> <code>goaccess [-f input-file][-c][-r][-d][-m][-q][-o][-h][&#8230;]</code></p>
<h2>DESCRIPTION</h2>
<p> <code>goaccess</code> GoAccess is an open source real-time web log analyzer and interactive viewer that runs in a <i>terminal</i> in *nix systems or through your <i>browser.</i> </p>
<p> It provides fast and valuable HTTP statistics for system administrators that require a visual server report on the fly. </p>
<p> GoAccess parses the specified web log file and outputs the data to the X terminal. Features include: </p>
<dl>
<dt>General Statistics:</dt>
<dd> This panel gives a summary of several metrics, some of them are: number of valid and invalid requests, time taken to analyze the data set, unique visitors, requested files, static files (CSS, ICO, JPG, etc) HTTP referrers, 404s, size of the parsed log file and bandwidth consumption.</dd>
<dt>Unique visitors</dt>
<dd> This panel shows metrics such as hits, unique visitors and cumulative bandwidth per date. HTTP requests containing the same IP, the same date, and the same user agent are considered a unique visitor. By default, it includes web crawlers/spiders.</dd>
<dd> Optionally, date specificity can be set to the hour level using <i>&#8211;date-spec=hr</i> which will display dates such as 05/Jun/2016:16. This is great if you want to track your daily traffic at the hour level.</dd>
<dt>Requested files</dt>
<dd> This panel displays the most highly requested files on your web server. It shows hits, unique visitors, and percentage, along with the cumulative bandwidth, protocol, and the request method used.</dd>
<dt>Requested static files</dt>
<dd> Lists the most frequently static files such as: JPG, CSS, SWF, JS, GIF, and PNG file types, along with the same metrics as the last panel. Additional static files can be added to the configuration file.</dd>
<dt>404 or Not Found</dt>
<dd> Displays the same metrics as the previous request panels, however, its data contains all pages that were not found on the server, or commonly known as 404 status code.</dd>
<dt>Hosts</dt>
<dd> This panel has detailed information on the hosts themselves. This is great for spotting aggressive crawlers and identifying who&#8217;s eating your bandwidth. </dd>
<p> Expanding the panel can display more information such as host&#8217;s reverse DNS lookup result, country of origin and city. If the <i>-a</i> argument is enabled, a list of user agents can be displayed by selecting the desired IP address, and then pressing ENTER.</p>
<dt>Operating Systems</dt>
<dd> This panel will report which operating system the host used when it hit the server. It attempts to provide the most specific version of each operating system.</dd>
<dt>Browsers</dt>
<dd> This panel will report which browser the host used when it hit the server. It attempts to provide the most specific version of each browser.</dd>
<dt>Visit Times</dt>
<dd> This panel will display an hourly report. This option displays 24 data points, one for each hour of the day.</dd>
<dd> Optionally, hour specificity can be set to the tenth of a minute level using <i>&#8211;hour-spec=min</i> which will display hours as 16:4 This is great if you want to spot peaks of traffic on your server.</dd>
<dt>Virtual Hosts</dt>
<dd> This panel will display all the different virtual hosts parsed from the access log. This panel is displayed if <i>%v</i> is used within the log-format string.</dd>
<dt>Referrers URLs</dt>
<dd> If the host in question accessed the site via another resource, or was linked/diverted to you from another host, the URL they were referred from will be provided in this panel. See `&#8211;ignore-panel` in your configuration file to enable it. <i>disabled</i> by default.</dd>
<dt>Referring Sites</dt>
<dd> This panel will display only the host part but not the whole URL. The URL where the request came from.</dd>
<dt>Keyphrases</dt>
<dd> It reports keyphrases used on Google search, Google cache, and Google translate that have lead to your web server. At present, it only supports Google search queries via HTTP. See `&#8211;ignore-panel` in your configuration file to enable it. <i>disabled</i> by default.</dd>
<dt>Geo Location</dt>
<dd> Determines where an IP address is geographically located. Statistics are broken down by continent and country. It needs to be compiled with GeoLocation support.</dd>
<dt>HTTP Status Codes</dt>
<dd> The values of the numeric status code to HTTP requests. </dd>
</dl>
<p> <i>NOTE:</i> Optionally and if configured, all panels can display the average time taken to serve the request. </p>
<h2>STORAGE</h2>
<p> There are three storage options that can be used with GoAccess. Choosing one will depend on your environment and needs.</p>
<dl>
<dt>Default Hash Tables</dt>
<dd> In-memory storage provides better performance at the cost of limiting the dataset size to the amount of available physical memory. By default GoAccess uses in-memory hash tables. If your dataset can fit in memory, then this will perform fine. It has very good memory usage and pretty good performance.</dd>
<dt>Tokyo Cabinet On-Disk B+ Tree</dt>
<dd> Use this storage method for large datasets where it is not possible to fit everything in memory. The B+ tree database is slower than any of the hash databases since data has to be committed to disk. However, using an SSD greatly increases the performance. You may also use this storage method if you need data persistence to quickly load statistics at a later date.</dd>
<dt>Tokyo Cabinet In-memory Hash Database</dt>
<dd> An alternative to the default hash tables. It uses generic typing and thus it&#8217;s performance in terms of memory and speed is average.</dd></dl>
<h2>CONFIGURATION</h2>
<p> Multiple options can be used to configure GoAccess. For a complete up-to-date list of configure options, run <i>./configure &#8211;help</i></p>
<dl>
<dt><code>--enable-debug</dt>
<dd> Compile with debugging symbols and turn off compiler optimizations.</dd>
<dt>--enable-utf8</dt>
<dd> Compile with wide character support. Ncursesw is required.</dd>
<dt>--enable-geoip</dt>
<dd> Compile with GeoLocation support. MaxMind&#8217;s GeoIP is required.</dd>
<dt>--enable-tcb=&lt;memhash|btree&gt;</dt>
<dd> Compile with Tokyo Cabinet storage support. </code><i>memhash</i> will utilize Tokyo Cabinet&#8217;s on-memory hash database. <i>btree</i> will utilize Tokyo Cabinet&#8217;s on-disk B+ Tree database.</dd>
<dt><code>--disable-zlib</dt>
<dd> Disable zlib compression on B+ Tree database.</dd>
<dt>--disable-bzip</dt>
<dd> Disable bzip2 compression on B+ Tree database.</dd>
<dt>--with-getline</dt>
<dd> Use GNU getline() to parse full line requests instead of a fixed size buffer of 4096.</dd></dl>
<p> </code></p>
<h2>OPTIONS</h2>
<p> The following options can be supplied to the command or specified in the configuration file. If specified in the configuration file, long options need to be used without prepending &#8211;.</p>
<dl>
<dt><code>--time-format=&lt;timeformat&gt;</dt>
<dd> The time-format variable followed by a space, specifies the log format time containing either a name of a predefined format (see options below) or any combination of regular characters and special format specifiers.</dd>
<dd> They all begin with a percentage (%) sign. See `man strftime`. </code><i>%T or %H:%M:%S.</i></dd>
<dd> Note that if a timestamp is given in microseconds, <i>%f</i> must be used as time-format</dd>
<dt><code>--date-format=&lt;dateformat&gt;</dt>
<dd> The date-format variable followed by a space, specifies the log format time containing either a name of a predefined format (see options below) or any combination of regular characters and special format specifiers.</dd>
<dd> They all begin with a percentage (%) sign. See `man strftime`. </code><i>%Y-%m-%d.</i></dd>
<dd> Note that if a timestamp is given in microseconds, <i>%f</i> must be used as date-format</dd>
<dt><code>--log-format=&lt;logformat&gt;</dt>
<dd> The log-format variable followed by a space or </code><i>\t</i> for tab-delimited, specifies the log format string. </dd>
<p> Note that if there are spaces within the format, the string needs to be enclosed in single/double quotes. Inner quotes need to be escaped.</p>
<dd> In addition to specifying the raw log/date/time formats, for simplicity, any of the following predefined log format names can be supplied to the log/date/time-format variables. GoAccess can also handle one predefined name in one variable and another predefined name in another variable.</dd>
<dd>
&nbsp;&nbsp;COMBINED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Combined Log Format,<br/>
&nbsp;&nbsp;VCOMBINED&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Combined Log Format with Virtual Host,<br/>
&nbsp;&nbsp;COMMON&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Common Log Format,<br/>
&nbsp;&nbsp;VCOMMON&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Common Log Format with Virtual Host,<br/>
&nbsp;&nbsp;W3C&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; W3C Extended Log File Format,<br/>
&nbsp;&nbsp;SQUID&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Native Squid Log Format,<br/>
&nbsp;&nbsp;CLOUDFRONT&nbsp;&nbsp;&nbsp;&#8211; Amazon CloudFront Web Distribution,<br/>
&nbsp;&nbsp;CLOUDSTORAGE &#8211; Google Cloud Storage,<br/>
&nbsp;&nbsp;AWSELB&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Amazon Elastic Load Balancing,</dd>
<dt><code>-a --agent-list</dt>
<dd> Enable a list of user-agents by host. For faster parsing, do not enable this flag.</dd>
<dt>-c --config-dialog</dt>
<dd> Prompt log/date configuration window on program start.</dd>
<dt>-p --config-file=&lt;configfile&gt;</dt>
<dd> Specify a custom configuration file to use. If set, it will take priority over the global configuration file (if any).</dd>
<dt>--debug-file=&lt;debugfile&gt;</dt>
<dd> Send all debug messages to the specified file.</dd>
<dt>-e --exclude-ip=&lt;IP|IP-range&gt;</dt>
<dd> Exclude an IPv4 or IPv6 from being counted. Ranges can be included as well using a dash in between the IPs (start-end).</dd>
<dd> </code><i>Examples:</i><br/>
&nbsp;&nbsp;exclude-ip 127.0.0.1<br/>
&nbsp;&nbsp;exclude-ip 192.168.0.1-192.168.0.100<br/>
&nbsp;&nbsp;exclude-ip ::1<br/>
&nbsp;&nbsp;exclude-ip 0:0:0:0:0:ffff:808:804-0:0:0:0:0:ffff:808:808</dd>
<dt><code>-g --std-geoip</dt>
<dd> Standard GeoIP database for less memory usage.</dd>
<dt>-h --help</dt>
<dd> The help.</dd>
<dt>-i --hl-header</dt>
<dd> Color highlight active panel.</dd>
<dt>-M --http-method=&lt;yes|no&gt;</dt>
<dd> Set/unset HTTP request method. This will create a request key containing the request method + the actual request.</dd>
<dt>-H --http-protocol=&lt;yes|no&gt;</dt>
<dd> Set/unset HTTP request protocol. This will create a request key containing the request protocol + the actual request.</dd>
<dt>-f --log-file=&lt;logfile&gt;</dt>
<dd> Specify the path to the input log file. If set in the config file, it will take priority over -f from the command line.</dd>
<dt>-q --no-query-string</dt>
<dd> Ignore request&#8217;s query string. i.e., <a rel="nofollow" href="http://www.google.com">www.google.com</a>/page.htm?query =&gt; <a rel="nofollow" href="http://www.google.com">www.google.com</a>/page.htm.</dd>
<dd> </code><i>Note:</i> Removing the query string can greatly decrease memory consumption, especially on timestamped requests.</dd>
<dt><code>-r --no-term-resolver</dt>
<dd> Disable IP resolver on terminal output.</dd>
<dt>-o --output=&lt;path/file.[json|csv|html]&gt;</dt>
<dd> Write output to stdout given one of the following files and the corresponding extension for the output format:</dd>
<dd>
&nbsp;&nbsp;/path/file.csv&nbsp;&nbsp;-- Comma-separated values&nbsp;(CSV)<br/>
&nbsp;&nbsp;/path/file.json -- JSON&nbsp;(JavaScript Object Notation)<br/>
&nbsp;&nbsp;/path/file.html -- HTML</dd>
<dt>-s --storage</dt>
<dd> Display current storage method. i.e., B+ Tree, Hash.</dd>
<dt>-V --version</dt>
<dd> Display version information and exit.</dd>
<dt>-m --with-mouse</dt>
<dd> Enable mouse support on main dashboard.</dd>
<dt>-d --with-output-resolver</dt>
<dd> Enable IP resolver on HTML|JSON output.</dd>
<dt>--444-as-404</dt>
<dd> Treat non-standard status code 444 as 404.</dd>
<dt>--4xx-to-unique-count</dt>
<dd> Add 4xx client errors to the unique visitors count.</dd>
<dt>--addr</dt>
<dd> Specify IP address to bind the server to. Otherwise it binds to 0.0.0.0.</dd>
<dd> Usually there is no need to specify the address, unless you intentionally would like to bind the server to a different address within your server.</dd>
<dt>--all-static-files</dt>
<dd> Include static files that contain a query string.</dd>
<dt>&#8212;color=&lt;fg:bg[attrs, PANEL]&gt;</dt>
<dd> Specify custom colors for the terminal output. </dd>
<p> </code><i>Color Syntax</i><br/>
&nbsp;&nbsp;DEFINITION space/tab colorFG#:colorBG#&nbsp;[attributes,PANEL] </p>
<p>&nbsp;FG#&nbsp;=&nbsp;foreground color&nbsp;[-1&#8230;255]&nbsp;(-1&nbsp;=&nbsp;default term color)<br/>
&nbsp;BG#&nbsp;=&nbsp;background color&nbsp;[-1&#8230;255]&nbsp;(-1&nbsp;=&nbsp;default term color) </p>
<p> Optionally, it is possible to apply color attributes (multiple attributes are comma separated), such as: <i>bold,</i> <i>underline,</i> <i>normal,</i> <i>reverse,</i> <i>blink</i> </p>
<p> If desired, it is possible to apply custom colors per panel, that is, a metric in the REQUESTS panel can be of color A, while the same metric in the BROWSERS panel can be of color B. </p>
<p> <i>Available color definitions:</i><br/>
&nbsp;&nbsp;COLOR_MTRC_HITS<br/>
&nbsp;&nbsp;COLOR_MTRC_VISITORS<br/>
&nbsp;&nbsp;COLOR_MTRC_DATA<br/>
&nbsp;&nbsp;COLOR_MTRC_BW<br/>
&nbsp;&nbsp;COLOR_MTRC_AVGTS<br/>
&nbsp;&nbsp;COLOR_MTRC_CUMTS<br/>
&nbsp;&nbsp;COLOR_MTRC_MAXTS<br/>
&nbsp;&nbsp;COLOR_MTRC_PROT<br/>
&nbsp;&nbsp;COLOR_MTRC_MTHD<br/>
&nbsp;&nbsp;COLOR_MTRC_PERC<br/>
&nbsp;&nbsp;COLOR_MTRC_PERC_MAX<br/>
&nbsp;&nbsp;COLOR_PANEL_COLS<br/>
&nbsp;&nbsp;COLOR_BARS<br/>
&nbsp;&nbsp;COLOR_ERROR<br/>
&nbsp;&nbsp;COLOR_SELECTED<br/>
&nbsp;&nbsp;COLOR_PANEL_ACTIVE<br/>
&nbsp;&nbsp;COLOR_PANEL_HEADER<br/>
&nbsp;&nbsp;COLOR_PANEL_DESC<br/>
&nbsp;&nbsp;COLOR_OVERALL_LBLS<br/>
&nbsp;&nbsp;COLOR_OVERALL_VALS<br/>
&nbsp;&nbsp;COLOR_OVERALL_PATH<br/>
&nbsp;&nbsp;COLOR_ACTIVE_LABEL<br/>
&nbsp;&nbsp;COLOR_BG<br/>
&nbsp;&nbsp;COLOR_DEFAULT<br/>
&nbsp;&nbsp;COLOR_PROGRESS </p>
<p> See configuration file for a sample color scheme.</p>
<dt><code>--color-scheme=&lt;1|2|3&gt;</dt>
<dd> Choose among color schemes. </code><i>1</i> for the default grey scheme. <i>2</i> for the green scheme.</dd>
<dt><code>--date-spec=&lt;date|hr&gt;</dt>
<dd> Set the date specificity to either date (default) or hr to display hours appended to the date.</dd>
<dd> This is used in the visitors panel. It&#8217;s useful for tracking visitors at the hour level. For instance, an hour specificity would yield to display traffic as 18/Dec/2010:19</dd>
<dt>--dcf</dt>
<dd> Display the path of the default config file when `-p` is not used.</dd>
<dt>--double-decode</dt>
<dd> Decode double-encoded values. This includes, user-agent, request, and referer.</dd>
<dt>--enable-panel=&lt;PANEL&gt;</dt>
<dd> Enable parsing and displaying the given panel.</dd>
<dd> </code><i>Available panels:</i><br/>
&nbsp;&nbsp;VISITORS<br/>
&nbsp;&nbsp;REQUESTS<br/>
&nbsp;&nbsp;REQUESTS_STATIC<br/>
&nbsp;&nbsp;NOT_FOUND<br/>
&nbsp;&nbsp;HOSTS<br/>
&nbsp;&nbsp;OS<br/>
&nbsp;&nbsp;BROWSERS<br/>
&nbsp;&nbsp;VISIT_TIMES<br/>
&nbsp;&nbsp;VIRTUAL_HOSTS<br/>
&nbsp;&nbsp;REFERRERS<br/>
&nbsp;&nbsp;REFERRING_SITES<br/>
&nbsp;&nbsp;KEYPHRASES<br/>
&nbsp;&nbsp;GEO_LOCATION<br/>
&nbsp;&nbsp;STATUS_CODES</dd>
<dt><code>--hour-spec=&lt;hr|min&gt;</dt>
<dd> Set the time specificity to either hour (default) or min to display the tenth of a minute appended to the hour.</dd>
<dd> This is used in the time distribution panel. It&#8217;s useful for tracking peaks of traffic on your server at specific times.</dd>
<dt>--html-custom-css=&lt;path.css&gt;</dt>
<dd> Specifies a custom CSS file path to load in the HTML report.</dd>
<dt>--html-custom-js=&lt;path.js&gt;</dt>
<dd> Specifies a custom JS file path to load in the HTML report.</dd>
<dt>--html-report-title=&lt;title&gt;</dt>
<dd> Set HTML report page title and header.</dd>
<dt>--ignore-crawlers</dt>
<dd> Ignore crawlers from being counted.</dd>
<dt>--ignore-panel=&lt;PANEL&gt;</dt>
<dd> Ignore parsing and displaying the given panel.</dd>
<dd> </code><i>Available panels:</i><br/>
&nbsp;&nbsp;VISITORS<br/>
&nbsp;&nbsp;REQUESTS<br/>
&nbsp;&nbsp;REQUESTS_STATIC<br/>
&nbsp;&nbsp;NOT_FOUND<br/>
&nbsp;&nbsp;HOSTS<br/>
&nbsp;&nbsp;OS<br/>
&nbsp;&nbsp;BROWSERS<br/>
&nbsp;&nbsp;VISIT_TIMES<br/>
&nbsp;&nbsp;VIRTUAL_HOSTS<br/>
&nbsp;&nbsp;REFERRERS<br/>
&nbsp;&nbsp;REFERRING_SITES<br/>
&nbsp;&nbsp;KEYPHRASES<br/>
&nbsp;&nbsp;GEO_LOCATION<br/>
&nbsp;&nbsp;STATUS_CODES</dd>
<dt><code>--ignore-referer=&lt;referer&gt;</dt>
<dd> Ignore referers from being counted. Wildcards allowed. e.g., </code><i>*.domain.com</i> <i>ww?.domain.*</i></dd>
<dt><code>--ignore-status=&lt;CODE&gt;</dt>
<dd> Ignore parsing and displaying one or multiple status code(s). For multiple status codes, use this option multiple times.</dd>
<dt>--invalid-requests=&lt;filename&gt;</dt>
<dd> Log invalid requests to the specified file.</dd>
<dt>--json-pretty-print</dt>
<dd> Format JSON output using tabs and newlines.</dd>
<dd> </code><i>Note:</i> This is not recommended when outputting a real-time HTML report since the WebSocket payload will much much larger.</dd>
<dt><code>--max-items=&lt;number&gt;</dt>
<dd> The maximum number of items to display per panel. The maximum can be a number between 1 and n.</dd>
<dd> </code><i>Note:</i> Only the CSV and JSON output allow a maximum number greater than the default value of 366 (or 50 in the real-time HTML output) items per panel.</dd>
<dt><code>--no-color</dt>
<dd> Turn off colored output. This is the default output on terminals that do not support colors.</dd>
<dt>--no-column-names</dt>
<dd> Don&#8217;t write column names in the terminal output. By default, it displays column names for each available metric in every panel.</dd>
<dt>--no-csv-summary</dt>
<dd> Disable summary metrics on the CSV output.</dd>
<dt>--no-global-config</dt>
<dd> Do not load the global configuration file. This directory should normally be /usr/local/etc, unless specified with </code><i>&#8211;sysconfdir=/dir.</i></dd>
<dt><code>--no-progress</dt>
<dd> Disable progress metrics [total requests/requests per second].</dd>
<dt>--no-tab-scroll</dt>
<dd> Disable scrolling through panels when TAB is pressed or when a panel is selected using a numeric key.</dd>
<dt>--origin=&lt;url&gt;</dt>
<dd> Ensure clients send the specified origin header upon the WebSocket handshake.</dd>
<dt>--port=&lt;port&gt;</dt>
<dd> Specify the port to use. By default GoAccess listens on port 7890 for the WebSocket server.</dd>
<dt>--real-os</dt>
<dd> Display real OS names. e.g, Windows XP, Snow Leopard.</dd>
<dt>--real-time-html</dt>
<dd> Enable real-time HTML output.</dd>
<dd> GoAccess uses its own WebSocket server to push the data from the server to the client. See <a rel="nofollow" href="http://gwsocket.io">http://gwsocket.io</a> for more details how the WebSocket server works.</dd>
<dt>--sort-panel=&lt;PANEL,FIELD,ORDER&gt;</dt>
<dd> Sort panel on initial load. Sort options are separated by comma. Options are in the form: PANEL,METRIC,ORDER</dd>
<dd> </code><i>Available metrics:</i><br/>
&nbsp;&nbsp;BY_HITS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by hits<br/>
&nbsp;&nbsp;BY_VISITORS &#8211; Sort by unique visitors<br/>
&nbsp;&nbsp;BY_DATA&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by data<br/>
&nbsp;&nbsp;BY_BW&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by bandwidth<br/>
&nbsp;&nbsp;BY_AVGTS&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by average time served<br/>
&nbsp;&nbsp;BY_CUMTS&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by cumulative time served<br/>
&nbsp;&nbsp;BY_MAXTS&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by maximum time served<br/>
&nbsp;&nbsp;BY_PROT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by http protocol<br/>
&nbsp;&nbsp;BY_MTHD&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; Sort by http method</dd>
<dd> <i>Available orders:</i><br/>
&nbsp;&nbsp;ASC<br/>
&nbsp;&nbsp;DESC</dd>
<dt><code>--ws-url=&lt;url[:port]&gt;</dt>
<dd> URL to which the WebSocket server responds. This is the URL supplied to the WebSocket constructor on the client side.</dd>
<dd> If GoAccess is running behind a proxy, you could set the client side to connect to a different port by specifying the host followed by a colon and the port. e.g., </code><i>goaccess.io:9999</i></dd>
<dd> By default, it will attempt to connect to localhost. If GoAccess is running on a remote server, the host of the remote server should be specified here. Also, make sure it is a valid host and NOT an http address.</dd>
<dt><code>--static-file=&lt;extension&gt;</dt>
<dd> Add static file extension. e.g.: </code><i>.mp3</i> Extensions are case sensitive.</dd>
<dt><code>--geoip-database=&lt;geofile&gt;</dt>
<dd> Specify path to GeoIP database file. i.e., GeoLiteCity.dat. File needs to be downloaded from maxmind.com. IPv4 and IPv6 files are supported as well. </code><i>Note:</i> `&#8211;geoip-city-data` is an alias of `&#8211;geoip-database`.</dd>
<dt><code>--keep-db-files</dt>
<dd> Persist parsed data into disk. If database files exist, files will be overwritten. This should be set to the first dataset. Setting it to false will delete all database files when exiting the program. See examples below. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--load-from-disk</dt>
<dd> Load previously stored data from disk. If reading persisted data only, the database files need to exist. See </code><i>keep-db-files</i> and examples below. </dd>
<p> Only if configured with &#8211;enable-tcb=btree</p>
<dt><code>--db-path=&lt;dir&gt;</dt>
<dd> Path where the on-disk database files are stored. The default value is the </code><i>/tmp</i> directory. </dd>
<p> Only if configured with &#8211;enable-tcb=btree</p>
<dt><code>--xmmap=&lt;num&gt;</dt>
<dd> Set the size in bytes of the extra mapped memory. The default value is 0. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--cache-lcnum=&lt;num&gt;</dt>
<dd> Specifies the maximum number of leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 1024. Setting a larger value will increase speed performance, however, memory consumption will increase. Lower value will decrease memory consumption. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--cache-ncnum=&lt;num&gt;</dt>
<dd> Specifies the maximum number of non-leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 512. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--tune-lmemb=&lt;num&gt;</dt>
<dd> Specifies the number of members in each leaf page. If it is not more than 0, the default value is specified. The default value is 128. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--tune-nmemb=&lt;num&gt;</dt>
<dd> Specifies the number of members in each non-leaf page. If it is not more than 0, the default value is specified. The default value is 256. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--tune-bnum=&lt;num&gt;</dt>
<dd> Specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is 32749. Suggested size of the bucket array is about from 1 to 4 times of the number of all pages to be stored. </dd>
<p> Only if configured with --enable-tcb=btree</p>
<dt>--compression=&lt;zlib|bz2&gt;</dt>
<dd> Specifies that each page is compressed with ZLIB|BZ2 encoding. </dd>
<p> Only if configured with --enable-tcb=btree </p>
</dl>
<p> </code></p>
<h2>CUSTOM LOG/DATE FORMAT</h2>
<p> GoAccess can parse virtually any web log format. </p>
<p> Predefined options include, Common Log Format (CLF), Combined Log Format (XLF/ELF), including virtual host, Amazon CloudFront (Download Distribution), Google Cloud Storage and W3C format (IIS). </p>
<p> GoAccess allows any custom format string as well. </p>
<p> There are two ways to configure the log format. The easiest is to run GoAccess with <i>-c</i> to prompt a configuration window. Otherwise, it can be configured under ~/.goaccessrc or the %sysconfdir%.</p>
<dl>
<dt>time-format</dt>
<dd> The <i>time-format</i> variable followed by a space, specifies the log format time containing any combination of regular characters and special format specifiers. They all begin with a percentage (%) sign. See `man strftime`. <i>%T or %H:%M:%S.</i></dd>
<dd> <i>Note:</i> If a timestamp is given in microseconds, <i>%f</i> must be used as <i>time-format</i></dd>
<dt>date-format</dt>
<dd> The <i>date-format</i> variable followed by a space, specifies the log format date containing any combination of regular characters and special format specifiers. They all begin with a percentage (%) sign. See `man strftime`. e.g., <i>%Y-%m-%d.</i></dd>
<dd> <i>Note:</i> If a timestamp is given in microseconds, <i>%f</i> must be used as <i>date-format</i></dd>
<dt>log-format</dt>
<dd> The <i>log-format</i> variable followed by a space or <i>\t</i> , specifies the log format string.</dd>
<dt>%x</dt>
<dd> A date and time field matching the <i>time-format</i> and <i>date-format</i> variables. This is used when a timestamp is given instead of the date and time being in two separated variables.</dd>
<dt>%t</dt>
<dd> time field matching the <i>time-format</i> variable.</dd>
<dt>%d</dt>
<dd> date field matching the <i>date-format</i> variable.</dd>
<dt>%v</dt>
<dd> The canonical Server Name of the server serving the request (Virtual Host).</dd>
<dt>%h</dt>
<dd> host (the client IP address, either IPv4 or IPv6)</dd>
<dt>%r</dt>
<dd> The request line from the client. This requires specific delimiters around the request (as single quotes, double quotes, or anything else) to be parsable. If not, we have to use a combination of special format specifiers as %m %U %H.</dd>
<dt>%q</dt>
<dd> The query string.</dd>
<dt>%m</dt>
<dd> The request method.</dd>
<dt>%U</dt>
<dd> The URL path requested. </dd>
<p> <i>Note:</i> If the query string is in %U, there is no need to use <i>%q.</i> However, if the URL path, does not include any query string, you may use <i>%q</i> and the query string will be appended to the request.</p>
<dt>%H</dt>
<dd> The request protocol.</dd>
<dt>%s</dt>
<dd> The status code that the server sends back to the client.</dd>
<dt>%b</dt>
<dd> The size of the object returned to the client.</dd>
<dt>%R</dt>
<dd> The &quot;Referrer&quot; HTTP request header.</dd>
<dt>%u</dt>
<dd> The user-agent HTTP request header.</dd>
<dt>%D</dt>
<dd> The time taken to serve the request, in microseconds as a decimal number.</dd>
<dt>%T</dt>
<dd> The time taken to serve the request, in seconds with milliseconds resolution.</dd>
<dt>%L</dt>
<dd> The time taken to serve the request, in milliseconds as a decimal number.</dd>
<dd> <i>Note:</i> If multiple time served specifiers are used at the same time, the first option specified in the format string will take priority over the other specifiers.</dd>
<dt>%^</dt>
<dd> Ignore this field.</dd>
<dt>%~</dt>
<dd> Move forward through the log string until a non-space (!isspace) char is found.</dd></dl>
<p> GoAccess <i>requires</i> the following fields:</p>
<dl>
<dd> <i>%h</i> a valid IPv4/6</dd>
<dd> <i>%d</i> a valid date</dd>
<dd> <i>%r</i> the request</dd></dl>
<h2>INTERACTIVE MENU</h2>
<dl>
<dt>F1 or h</dt>
<dd> Main help.</dd>
<dt>F5</dt>
<dd> Redraw main window.</dd>
<dt>q</dt>
<dd> Quit the program, current window or collapse active module</dd>
<dt>o or ENTER</dt>
<dd> Expand selected module or open window</dd>
<dt>0-9 and Shift + 0</dt>
<dd> Set selected module to active</dd>
<dt>j</dt>
<dd> Scroll down within expanded module</dd>
<dt>k</dt>
<dd> Scroll up within expanded module</dd>
<dt>c</dt>
<dd> Set or change scheme color.</dd>
<dt>TAB</dt>
<dd> Forward iteration of modules. Starts from current active module.</dd>
<dt>SHIFT + TAB</dt>
<dd> Backward iteration of modules. Starts from current active module.</dd>
<dt>^f</dt>
<dd> Scroll forward one screen within an active module.</dd>
<dt>^b</dt>
<dd> Scroll backward one screen within an active module.</dd>
<dt>s</dt>
<dd> Sort options for active module</dd>
<dt>/</dt>
<dd> Search across all modules (regex allowed)</dd>
<dt>n</dt>
<dd> Find the position of the next occurrence across all modules.</dd>
<dt>g</dt>
<dd> Move to the first item or top of screen.</dd>
<dt>G</dt>
<dd> Move to the last item or bottom of screen.</dd></dl>
<h2>EXAMPLES</h2>
<h3>DIFFERENT OUTPUTS</h3>
<p> To output to a terminal and generate an interactive report:</p>
<dl>
<dd> # goaccess -f access.log</dd></dl>
<p> To generate an HTML report:</p>
<dl>
<dd> # goaccess -f access.log -a -o report.html</dd></dl>
<p> To generate a JSON report:</p>
<dl>
<dd> # goaccess -f access.log -a -d -o report.json</dd></dl>
<p> To generate a CSV file:</p>
<dl>
<dd> # goaccess -f access.log &#8211;no-csv-summary -o report.csv</dd>
<dt>&bull;</dt>
<dd> <i>-a</i> flag indicates that we want to process an agent-list for every host parsed.</dd>
<dt>&bull;</dt>
<dd> <i>-d</i> flag indicates that we want to enable the IP resolver on the HTML|JSON output. (It will take longer time to output since it has to resolve all queries)</dd>
<dt>&bull;</dt>
<dd> <i>-c</i> flag will prompt the date and log format configuration window. Only when curses is initialized.</dd></dl>
<h3>REAL TIME HTML OUTPUT</h3>
<p> GoAccess has the ability the output real-time data in the HTML report. You can even email the HTML file since it is composed of a single file with no external file dependencies, how neat is that! </p>
<p> To output an HTML report and set the WebSocket server to listen on port 7890 and localhost.</p>
<dl>
<dd> # goaccess -f access.log -o report.html &#8211;real-time-html</dd></dl>
<p> If GoAccess is running and parsing logs on a specific host, you can specify the URL to which the client&#8217;s browser will connect to.</p>
<dl>
<dd> # goaccess -f access.log -o report.html &#8211;real-time-html &#8211;ws-url=goaccess.io</dd></dl>
<p> To use a different port other than 7890, you can specify it as:</p>
<dl>
<dd> # goaccess -f access.log -o report.html &#8211;real-time-html &#8211;ws-url=goaccess.io &#8211;port=9870</dd></dl>
<p> And to bind the WebSocket server to a different address other than 0.0.0.0, you can specify it as:</p>
<dl>
<dd> # goaccess -f access.log -o report.html &#8211;real-time-html &#8211;ws-url=goaccess.io &#8211;addr=127.0.0.1</dd></dl>
<h3>MULTIPLE LOG FILES</h3>
<p> Now if we want to add more flexibility to GoAccess, we can do a series of pipes. For instance: </p>
<p> If we would like to process all <i>access.log.*.gz</i> we can do one of the following:</p>
<dl>
<dd> # zcat -f access.log* | goaccess</dd>
<dd> # zcat access.log.*.gz | goaccess</dd></dl>
<p> <i>Note:</i> On Mac OS X, use gunzip -c instead of zcat.</p>
<h3>WORKING WITH DATES</h3>
<p> Another useful pipe would be filtering dates out of the web log </p>
<p> The following will get all HTTP requests starting on 05/Dec/2010 until the end of the file.</p>
<dl>
<dd> # sed -n &#8216;/05/Dec/2010/,$ p&#8217; access.log | goaccess -a</dd></dl>
<p> or using relative dates such as yesterdays or tomorrows day:</p>
<dl>
<dd> # sed -n &#8216;/&#8217;$(date &#8216;+%d/%b/%Y&#8217; -d &#8216;1 week ago&#8217;)&#8217;/,$ p&#8217; access.log | goaccess -a</dd></dl>
<p> If we want to parse only a certain time-frame from DATE a to DATE b, we can do:</p>
<dl>
<dd> # sed -n &#8216;/5/Nov/2010/,/5/Dec/2010/ p&#8217; access.log | goaccess -a</dd></dl>
<h3>VIRTUAL HOSTS</h3>
<p> Assuming your log contains the virtual host field. For instance:</p>
<dl>
<dd> vhost.com:80 10.131.40.139 &#8211; &#8211; [02/Mar/2016:08:14:04 -0600] &quot;GET /shop/bag-p-20 HTTP/1.1&quot; 200 6715 &quot;-&quot; &quot;Apache (internal dummy connection)&quot;</dd></dl>
<p> And you would like to append the virtual host to the request in order to see which virtual host the top urls belong to</p>
<dl>
<dd> awk &#8216;$8=$1$8&#8217; access.log | goaccess -a</dd></dl>
<p> To exclude a list of virtual hosts you can do the following:</p>
<dl>
<dd> # grep -v &quot;`cat exclude_vhost_list_file`&quot; vhost_access.log | goaccess</dd></dl>
<h3>FILES &amp; STATUS CODES</h3>
<p> To parse specific pages, e.g., page views, html, htm, php, etc. within a request:</p>
<dl>
<dd> # awk &#8216;$7~/.html|.htm|.php/&#8217; access.log | goaccess</dd></dl>
<p> Note, <i>$7</i> is the request field for the common and combined log format, (without Virtual Host), if your log includes Virtual Host, then you probably want to use <i>$8</i> instead. It&#8217;s best to check which field you are shooting for, e.g.:</p>
<dl>
<dd> # tail -10 access.log | awk &#8216;{print $8}&#8217;</dd></dl>
<p> Or to parse a specific status code, e.g., 500 (Internal Server Error):</p>
<dl>
<dd> # awk &#8216;$9~/500/&#8217; access.log | goaccess</dd></dl>
<h3>SERVER</h3>
<p> Also, it is worth pointing out that if we want to run GoAccess at lower priority, we can run it as:</p>
<dl>
<dd> # nice -n 19 goaccess -f access.log -a</dd></dl>
<p> and if you don&#8217;t want to install it on your server, you can still run it from your local machine:</p>
<dl>
<dd> # ssh root [at] server &#8216;cat /var/log/apache2/access.log&#8217; | goaccess -a</dd></dl>
<h3>INCREMENTAL LOG PROCESSING</h3>
<p> GoAccess has the ability to process logs incrementally through the on-disk B+Tree database. It works in the following way: </p>
<dl>
<dt>step]</dt>
<dd> A data set must be persisted first with <i>&#8211;keep-db-files,</i> then the same data set can be loaded with <i>&#8211;load-from-disk.</i></dd>
<dt>step]</dt>
<dd> If new data is passed (piped or through a log file), it will append it to the original data set.</dd>
<dt>step]</dt>
<dd> To preserve the data at all times, <i>&#8211;keep-db-files</i> must be used.</dd>
<dt>step]</dt>
<dd> If <i>&#8211;load-from-disk</i> is used without <i>&#8211;keep-db-files,</i> database files will be deleted upon closing the program.</dd></dl>
<p> For instance:</p>
<dl>
<dd> // last month access log<br/>
 goaccess -f access.log.1 &#8211;keep-db-files</dd></dl>
<p> then, load it with</p>
<dl>
<dd> // append this month access log, and preserve new data<br/>
 goaccess -f access.log &#8211;load-from-disk &#8211;keep-db-files</dd></dl>
<p> To read persisted data only (without parsing new data)</p>
<dl>
<dd> goaccess &#8211;load-from-disk &#8211;keep-db-files</dd></dl>
<h2>NOTES</h2>
<p> Each active panel has a total of 366 items or 50 in the real-time HTML report. The number of items is customizable using <i>max-items</i> However, only the CSV and JSON output allow a maximum number greater than the default value of 366 items per panel. </p>
<p> Piping a log to GoAccess will disable the real-time functionality. This is due to the portability issue on determining the actual size of STDIN. However, a future release *might* include this feature. </p>
<p> A hit is a request (line in the access log), e.g., 10 requests = 10 hits. HTTP requests with the same IP, date, and user agent are considered a unique visit.</p>
<h2>BUGS</h2>
<p> If you think you have found a bug, please send me an email to <i>goaccess [at] prosoftcorp.com</i> or use the issue tracker in <a rel="nofollow" href="https://github.com/allinurl/goaccess/issues">https://github.com/allinurl/goaccess/issues</a></p>
<h2>AUTHOR</h2>
<p> Gerardo Orellana &lt;goaccess [at] prosoftcorp.com&gt; For more details about it, or new releases, please visit <a rel="nofollow" href="http://goaccess.io">http://goaccess.io</a> </p>
