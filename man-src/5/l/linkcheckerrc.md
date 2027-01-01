---
title: "linkcheckerrc(5)"
name: "linkcheckerrc"
section: "5"
letter: "l"
url: "/docs/linux/man/5-linkcheckerrc/"
description: "linkcheckerrc – configuration file for LinkChecker"
---

<p>linkcheckerrc – configuration file for LinkChecker</p> <h2>DESCRIPTION</h2>
<p><b>linkcheckerrc</b> is the configuration file for LinkChecker. The file is written in an INI-style format. The default file location is <b>$XDG_CONFIG_HOME/linkchecker/linkcheckerrc</b> or else <b>~/.config/linkchecker/linkcheckerrc</b> on Unix, <b>%HOMEPATH%\.config\linkchecker\linkcheckerrc</b> on Windows systems.</p> <h2>SETTINGS</h2> <h3>checking</h3> <dl> 
<dt><b>cookiefile=</b><i>filename</i></dt> 
<dd>Read a file with initial cookie data. The cookie data format is explained in <b></b><i><a href="/docs/linux/man/1-linkchecker/">linkchecker</a>(1)</i><b></b><i>.</i> <i>Command line option: </i><i>--cookiefile</i><i></i></dd> 
<dt><b>debugmemory=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>Write memory allocation statistics to a file on exit, requires <i>meliae</i>. The default is not to write the file. Command line option: none</dd> 
<dt><b>localwebroot=</b><i>STRING</i></dt> 
<dd>When checking absolute URLs inside local files, the given root directory is used as base URL. Note that the given directory must have URL syntax, so it must use a slash to join directories instead of a backslash. And the given directory must end with a slash. Command line option: none</dd> 
<dt><b>recursionlevel=</b><i>NUMBER</i></dt> 
<dd>Check recursively all links up to given depth. A negative depth will enable infinite recursion. Default depth is infinite. Command line option: <i>--recursion-level</i></dd> 
<dt><b>threads=</b><i>NUMBER</i></dt> 
<dd>Generate no more than the given number of threads. Default number of threads is 10. To disable threading specify a non-positive number. Command line option: <i>--threads</i></dd> 
<dt><b>timeout=</b><i>NUMBER</i></dt> 
<dd>Set the timeout for connection attempts in seconds. The default timeout is 60 seconds. Command line option: <i>--timeout</i></dd> 
<dt><b>aborttimeout=</b><i>NUMBER</i></dt> 
<dd>Time to wait for checks to finish after the user aborts the first time (with Ctrl-C or the abort button). The default abort timeout is 300 seconds. Command line option: none</dd> 
<dt><b>useragent=</b><i>STRING</i></dt> 
<dd>Specify the User-Agent string to send to the HTTP server, for example &quot;Mozilla/4.0&quot;. The default is &quot;LinkChecker/X.Y&quot; where X.Y is the current version of LinkChecker. Command line option: <i>--user-agent</i></dd> 
<dt><b>sslverify=</b>[<b>0</b>|<b>1</b>|<i>filename</i>]</dt> 
<dd>If set to zero disables SSL certificate checking. If set to one (the default) enables SSL certificate checking with the provided CA certificate file. If a filename is specified, it will be used as the certificate file. Command line option: none</dd> 
<dt><b>maxrunseconds=</b><i>NUMBER</i></dt> 
<dd>Stop checking new URLs after the given number of seconds. Same as if the user stops (by hitting Ctrl-C) after the given number of seconds. The default is not to stop until all URLs are checked. Command line option: none</dd> 
<dt><b>maxfilesizedownload=</b><i>NUMBER</i></dt> 
<dd>Files larger than NUMBER bytes will be ignored, without downloading anything if accessed over http and an accurate Content-Length header was returned. No more than this amount of a file will be downloaded. The default is 5242880 (5 MB). Command line option: none</dd> 
<dt><b>maxfilesizeparse=</b><i>NUMBER</i></dt> 
<dd>Files larger than NUMBER bytes will not be parsed for links. The default is 1048576 (1 MB). Command line option: none</dd> 
<dt><b>maxnumurls=</b><i>NUMBER</i></dt> 
<dd>Maximum number of URLs to check. New URLs will not be queued after the given number of URLs is checked. The default is to queue and check all URLs. Command line option: none</dd> 
<dt><b>maxrequestspersecond=</b><i>NUMBER</i></dt> 
<dd>Limit the maximum number of HTTP requests per second to one host. The average number of requests per second is approximately one third of the maximum. Values less than 1 and at least 0.001 can be used. To use values greater than 10, the HTTP server must return a <b>LinkChecker</b> response header. The default is 10. Command line option: none</dd> 
<dt><b>robotstxt=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>When using http, fetch robots.txt, and confirm whether each URL should be accessed before checking. The default is to use robots.txt files. Command line option: <i>--no-robots</i></dd> 
<dt><b>allowedschemes=</b><i>NAME</i>[<b>,</b><i>NAME</i>...]</dt> 
<dd>Allowed URL schemes as comma-separated list. Command line option: none</dd> 
<dt><b>resultcachesize=</b><i>NUMBER</i></dt> 
<dd>Set the result cache size. The default is 100 000 URLs. Command line option: none</dd>
</dl><h3>filtering</h3> <dl> 
<dt><b>ignore=</b><i>REGEX</i> (<i>MULTILINE</i>)</dt> 
<dd>Only check syntax of URLs matching the given regular expressions. Command line option: <i>--ignore-url</i></dd> 
<dt><b>ignorewarnings=</b><i>NAME</i>[<b>,</b><i>NAME</i>...]</dt> 
<dd>Ignore the comma-separated list of warnings. See <i>WARNINGS</i> for the list of supported warnings. Messages are logged as information. Command line option: none</dd> 
<dt><b>ignorewarningsforurls=</b><i>URL_REGEX</i> [<i>NAME_REGEX</i>] (<i>MULTILINE</i>)</dt> 
<dd>Specify regular expressions to ignore warnings for matching URLs, one per line. On each line, you can specify a second regular expression, ensuring that only the warnings with names matching the second expression will be ignored for that URL. If the second expression is omitted, all warnings are ignored for that URL. <p>Default is to not ignore any warnings. See <i>WARNINGS</i> for the list of supported warnings. Messages are logged as information. Command line option: none</p> <p>Example:</p> </dd>
</dl>
<pre>[filtering]
ignorewarningsforurls=
  ^https://redirected\.example\.com ^http-redirected
