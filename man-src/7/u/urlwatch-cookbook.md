---
title: "urlwatch-cookbook(7)"
name: "urlwatch-cookbook"
section: "7"
letter: "u"
url: "/docs/linux/man/7-urlwatch-cookbook/"
description: "urlwatch-cookbook – Advanced topics and recipes for urlwatch"
---

<p>urlwatch-cookbook – Advanced topics and recipes for urlwatch</p> <h2>ADDING URLS FROM THE COMMAND LINE</h2>
<p>Quickly adding new URLs to the job list from the command line:</p> 
<pre>urlwatch --add url=http://example.org,name=Example
</pre>
<h2>USING WORD-BASED DIFFERENCES</h2>
<p>You can also specify an external <b>diff</b>-style tool (a tool that takes two filenames (old, new) as parameter and returns on its standard output the difference of the files), for example to use <b><a href="/docs/linux/man/1-wdiff/">wdiff</a>(1)</b> to get word-based differences instead of line-based difference, or <i>pandiff</i> &lt;<b>https://github.com/davidar/pandiff</b>&gt; to get markdown differences:</p> 
<pre>url: https://example.com/
diff_tool: wdiff
</pre>
<p>Note that <b>diff_tool</b> specifies an external command-line tool, so that tool must be installed separately (e.g. <b>apt install wdiff</b> on Debian or <b>brew install wdiff</b> on macOS). Syntax highlighting is supported for <b>wdiff</b>-style output, but potentially not for other diff tools.</p> <h2>IGNORING WHITESPACE CHANGES</h2>
<p>If you would like to ignore whitespace changes so that you don't receive notifications for trivial differences, you can use <b>diff_tool</b> for this. For example:</p> 
<pre>diff_tool: &quot;diff --ignore-all-space --unified&quot;
</pre>
<p>When using another external <b>diff</b>-like tool, make sure it returns unified output format to retain syntax highlighting.</p> <h2>ONLY SHOW ADDED OR REMOVED LINES</h2>
<p>The <b>diff_filter</b> feature can be used to filter the diff output text with the same tools (see <i>Filters</i>) used for filtering web pages.</p>
<p>In order to show only diff lines with added lines, use:</p> 
<pre>url: http://example.com/things-get-added.html
diff_filter:
  - grep: '^[@+]'
</pre>
<p>This will only keep diff lines starting with <b>@</b> or <b>+</b>. Similarly, to only keep removed lines:</p> 
<pre>url: http://example.com/things-get-removed.html
diff_filter:
  - grep: '^[@-]'
</pre>
<p>More sophisticated diff filtering is possibly by combining existing filters, writing a new filter or using <b>shellpipe</b> to delegate the filtering/processing of the diff output to an external tool.</p>
<p>Read the next section if you want to disable empty notifications.</p> <h2>DISABLE EMPTY NOTIFICATIONS</h2>
<p>As an extension to the previous example, let's say you want to only get notified with all lines added, but receive no notifications at all if lines are removed.</p>
<p>A diff usually looks like this:</p> 
<pre>--- @       Fri, 04 Mar 2022 19:58:14 +0100
+++ @       Fri, 04 Mar 2022 19:58:22 +0100
@@ -1,3 +1,3 @@
 someline
-someotherlines
+someotherline
 anotherline
</pre>
<p>We want to filter all lines starting with &quot;+&quot; only, but because of the headers we also want to filter lines that start with &quot;+++&quot;, which can be accomplished like so:</p> 
<pre>url: http://example.com/only-added.html
diff_filter:
  - grep: '^[+]'      # Include all lines starting with &quot;+&quot;
  - grepi: '^[+]{3}'  # Exclude the line starting with &quot;+++&quot;
</pre>
<p>This deals with all diff lines now, but since urlwatch reports &quot;changed&quot; pages even when the <b>diff_filter</b> returns an empty string (which might be useful in some cases), you have to explicitly opt out by using <b>urlwatch --edit-config</b> and setting the <b>empty-diff</b> option to <b>false</b> in the <b>display</b> category:</p> 
<pre>display:
  empty-diff: false
