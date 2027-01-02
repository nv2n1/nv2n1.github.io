---
title: "urlwatch-intro(7)"
name: "urlwatch-intro"
section: "7"
letter: "u"
url: "/docs/linux/man/7-urlwatch-intro/"
description: "urlwatch-intro – Introduction to basic urlwatch usage"
---

<p>urlwatch-intro – Introduction to basic urlwatch usage</p> <h2>QUICK START</h2> <dl> 
<dt>1.</dt> 
<dd>Run <b>urlwatch</b> once to migrate your old data or start fresh</dd> 
<dt>2.</dt> 
<dd>Use <b>urlwatch --edit</b> to customize jobs and filters (<b>urls.yaml</b>)</dd> 
<dt>3.</dt> 
<dd>Use <b>urlwatch --edit-config</b> to customize settings and reporters (<b>urlwatch.yaml</b>)</dd> 
<dt>4.</dt> 
<dd>Add <b>urlwatch</b> to your crontab (<b>crontab -e</b>) to monitor webpages periodically</dd>
</dl><p>The checking interval is defined by how often you run <b>urlwatch</b>. You can use e.g. <i>crontab.guru</i> &lt;<b>https://crontab.guru</b>&gt; to figure out the schedule expression for the checking interval, we recommend not more often than 30 minutes (this would be <b>*/30 * * * *</b>). If you have never used cron before, check out the <i>crontab command</i> <i>help</i> &lt;<b>https://www.computerhope.com/unix/ucrontab.htm</b>&gt;.</p>
<p>On Windows, <b>cron</b> is not installed by default. Use the <i>Windows Task</i> <i>Scheduler</i> &lt;<b>https://en.wikipedia.org/wiki/Windows_Task_Scheduler</b>&gt; instead, or see <i>this StackOverflow</i> <i>question</i> &lt;<b>https://stackoverflow.com/q/132971/1047040</b>&gt; for alternatives.</p> <h2>HOW IT WORKS</h2>
<p>Every time you run <b>urlwatch(1)</b>, it:</p> <ul> <li>retrieves the output of each job and filters it</li> <li>compares it with the version retrieved the previous time (&quot;diffing&quot;)</li> <li>if it finds any differences, it invokes enabled reporters (e.g. text reporter, e-mail reporter, ...) to notify you of the changes</li>
</ul><h2>JOBS AND FILTERS</h2>
<p>Each website or shell command to be monitored constitutes a &quot;job&quot;.</p>
<p>The instructions for each such job are contained in a config file in the <i>YAML</i> <i>format</i> &lt;<b>https://yaml.org/spec/</b>&gt;. If you have more than one job, you separate them with a line containing only <b>---</b>.</p>
<p>You can edit the job and filter configuration file using:</p> 
<pre>urlwatch --edit
</pre>
<p>If you get an error, set your <b>$EDITOR</b> (or <b>$VISUAL</b>) environment variable in your shell, for example:</p> 
<pre>export EDITOR=/bin/nano
</pre>
<p>While you can edit the YAML file manually, using <b>--edit</b> will do sanity checks before activating the new configuration file.</p> <h3>Kinds of Jobs</h3>
<p>Each job must have exactly one of the following keys, which also defines the kind of job:</p> <ul> <li><b>url</b> retrieves what is served by the web server (HTTP GET by default),</li> <li><b>navigate</b> uses a headless browser to load web pages requiring JavaScript, and</li> <li><b>command</b> runs a shell command.</li>
</ul><p>Each job can have an optional <b>name</b> key to define a user-visible name for the job.</p>
<p>You can then use optional keys to finely control various job's parameters.</p>
<p>See <b>urlwatch-jobs(5)</b> for detailed information on job configuration.</p> <h3>Filters</h3>
<p>You may use the <b>filter</b> key to select one or more <i>Filters</i> to apply to the data after it is retrieved, for example to:</p> <ul> <li>select HTML: <b>css</b>, <b>xpath</b>, <b>element-by-class</b>, <b>element-by-id</b>, <b>element-by-style</b>, <b>element-by-tag</b></li> <li>make HTML more readable: <b>html2text</b>, <b>beautify</b></li> <li>make PDFs readable: <b>pdf2text</b></li> <li>make JSON more readable: <b>format-json</b></li> <li>make iCal more readable: <b>ical2text</b></li> <li>make binary readable: <b>hexdump</b></li> <li>just detect changes: <b>sha1sum</b></li> <li>edit text: <b>grep</b>, <b>grepi</b>, <b>strip</b>, <b>sort</b>, <b>striplines</b></li>
</ul><p>These filters can be chained. As an example, after retrieving an HTML document by using the <b>url</b> key, you can extract a selection with the <b>xpath</b> filter, convert this to text with <b>html2text</b>, use <b>grep</b> to extract only lines matching a specific regular expression, and then <b>sort</b> them:</p> 
<pre>name: &quot;Sample urlwatch job definition&quot;
url: &quot;https://example.dummy/&quot;
https_proxy: &quot;http://dummy.proxy/&quot;
max_tries: 2
filter:
  - xpath: '//section[@role=&quot;main&quot;]'
  - html2text:
      method: pyhtml2text
      unicode_snob: true
      body_width: 0
      inline_links: false
      ignore_links: true
      ignore_images: true
      pad_tables: false
      single_line_break: true
  - grep: &quot;lines I care about&quot;
  - sort:
---
</pre>
<p>See <b>urlwatch-filters(5)</b> for detailed information on filter configuration.</p> <h2>REPORTERS</h2>
<p><i>urlwatch</i> can be configured to do something with its report besides (or in addition to) the default of displaying it on the console.</p>
<p><i>Reporters</i> are configured in the global configuration file:</p> 
<pre>urlwatch --edit-config
</pre>
<p>Examples of reporters:</p> <ul> <li><b>email</b> (using SMTP)</li> <li>email using <b>mailgun</b></li> <li><b>slack</b></li> <li><b>discord</b></li> <li><b>pushbullet</b></li> <li><b>telegram</b></li> <li><b>matrix</b></li> <li><b>pushover</b></li> <li><b>stdout</b></li> <li><b>xmpp</b></li> <li><b>shell</b></li>
</ul><p>See <b>urlwatch-reporters(5)</b> for reporter configuration options.</p> <h2>SEE ALSO</h2>
<p><b>urlwatch(1)</b>, <b>urlwatch-jobs(5)</b>, <b>urlwatch-filters(5)</b>, <b>urlwatch-config(5)</b>, <b>urlwatch-reporters(5)</b>, <b><a href="/docs/linux/man/8-cron/">cron</a>(8)</b></p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