</pre>
<dl> 
<dt><b>internlinks=</b><i>REGEX</i></dt> 
<dd>Regular expression to add more URLs recognized as internal links. Default is that URLs given on the command line are internal. Command line option: none</dd> 
<dt><b>nofollow=</b><i>REGEX</i> (<i>MULTILINE</i>)</dt> 
<dd>Check but do not recurse into URLs matching the given regular expressions. Command line option: <i>--no-follow-url</i></dd> 
<dt><b>checkextern=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>Check external links. Default is to check internal links only. Command line option: <i>--check-extern</i></dd>
</dl><h3>authentication</h3> <dl> 
<dt><b>entry=</b><i>REGEX</i> <i>USER</i> [<i>PASS</i>] (<i>MULTILINE</i>)</dt> 
<dd>Provide individual username/password pairs for different links. In addition to a single login page specified with <b>loginurl</b> multiple FTP and HTTP (Basic Authentication) links are supported. Entries are a triple (URL regex, username, password) or a tuple (URL regex, username), where the entries are separated by whitespace. The password is optional and if missing it has to be entered at the commandline. If the regular expression matches the checked URL, the given username/password pair is used for authentication. The command line options <i>-u</i> and <i>-p</i> match every link and therefore override the entries given here. The first match wins. Command line option: <i>-u</i>, <i>-p</i></dd> 
<dt><b>loginurl=</b><i>URL</i></dt> 
<dd>The URL of a login page to be visited before link checking. The page is expected to contain an HTML form to collect credentials and submit them to the address in its action attribute using an HTTP POST request. The name attributes of the input elements of the form and the values to be submitted need to be available (see <b>entry</b> for an explanation of username and password values).</dd> 
<dt><b>loginuserfield=</b><i>STRING</i></dt> 
<dd>The name attribute of the username input element. Default: <b>login</b>.</dd> 
<dt><b>loginpasswordfield=</b><i>STRING</i></dt> 
<dd>The name attribute of the password input element. Default: <b>password</b>.</dd> 
<dt><b>loginextrafields=</b><i>NAME</i><b>:</b><i>VALUE</i> (<i>MULTILINE</i>)</dt> 
<dd>Optionally the name attributes of any additional input elements and the values to populate them with. Note that these are submitted without checking whether matching input elements exist in the HTML form.</dd>
</dl><h3>output</h3> <h3>URL checking results</h3> <dl> 
<dt><b>fileoutput=</b><i>TYPE</i>[<b>,</b><i>TYPE</i>...]</dt> 
<dd>Output to a file <b>linkchecker-out.</b><i>TYPE</i>, or <b>$XDG_DATA_HOME/linkchecker/failures</b> for the <b>failures</b> output type. Valid file output types are <b>text</b>, <b>html</b>, <b>sql</b>, <b>csv</b>, <b>gml</b>, <b>dot</b>, <b>xml</b>, <b>none</b> or <b>failures</b>. Default is no file output. The various output types are documented below. Note that you can suppress all console output with <b>output=none</b>. Command line option: <i>--file-output</i></dd> 
<dt><b>log=</b><i>TYPE</i>[<b>/</b><i>ENCODING</i>]</dt> 
<dd>Specify the console output type as <b>text</b>, <b>html</b>, <b>sql</b>, <b>csv</b>, <b>gml</b>, <b>dot</b>, <b>xml</b>, <b>none</b> or <b>failures</b>. Default type is <b>text</b>. The various output types are documented below. The <i>ENCODING</i> specifies the output encoding, the default is that of your locale. Valid encodings are listed at <i>https://docs.python.org/library/codecs.html#standard-encodings</i>. Command line option: <i>--output</i></dd> 
<dt><b>verbose=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>If set log all checked URLs once, overriding <b>warnings</b>. Default is to log only errors and warnings. Command line option: <i>--verbose</i></dd> 
<dt><b>warnings=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>If set log warnings. Default is to log warnings. Command line option: <i>--no-warnings</i></dd> 
<dt><b>ignoreerrors=</b><i>URL_REGEX</i> [<i>MESSAGE_REGEX</i>] (<i>MULTILINE</i>)</dt> 
<dd>Specify regular expressions to ignore errors for matching URLs, one per line. A second regular expression can be specified per line to only ignore matching error messages per corresponding URL. If the second expression is omitted, all errors are ignored. In contrast to <i>filtering</i>, this happens <i>after</i> checking, which allows checking URLs despite certain expected and tolerable errors. Default is to not ignore any errors. Example:</dd>
</dl>
<pre>[output]
ignoreerrors=
  ^https://deprecated\.example\.com ^410 Gone
  # ignore all errors (no second expression), also for syntax check:
  ^mailto:.*@example\.com$
