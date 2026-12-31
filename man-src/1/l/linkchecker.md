---

title: "linkchecker(1)"
name: "linkchecker"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linkchecker/"
description: "linkchecker – command line client to check HTML documents and websites for broken links"
---

<p>linkchecker – command line client to check HTML documents and websites for broken links</p> <h2>SYNOPSIS</h2>
<pre><code>linkchecker [options] [file-or-url]...</code></pre><h2>DESCRIPTION</h2>
<p>LinkChecker features</p> <ul> <li>recursive and multithreaded checking</li> <li>output in colored or normal text, HTML, SQL, CSV, XML or a sitemap graph in different formats</li> <li>support for HTTP/1.1, HTTPS, FTP, mailto: and local file links</li> <li>restriction of link checking with URL filters</li> <li>proxy support</li> <li>username/password authorization for HTTP and FTP</li> <li>support for robots.txt exclusion protocol</li> <li>support for Cookies</li> <li>support for HTML5</li> <li>Antivirus check</li> <li>a command line and web interface</li>
</ul><h2>EXAMPLES</h2>
<p>The most common use checks the given domain recursively:</p> 
<pre>$ linkchecker http://www.example.com/
</pre>
<p>Beware that this checks the whole site which can have thousands of URLs. Use the <i>-r</i> option to restrict the recursion depth.</p>
<p>Don't check URLs with <b>/secret</b> in its name. All other links are checked as usual:</p> 
<pre>$ linkchecker --ignore-url=/secret mysite.example.com
</pre>
<p>Checking a local HTML file on Unix:</p> 
<pre>$ linkchecker ../bla.html
</pre>
<p>Checking a local HTML file on Windows:</p> 
<pre>C:\&gt; linkchecker c:empest.html
</pre>
<p>You can skip the <b>http://</b> url part if the domain starts with <b>www.</b>:</p> 
<pre>$ linkchecker www.example.com
</pre>
<p>You can skip the <b>ftp://</b> url part if the domain starts with <b>ftp.</b>:</p> 
<pre>$ linkchecker -r0 ftp.example.com
</pre>
<p>Generate a sitemap graph and convert it with the graphviz dot utility:</p> 
<pre>$ linkchecker -odot -v www.example.com | dot -Tps &gt; sitemap.ps
</pre>
<h2>OPTIONS</h2> <h3>General options</h3> <dl> 
<dt><b>-f FILENAME, --config=FILENAME</b></dt> 
<dd>Use FILENAME as configuration file. By default LinkChecker uses $XDG_CONFIG_HOME/linkchecker/linkcheckerrc.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Help me! Print usage information for this program.</dd>
</dl><dl> 
<dt><b>-t NUMBER, --threads=NUMBER</b></dt> 
<dd>Generate no more than the given number of threads. Default number of threads is 10. To disable threading specify a non-positive number.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Print version and exit.</dd>
</dl><dl> 
<dt><b>--list-plugins</b></dt> 
<dd>Print available check plugins and exit.</dd>
</dl><h3>Output options</h3> <h3>URL checking results</h3> <dl> 
<dt><b>-F TYPE[/ENCODING][/FILENAME], --file-output=TYPE[/ENCODING][/FILENAME]</b></dt> 
<dd>Output to a file linkchecker-out.TYPE, $XDG_DATA_HOME/linkchecker/failures for the failures output type, or FILENAME if specified. The ENCODING specifies the output encoding, the default is that of your locale. Valid encodings are listed at <i>https://docs.python.org/library/codecs.html#standard-encodings</i>. The FILENAME and ENCODING parts of the none output type will be ignored, else if the file already exists, it will be overwritten. You can specify this option more than once. Valid file output TYPEs are text, html, sql, csv, gml, dot, xml, sitemap, none or failures. Default is no file output. The various output types are documented below. Note that you can suppress all console output with the option <i>-o</i> <i>none</i>.</dd>
</dl><dl> 
<dt><b>--no-warnings</b></dt> 
<dd>Don't log warnings. Default is to log warnings.</dd>
</dl><dl> 
<dt><b>-o TYPE[/ENCODING], --output=TYPE[/ENCODING]</b></dt> 
<dd>Specify the console output type as text, html, sql, csv, gml, dot, xml, sitemap, none or failures. Default type is text. The various output types are documented below. The ENCODING specifies the output encoding, the default is that of your locale. Valid encodings are listed at <i>https://docs.python.org/library/codecs.html#standard-encodings</i>.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Log all checked URLs, overriding <i>--no-warnings</i>. Default is to log only errors and warnings.</dd>
</dl><h3>Progress updates</h3> <dl> 
<dt><b>--no-status</b></dt> 
<dd>Do not print URL check status messages.</dd>
</dl><h3>Application</h3> <dl> 
<dt><b>-D STRING, --debug=STRING</b></dt> 
<dd>Print debugging output for the given logger. Available debug loggers are cmdline, checking, cache, plugin and all. all is an alias for all available loggers. This option can be given multiple times to debug with more than one logger.</dd>
</dl><h3>Quiet</h3> <dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet operation, an alias for <i>-o</i> <i>none</i> that also hides application information messages. This is only useful with <i>-F</i>, else no results will be output.</dd>
</dl><h3>Checking options</h3> <dl> 
<dt><b>--cookiefile=FILENAME</b></dt> 
<dd>Use initial cookie data read from a file. The cookie data format is explained below.</dd>
</dl><dl> 
<dt><b>--check-extern</b></dt> 
<dd>Check external URLs.</dd>
</dl><dl> 
<dt><b>--ignore-url=REGEX</b></dt> 
<dd>URLs matching the given regular expression will only be syntax checked. This option can be given multiple times. See section <i>REGULAR EXPRESSIONS</i> for more info.</dd>
</dl><dl> 
<dt><b>--no-follow-url=REGEX</b></dt> 
<dd>Check but do not recurse into URLs matching the given regular expression. This option can be given multiple times. See section <i>REGULAR EXPRESSIONS</i> for more info.</dd>
</dl><dl> 
<dt><b>--no-robots</b></dt> 
<dd>Check URLs regardless of any robots.txt files.</dd>
</dl><dl> 
<dt><b>-p, --password</b></dt> 
<dd>Read a password from console and use it for HTTP and FTP authorization. For FTP the default password is anonymous@. For HTTP there is no default password. See also <i>-u</i>.</dd>
</dl><dl> 
<dt><b>-r NUMBER, --recursion-level=NUMBER</b></dt> 
<dd>Check recursively all links up to given depth. A negative depth will enable infinite recursion. Default depth is infinite.</dd>
</dl><dl> 
<dt><b>--timeout=NUMBER</b></dt> 
<dd>Set the timeout for connection attempts in seconds. The default timeout is 60 seconds.</dd>
</dl><dl> 
<dt><b>-u STRING, --user=STRING</b></dt> 
<dd>Try the given username for HTTP and FTP authorization. For FTP the default username is anonymous. For HTTP there is no default username. See also <i>-p</i>.</dd>
</dl><dl> 
<dt><b>--user-agent=STRING</b></dt> 
<dd>Specify the User-Agent string to send to the HTTP server, for example &quot;Mozilla/4.0&quot;. The default is &quot;LinkChecker/X.Y&quot; where X.Y is the current version of LinkChecker.</dd>
</dl><h3>Input options</h3> <dl> 
<dt><b>--stdin</b></dt> 
<dd>Read from stdin a list of white-space separated URLs to check.</dd>
</dl><dl> 
<dt><b>FILE-OR-URL</b></dt> 
<dd>The location to start checking with. A file can be a simple list of URLs, one per line, if the first line is &quot;# LinkChecker URL list&quot;.</dd>
</dl><h2>CONFIGURATION FILES</h2>
<p>Configuration files can specify all options above. They can also specify some options that cannot be set on the command line. See <b></b><i><a href="/docs/linux/man/5-linkcheckerrc/">linkcheckerrc</a>(5)</i><b></b><i> for more info.</i></p> <h2>OUTPUT TYPES</h2>
<p>Note that by default only errors and warnings are logged. You should use the option <i>--verbose</i> to get the complete URL list, especially when outputting a sitemap graph format.</p> <dl> 
<dt><b>text</b></dt> 
<dd>Standard text logger, logging URLs in keyword: argument fashion.</dd> 
<dt><b>html</b></dt> 
<dd>Log URLs in keyword: argument fashion, formatted as HTML. Additionally has links to the referenced pages. Invalid URLs have HTML and CSS syntax check links appended.</dd> 
<dt><b>csv</b></dt> 
<dd>Log check result in CSV format with one URL per line.</dd> 
<dt><b>gml</b></dt> 
<dd>Log parent-child relations between linked URLs as a GML sitemap graph.</dd> 
<dt><b>dot</b></dt> 
<dd>Log parent-child relations between linked URLs as a DOT sitemap graph.</dd> 
<dt><b>gxml</b></dt> 
<dd>Log check result as a GraphXML sitemap graph.</dd> 
<dt><b>xml</b></dt> 
<dd>Log check result as machine-readable XML.</dd> 
<dt><b>sitemap</b></dt> 
<dd>Log check result as an XML sitemap whose protocol is documented at <i>https://www.sitemaps.org/protocol.html</i>.</dd> 
<dt><b>sql</b></dt> 
<dd>Log check result as SQL script with INSERT commands. An example script to create the initial SQL table is included as create.sql.</dd> 
<dt><b>failures</b></dt> 
<dd>Suitable for cron jobs. Logs the check result into a file <b>$XDG_DATA_HOME/linkchecker/failures</b> which only contains entries with invalid URLs and the number of times they have failed.</dd> 
<dt><b>none</b></dt> 
<dd>Logs nothing. Suitable for debugging or checking the exit code.</dd>
</dl><h2>REGULAR EXPRESSIONS</h2>
<p>LinkChecker accepts Python regular expressions. See <i>https://docs.python.org/howto/regex.html</i> for an introduction. An addition is that a leading exclamation mark negates the regular expression.</p> <h2>COOKIE FILES</h2>
<p>A cookie file contains standard HTTP header (RFC 2616) data with the following possible names:</p> <dl> 
<dt><b>Host</b> (required)</dt> 
<dd>Sets the domain the cookies are valid for.</dd> 
<dt><b>Path</b> (optional)</dt> 
<dd>Gives the path the cookies are value for; default path is <b>/</b>.</dd> 
<dt><b>Set-cookie</b> (required)</dt> 
<dd>Set cookie name/value. Can be given more than once.</dd>
</dl><p>Multiple entries are separated by a blank line. The example below will send two cookies to all URLs starting with <b>http://example.com/hello/</b> and one to all URLs starting with <b>https://example.org/</b>:</p> 
<pre>Host: example.com
Path: /hello
Set-cookie: ID=&quot;smee&quot;
Set-cookie: spam=&quot;egg&quot;
</pre>

