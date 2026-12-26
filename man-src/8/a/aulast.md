---
title: "aulast(8)"
name: "aulast"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aulast/"
description: "aulast – a program similar to last"
---

<p>aulast – a program similar to last</p> <h2>SYNOPSIS</h2>
<pre><code>aulast [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>aulast</b> is a program that prints out a listing of the last logged in users similarly to the program <b>last</b> and <b>lastb</b>. Aulast searches back through the audit logs or the given audit log file and displays a list of all users logged in (and out) based on the range of time in the audit logs. Names of users and tty’s can be given, in which case aulast will show only those entries matching the arguments.</p>
<p>The pseudo user reboot logs in each time the system is rebooted. Thus last reboot will show a log of all reboots since the log file was created.</p>
<p>The main difference that a user will notice is that <b>aulast</b> print events from oldest to newest, while <b>last</b> prints records from newest to oldest. Also, the audit system is not notified each time a tty or pty is allocated, so you may not see quite as many records indicating users and their tty's.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--bad</b></dt> 
<dd>Report on the bad logins.  </dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages to stderr.  </dd> 
<dt><b>--extract</b></dt> 
<dd>Write raw audit records used to create the displayed report into a file aulast.log in the current working directory.  </dd> 
<dt><b>-f </b><i>file</i></dt> 
<dd>Use the file instead of the audit logs for input.  </dd> 
<dt><b>--proof</b></dt> 
<dd>Print out the audit event serial numbers used to determine the preceding line of the report. A Serial number of 0 is a place holder and not an actual event serial number. The serial numbers can be used to examine the actual audit records in more detail. Also an ausearch query is printed that will let you find the audit records associated with that session.  </dd> 
<dt><b>--stdin</b></dt> 
<dd>Take audit records from stdin. The audit events must be in the raw format.  </dd> 
<dt><b>--tty </b><i>tty</i></dt> 
<dd>Limit the report to a specific tty's activity. The names of ttys can be abbreviated. For example, 0 is the same as tty0.  </dd> 
<dt><b>--user </b><i>name</i></dt> 
<dd>Limit the report to a specific user.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>To see this month's logins
<b>ausearch --start this-month --raw | aulast --stdin</b>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-last/">last</a></b>(1), <b><a href="/docs/linux/man/1-lastb/">lastb</a></b>(1), <b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b><a href="/docs/linux/man/8-aureport/">aureport</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
