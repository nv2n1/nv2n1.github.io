---
title: "urlwatch(1)"
name: "urlwatch"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urlwatch/"
description: "urlwatch – Monitor webpages and command output for changes"
---

<p>urlwatch – Monitor webpages and command output for changes</p> <h2>SYNOPSIS</h2>
<pre><code>urlwatch [options] [JOB ...]</code></pre><h2>DESCRIPTION</h2>
<p>urlwatch is intended to help you watch changes in webpages and get notified (via e-mail, in your terminal or through various third party services) of any changes. The change notification will include the URL that has changed and a unified diff of what has changed.</p>
<p>See <b>urlwatch-intro(7)</b> for a quick start guide and tutorial, and <b>urlwatch-cookbook(7)</b> for usage recipes and tricks.</p>
<p>This manpage describes the CLI tool.</p> <dl> 
<dt><b>positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>JOB</b></dt> 
<dd>indexes or tags of job(s) to run. If --tags is set, each JOB is a tag, if not, each JOB is an index numbered according to the --list command.</dd>
</dl>
<dl> 
<dt><b>optional arguments:</b></dt> 

</dl> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--tags</b></dt> 
<dd>use tags instead of indexes to select jobs to run</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>show debug output</dd>
</dl>
<dl> 
<dt><b>files and directories:</b></dt> 

</dl> <dl> 
<dt><b>--urls</b><i> FILE</i></dt> 
<dd>read job list (URLs) from FILE</dd> 
<dt><b>--config</b><i> FILE</i></dt> 
<dd>read configuration from FILE</dd> 
<dt><b>--hooks</b><i> FILE</i></dt> 
<dd>use FILE as hooks.py module</dd> 
<dt><b>--cache</b><i> FILE</i></dt> 
<dd>use FILE as cache database</dd>
</dl>
<dl> 
<dt><b>Authentication:</b></dt> 

</dl> <dl> 
<dt><b>--smtp-login</b></dt> 
<dd>Enter password for SMTP (store in keyring)</dd> 
<dt><b>--xmpp-login</b></dt> 
<dd>Enter password for XMPP (store in keyring)</dd> 
<dt><b>--telegram-chats</b></dt> 
<dd>List telegram chats the bot is joined to</dd> 
<dt><b>--test-reporter</b><i> REPORTER</i></dt> 
<dd>Send a test notification</dd>
</dl>
<dl> 
<dt><b>job list management:</b></dt> 

</dl> <dl> 
<dt><b>--list</b></dt> 
<dd>list jobs</dd> 
<dt><b>--add</b><i> JOB</i></dt> 
<dd>add job (key1=value1,key2=value2,...)</dd> 
<dt><b>--delete</b><i> JOB</i></dt> 
<dd>delete job by location or index</dd> 
<dt><b>--enable</b><i> JOB</i></dt> 
<dd>enable job by location or index</dd> 
<dt><b>--disable</b><i> JOB</i></dt> 
<dd>delete job by location or index</dd>
</dl>

<dl> 
<dt><b>--change_location JOB NEW_LOCATION</b></dt> 
<dd>change the location of an existing job by location or index</dd>
</dl>

<dl> 
<dt><b>--test-filter</b><i> JOB</i></dt> 
<dd>test filter output of job by location or index</dd> 
<dt><b>--test-diff-filter</b><i> JOB</i></dt> 
<dd>test diff filter output of job by location or index (needs at least 2 snapshots)</dd> 
<dt><b>--dump-history</b><i> JOB</i></dt> 
<dd>dump historical cached data for a job</dd>
</dl>
<dl> 
<dt><b>interactive commands ($EDITOR/$VISUAL):</b></dt> 

</dl> <dl> 
<dt><b>--edit</b></dt> 
<dd>edit URL/job list</dd> 
<dt><b>--edit-config</b></dt> 
<dd>edit configuration file</dd> 
<dt><b>--edit-hooks</b></dt> 
<dd>edit hooks script</dd>
</dl>
<dl> 
<dt><b>miscellaneous:</b></dt> 

</dl> <dl> 
<dt><b>--features</b></dt> 
<dd>list supported jobs/filters/reporters</dd> 
<dt><b>--gc-cache</b><i> RETAIN_LIMIT</i></dt> 
<dd>remove old cache entries, keeping the latest RETAIN_LIMIT (default: 1)</dd>
</dl>
<h2>FILES</h2> <dl> 
<dt><b><b>$XDG_CONFIG_HOME/urlwatch/urls.yaml</b></b></dt> 
<dd>Configured job and filter list, see <b>urlwatch-jobs(5)</b> and <b>urlwatch-filters(5)</b></dd> 
<dt><b><b>$XDG_CONFIG_HOME/urlwatch/urlwatch.yaml</b></b></dt> 
<dd>Global and reporter settings, see <b>urlwatch-config(5)</b> and <b>urlwatch-reporters(5)</b></dd> 
<dt><b><b>$XDG_CONFIG_HOME/urlwatch/hooks.py</b></b></dt> 
<dd>A Python 3 module that can implement new job types, filters and reporters</dd> 
<dt><b><b>$XDG_CACHE_HOME/urlwatch/cache.db</b></b></dt> 
<dd>A SQLite 3 database (minidb) that contains the state history of jobs (for diffing)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>urlwatch-intro(7)</b>, <b>urlwatch-cookbook(7)</b>, <b>urlwatch-deprecated(7)</b>, <b>urlwatch-jobs(5)</b>, <b>urlwatch-filters(5)</b>, <b>urlwatch-config(5)</b>, <b>urlwatch-reporters(5)</b></p> <h2>AUTHOR</h2>
<p>Thomas Perl &lt;<i>https://thp.io/</i>&gt;</p> <h2>BUG TRACKER</h2>
<p><i>https://github.com/thp/urlwatch/issues</i></p> <h2>WEBSITE</h2>
<p><i>https://thp.io/2008/urlwatch/</i></p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
