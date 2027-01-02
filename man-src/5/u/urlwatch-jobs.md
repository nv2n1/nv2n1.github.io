---
title: "urlwatch-jobs(5)"
name: "urlwatch-jobs"
section: "5"
letter: "u"
url: "/docs/linux/man/5-urlwatch-jobs/"
description: "urlwatch-jobs – Job types and configuration for urlwatch"
---

<p>urlwatch-jobs – Job types and configuration for urlwatch</p> <h2>SYNOPSIS</h2>
<pre><code>urlwatch --edit</code></pre><h2>DESCRIPTION</h2>
<p>Jobs are the kind of things that <b>urlwatch(1)</b> can monitor.</p>
<p>The list of jobs to run are contained in the configuration file <b>urls.yaml</b>, accessed with the command <b>urlwatch --edit</b>, each separated by a line containing only <b>---</b>. The command <b>urlwatch --list</b> prints the name of each job, along with its index number (1, 2, 3, ...) which gets assigned automatically according to its position in the configuration file.</p>
<p>While optional, it is recommended that each job starts with a <b>name</b> entry:</p> 
<pre>name: &quot;This is a human-readable name/label of the job&quot;
</pre>
<p>The following job types are available:</p> <h2>URL</h2>
<p>This is the main job type -- it retrieves a document from a web server:</p> 
<pre>name: &quot;urlwatch homepage&quot;
url: &quot;https://thp.io/2008/urlwatch/&quot;
</pre>
<p>Required keys:</p> <dl> 
<dt>•</dt> 
<dd><b>url</b>: The URL to the document to watch for changes</dd>
</dl><p>Job-specific optional keys:</p> <ul> <li><b>cookies</b>: Cookies to send with the request (see <i>Advanced Topics</i>)</li> <li><b>method</b>: HTTP method to use (default: <b>GET</b>)</li> <li><b>data</b>: HTTP POST/PUT data</li> <li><b>ssl_no_verify</b>: Do not verify SSL certificates (true/false)</li> <li><b>ignore_cached</b>: Do not use cache control (ETag/Last-Modified) values (true/false)</li> <li><b>http_proxy</b>: Proxy server to use for HTTP requests (might be <i>http://</i> or socks5://)</li> <li><b>https_proxy</b>: Proxy server to use for HTTPS requests (might be <i>http://</i> or socks5://)</li> <li><b>headers</b>: HTTP header to send along with the request</li> <li><b>encoding</b>: Override the character encoding from the server (see <i>Advanced Topics</i>)</li> <li><b>timeout</b>: Override the default socket timeout (see <i>Advanced Topics</i>)</li> <li><b>ignore_connection_errors</b>: Ignore (temporary) connection errors (see <i>Advanced Topics</i>)</li> <li><b>ignore_http_error_codes</b>: List of HTTP errors to ignore (see <i>Advanced Topics</i>)</li> <li><b>ignore_timeout_errors</b>: Do not report errors when the timeout is hit</li> <li><b>ignore_too_many_redirects</b>: Ignore redirect loops (see <i>Advanced Topics</i>)</li> <li><b>ignore_incomplete_reads</b>: Ignore incomplete HTTP responses (see <i>Advanced Topics</i>)</li>
</ul><p>(Note: <b>url</b> implies <b>kind: url</b>)</p> <h2>BROWSER</h2>
<p>This job type is a resource-intensive variant of &quot;URL&quot; to handle web pages that require JavaScript to render the content being monitored.</p>
<p>The optional <i>playwright</i> package must be installed in order to run Browser jobs (see <i>Dependencies</i>). You will also need to install the browsers using <b>playwright install</b> (see <i>Playwright Installation</i> &lt;<b>https://playwright.dev/python/docs/intro</b>&gt; for details).</p> 
<pre>name: &quot;A page with JavaScript&quot;
navigate: &quot;https://example.org/&quot;
</pre>
<p>Required keys:</p> <dl> 
<dt>•</dt> 
<dd><b>navigate</b>: URL to navigate to with the browser</dd>
</dl><p>Job-specific optional keys:</p> <ul> <li><b>wait_until</b>: Either <b>load</b>, <b>domcontentloaded</b>, <b>networkidle</b>, or <b>commit</b> (see <i>Advanced Topics</i>)</li> <li><b>wait_for</b>: A CSS or XPath selector based on the : <i>https://playwright.dev/python/docs/locators#locate-by-css-or-xpath</i> spec. The job will wait for the default timeout of 30 seconds.</li> <li><b>useragent</b>: <b>User-Agent</b> header used for requests (otherwise browser default is used)</li> <li><b>browser</b>: Either <b>chromium</b>, <b>chrome</b>, <b>chrome-beta</b>, <b>msedge</b>, <b>msedge-beta</b>, <b>msedge-dev</b>, <b>firefox</b>, <b>webkit</b> (must be installed with <b>playwright install</b>)</li>
</ul><p>Because this job uses <i>Playwright</i> &lt;<b>https://playwright.dev/python/</b>&gt; to render the page in a headless browser instance, it uses massively more resources than a &quot;URL&quot; job. Use it only on pages where <b>url</b> does not return the correct results. In many cases, instead of using a &quot;Browser&quot; job, you can use the output of an API called by the page as it loads, which contains the information you are you're looking for by using the much faster &quot;URL&quot; job type.</p>
<p>(Note: <b>navigate</b> implies <b>kind: browser</b>)</p> <h2>SHELL</h2>
<p>This job type allows you to watch the output of arbitrary shell commands, which is useful for e.g. monitoring an FTP uploader folder, output of scripts that query external devices (RPi GPIO), etc...</p> 
<pre>name: &quot;What is in my Home Directory?&quot;
command: &quot;ls -al ~&quot;
</pre>
<p>Required keys:</p> <dl> 
<dt>•</dt> 
<dd><b>command</b>: The shell command to execute</dd>
</dl><p>Job-specific optional keys:</p> <dl> 
<dt>•</dt> 
<dd><b>stderr</b>: Change how standard error is treated, see below</dd>
</dl><p>(Note: <b>command</b> implies <b>kind: shell</b>)</p> <h3>Configuring <b>stderr</b> behavior for shell jobs</h3>
<p>By default urlwatch captures <b>stderr</b> for error reporting (non-zero exit code), but ignores the output when the shell job exits with exit code 0.</p>
<p>This behavior can be customized using the <b>stderr</b> key:</p> <ul> <li><b>ignore</b>: Capture <b>stderr</b>, report on non-zero exit code, ignore otherwise (default)</li> <li><b>urlwatch</b>: <b>stderr</b> of the shell job is sent to <b>stderr</b> of the <b>urlwatch</b> process; any error message on <b>stderr</b> will not be visible in the error message from the reporter (legacy default behavior of urlwatch 2.24 and older)</li> <li><b>fail</b>: Treat the job as failed if there is <i>any</i> output on <b>stderr</b>, even with exit status 0</li> <li><b>stdout</b>: Merge <b>stderr</b> output into <b>stdout</b>, which means stderr output is also considered for the change detection/diff part of urlwatch (this is similar to <b>2&gt;&amp;1</b> in a shell)</li>
</ul><p>For example, this job definition will make the job appear as failed, even though the script exits with exit code 0:</p> 
<pre>command: |
  echo &quot;Normal standard output.&quot;
  echo &quot;Something goes to stderr, which makes this job fail.&quot; 1&gt;&amp;2
  exit 0
stderr: fail
</pre>
<p>On the other hand, if you want to diff both stdout and stderr of the job, use this:</p> 
<pre>command: |
  echo &quot;An important line on stdout.&quot;
  echo &quot;Another important line on stderr.&quot; 1&gt;&amp;2
stderr: stdout
</pre>
<h2>OPTIONAL KEYS FOR ALL JOB TYPES</h2> <ul> <li><b>name</b>: Human-readable name/label of the job</li> <li><b>tags</b>: Array of tags, or a single tag as a string</li> <li><b>filter</b>: <i>Filters</i> (if any) to apply to the output (can be tested with <b>--test-filter</b>)</li> <li><b>max_tries</b>: After this many sequential failed runs, the error will be reported rather than ignored</li> <li><b>diff_tool</b>: Command to a custom tool for generating diff text</li> <li><b>diff_filter</b>: <i>Filters</i> (if any) to apply to the diff result (can be tested with <b>--test-diff-filter</b>)</li> <li><b>treat_new_as_changed</b>: Will treat jobs that don't have any historic data as <b>CHANGED</b> instead of <b>NEW</b> (and create a diff for new jobs)</li> <li><b>compared_versions</b>: Number of versions to compare for similarity</li> <li><b>kind</b> (redundant): Either <b>url</b>, <b>shell</b> or <b>browser</b>. Automatically derived from the unique key (<b>url</b>, <b>command</b> or <b>navigate</b>) of the job type</li> <li><b>user_visible_url</b>: Different URL to show in reports (e.g. when watched URL is a REST API URL, and you want to show a webpage)</li> <li><b>enabled</b>: Can be set to false to disable an individual job (default is <b>true</b>)</li>
</ul><h2>SETTING KEYS FOR ALL JOBS AT ONCE</h2>
<p>The main <i>Configuration</i> file has a <b>job_defaults</b> key that can be used to configure keys for all jobs at once.</p>
<p>See <b>urlwatch-config(5)</b> for how to configure job defaults.</p> <h2>EXAMPLES</h2>
<p>See <b>urlwatch-cookbook(7)</b> for example job configurations.</p> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/urlwatch/urls.yaml</b></p> <h2>SEE ALSO</h2>
<p><b>urlwatch(1)</b>, <b>urlwatch-intro(5)</b>, <b>urlwatch-filters(5)</b></p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
