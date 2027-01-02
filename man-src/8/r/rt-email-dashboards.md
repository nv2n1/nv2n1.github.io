---
title: "rt-email-dashboards(8)"
name: "rt-email-dashboards"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-email-dashboards/"
description: "rt-email-dashboards – Send email dashboards"
---

<p>rt-email-dashboards – Send email dashboards</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-email-dashboards [options]</code></pre><h2>DESCRIPTION</h2>
<p>This tool will send users email based on how they have subscribed to dashboards. A dashboard is a set of saved searches, the subscription controls how often that dashboard is sent and how it's displayed.</p>
<p>Each subscription has an hour, and possibly day of week or day of month. These are taken to be in the user's timezone if available, UTC otherwise.</p> <h2>SETUP</h2>
<p>You'll need to have cron run this script every hour. Here's an example crontab entry to do this.</p>

<pre>    0 * * * * /usr/sbin/rt-email-dashboards
</pre>
<p>This will run the script every hour on the hour. This may need some further tweaking to be run as the correct user.</p> <h2>OPTIONS</h2>
<p>This tool supports a few options. Most are for debugging.</p>
<dl> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Display this documentation</dd> 
<dt>--dryrun</dt> 
<dd>Figure out which dashboards would be sent, but don't actually generate or email any of them</dd> 
<dt>--dashboards DASHBOARD_IDS</dt> 
<dd>Only check specified dashboards(comma-separated IDs).</dd> 
<dt>--time SECONDS</dt> 
<dd>Instead of using the current time to figure out which dashboards should be sent, use SECONDS (usually since midnight Jan 1st, 1970, so 1192216018 would be Oct 12 19:06:58 GMT 2007).</dd> 
<dt>--epoch SECONDS</dt> 
<dd>Backwards-compatible for --time SECONDS.</dd> 
<dt>--all</dt> 
<dd>Ignore subscription frequency when considering each dashboard (should only be used with --dryrun for testing and debugging)</dd> 
<dt>--user User NAME or ID</dt> 
<dd>Only check the specified user's subscriptions</dd> 
<dt>--recipient User NAME or EMAIL or ID</dt> 
<dd>Only send emails to the specified user. Can be specified multiple times to send multiple emails, e.g.  <pre>    --recipient alice@example.com --recipient bob@example.com
    </pre> <p>This is mostly useful for testing, especially dashboard issues seen only by a specific user. For typical dashboard emails, set recipients via the subscription settings in the web UI.</p> </dd> 
<dt>--log LEVEL</dt> 
<dd>Adjust LogToSTDERR config option</dd> 
<dt>--statement-log LEVEL</dt> 
<dd>Log any SQL queries produced at the specified log level. This works similar to the $StatementLog option in the main RT config file.</dd>
</dl>