</pre>
<h2>PASS DIFF OUTPUT TO A CUSTOM SCRIPT</h2>
<p>In some situations, it might be useful to run a script with the diff as input when changes were detected (e.g. to start an update or process something). This can be done by combining <b>diff_filter</b> with the <b>shellpipe</b> filter, which can be any custom script.</p>
<p>The output of the custom script will then be the diff result as reported by urlwatch, so if it outputs any status, the <b>CHANGED</b> notification that urlwatch does will contain the output of the custom script, not the original diff. This can even have a &quot;normal&quot; filter attached to only watch links (the <b>css: a</b> part of the filter definitions):</p> 
<pre>url: http://example.org/downloadlist.html
filter:
  - css: a
diff_filter:
  - shellpipe: /usr/local/bin/process_new_links.sh
</pre>
<h2>COMPARING WEB PAGES VISUALLY</h2>
<p>To compare the visual contents of web pages, Nicolai has written <i>pyvisualcompare</i> &lt;<b>https://github.com/nspo/pyvisualcompare</b>&gt; as a frontend (with GUI) to <b>urlwatch</b>. The tool can be used to select a region of a web page. It then generates a configuration for <b>urlwatch</b> to run <b>pyvisualcompare</b> and generate a hash for the screen contents.</p> <h2>IGNORING CONNECTION ERRORS</h2>
<p>In some cases, it might be useful to ignore (temporary) network errors to avoid notifications being sent. While there is a <b>display.error</b> config option (defaulting to <b>true</b>) to control reporting of errors globally, to ignore network errors for specific jobs only, you can use the <b>ignore_connection_errors</b> key in the job list configuration file:</p> 
<pre>url: https://example.com/
ignore_connection_errors: true
</pre>
<p>Similarly, you might want to ignore some (temporary) HTTP errors on the server side:</p> 
<pre>url: https://example.com/
ignore_http_error_codes: 408, 429, 500, 502, 503, 504
</pre>
<p>or ignore all HTTP errors if you like:</p> 
<pre>url: https://example.com/
ignore_http_error_codes: 4xx, 5xx
</pre>
<p>You can also ignore incomplete reads:</p> 
<pre>url: &quot;https://example.com/&quot;
ignore_incomplete_reads: true
</pre>
<h2>OVERRIDING THE CONTENT ENCODING</h2>
<p>For web pages with misconfigured HTTP headers or rare encodings, it may be useful to explicitly specify an encoding from Python’s <i>Standard</i> <i>Encodings</i> &lt;<b>https://docs.python.org/3/library/codecs.html#standard-encodings</b>&gt;.</p> 
<pre>url: https://example.com/
encoding: utf-8
</pre>
<h2>CHANGING THE DEFAULT TIMEOUT</h2>
<p>By default, url jobs timeout after 60 seconds. If you want a different timeout period, use the <b>timeout</b> key to specify it in number of seconds, or set it to 0 to never timeout.</p> 
<pre>url: https://example.com/
timeout: 300
</pre>
<h2>SUPPLYING COOKIE DATA</h2>
<p>It is possible to add cookies to HTTP requests for pages that need it, the YAML syntax for this is:</p> 
<pre>url: http://example.com/
cookies:
    Key: ValueForKey
    OtherKey: OtherValue
