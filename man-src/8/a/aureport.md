---
title: "aureport(8)"
name: "aureport"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aureport/"
description: "aureport – a tool that produces summary reports of audit daemon logs"
---

<p>aureport &#8211; a tool that produces summary reports of audit daemon logs</p>
<h2>Synopsis</h2>
<p><code>aureport</code> [<i>options</i>]</p>
<h2>Description</h2>
<p><code>aureport</code> is a tool that produces summary reports of the audit system logs. The aureport utility can also take input from stdin as long as the input is the raw log data. The reports have a column label at the top to help with interpretation of the various fields. Except for the main summary report, all reports have the audit event number. You can subsequently lookup the full event with ausearch <code>-a</code> <i>event number</i>. You may need to specify start &amp; stop times if you get multiple hits. The reports produced by aureport can be used as building blocks for more complicated analysis. </p>
<h2>Options</h2>
<dl>
<dt><code>-au</code>,&nbsp;<code>--auth</code></dt>
<dd>Report about authentication attempts</dd>
<dt><code>-a</code>,&nbsp;<code>--avc</code></dt>
<dd>Report about avc messages</dd>
<dt><code>--comm</code></dt>
<dd>Report about commands run</dd>
<dt><code>-c</code>,&nbsp;<code>--config</code></dt>
<dd>Report about config changes</dd>
<dt><code>-cr</code>,&nbsp;<code>--crypto</code></dt>
<dd>Report about crypto events</dd>
<dt><code>-e</code>,&nbsp;<code>--event</code></dt>
<dd>Report about events</dd>
<dt><code>--escape</code>&nbsp;<i>option</i></dt>
<dd>This option determines if the output is escaped to make the content safer for certain uses. The options are <i>raw</i> , <i>tty</i> , <i>shell</i> , and <i>shell_quote</i>. Each mode includes the characters of the preceding mode and escapes more characters. That is to say <i>shell</i> includes all characters escaped by <i>tty</i> and adds more. <i>tty</i> is the default.</dd>
<dt><code>-f</code>,&nbsp;<code>--file</code></dt>
<dd>Report about files and af_unix sockets</dd>
<dt><code>--failed</code></dt>
<dd>Only select failed events for processing in the reports. The default is both success and failed events.</dd>
<dt><code>-h</code>,&nbsp;<code>--host</code></dt>
<dd>Report about hosts</dd>
<dt><code>--help</code></dt>
<dd>Print brief command summary</dd>
<dt><code>-i</code>,&nbsp;<code>--interpret</code></dt>
<dd>Interpret numeric entities into text. For example, uid is converted to account name. The conversion is done using the current resources of the machine where the search is being run. If you have renamed the accounts, or don&#8217;t have the same accounts on your machine, you could get misleading results.</dd>
<dt><code>-if</code>,&nbsp;<code>--input</code>&nbsp;<i>file</i>&nbsp;|&nbsp;<i>directory</i></dt>
<dd>Use the given <i>file</i> or <i>directory</i> instead of the logs. This is to aid analysis where the logs have been moved to another machine or only part of a log was saved.</dd>
<dt><code>--input-logs</code></dt>
<dd>Use the log file location from auditd.conf as input for analysis. This is needed if you are using aureport from a cron job.</dd>
<dt><code>--integrity</code></dt>
<dd>Report about integrity events</dd>
<dt><code>-k</code>,&nbsp;<code>--key</code></dt>
<dd>Report about audit rule keys</dd>
<dt><code>-l</code>,&nbsp;<code>--login</code></dt>
<dd>Report about logins</dd>
<dt><code>-m</code>,&nbsp;<code>--mods</code></dt>
<dd>Report about account modifications</dd>
<dt><code>-ma</code>,&nbsp;<code>--mac</code></dt>
<dd>Report about Mandatory Access Control (MAC) events</dd>
<dt><code>-n</code>,&nbsp;<code>--anomaly</code></dt>
<dd>Report about anomaly events. These events include NIC going into promiscuous mode and programs segfaulting.</dd>
<dt><code>--node</code>&nbsp;<i>node-name</i></dt>
<dd>Only select events originating from <i>node name</i> string for processing in the reports. The default is to include all nodes. Multiple nodes are allowed.</dd>
<dt><code>-nc</code>,&nbsp;<code>--no-config</code></dt>
<dd>Do not include the CONFIG_CHANGE event. This is particularly useful for the key report because audit rules have key labels in many cases. Using this option gets rid of these false positives.</dd>
<dt><code>-p</code>,&nbsp;<code>--pid</code></dt>
<dd>Report about processes</dd>
<dt><code>-r</code>,&nbsp;<code>--response</code></dt>
<dd>Report about responses to anomaly events</dd>
<dt><code>-s</code>,&nbsp;<code>--syscall</code></dt>
<dd>Report about syscalls</dd>
<dt><code>--success</code></dt>
<dd>Only select successful events for processing in the reports. The default is both success and failed events.</dd>
<dt><code>--summary</code></dt>
<dd>Run the summary report that gives a total of the elements of the main report. Not all reports have a summary.</dd>
<dt><code>-t</code>,&nbsp;<code>--log</code></dt>
<dd>This option will output a report of the start and end times for each log.</dd>
<dt><code>--tty</code></dt>
<dd>Report about tty keystrokes</dd>
<dt><code>-te</code>,&nbsp;<code>--end</code>&nbsp;[<i>end-date</i>]&nbsp;[<i>end-time</i>]</dt>
<dd>Search for events with time stamps equal to or before the given end time. The format of end time depends on your locale. If the date is omitted, <code>today</code> is assumed. If the time is omitted, <code>now</code> is assumed. Use 24 hour clock time rather than AM or PM to specify time. An example date using the en_US.utf8 locale is 09/03/2009. An example of time is 18:00:00. The date format accepted is influenced by the LC_TIME environmental variable. </dd>
<p> You may also use the word: <code>now</code>, <code>recent</code>, <code>boot</code>, <code>today</code>, <code>yesterday</code>, <code>this-week</code>, <code>week-ago</code>, <code>this-month</code>, <code>this-year</code>. <code>Now</code> means starting now. <code>Recent</code> is 10 minutes ago. <code>Boot</code> means the time of day to the second when the system last booted. <code>Today</code> means now. <code>Yesterday</code> is 1 second after midnight the previous day. <code>This-week</code> means starting 1 second after midnight on day 0 of the week determined by your locale (see <code>localtime</code>). <code>Week-ago</code> means 1 second after midnight exactly 7 days ago. <code>This-month</code> means 1 second after midnight on day 1 of the month. <code>This-year</code> means the 1 second after midnight on the first day of the first month.</p>
<dt><code>-tm</code>,&nbsp;<code>--terminal</code></dt>
<dd>Report about terminals</dd>
<dt><code>-ts</code>,&nbsp;<code>--start</code>&nbsp;[<i>start-date</i>]&nbsp;[<i>start-time</i>]</dt>
<dd>Search for events with time stamps equal to or after the given end time. The format of end time depends on your locale. If the date is omitted, <code>today</code> is assumed. If the time is omitted, <code>midnight</code> is assumed. Use 24 hour clock time rather than AM or PM to specify time. An example date using the en_US.utf8 locale is 09/03/2009. An example of time is 18:00:00. The date format accepted is influenced by the LC_TIME environmental variable. </dd>
<p> You may also use the word: <code>now</code>, <code>recent</code>, <code>boot</code>, <code>today</code>, <code>yesterday</code>, <code>this-week</code>, <code>week-ago</code>, <code>this-month</code>, <code>this-year</code>. <code>Boot</code> means the time of day to the second when the system last booted. <code>Today</code> means starting at 1 second after midnight. <code>Recent</code> is 10 minutes ago. <code>Yesterday</code> is 1 second after midnight the previous day. <code>This-week</code> means starting 1 second after midnight on day 0 of the week determined by your locale (see <code>localtime</code>). <code>Week-ago</code> means starting 1 second after midnight exactly 7 days ago. <code>This-month</code> means 1 second after midnight on day 1 of the month. <code>This-year</code> means the 1 second after midnight on the first day of the first month.</p>
<dt><code>-u</code>,&nbsp;<code>--user</code></dt>
<dd>Report about users</dd>
<dt><code>-v</code>,&nbsp;<code>--version</code></dt>
<dd>Print the version and exit</dd>
<dt><code>--virt</code></dt>
<dd>Report about Virtualization events</dd>
<dt><code>-x</code>,&nbsp;<code>--executable</code></dt>
<dd>Report about executables </dd>
</dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-ausearch/">ausearch</a></code>(8), <code><a href="/docs/linux/man/8-auditd/">auditd</a></code>(8). </p>