<pre>Host: example.org
Set-cookie: baggage=&quot;elitist&quot;; comment=&quot;hologram&quot;
</pre>
<h2>PROXY SUPPORT</h2>
<p>To use a proxy on Unix or Windows set the <i>http_proxy</i> or <i>https_proxy</i> environment variables to the proxy URL. The URL should be of the form <b>http://</b>[<i>user</i><b>:</b><i>pass</i><b>@</b>]<i>host</i>[<b>:</b><i>port</i>]. LinkChecker also detects manual proxy settings of Internet Explorer under Windows systems. On a Mac use the Internet Config to select a proxy. You can also set a comma-separated domain list in the <i>no_proxy</i> environment variable to ignore any proxy settings for these domains. The <i>curl_ca_bundle</i> environment variable can be used to identify an alternative certificate bundle to be used with an HTTPS proxy.</p>
<p>Setting a HTTP proxy on Unix for example looks like this:</p> 
<pre>$ export http_proxy=&quot;http://proxy.example.com:8080&quot;
</pre>
<p>Proxy authentication is also supported:</p> 
<pre>$ export http_proxy=&quot;http://user1:mypass@proxy.example.org:8081&quot;
</pre>
<p>Setting a proxy on the Windows command prompt:</p> 
<pre>C:\&gt; set http_proxy=http://proxy.example.com:8080
</pre>
<h2>PERFORMED CHECKS</h2>
<p>All URLs have to pass a preliminary syntax test. Minor quoting mistakes will issue a warning, all other invalid syntax issues are errors. After the syntax check passes, the URL is queued for connection checking. All connection check types are described below.</p> <dl> 
<dt>HTTP links (<b>http:</b>, <b>https:</b>)</dt> 
<dd>After connecting to the given HTTP server the given path or query is requested. All redirections are followed, and if user/password is given it will be used as authorization when necessary. All final HTTP status codes other than 2xx are errors. <p>HTML page contents are checked for recursion.</p> </dd> 
<dt>Local files (<b>file:</b>)</dt> 
<dd>A regular, readable file that can be opened is valid. A readable directory is also valid. All other files, for example device files, unreadable or non-existing files are errors. <p>HTML or other parseable file contents are checked for recursion.</p> </dd> 
<dt>Mail links (<b>mailto:</b>)</dt> 
<dd>A mailto: link eventually resolves to a list of email addresses. If one address fails, the whole list will fail. For each mail address we check the following things:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Check the address syntax, both the parts before and after the @ sign.</dd> 
<dt>2.</dt> 
<dd>Look up the MX DNS records. If we found no MX record, print an error.</dd> 
<dt>3.</dt> 
<dd>Check if one of the mail hosts accept an SMTP connection. Check hosts with higher priority first. If no host accepts SMTP, we print a warning.</dd> 
<dt>4.</dt> 
<dd>Try to verify the address with the VRFY command. If we got an answer, print the verified address as an info.</dd>
</dl>
<dl> 
<dt>FTP links (<b>ftp:</b>)</dt> 
<dd>For FTP links we do:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>connect to the specified host</dd> 
<dt>2.</dt> 
<dd>try to login with the given user and password. The default user is <b>anonymous</b>, the default password is <b>anonymous@</b>.</dd> 
<dt>3.</dt> 
<dd>try to change to the given directory</dd> 
<dt>4.</dt> 
<dd>list the file with the NLST command</dd>
</dl>
<dl> 
<dt>Unsupported links (<b>javascript:</b>, etc.)</dt> 
<dd>An unsupported link will only print a warning. No further checking will be made. <p>The complete list of recognized, but unsupported links can be found in the <i>linkcheck/checker/unknownurl.py</i> source file. The most prominent of them should be JavaScript links.</p> </dd>
</dl><h2>SITEMAPS</h2>
<p>Sitemaps are parsed for links to check and can be detected either from a sitemap entry in a robots.txt, or when passed as a <i>FILE-OR-URL</i> argument in which case detection requires the urlset/sitemapindex tag to be within the first 70 characters of the sitemap. Compressed sitemap files are not supported.</p> <h2>PLUGINS</h2>
<p>There are two plugin types: connection and content plugins. Connection plugins are run after a successful connection to the URL host. Content plugins are run if the URL type has content (mailto: URLs have no content for example) and if the check is not forbidden (ie. by HTTP robots.txt). Use the option <i>--list-plugins</i> for a list of plugins and their documentation. All plugins are enabled via the <b></b><i><a href="/docs/linux/man/5-linkcheckerrc/">linkcheckerrc</a>(5)</i><b></b><i></i> <i>configuration file.</i></p> <h2>RECURSION</h2>
<p>Before descending recursively into a URL, it has to fulfill several conditions. They are checked in this order:</p> <dl> 
<dt>1.</dt> 
<dd>A URL must be valid.</dd> 
<dt>2.</dt> 
<dd>A URL must be parseable. This currently includes HTML files, Opera bookmarks files, and directories. If a file type cannot be determined (for example it does not have a common HTML file extension, and the content does not look like HTML), it is assumed to be non-parseable.</dd> 
<dt>3.</dt> 
<dd>The URL content must be retrievable. This is usually the case except for example mailto: or unknown URL types.</dd> 
<dt>4.</dt> 
<dd>The maximum recursion level must not be exceeded. It is configured with the <i>--recursion-level</i> option and is unlimited per default.</dd> 
<dt>5.</dt> 
<dd>It must not match the ignored URL list. This is controlled with the <i>--ignore-url</i> option.</dd> 
<dt>6.</dt> 
<dd>The Robots Exclusion Protocol must allow links in the URL to be followed recursively. This is checked by searching for a &quot;nofollow&quot; directive in the HTML header data.</dd>
</dl><p>Note that the directory recursion reads all files in that directory, not just a subset like <b>index.htm</b>.</p> <h2>NOTES</h2>
<p>URLs on the commandline starting with <b>ftp.</b> are treated like <b>ftp://ftp.</b>, URLs starting with <b>www.</b> are treated like <b>http://www.</b>. You can also give local files as arguments. If you have your system configured to automatically establish a connection to the internet (e.g. with diald), it will connect when checking links not pointing to your local host. Use the <i>--ignore-url</i> option to prevent this.</p>
<p>Javascript links are not supported.</p>
<p>If your platform does not support threading, LinkChecker disables it automatically.</p>
<p>You can supply multiple user/password pairs in a configuration file.</p> <h2>ENVIRONMENT</h2> <dl> 
<dt><b>http_proxy</b></dt> 
<dd>specifies default HTTP proxy server</dd>
</dl><dl> 
<dt><b>https_proxy</b></dt> 
<dd>specifies default HTTPS proxy server</dd>
</dl><dl> 
<dt><b>curl_ca_bundle</b></dt> 
<dd>an alternative certificate bundle to be used with an HTTPS proxy</dd>
</dl><dl> 
<dt><b>no_proxy</b></dt> 
<dd>comma-separated list of domains to not contact over a proxy server</dd>
</dl><dl> 
<dt><b>LC_MESSAGES, LANG, LANGUAGE</b></dt> 
<dd>specify output language</dd>
</dl><h2>RETURN VALUE</h2>
<p>The return value is 2 when</p> <dl> 
<dt>•</dt> 
<dd>a program error occurred.</dd>
</dl><p>The return value is 1 when</p> <ul> <li>invalid links were found or</li> <li>link warnings were found and warnings are enabled</li>
</ul><p>Else the return value is zero.</p> <h2>LIMITATIONS</h2>
<p>LinkChecker consumes memory for each queued URL to check. With thousands of queued URLs the amount of consumed memory can become quite large. This might slow down the program or even the whole system.</p> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/linkchecker/linkcheckerrc</b> - default configuration file</p>
<p><b>$XDG_DATA_HOME/linkchecker/failures</b> - default failures logger output filename</p>
<p><b>linkchecker-out.</b><i>TYPE</i> - default logger file output name</p> <h2>SEE ALSO</h2>
<p><b></b><i><a href="/docs/linux/man/5-linkcheckerrc/">linkcheckerrc</a>(5)</i><b></b><i></i></p>
<p><i>https://docs.python.org/library/codecs.html#standard-encodings</i> - valid output encodings</p>
<p><i>https://docs.python.org/howto/regex.html</i> - regular expression documentation</p> <h2>AUTHOR</h2>
<p>Bastian Kleineidam &lt;bastian.kleineidam@web.de&gt;</p> <h2>COPYRIGHT</h2>
<p>2000-2016 Bastian Kleineidam, 2010-2025 LinkChecker Authors</p>