</pre>
<h3>Progress updates</h3> <dl> 
<dt><b>status=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>Control printing URL checker status messages. Default is 1. Command line option: <i>--no-status</i></dd>
</dl><h3>Application</h3> <dl> 
<dt><b>debug=</b><i>STRING</i>[<b>,</b><i>STRING</i>...]</dt> 
<dd>Print debugging output for the given logger. Available debug loggers are <b>cmdline</b>, <b>checking</b>, <b>cache</b>, <b>plugin</b> and <b>all</b>. <b>all</b> is an alias for all available loggers. Command line option: <i>--debug</i></dd>
</dl><h3>Quiet</h3> <dl> 
<dt><b>quiet=</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>If set, operate quiet. An alias for <b>log=none</b> that also hides application information messages. This is only useful with <b>fileoutput</b>, else no results will be output. Command line option: <i>--quiet</i></dd>
</dl><h2>OUTPUT TYPES</h2> <h3>text</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>Specify output filename for text logging. Default filename is <b>linkchecker-out.txt</b>. Command line option: <i>--file-output</i></dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>Comma-separated list of parts that have to be logged. See <i>LOGGER PARTS</i> below. Command line option: none</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>Valid encodings are listed in <i>https://docs.python.org/library/codecs.html#standard-encodings</i>. Default encoding is the system default locale encoding.</dd> 
<dt><b>wraplength=</b><i>NUMBER</i></dt> 
<dd>The number of characters at which to wrap each message line. The default is 65. Command line option: none</dd> 
<dt><b><i>color*</i></b></dt> 
<dd>Color settings for the various log parts, syntax is <i>color</i> or <i>type</i><b>;</b><i>color</i>. The <i>type</i> can be <b>bold</b>, <b>light</b>, <b>blink</b>, <b>invert</b>. The <i>color</i> can be <b>default</b>, <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>purple</b>, <b>cyan</b>, <b>white</b>, <b>Black</b>, <b>Red</b>, <b>Green</b>, <b>Yellow</b>, <b>Blue</b>, <b>Purple</b>, <b>Cyan</b> or <b>White</b>. Command line option: none</dd> 
<dt><b>colorparent=</b><i>STRING</i></dt> 
<dd>Set parent color. Default is <b>white</b>.</dd> 
<dt><b>colorurl=</b><i>STRING</i></dt> 
<dd>Set URL color. Default is <b>default</b>.</dd> 
<dt><b>colorname=</b><i>STRING</i></dt> 
<dd>Set name color. Default is <b>default</b>.</dd> 
<dt><b>colorreal=</b><i>STRING</i></dt> 
<dd>Set real URL color. Default is <b>cyan</b>.</dd> 
<dt><b>colorbase=</b><i>STRING</i></dt> 
<dd>Set base URL color. Default is <b>purple</b>.</dd> 
<dt><b>colorvalid=</b><i>STRING</i></dt> 
<dd>Set valid color. Default is <b>bold;green</b>.</dd> 
<dt><b>colorinvalid=</b><i>STRING</i></dt> 
<dd>Set invalid color. Default is <b>bold;red</b>.</dd> 
<dt><b>colorinfo=</b><i>STRING</i></dt> 
<dd>Set info color. Default is <b>default</b>.</dd> 
<dt><b>colorwarning=</b><i>STRING</i></dt> 
<dd>Set warning color. Default is <b>bold;yellow</b>.</dd> 
<dt><b>colordltime=</b><i>STRING</i></dt> 
<dd>Set download time color. Default is <b>default</b>.</dd> 
<dt><b>colorreset=</b><i>STRING</i></dt> 
<dd>Set reset color. Default is <b>default</b>.</dd>
</dl><h3>gml</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd>
</dl><h3>dot</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd>
</dl><h3>csv</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>separator=</b><i>CHAR</i></dt> 
<dd>Set CSV separator. Default is a semicolon (<b>;</b>).</dd> 
<dt><b>quotechar=</b><i>CHAR</i></dt> 
<dd>Set CSV quote character. Default is a double quote (<b>&quot;</b>).</dd> 
<dt><b>dialect=</b><i>STRING</i></dt> 
<dd>Controls the output formatting. See <i>https://docs.python.org/3/library/csv.html#csv.Dialect</i>. Default is <b>excel</b>.</dd>
</dl><h3>sql</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>dbname=</b><i>STRING</i></dt> 
<dd>Set database name to store into. Default is <b>linksdb</b>.</dd> 
<dt><b>separator=</b><i>CHAR</i></dt> 
<dd>Set SQL command separator character. Default is a semicolon (<b>;</b>).</dd>
</dl><h3>html</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>colorbackground=</b><i>COLOR</i></dt> 
<dd>Set HTML background color. Default is <b>#fff7e5</b>.</dd> 
<dt><b>colorurl=</b></dt> 
<dd>Set HTML URL color. Default is <b>#dcd5cf</b>.</dd> 
<dt><b>colorborder=</b></dt> 
<dd>Set HTML border color. Default is <b>#000000</b>.</dd> 
<dt><b>colorlink=</b></dt> 
<dd>Set HTML link color. Default is <b>#191c83</b>.</dd> 
<dt><b>colorwarning=</b></dt> 
<dd>Set HTML warning color. Default is <b>#e0954e</b>.</dd> 
<dt><b>colorerror=</b></dt> 
<dd>Set HTML error color. Default is <b>#db4930</b>.</dd> 
<dt><b>colorok=</b></dt> 
<dd>Set HTML valid color. Default is <b>#3ba557</b>.</dd>
</dl><h3>failures</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd>
</dl><h3>xml</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd>
</dl><h3>gxml</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd>
</dl><h3>sitemap</h3> <dl> 
<dt><b>filename=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>parts=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>encoding=</b><i>STRING</i></dt> 
<dd>See <i>[text]</i> section above.</dd> 
<dt><b>priority=</b><i>FLOAT</i></dt> 
<dd>A number between 0.0 and 1.0 determining the priority. The default priority for the first URL is 1.0, for all child URLs 0.5.</dd> 
<dt><b>frequency=</b>[<b>always</b>|<b>hourly</b>|<b>daily</b>|<b>weekly</b>|<b>monthly</b>|<b>yearly</b>|<b>never</b>]</dt> 
<dd>How frequently pages are changing. Default is <b>daily</b>.</dd>
</dl><h2>LOGGER PARTS</h2> <dl> 
<dt><b>all</b></dt> 
<dd>for all parts</dd> 
<dt><b>id</b></dt> 
<dd>a unique ID for each logentry</dd> 
<dt><b>realurl</b></dt> 
<dd>the full url link</dd> 
<dt><b>result</b></dt> 
<dd>valid or invalid, with messages</dd> 
<dt><b>extern</b></dt> 
<dd>1 or 0, only in some logger types reported</dd> 
<dt><b>base</b></dt> 
<dd>base href=...</dd> 
<dt><b>name</b></dt> 
<dd>&lt;a href=...&gt;name&lt;/a&gt; and &lt;img alt=&quot;name&quot;&gt;</dd> 
<dt><b>parenturl</b></dt> 
<dd>if any</dd> 
<dt><b>info</b></dt> 
<dd>some additional info, e.g. FTP welcome messages</dd> 
<dt><b>warning</b></dt> 
<dd>warnings</dd> 
<dt><b>dltime</b></dt> 
<dd>download time</dd> 
<dt><b>checktime</b></dt> 
<dd>check time</dd> 
<dt><b>url</b></dt> 
<dd>the original url name, can be relative</dd> 
<dt><b>intro</b></dt> 
<dd>the blurb at the beginning, &quot;starting at ...&quot;</dd> 
<dt><b>outro</b></dt> 
<dd>the blurb at the end, &quot;found x errors ...&quot;</dd>
</dl><h2>MULTILINE</h2>
<p>Some option values can span multiple lines. Each line has to be indented for that to work. Lines starting with a hash (<b>#</b>) will be ignored, though they must still be indented.</p> 
<pre>ignore=
  lconline
  bookmark
  # a comment
  ^mailto:
</pre>
<h2>EXAMPLE</h2> 
<pre>[output]
log=html
[checking]
threads=5
[filtering]
ignorewarnings=http-moved-permanent
</pre>
<h2>PLUGINS</h2>
<p>All plugins have a separate section. If the section appears in the configuration file the plugin is enabled. Some plugins read extra options in their section.</p> <h3>AnchorCheck</h3>
<p>Checks validity of HTML anchors. When checking local files, URLs with anchors that link to directories e.g. &quot;example/#anchor&quot; are not supported. There is no such limitation when using http(s).</p> <h3>LocationInfo</h3>
<p>Adds the country and if possible city name of the URL host as info. Needs GeoIP or pygeoip and a local country or city lookup DB installed.</p> <h3>RegexCheck</h3>
<p>Define a regular expression which prints a warning if it matches any content of the checked link. This applies only to valid pages, so we can get their content.</p> <dl> 
<dt><b>warningregex=</b><i>REGEX</i></dt> 
<dd>Use this to check for pages that contain some form of error message, for example &quot;This page has moved&quot; or &quot;Oracle Application error&quot;. <i>REGEX</i> should be unquoted. <p>Note that multiple values can be combined in the regular expression, for example &quot;(This page has moved|Oracle Application error)&quot;.</p> </dd>
</dl><h3>SslCertificateCheck</h3>
<p>Check SSL certificate expiration date. Only internal https: links will be checked. A domain will only be checked once to avoid duplicate warnings.</p> <dl> 
<dt><b>sslcertwarndays=</b><i>NUMBER</i></dt> 
<dd>Configures the expiration warning time in days.</dd>
</dl><h3>HtmlSyntaxCheck</h3>
<p>Check the syntax of HTML pages by submitting their URLs to the online W3C HTML validator. If a page URL is not accessible to the validator no check is performed and no warning given. See <i>https://validator.w3.org/docs/api.html</i>.</p>
<p><b>NOTE:</b></p> <p>The HtmlSyntaxCheck plugin is currently broken and is disabled.</p><h3>HttpHeaderInfo</h3>
<p>Print HTTP headers in URL info.</p> <dl> 
<dt><b>prefixes=</b><i>prefix1</i>[,*prefix2*]...</dt> 
<dd>List of comma separated header prefixes. For example to display all HTTP headers that start with &quot;X-&quot;.</dd>
</dl><h3>CssSyntaxCheck</h3>
<p>Check the syntax of CSS stylesheets by submitting their URLs to the online W3C CSS validator. If a stylesheet URL is not accessible to the validator no check is performed and no warning given. See <i>https://jigsaw.w3.org/css-validator/manual.html#expert</i>.</p> <h3>VirusCheck</h3>
<p>Checks the page content for virus infections with clamav. A local clamav daemon must be installed.</p> <dl> 
<dt><b>clamavconf=</b><i>filename</i></dt> 
<dd>Filename of <b>clamd.conf</b> config file.</dd>
</dl><p><b>NOTE:</b></p> <p>The VirusCheck plugin does not support ClamAV &gt;= 1.0 and is disabled.</p><h3>PdfParser</h3>
<p>Parse PDF files for URLs to check. Needs the <i>pdfminer.six</i> Python package installed.</p> <h3>WordParser</h3>
<p>Parse Word files for URLs to check. Needs the <i>pywin32</i> Python extension installed.</p> <h3>MarkdownCheck</h3>
<p>Parse Markdown files for URLs to check.</p> <dl> 
<dt><b>filename_re=</b><i>REGEX</i></dt> 
<dd>Regular expression matching the names of Markdown files.</dd>
</dl><h2>WARNINGS</h2>
<p>The following warnings are recognized by <b>ignorewarnings</b> and <b>ignorewarningsforurls</b>:</p> <dl> 
<dt><b>file-anchorcheck-directory</b></dt> 
<dd>A local directory with an anchor, not supported by AnchorCheck.</dd> 
<dt><b>file-missing-slash</b></dt> 
<dd>The file: URL is missing a trailing slash.</dd> 
<dt><b>file-system-path</b></dt> 
<dd>The file: path is not the same as the system specific path.</dd> 
<dt><b>ftp-missing-slash</b></dt> 
<dd>The ftp: URL is missing a trailing slash.</dd> 
<dt><b>http-cookie-store-error</b></dt> 
<dd>An error occurred while storing a cookie.</dd> 
<dt><b>http-empty-content</b></dt> 
<dd>The URL had no content.</dd> 
<dt><b>http-rate-limited</b></dt> 
<dd>Too many HTTP requests.</dd> 
<dt><b>http-redirected</b></dt> 
<dd>Redirected to a different URL.</dd> 
<dt><b>mail-no-mx-host</b></dt> 
<dd>The mail MX host could not be found.</dd> 
<dt><b>url-content-size-zero</b></dt> 
<dd>The URL content size is zero.</dd> 
<dt><b>url-content-too-large</b></dt> 
<dd>The URL content size is too large.</dd> 
<dt><b>url-content-type-unparseable</b></dt> 
<dd>The URL content type is not parseable.</dd> 
<dt><b>url-effective-url</b></dt> 
<dd>The effective URL is different from the original.</dd> 
<dt><b>url-error-getting-content</b></dt> 
<dd>Could not get the content of the URL.</dd> 
<dt><b>url-obfuscated-ip</b></dt> 
<dd>The IP is obfuscated.</dd> 
<dt><b>url-whitespace</b></dt> 
<dd>The URL contains leading or trailing whitespace.</dd>
</dl><h2>SEE ALSO</h2>
<p><b></b><i><a href="/docs/linux/man/1-linkchecker/">linkchecker</a>(1)</i><b></b><i></i></p> <h2>AUTHOR</h2>
<p>Bastian Kleineidam &lt;bastian.kleineidam@web.de&gt;</p> <h2>COPYRIGHT</h2>
<p>2000-2016 Bastian Kleineidam, 2010-2025 LinkChecker Authors</p>