</pre>
<h2>COMPARING WITH SEVERAL LATEST SNAPSHOTS</h2>
<p>If a webpage frequently changes between several known stable states, it may be desirable to have changes reported only if the webpage changes into a new unknown state. You can use <b>compared_versions</b> to do this.</p> 
<pre>url: https://example.com/
compared_versions: 3
</pre>
<p>In this example, changes are only reported if the webpage becomes different from the latest three distinct states. The differences are shown relative to the closest match.</p> <h2>RECEIVING A REPORT EVERY TIME URLWATCH RUNS</h2>
<p>If you are watching pages that change seldomly, but you still want to be notified daily if <b>urlwatch</b> still works, you can watch the output of the <b>date</b> command, for example:</p> 
<pre>name: &quot;urlwatch watchdog&quot;
command: &quot;date&quot;
</pre>
<p>Since the output of <b>date</b> changes every second, this job should produce a report every time urlwatch is run.</p> <h2>USING REDIS AS A CACHE BACKEND</h2>
<p>If you want to use Redis as a cache backend over the default SQLite3 file:</p> 
<pre>urlwatch --cache=redis://localhost:6379/
</pre>
<p>There is no migration path from the SQLite3 format, the cache will be empty the first time Redis is used.</p> <h2>WATCHING CHANGES ON .ONION (TOR) PAGES</h2>
<p>Since pages on the <i>Tor Network</i> &lt;<b>https://www.torproject.org</b>&gt; are not accessible via public DNS and TCP, you need to either configure a Tor client as HTTP/HTTPS proxy or use the <b><a href="/docs/linux/man/1-torify/">torify</a>(1)</b> tool from the <b>tor</b> package (<b>apt install tor</b> on Debian, <b>brew install tor</b> on macOS). Setting up Tor is out of scope for this document. On a properly set up Tor installation, one can just prefix the <b>urlwatch</b> command with the <b>torify</b> wrapper to access .onion pages:</p> 
<pre>torify urlwatch
</pre>
<h2>WATCHING FACEBOOK PAGE EVENTS</h2>
<p>If you want to be notified of new events on a public Facebook page, you can use the following job pattern, replace <b>PAGE</b> with the name of the page (can be found by navigating to the events page on your browser):</p> 
<pre>url: http://m.facebook.com/PAGE/pages/permalink/?view_type=tab_events
filter:
  - css:
      selector: div#objects_container
      exclude: 'div.x, #m_more_friends_who_like_this, img'
  - re.sub:
      pattern: '(/events/\d*)[^&quot;]*'
      repl: '\1'
  - html2text: pyhtml2text
</pre>
<h2>SETTING THE CONTENT WIDTH FOR HTML2TEXT (LYNX METHOD)</h2>
<p>When using the <b>lynx</b> method in the <b>html2text</b> filter, it uses a default width that will cause additional line breaks to be inserted.</p>
<p>To set the <b>lynx</b> output width to 400 characters, use this filter setup:</p> 
<pre>url: http://example.com/longlines.html
filter:
  - html2text:
      method: lynx
      width: 400
