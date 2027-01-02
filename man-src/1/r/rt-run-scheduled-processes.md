---
title: "rt-run-scheduled-processes(1)"
name: "rt-run-scheduled-processes"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rt-run-scheduled-processes/"
description: "rt-run-scheduled-processes – Run scheduled processes for Request Tracker them"
---

<p>rt-run-scheduled-processes – Run scheduled processes for Request Tracker them</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-run-scheduled-processes [options]</code></pre><h2>DESCRIPTION</h2>
<p>This tool will find any scheduled processes that are scheduled and run them.</p>
<p>Each scheduled process has a minute and hour, and possibly day of week or day of month. These are taken to be in the RT server timezone.</p> <h2>SETUP</h2>
<p>You'll need to have cron run this script every 15 minutes. Here's an example crontab entry to do this.</p>

<pre>    */15 * * * * /usr/bin/rt-run-scheduled-processes
</pre>
<p>This will run the script every 15 minutes, every hour. This may need some further tweaking to be run as the correct user.</p> <h2>OPTIONS</h2>
<p>This tool supports a few options. Most are for debugging.</p>
<dl> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Display this documentation</dd> 
<dt>--dryrun</dt> 
<dd>Figure out which scheduled processes would be run, but don't actually run them</dd> 
<dt>--time SECONDS</dt> 
<dd>Instead of using the current time to figure out which scheduled processes should be run, use SECONDS (usually since midnight Jan 1st, 1970, so 1192216018 would be Oct 12 19:06:58 GMT 2007).</dd> 
<dt>--all</dt> 
<dd>Ignore scheduled process frequency when considering each scheduled process. This will run all enabled scheduled processes.</dd> 
<dt>--log LEVEL</dt> 
<dd>Adjust LogToSTDERR config option</dd>
</dl>
