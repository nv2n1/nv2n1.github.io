---
title: "analysis.cfg(5)"
name: "analysis-cfg"
section: "5"
letter: "a"
url: "/docs/linux/man/5-analysis-cfg/"
description: "analysis.cfg – Configuration file for the xymond_client module"
---

<p>analysis.cfg – Configuration file for the xymond_client module</p>
 <h2>SYNOPSIS</h2>
<pre><code>~Xymon/server/etc/analysis.cfg</code></pre><h2>DESCRIPTION</h2>
<p>The analysis.cfg file controls what color is assigned to the status-messages that are generated from the Xymon client data - typically the cpu, disk, memory, procs- and msgs-columns. Color is decided on the basis of some <b>settings</b> defined in this file; settings apply to specific hosts through a set of <b>rules</b>.</p>
<p>Note: This file is only used on the Xymon server - it is not used by the Xymon client, so there is no need to distribute it to your client systems.</p>
 <h2>FILE FORMAT</h2>
<p>Blank lines and lines starting with a hash mark (#) are treated as comments and ignored.</p>

 <h2>CPU STATUS COLUMN SETTINGS</h2>
<p><b>LOAD warnlevel paniclevel</b></p>
<p>If the system load exceeds &quot;warnlevel&quot; or &quot;paniclevel&quot;, the &quot;cpu&quot; status will go yellow or red, respectively. These are decimal numbers.</p>
<p>Defaults: warnlevel=5.0, paniclevel=10.0</p>
<p><b>UP bootlimit toolonglimit [color]</b></p>
<p>The cpu status goes yellow/red if the system has been up for less than &quot;bootlimit&quot; time, or longer than &quot;toolonglimit&quot;. The time is in minutes, or you can add h/d/w for hours/days/weeks - eg. &quot;2h&quot; for two hours, or &quot;4w&quot; for 4 weeks.</p>
<p>Defaults: bootlimit=1h, toolonglimit=-1 (infinite), color=yellow.</p>

<p><b>CLOCK max.offset [color]</b></p>
<p>The cpu status goes yellow/red if the system clock on the client differs more than &quot;max.offset&quot; seconds from that of the Xymon server. Note that this is not a particularly accurate test, since it is affected by network delays between the client and the server, and the load on both systems. You should therefore not rely on this being accurate to more than +/- 5 seconds, but it will let you catch a client clock that goes completely wrong. The default is NOT to check the system clock. <br/> <b>NOTE:</b> Correct operation of this test obviously requires that the system clock of the Xymon server is correct. You should therefore make sure that the Xymon server is synchronized to the real clock, e.g. by using NTP.</p>

<p>Example: Go yellow if the load average exceeds 5, and red if it exceeds 10. Also, go yellow for 10 minutes after a reboot, and after 4 weeks uptime. Finally, check that the system clock is at most 15 seconds offset from the clock of the Xymon system and go red if that is exceeded.</p>
<dl> 
 
<dd> <pre>LOAD 5 10
UP 10m 4w yellow
CLOCK 15 red</pre> </dd>
</dl> <h2>DISK STATUS COLUMN SETTINGS</h2>
<p><b>DISK filesystem warnlevel paniclevel</b> <br/> <b>DISK filesystem IGNORE</b> <br/> <b>INODE filesystem warnlevel paniclevel</b> <br/> <b>INODE filesystem IGNORE</b></p>
<p>If the utilization of &quot;filesystem&quot; is reported to exceed &quot;warnlevel&quot; or &quot;paniclevel&quot;, the &quot;disk&quot; status will go yellow or red, respectively. &quot;warnlevel&quot; and &quot;paniclevel&quot; are either the percentage used, or the space available as reported by the local &quot;df&quot; command on the host. For the latter type of check, the &quot;warnlevel&quot; must be followed by the letter &quot;U&quot;, e.g. &quot;1024U&quot;.</p>
<p>The special keyword &quot;IGNORE&quot; causes this filesystem to be ignored completely, i.e. it will not appear in the &quot;disk&quot; status column and it will not be tracked in a graph. This is useful for e.g. removable devices, backup-disks and similar hardware.</p>
<p>&quot;filesystem&quot; is the mount-point where the filesystem is mounted, e.g. &quot;/usr&quot; or &quot;/home&quot;. A filesystem-name that begins with &quot;%&quot; is interpreted as a Perl-compatible regular expression; e.g. &quot;%^/oracle.*/&quot; will match any filesystem whose mountpoint begins with &quot;/oracle&quot;.</p>
<p>&quot;INODE&quot; works identical to &quot;DISK&quot;, but uses the count of i-nodes in the filesystem instead of the amount of disk space.</p>
<p>Defaults DISK: warnlevel=90%, paniclevel=95% Defaults INODE: warnlevel=70%, paniclevel=90%</p>

 <h2>MEMORY STATUS COLUMN SETTINGS</h2>
<p><b>MEMPHYS warnlevel paniclevel</b> <br/> <b>MEMACT warnlevel paniclevel</b> <br/> <b>MEMSWAP warnlevel paniclevel</b></p>
<p>If the memory utilization exceeds the &quot;warnlevel&quot; or &quot;paniclevel&quot;, the &quot;memory&quot; status will change to yellow or red, respectively. Note: The words &quot;PHYS&quot;, &quot;ACT&quot; and &quot;SWAP&quot; are also recognized.</p>
<p>Example: Go yellow if more than 20% swap is used, and red if more than 40% swap is used or the actual memory utilisation exceeds 90%. Don't alert on physical memory usage.</p>
<dl> 
 
<dd> <pre>MEMSWAP 20 40
MEMACT 90 90
MEMPHYS 101 101</pre> </dd>
</dl>
<p>Defaults:</p>
<dl> 
 
<dd> <pre>MEMPHYS warnlevel=100 paniclevel=101 (i.e. it will never go red).
MEMSWAP warnlevel=50 paniclevel=80
MEMACT  warnlevel=90 paniclevel=97</pre> </dd>
</dl> <h2>PROCS STATUS COLUMN SETTINGS</h2>
<p><b>PROC processname minimumcount maximumcount color [TRACK=id] [TEXT=text]</b></p>
<p>The &quot;ps&quot; listing sent by the client will be scanned for how many processes containing &quot;processname&quot; are running, and this is then matched against the min/max settings defined here. If the running count is outside the thresholds, the color of the &quot;procs&quot; status changes to &quot;color&quot;.</p>
<p>To check for a process that must NOT be running: Set minimum and maximum to 0.</p>
<p>&quot;processname&quot; can be a simple string, in which case this string must show up in the &quot;ps&quot; listing as a command. The scanner will find a ps-listing of e.g. &quot;/usr/sbin/cron&quot; if you only specify &quot;processname&quot; as &quot;cron&quot;. &quot;processname&quot; can also be a Perl-compatiable regular expression, e.g. &quot;%java.*inst[0123]&quot; can be used to find entries in the ps-listing for &quot;java -Xmx512m inst2&quot; and &quot;java -Xmx256 inst3&quot;. In that case, &quot;processname&quot; must begin with &quot;%&quot; followed by the regular expression. Note that Xymon defaults to case-insensitive pattern matching; if that is not what you want, put &quot;(?-i)&quot; between the &quot;%&quot; and the regular expression to turn this off. E.g. &quot;%(?-i)HTTPD&quot; will match the word HTTPD only when it is upper-case. <br/> If &quot;processname&quot; contains whitespace (blanks or TAB), you must enclose the full string in double quotes - including the &quot;%&quot; if you use regular expression matching. E.g.</p>
<p> <br/> PROC &quot;%xymond_channel --channel=data.*xymond_rrd&quot; 1 1 yellow</p>
<p>or</p>
<p> <br/> PROC &quot;java -DCLASSPATH=/opt/java/lib&quot; 2 5</p>
<p>You can have multiple &quot;PROC&quot; entries for the same host, all of the checks are merged into the &quot;procs&quot; status and the most severe check defines the color of the status.</p>
<p>The optional <b>TRACK=id</b> setting causes Xymon to track the number of processes found in an RRD file, and put this into a graph which is shown on the &quot;procs&quot; status display. The <b>id</b> setting is a simple text string which will be used as the legend for the graph, and also as part of the RRD filename. It is recommended that you use only letters and digits for the ID. <br/> Note that the process counts which are tracked are only performed once when the client does a poll cycle - i.e. the counts represent snapshots of the system state, not an average value over the client poll cycle. Therefore there may be peaks or dips in the actual process counts which will not show up in the graphs, because they happen while the Xymon client is not doing any polling.</p>
<p>The optional <b>TEXT=text</b> setting is used in the summary of the &quot;procs&quot; status. Normally, the summary will show the &quot;processname&quot; to identify the process and the related count and limits. But this may be a regular expression which is not easily recognizable, so if defined, the <b>text</b> setting string will be used instead. This only affects the &quot;procs&quot; status display - it has no effect on how the rule counts or recognizes processes in the &quot;ps&quot; output.</p>
<p>Example: Check that &quot;cron&quot; is running: <br/> PROC cron</p>
<p>Example: Check that at least 5 &quot;httpd&quot; processes are running, but not more than 20: <br/> PROC httpd 5 20</p>
<p>Defaults: <br/> mincount=1, maxcount=-1 (unlimited), color=&quot;red&quot;. <br/> Note that no processes are checked by default.</p>
 <h2>MSGS STATUS COLUMN SETTINGS</h2>
<p><b>LOG logfilename pattern [COLOR=color] [IGNORE=excludepattern] [OPTIONAL]</b></p>
<p>The Xymon client extracts interesting lines from one or more logfiles - see the <i>client-local.cfg(5)</i> man-page for information about how to configure which logs a client should look at.</p>
<p>The <b>LOG</b> setting determine how these extracts of log entries are processed, and what warnings or alerts trigger as a result.</p>
<p>&quot;logfilename&quot; is the name of the logfile. Only logentries from this filename will be matched against this rule. Note that &quot;logfilename&quot; can be a regular expression (if prefixed with a '%' character).</p>
<p>&quot;pattern&quot; is a string or regular expression. If the logfile data matches &quot;pattern&quot;, it will trigger the &quot;msgs&quot; column to change color. If no &quot;color&quot; parameter is present, the default is to go &quot;red&quot; when the pattern is matched. To match against a regular expression, &quot;pattern&quot; must begin with a '%' sign - e.g &quot;%WARNING|NOTICE&quot; will match any lines containing either of these two words. Note that Xymon defaults to case-insensitive pattern matching; if that is not what you want, put &quot;(?-i)&quot; between the &quot;%&quot; and the regular expression to turn this off. E.g. &quot;%(?-i)WARNING&quot; will match the word WARNING only when it is upper-case.</p>
<p>&quot;excludepattern&quot; is a string or regular expression that can be used to filter out any unwanted strings that happen to match &quot;pattern&quot;.</p>
<p>The <b>OPTIONAL</b> keyword causes the check to be skipped if the logfile does not exist.</p>
<p>Example: Trigger a red alert when the string &quot;ERROR&quot; appears in the &quot;/var/log/syslog&quot; file: <br/> LOG /var/log/syslog ERROR</p>
<p>Example: Trigger a yellow warning on all occurrences of the word &quot;WARNING&quot; or &quot;NOTICE&quot; in the &quot;daemon.log&quot; file, except those from the &quot;lpr&quot; system: <br/> LOG /var/log/daemon.log %WARNING|NOTICE COLOR=yellow IGNORE=lpr</p>
<p>Defaults: <br/> color=&quot;red&quot;, no &quot;excludepattern&quot;.</p>
<p>Note that no logfiles are checked by default. Any log data reported by a client will just show up on the &quot;msgs&quot; column with status OK (green).</p>

 <h2>FILES STATUS COLUMN SETTINGS</h2>
<p><b>FILE filename [color] [things to check] [OPTIONAL] [TRACK]</b></p>
<p><b>DIR directoryname [color] [size&lt;MAXSIZE] [size&gt;MINSIZE] [TRACK]</b></p>
<p>These entries control the status of the &quot;files&quot; column. They allow you to check on various data for files and directories.</p>
<p><b>filename</b> and <b>directoryname</b> are names of files or directories, with a full path. You can use a regular expression to match the names of files and directories reported by the client, if you prefix the expression with a '%' character.</p>
<p><b>color</b> is the color that triggers when one or more of the checks fail.</p>
<p>The <b>OPTIONAL</b> keyword causes this check to be skipped if the file does not exist. E.g. you can use this to check if files that should be temporary are not deleted, by checking that they are not older than the max time you would expect them to stick around, and then using OPTIONAL to ignore the state where no files exist.</p>
<p>The <b>TRACK</b> keyword causes the size of the file or directory to be tracked in an RRD file, and presented in a graph on the &quot;files&quot; status display.</p>
<p>For files, you can check one or more of the following:</p>
<dl> 
<dt>noexist</dt> 
<dd>triggers a warning if the file exists. By default, a warning is triggered for files that have a FILE entry, but which do not exist.</dd> 
<dt>ifexist</dt> 
<dd>only checks the file if it exists. If the file is reported as missing by the client, it is ignored.</dd> 
<dt>type=TYPE</dt> 
<dd>where TYPE is one of &quot;file&quot;, &quot;dir&quot;, &quot;char&quot;, &quot;block&quot;, &quot;fifo&quot;, or &quot;socket&quot;. Triggers warning if the file is not of the specified type.</dd> 
<dt>ownerid=OWNER</dt> 
<dd>triggers a warning if the owner does not match what is listed here. OWNER is specified either with the numeric uid, or the user name.</dd> 
<dt>groupid=GROUP</dt> 
<dd>triggers a warning if the group does not match what is listed here. GROUP is specified either with the numeric gid, or the group name.</dd> 
<dt>mode=MODE</dt> 
<dd>triggers a warning if the file permissions are not as listed. MODE is written in the standard octal notation, e.g. &quot;644&quot; for the rw-r--r-- permissions.</dd> 
<dt>size&lt;MAX.SIZE and size&gt;MIN.SIZE</dt> 
<dd>triggers a warning it the file size is greater than MAX.SIZE or less than MIN.SIZE, respectively. For filesizes, you can use the letters &quot;K&quot;, &quot;M&quot;, &quot;G&quot; or &quot;T&quot; to indicate that the filesize is in Kilobytes, Megabytes, Gigabytes or Terabytes, respectively. If there is no such modifier, Kilobytes is assumed. E.g. to warn if a file grows larger than 1MB, use <b>size&lt;1024M</b>.</dd> 
<dt>mtime&gt;MIN.MTIME mtime&lt;MAX.MTIME</dt> 
<dd>checks how long ago the file was last modified (in seconds). E.g. to check if a file was updated within the past 10 minutes (600 seconds): <b>mtime&lt;600</b>. Or to check that a file has NOT been updated in the past 24 hours: <b>mtime&gt;86400</b>.</dd> 
<dt>mtime=TIMESTAMP</dt> 
<dd>checks if a file was last modified at TIMESTAMP. TIMESTAMP is a unix epoch time (seconds since midnight Jan 1 1970 UTC).</dd> 
<dt>ctime&gt;MIN.CTIME, ctime&lt;MAX.CTIME, ctime=TIMESTAMP</dt> 
<dd>acts as the mtime checks, but for the ctime timestamp (when the directory entry of the file was last changed, eg. by chown, chgrp or chmod).</dd> 
<dt>md5=MD5SUM, sha1=SHA1SUM, rmd160=RMD160SUM</dt> 
<dd>and so on for RMD160, SHA256, SHA512, SHA224, and SHA384 trigger a warning if the file checksum using the specified message digest algorithm does not match the one configured here. Note: The &quot;file&quot; entry in the <i>client-local.cfg(5)</i> file must specify which algorithm to use as that is the only one that will be sent.  </dd>
</dl>
<p>For directories, you can check one or more of the following:</p>
<dl> 
<dt>size&lt;MAX.SIZE and size&gt;MIN.SIZE</dt> 
<dd>triggers a warning it the directory size is greater than MAX.SIZE or less than MIN.SIZE, respectively. Directory sizes are reported in whatever unit the <b>du</b> command on the client uses - often KB or diskblocks - so MAX.SIZE and MIN.SIZE must be given in the same unit.  </dd>
</dl>
<p>Experience shows that it can be difficult to get these rules right. Especially when defining minimum/maximum values for file sizes, when they were last modified etc. The one thing you must remember when setting up these checks is that the rules describe criteria that must be met - only when they are met will the status be green.</p>
<p>So &quot;mtime&lt;600&quot; means &quot;the difference between current time and the mtime of the file must be less than 600 seconds - if not, the file status will go red&quot;.</p>

 <h2>PORTS STATUS COLUMN SETTINGS</h2>
<p><b>PORT criteria [MIN=mincount] [MAX=maxcount] [COLOR=color] [TRACK=id] [TEXT=displaytext]</b></p>
<p>The &quot;netstat&quot; listing sent by the client will be scanned for how many sockets match the <b>criteria</b> listed. The criteria you can use are:</p>
<dl> 
<dt>LOCAL=addr</dt> 
<dd>&quot;addr&quot; is a (partial) local address specification in the format used on the output from netstat.</dd> 
<dt>EXLOCAL=addr</dt> 
<dd>Exclude certain local addresses from the rule.</dd> 
<dt>REMOTE=addr</dt> 
<dd>&quot;addr&quot; is a (partial) remote address specification in the format used on the output from netstat.</dd> 
<dt>EXREMOTE=addr</dt> 
<dd>Exclude certain remote addresses from the rule.</dd> 
<dt>STATE=state</dt> 
<dd>Causes only the sockets in the specified state to be included, &quot;state&quot; is usually LISTEN or ESTABLISHED but can be any socket state reported by the clients &quot;netstat&quot; command.</dd> 
<dt>EXSTATE=state</dt> 
<dd>Exclude certain states from the rule.</dd>
</dl>
<p>&quot;addr&quot; is typically &quot;10.0.0.1:80&quot; for the IP 10.0.0.1, port 80. Or &quot;*:80&quot; for any local address, port 80. Note that the Xymon clients normally report only the numeric data for IP-addresses and port-numbers, so you must specify the port number (e.g. &quot;80&quot;) instead of the service name (&quot;www&quot;). <br/> &quot;addr&quot; and &quot;state&quot; can also be a Perl-compatiable regular expression, e.g. &quot;LOCAL=%[.:](80|443)&quot; can be used to find entries in the netstat local port for both http (port 80) and https (port 443). In that case, portname or state must begin with &quot;%&quot; followed by the reg.expression.</p>
<p>The socket count found is then matched against the min/max settings defined here. If the count is outside the thresholds, the color of the &quot;ports&quot; status changes to &quot;color&quot;. To check for a socket that must NOT exist: Set minimum and maximum to 0.</p>
<p>The optional <b>TRACK=id</b> setting causes Xymon to track the number of sockets found in an RRD file, and put this into a graph which is shown on the &quot;ports&quot; status display. The <b>id</b> setting is a simple text string which will be used as the legend for the graph, and also as part of the RRD filename. It is recommended that you use only letters and digits for the ID. <br/> Note that the sockets counts which are tracked are only performed once when the client does a poll cycle - i.e. the counts represent snapshots of the system state, not an average value over the client poll cycle. Therefore there may be peaks or dips in the actual sockets counts which will not show up in the graphs, because they happen while the Xymon client is not doing any polling.</p>
<p>The <b>TEXT=displaytext</b> option affects how the port appears on the &quot;ports&quot; status page. By default, the port is listed with the local/remote/state rules as identification, but this may be somewhat difficult to understand. You can then use e.g. &quot;TEXT=Secure Shell&quot; to make these ports appear with the name &quot;Secure Shell&quot; instead.</p>
<p>Defaults: mincount=1, maxcount=-1 (unlimited), color=&quot;red&quot;. Note: No ports are checked by default.</p>
<p>Example: Check that the SSH daemon is listening on port 22. Track the number of active SSH connections, and warn if there are more than 5. <br/> PORT LOCAL=%[.:]22$ STATE=LISTEN &quot;TEXT=SSH listener&quot; <br/> PORT LOCAL=%[.:]22$ STATE=ESTABLISHED MAX=5 TRACK=ssh TEXT=SSH</p>

 <h2>SVCS status (Microsoft Windows clients)</h2>
<p><b>SVC servicename status=(started|stopped) [startup=automatic|disabled|manual]</b></p>
 <h2>DS - RRD based status override</h2>
<p><b>DS column filename:dataset rules COLOR=colorname TEXT=explanation</b></p>
<p>&quot;column&quot; is the statuscolumn that will be modified. &quot;filename&quot; is the name of the RRD file holding the data you use for comparison. &quot;dataset&quot; is the name of the dataset in the RRD file - the &quot;rrdtool info&quot; command is useful when determining these. &quot;rules&quot; determine when to apply the override. You can use &quot;&gt;&quot;, &quot;&gt;=&quot;, &quot;&lt;&quot; or &quot;&lt;=&quot; to compare the current measurement value against one or more thresholds. &quot;explanation&quot; is a text that will be shown to explain the override - you can use some placeholders in the text: &quot;&amp;N&quot; is replaced with the name of the dataset, &quot;&amp;V&quot; is replaced with the current value, &quot;&amp;L&quot; is replaced by the low threshold, &quot;&amp;U&quot; is replaced with the upper threshold.</p>
<p>NOTE: This rule uses the <b>raw</b> data value from a client to examine the rules. So this type of test is only really suitable for datasets that are of the &quot;GAUGE&quot; type. It cannot be used meaningfully for datasets that use &quot;COUNTER&quot; or &quot;DERIVE&quot; - e.g. the datasets that are used to capture network packet traffic - because the data stored in the RRD for COUNTER-based datasets undergo a transformation (calculation) when going into the RRD. Xymon does not have direct access to the calculated data.</p>
<p>Example: Flag &quot;conn&quot; status a yellow if responsetime exceeds 100 msec. <br/> DS conn tcp.conn.rrd:sec &gt;0.1 COLOR=yellow TEXT=&quot;Response time &amp;V exceeds &amp;U seconds&quot;</p>
 <h2>MQ Series SETTINGS</h2>
<p><b>MQ_QUEUE queuename [age-warning=N] [age-critical=N] [depth-warning=N] [depth-critical=N]</b> <br/> <b>MQ_CHANNEL channelname [warning=PATTERN] [alert=PATTERN]</b></p>
<p>This is a set of checks for checking the health of IBM MQ message-queues. It requires the &quot;mq.sh&quot; or similar collector module to run on a node with access to the MQ &quot;Queue Manager&quot; so it can report the status of queues and channels.</p>
<p>The MQ_QUEUE setting checks the health of a single queue: You can warn (yellow) or alert (red) based on the depth of the queue, and/or the age of the oldest entry in the queue. These values are taken directly from the output generated by the &quot;runmqsc&quot; utility.</p>
<p>The MQ_CHANNEL setting checks the health of a single MQ channel: You can warn or alert based on the reported status of the channel. The PATTERN is a normal pattern, i.e. either a list of status keywords, or a regular expression pattern.</p>
 <h2>CHANGING THE DEFAULT SETTINGS</h2>
<p>If you would like to use different defaults for the settings described above, then you can define the new defaults after a DEFAULT line. E.g. this would explicitly define all of the default settings:</p>
<dl> 
 
<dd> <pre>DEFAULT
	UP      1h
	LOAD    5.0 10.0
	DISK    * 90 95
	MEMPHYS 100 101
	MEMSWAP 50 80
	MEMACT  90 97</pre> </dd>
</dl> <h2>RULES TO SELECT HOSTS</h2>
<p>All of the settings can be applied to a group of hosts, by preceding them with rules. A rule defines of one of more filters using these keywords (note that this is identical to the rule definitions used in the <i>alerts.cfg(5)</i> file).</p>
<p><b>PAGE=targetstring</b> Rule matching an alert by the name of the page in Xymon. &quot;targetstring&quot; is the path of the page as defined in the hosts.cfg file. E.g. if you have this setup:</p>
<dl> 
 
<dd> <pre>page servers All Servers
subpage web Webservers
10.0.0.1 www1.foo.com
subpage db Database servers
10.0.0.2 db1.foo.com</pre> </dd>
</dl>
<p>Then the &quot;All servers&quot; page is found with <b>PAGE=servers</b>, the &quot;Webservers&quot; page is <b>PAGE=servers/web</b> and the &quot;Database servers&quot; page is <b>PAGE=servers/db</b>. Note that you can also use regular expressions to specify the page name, e.g. <b>PAGE=%.*/db</b> would find the &quot;Database servers&quot; page regardless of where this page was placed in the hierarchy.</p>
<p>The top-level page has a the fixed name <b>/</b>, e.g. <b>PAGE=/</b> would match all hosts on the Xymon frontpage. If you need it in a regular expression, use <b>PAGE=%^/</b> to avoid matching the forward-slash present in subpage-names.</p>
<p><b>EXPAGE=targetstring</b> Rule excluding a host if the pagename matches.</p>
<p><b>HOST=targetstring</b> Rule matching a host by the hostname. &quot;targetstring&quot; is either a comma-separated list of hostnames (from the hosts.cfg file), &quot;*&quot; to indicate &quot;all hosts&quot;, or a Perl-compatible regular expression. E.g. &quot;HOST=dns.foo.com,www.foo.com&quot; identifies two specific hosts; &quot;HOST=%www.*.foo.com EXHOST=www-test.foo.com&quot; matches all hosts with a name beginning with &quot;www&quot;, except the &quot;www-test&quot; host.</p>
<p><b>EXHOST=targetstring</b> Rule excluding a host by matching the hostname.</p>
<p><b>CLASS=classname</b> Rule match by the client class-name. You specify the class-name for a host when starting the client through the &quot;--class=NAME&quot; option to the runclient.sh script. If no class is specified, the host by default goes into a class named by the operating system.</p>
<p><b>EXCLASS=classname</b> Exclude all hosts belonging to &quot;classname&quot; from this rule.</p>
<p><b>DISPLAYGROUP=groupstring</b> Rule matching an alert by the text of the display-group (text following the group, group-only, group-except heading) in the hosts.cfg file. &quot;groupstring&quot; is the text for the group, stripped of any HTML tags. E.g. if you have this setup:</p>
<dl> 
 
<dd> <pre>group Web
10.0.0.1 www1.foo.com
10.0.0.2 www2.foo.com
group Production databases
10.0.1.1 db1.foo.com</pre> </dd>
</dl>
<p>Then the hosts in the Web-group can be matched with <b>DISPLAYGROUP=Web</b>, and the database servers can be matched with <b>DISPLAYGROUP=&quot;Production databases&quot;</b>. Note that you can also use regular expressions, e.g. <b>DISPLAYGROUP=%database</b>. If there is no group-setting for the host, use &quot;DISPLAYGROUP=NONE&quot;.</p>
<p><b>EXDISPLAYGROUP=groupstring</b> Rule excluding a group by matching the display-group string.</p>
<p><b>TIME=timespecification</b> Rule matching by the time-of-day. This is specified as the DOWNTIME time specification in the hosts.cfg file. E.g. &quot;TIME=W:0800:2200&quot; applied to a rule will make this rule active only on week-days between 8AM and 10PM.</p>
<p><b>EXTIME=timespecification</b> Rule excluding by the time-of-day. This is also specified as the DOWNTIME time specification in the hosts.cfg file. E.g. &quot;TIME=W:0400:0600&quot; applied to a rule will make this rule exclude on week-days between 4AM and 6AM. This applies on top of any TIME= specification, so both must match.</p>
 <h2>DIRECTING ALERTS TO GROUPS</h2>
<p>For some tests - e.g. &quot;procs&quot; or &quot;msgs&quot; - the right group of people to alert in case of a failure may be different, depending on which of the client rules actually detected a problem. E.g. if you have PROCS rules for a host checking both &quot;httpd&quot; and &quot;sshd&quot; processes, then the Web admins should handle httpd-failures, whereas &quot;sshd&quot; failures are handled by the Unix admins.</p>
<p>To handle this, all rules can have a &quot;GROUP=groupname&quot; setting. When a rule with this setting triggers a yellow or red status, the groupname is passed on to the Xymon alerts module, so you can use it in the alert rule definitions in <i>alerts.cfg(5)</i> to direct alerts to the correct group of people.</p>
 <h2>RULES: APPLYING SETTINGS TO SELECTED HOSTS</h2>
<p>Rules must be placed after the settings, e.g.</p>
<dl> 
 
<dd> <pre>LOAD 8.0 12.0  HOST=db.foo.com TIME=*:0800:1600</pre> </dd>
</dl>
<p>If you have multiple settings that you want to apply the same rules to, you can write the rules *only* on one line, followed by the settings. E.g.</p>
<dl> 
 
<dd> <pre>HOST=%db.*.foo.com TIME=W:0800:1600
	LOAD 8.0 12.0
	DISK /db  98 100
	PROC mysqld 1</pre> </dd>
</dl>
<p>will apply the three settings to all of the &quot;db&quot; hosts on week-days between 8AM and 4PM. This can be combined with per-settings rule, in which case the per-settings rule overrides the general rule; e.g.</p>
<dl> 
 
<dd> <pre>HOST=%.*.foo.com
	LOAD 7.0 12.0 HOST=bax.foo.com
	LOAD 3.0 8.0</pre> </dd>
</dl>
<p>will result in the load-limits being 7.0/12.0 for the &quot;bax.foo.com&quot; host, and 3.0/8.0 for all other foo.com hosts.</p>
<p>The entire file is evaluated from the top to bottom, and the first match found is used. So you should put the specific settings first, and the generic ones last.</p>

 <h2>NOTES</h2>
<p>For the LOG, FILE and DIR checks, it is necessary also to configure the actual file- and directory-names in the <i>client-local.cfg(5)</i> file. If the filenames are not listed there, the clients will not collect any data about these files/directories, and the settings in the analysis.cfg file will be silently ignored.</p>
<p>The ability to compute file checksums with MD5, SHA1 or RMD160 should not be used for general-purpose file integrity checking, since the overhead of calculating these on a large number of files can be significant. If you need this, look at tools designed for this purpose - e.g. Tripwire or AIDE.</p>
<p>At the time of writing (april 2006), the SHA-1 and RMD160 algorithms are considered cryptographically safe. The MD5 algorithm has been shown to have some weaknesses, and is not considered strong enough when a high level of security is required.</p>

 <h2>SEE ALSO</h2>
<p>xymond_client(8), client-local.cfg(5), xymond(8), xymon(7)</p>
