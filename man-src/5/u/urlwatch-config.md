---
title: "urlwatch-config(5)"
name: "urlwatch-config"
section: "5"
letter: "u"
url: "/docs/linux/man/5-urlwatch-config/"
description: "urlwatch-config – Configuration of urlwatch behavior"
---

<p>urlwatch-config – Configuration of urlwatch behavior</p> <h2>SYNOPSIS</h2>
<pre><code>urlwatch --edit-config</code></pre><h2>DESCRIPTION</h2>
<p>The global configuration for urlwatch contains basic settings for the generic behavior of urlwatch as well as the <i>Reporters</i>.</p> <h2>DISPLAY</h2>
<p>In addition to always reporting changes (which is the whole point of urlwatch), urlwatch by default reports newly-added (<b>new</b>) pages and errors (<b>error</b>). You can change this behavior in the <b>display</b> section of the configuration:</p> 
<pre>display:
  new: true
  error: true
  unchanged: false
  empty-diff: true
</pre>
<p>If you set <b>unchanged</b> to <b>true</b>, urlwatch will always report all pages that are checked but have not changed.</p>
<p>The <b>empty-diff</b> settings control what happens if a page is <b>changed</b>, but due to e.g. a <b>diff_filter</b> the diff is reduced to the empty string. If set to <b>true</b>, urlwatch will report an (empty) change. If set to <b>false</b>, the change will not be included in the report.</p> <h3>Filter changes are not applied for <b>unchanged</b></h3>
<p>Due to the way the filtered output is stored, <b>unchanged</b> will always report the old contents with the filters at the time of retrieval, meaning that any changes you do to the <b>filter</b> of a job will not be visible in the <b>unchanged</b> report. When the page changes, the new filter will be applied.</p>
<p>For this reason, <b>unchanged</b> cannot be used to test filters, you should use the <b>--test-filter</b> command line option to apply your current filter to the current page contents.</p> <h2>REPORTERS</h2>
<p>&quot;Reporters&quot; are the modules that deliver notifications through their respective medium when they are enabled through the configuration file.</p>
<p>See <b>urlwatch-reporters(5)</b> for reporter-specific options.</p>
<p>In addition to the reporter-specific options, all reporters support these options:</p> <ul> <li><b>enabled</b>: <i>[bool]</i> Activate the reporter. (default: False)</li> <li><b>separate</b>: <i>[bool]</i> Send a report for each job rather than a combined report for all jobs. (default: False)</li>
</ul><p>Reporters are implemented in a hierarchy, such that these common configuration settings will apply to all descendent reporters:</p> 
<pre>html
text
├───stdout
├───email
├───ifttt
├───webservice
│   ├───pushover
│   └───pushbullet
├───mailgun
├───telegram
├───slack
│   └───mattermost
├───discord
├───xmpp
├───prowl
└───shell
markdown
├───matrix
└───gotify
</pre>
<p><b>NOTE:</b></p> <p>Setting the <i>email</i> reporter's <i>html</i> option to <i>true</i> will cause it to inherit from the <i>html</i> configuration.</p><p>Here is an example configuration that reports on standard output in color, as well as HTML e-mail using <b>sendmail</b>:</p> 
<pre>report:
  text:
    details: true
    footer: true
    line_length: 75
  html:
    diff: unified
    separate: true
  email:
    enabled: true
    method: sendmail
    sendmail:
        path: /usr/sbin/sendmail
    from: 'urlwatch@example.org'
    to: 'you@example.org'
    html: true
    subject: '{count} changes: {jobs}'
  stdout:
    color: true
    enabled: true
</pre>
<p>Any reporter-specific configuration must be below the <b>report</b> key in the configuration.</p> <h2>JOB DEFAULTS</h2>
<p>If you want to change some settings for all your jobs, edit the <b>job_defaults</b> section in your config file:</p> 
<pre>job_defaults:
  all:
    diff_tool: wdiff
  url:
    ignore_connection_errors: true
</pre>
<p>The above config file sets all jobs to use <b>wdiff</b> as diff tool, and all <b>url</b> jobs to ignore connection errors.</p>
<p>The possible sub-keys to <b>job_defaults</b> are:</p> <ul> <li><b>all</b>: Applies to all your jobs, independent of its kind</li> <li><b>shell</b>: Applies only to <b>shell</b> jobs (with key <b>command</b>)</li> <li><b>url</b>: Applies only to <b>url</b> jobs (with key <b>url</b>)</li> <li><b>browser</b>: Applies only to <b>browser</b> jobs (with key <b>navigate</b>)</li>
</ul><p>See <i>Jobs</i> about the different job kinds and what the possible keys are.</p> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/urlwatch/urlwatch.yaml</b></p> <h2>SEE ALSO</h2>
<p><b>urlwatch(1)</b>, <b>urlwatch-reporters(5)</b>, <b>urlwatch-intro(7)</b>, <b>urlwatch-cookbook(7)</b></p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
