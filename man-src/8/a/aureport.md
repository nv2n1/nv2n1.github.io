---
title: "aureport(8)"
name: "aureport"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aureport/"
description: "aureport – a tool that produces summary reports of audit daemon logs"
---

<p>aureport – a tool that produces summary reports of audit daemon logs</p> <h2>SYNOPSIS</h2>
<pre><code>aureport [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>aureport</b> is a tool that produces summary reports of the audit system logs. The aureport utility can also take input from stdin as long as the input is the raw log data. The reports have a column label at the top to help with interpretation of the various fields. Except for the main summary report, all reports have the audit event number. You can subsequently lookup the full event with ausearch <b>-a</b> <i>event number</i>. You may need to specify start &amp; stop times if you get multiple hits. The reports produced by aureport can be used as building blocks for more complicated analysis.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-au</b>, <b>--auth</b></dt> 
<dd>Report about authentication attempts</dd> 
<dt><b>-a</b>, <b>--avc</b></dt> 
<dd>Report about avc messages</dd> 
<dt><b>--comm</b></dt> 
<dd>Report about commands run</dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>Report about config changes</dd> 
<dt><b>-cr</b>, <b>--crypto</b></dt> 
<dd>Report about crypto events</dd> 
<dt><b>--debug</b></dt> 
<dd>Write malformed events that are skipped to stderr.</dd> 
<dt><b>--eoe-timeout</b> <i>seconds</i></dt> 
<dd>Set the end of event parsing timeout. See <b>end_of_event_timeout</b> in <i><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a>(5)</i> for details. Note that setting this value will override any configured value found in /etc/auditd/auditd.conf.</dd> 
<dt><b>-e</b>, <b>--event</b></dt> 
<dd>Report about events</dd> 
<dt><b>--escape</b> <i>option</i></dt> 
<dd>This option determines if the output is escaped to make the content safer for certain uses. The options are <i>raw</i> , <i>tty</i> , <i>shell</i> , and <i>shell_quote</i>. Each mode includes the characters of the preceding mode and escapes more characters. That is to say <i>shell</i> includes all characters escaped by <i>tty</i> and adds more. <i>tty</i> is the default.</dd> 
<dt><b>-f</b>, <b>--file</b></dt> 
<dd>Report about files and af_unix sockets</dd> 
<dt><b>--failed</b></dt> 
<dd>Only select failed events for processing in the reports. The default is both success and failed events.</dd> 
<dt><b>-h</b>, <b>--host</b></dt> 
<dd>Report about hosts</dd> 
<dt><b>--help</b></dt> 
<dd>Print brief command summary</dd> 
<dt><b>-i</b>, <b>--interpret</b></dt> 
<dd>Interpret numeric entities into text. For example, uid is converted to account name. The conversion is done using the current resources of the machine where the search is being run. If you have renamed the accounts, or don't have the same accounts on your machine, you could get misleading results.</dd> 
<dt><b>-if</b>, <b>--input</b> <i>file</i> | <i>directory</i></dt> 
<dd>Use the given <i>file</i> or <i>directory</i> instead of the logs. This is to aid analysis where the logs have been moved to another machine or only part of a log was saved. The path length is limited to 4064 bytes.</dd> 
<dt><b>--input-logs</b></dt> 
<dd>Use the log file location from auditd.conf as input for analysis. This is needed if you are using aureport from a cron job.</dd> 
<dt><b>--integrity</b></dt> 
<dd>Report about integrity events</dd> 
<dt><b>-k</b>, <b>--key</b></dt> 
<dd>Report about audit rule keys</dd> 
<dt><b>-l</b>, <b>--login</b></dt> 
<dd>Report about logins</dd> 
<dt><b>-m</b>, <b>--mods</b></dt> 
<dd>Report about account modifications</dd> 
<dt><b>-ma</b>, <b>--mac</b></dt> 
<dd>Report about Mandatory Access Control (MAC) events</dd> 
<dt><b>-n</b>, <b>--anomaly</b></dt> 
<dd>Report about anomaly events. These events include NIC going into promiscuous mode and programs segfaulting.</dd> 
<dt><b>--node</b> <i>node-name</i></dt> 
<dd>Only select events originating from <i>node name</i> string for processing in the reports. The default is to include all nodes. Multiple nodes are allowed.</dd> 
<dt><b>-nc</b>, <b>--no-config</b></dt> 
<dd>Do not include the CONFIG_CHANGE event. This is particularly useful for the key report because audit rules have key labels in many cases. Using this option gets rid of these false positives.</dd> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>Report about processes</dd> 
<dt><b>-r</b>, <b>--response</b></dt> 
<dd>Report about responses to anomaly events</dd> 
<dt><b>-s</b>, <b>--syscall</b></dt> 
<dd>Report about syscalls</dd> 
<dt><b>--success</b></dt> 
<dd>Only select successful events for processing in the reports. The default is both success and failed events.</dd> 
<dt><b>--summary</b></dt> 
<dd>Run the summary report that gives a total of the elements of the main report. Not all reports have a summary.</dd> 
<dt><b>-t</b>, <b>--log</b></dt> 
<dd>This option will output a report of the start and end times for each log.</dd> 
<dt><b>--tty</b></dt> 
<dd>Report about tty keystrokes</dd> 
<dt><b>-te</b>, <b>--end</b> [<i>end-date</i>] [<i>end-time</i>]</dt> 
<dd>Search for events with time stamps equal to or before the given end time. The format of end time depends on your locale. If the date is omitted, <b>today</b> is assumed. If the time is omitted, <b>now</b> is assumed. Use 24 hour clock time rather than AM or PM to specify time. An example date using the en_US.utf8 locale is 09/03/2009. An example of time is 18:00:00. The date format accepted is influenced by the LC_TIME environmental variable. <p>You may also use the word: <b>now</b>, <b>recent</b>, <b>this-hour</b>, <b>boot</b>, <b>today</b>, <b>yesterday</b>, <b>this-week</b>, <b>week-ago</b>, <b>this-month</b>, <b>this-year</b>. <b>Now</b> means starting now. <b>Recent</b> is 10 minutes ago. <b>Boot</b> means the time of day to the second when the system last booted. <b>Today</b> means now. <b>Yesterday</b> is 1 second after midnight the previous day. <b>This-week</b> means starting 1 second after midnight on day 0 of the week determined by your locale (see <b>localtime</b>). <b>Week-ago</b> means 1 second after midnight exactly 7 days ago. <b>This-month</b> means 1 second after midnight on day 1 of the month. <b>This-year</b> means the 1 second after midnight on the first day of the first month.</p> </dd> 
<dt><b>-tm</b>, <b>--terminal</b></dt> 
<dd>Report about terminals</dd> 
<dt><b>-ts</b>, <b>--start</b> [<i>start-date</i>] [<i>start-time</i>]</dt> 
<dd>Search for events with time stamps equal to or after the given end time. The format of end time depends on your locale. If the date is omitted, <b>today</b> is assumed. If the time is omitted, <b>midnight</b> is assumed. Use 24 hour clock time rather than AM or PM to specify time. An example date using the en_US.utf8 locale is 09/03/2009. An example of time is 18:00:00. The date format accepted is influenced by the LC_TIME environmental variable. <p>You may also use the word: <b>now</b>, <b>recent</b>, <b>this-hour</b>, <b>boot</b>, <b>today</b>, <b>yesterday</b>, <b>this-week</b>, <b>week-ago</b>, <b>this-month</b>, <b>this-year</b>. <b>Boot</b> means the time of day to the second when the system last booted. <b>Today</b> means starting at 1 second after midnight. <b>Recent</b> is 10 minutes ago. <b>Yesterday</b> is 1 second after midnight the previous day. <b>This-week</b> means starting 1 second after midnight on day 0 of the week determined by your locale (see <b>localtime</b>). <b>Week-ago</b> means starting 1 second after midnight exactly 7 days ago. <b>This-month</b> means 1 second after midnight on day 1 of the month. <b>This-year</b> means the 1 second after midnight on the first day of the first month.</p> </dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Report about users</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version and exit</dd> 
<dt><b>--virt</b></dt> 
<dd>Report about Virtualization events</dd> 
<dt><b>-x</b>, <b>--executable</b></dt> 
<dd>Report about executables  </dd>
</dl> <h2>NOTE</h2>
<p>The boot time option is a convenience function and has limitations. The time it calculates is based on time now minus /proc/uptime. If after boot the system clock has been adjusted, perhaps by ntp, then the calculation may be wrong. In that case you'll need to fully specify the time. You can check the time it would use by running:</p>
<p>date -d &quot;`cut -f1 -d. /proc/uptime` seconds ago&quot;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8), <b><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a></b>(5).</p>