</pre>
<h2>CONFIGURING HOW LONG BROWSER JOBS WAIT FOR PAGES TO LOAD</h2>
<p>For browser jobs, you can configure how long the headless browser will wait before a page is considered loaded by using the <b>wait_until</b> option.</p>
<p>It can take one of four values (see <i>wait_until docs</i> &lt;<b>https://playwright.dev/python/docs/api/class-page#page-goto-option-wait-until</b>&gt; of Playwright):</p> <ul> <li><b>load</b> - consider operation to be finished when the load event is fired</li> <li><b>domcontentloaded</b> - consider operation to be finished when the DOMContentLoaded event is fired</li> <li><b>networkidle</b> - <b>discouraged</b> consider operation to be finished when there are no network connections for at least 500 ms. Don't use this method for testing, rely on web assertions to assess readiness instead</li> <li><b>commit</b> - consider operation to be finished when network response is received and the document started loading</li>
</ul>
<h2>TREATING NEW JOBS AS CHANGED</h2>
<p>In some cases (e.g. when the <b>diff_tool</b> or <b>diff_filter</b> executes some external command as a side effect that should also run for the initial page state), you can set the <b>treat_new_as_changed</b> to <b>true</b>, which will make the job report as <b>CHANGED</b> instead of <b>NEW</b> the first time it is retrieved (and the diff will be reported, too).</p> 
<pre>url: http://example.com/initialpage.html
treat_new_as_changed: true
</pre>
<p>This option will also change the behavior of <b>--test-diff-filter</b>, and allow testing the diff filter if only a single version of the page has been retrieved.</p> <h2>MONITORING THE SAME URL IN MULTIPLE JOBS</h2>
<p>Because urlwatch uses the <b>url</b>/<b>navigate</b> (for URL/Browser jobs) and/or the <b>command</b> (for Shell jobs) key as unique identifier, each URL can only appear in a single job. If you want to monitor the same URL multiple times, you can append <b>#1</b>, <b>#2</b>, ... (or anything that makes them unique) to the URLs, like this:</p> 
<pre>name: &quot;Looking for Thing A&quot;
url: http://example.com/#1
filter:
  - grep: &quot;Thing A&quot;
---
name: &quot;Looking for Thing B&quot;
url: http://example.com/#2
filter:
  - grep: &quot;Thing B&quot;
</pre>
<h2>UPDATING A URL AND KEEPING PAST HISTORY</h2>
<p>Job history is stored based on the value of the <b>url</b> parameter, so updating a job's URL in the configuration file <b>urls.yaml</b> will create a new job with no history. Retain history by using <b>--change-location</b>:</p> 
<pre>urlwatch --change-location http://example.org#old http://example.org#new
</pre>
<p>The command also works with Browser and Shell jobs, changing <b>navigate</b> and <b>command</b> respectively.</p> <h2>RUNNING A SUBSET OF JOBS</h2>
<p>To run one or more specific jobs instead of all known jobs, provide the job index numbers to the urlwatch command. For example, to run jobs with index 2, 4, and 7:</p> 
<pre>urlwatch 2 4 7
</pre>
<h2>SENDING HTML FORM DATA USING POST</h2>
<p>To simulate submitting a HTML form using the POST method, you can pass the form fields in the <b>data</b> field of the job description:</p> 
<pre>name: &quot;My POST Job&quot;
url: http://example.com/foo
data:
  username: &quot;foo&quot;
  password: &quot;bar&quot;
  submit: &quot;Send query&quot;
</pre>
<p>By default, the request will use the HTTP <b>POST</b> method, and the <b>Content-type</b> will be set to <b>application/x-www-form-urlencoded</b>.</p> <h2>SENDING ARBITRARY DATA USING HTTP PUT</h2>
<p>It is possible to customize the HTTP method and <b>Content-type</b> header, allowing you to send arbitrary requests to the server:</p> 
<pre>name: &quot;My PUT Request&quot;
url: http://example.com/item/new
method: PUT
headers:
  Content-type: application/json
data: '{&quot;foo&quot;: true}'
</pre>
<h2>SEE ALSO</h2>
<p><b>urlwatch(1)</b>, <b>urlwatch-intro(7)</b>, <b>urlwatch-jobs(5)</b>, <b>urlwatch-filters(5)</b>, <b>urlwatch-config(5)</b>, <b>urlwatch-reporters(5)</b></p> <h2>UTF-8 SUPPORT ON WINDOWS</h2>
<p>On Windows, the default file encoding might be locale-specific and not work correctly if files are saved using the (recommended) UTF-8 encoding.</p>
<p>If you are having problems loading UTF-8-encoded files on Windows, you might see an issue like the following when <b>urlwatch</b> parses your config files:</p> 
<pre>UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d in position 214: character maps to &lt;undefined&gt;
</pre>
<p>To work around this issue, Python 3.7 and newer have a new <i>UTF-8 Mode</i> &lt;<b>https://peps.python.org/pep-0540/</b>&gt; that can be enabled by setting the environment variable <b>PYTHONUTF8</b> to <b>1</b>:</p> 
<pre>set PYTHONUTF8=1
urlwatch
</pre>
<p>You can also add this environment variable to your user environment or system environment to apply the UTF-8 Mode to all Python programs on your machine.</p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
