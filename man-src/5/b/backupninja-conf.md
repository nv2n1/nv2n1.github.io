---
title: "backupninja-conf(5)"
name: "backupninja-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-backupninja-conf/"
description: "BACKUPNINJA.CONF – Configuration file(s) for backupninja (1)."
---

<p>BACKUPNINJA.CONF &#8211; Configuration file(s) for <code>backupninja (1)</code>. </p>
<h2>Synopsis</h2>
<p><code>/etc/backupninja.conf </code></p>
<h2>Description</h2>
<p><code>backupninja.conf</code> is the general configuration file. In this file you can set the log level and change the default directory locations. You can force a different general configuration file with &quot;backupninja -f /path/to/conf&quot;. </p>
<h2>Options</h2>
<dl>
<dt><code>loglevel</code></dt>
<dd>How verbose to make the logs.<br/>
 5 = Debugging messages<br/>
 4 = Informational messages<br/>
 3 = Warnings<br/>
 2 = Errors<br/>
 1 = Fatal errors </dd>
<dt><code>reportemail</code></dt>
<dd>Send a summary of the backup status to this email address </dd>
<dt><code>reportsuccess</code></dt>
<dd>If set to &#8216;yes&#8217;, a report email will be generated even if all modules reported success. </dd>
<dt><code>reportwarning</code></dt>
<dd>If set to &#8216;yes&#8217;, a report email will be generated even if there was no error. </dd>
<dt><code>logfile</code></dt>
<dd>The path of the logfile. </dd>
<dt><code>configdirectory</code></dt>
<dd>The directory where all the backup action configuration files live. </dd>
<dt><code>scriptdirectory </code></dt>
<dd>Where backupninja handler scripts are found </dd>
<dt><code>usecolors</code></dt>
<dd>If set to &#8216;yes&#8217;, use colors in the log file and debug output. </dd>
<dt><code>when</code></dt>
<dd>When to process each configuration file. The value used here will be applied for each configuration file. It is possibile to override this &quot;when&quot; in each each configuration file, see also section &quot;Scheduling&quot; in <a href="/docs/linux/man/5-backup-d/">backup.d</a>(5). </dd>
<p> For example: </p>
<p>&nbsp;&nbsp;when&nbsp;=&nbsp;sundays at 02:00<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;30th at 22<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;30 at 22:00<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;everyday at 01&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;&#8211; the default<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;Tuesday at 05:00 </p>
<p> These values for &#8216;when&#8217; are equivalent: </p>
<p>&nbsp;&nbsp;when&nbsp;=&nbsp;tuesday at 05:30<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;TUESDAYS at 05 </p>
<p> These values for &#8216;when&#8217; are invalid:<br/>
&nbsp;&nbsp;<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;tuesday at 2am<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;tuesday at 2<br/>
&nbsp;&nbsp;when&nbsp;=&nbsp;tues at 02 </p>
<dt><code>vservers</code></dt>
<dd>If you are using Linux-Vservers (<a rel="nofollow" href="http://linux-vserver.org">http://linux-vserver.org</a>), there are some special capabilities that different handlers have to make vserver backups easier. See the example configuration files for each handler to configure the vserver specific variables. </dd>
</dl>
<h2>Defaults</h2>
<p>loglevel = 4<br/>
 reportemail = root<br/>
 reportsuccess = yes<br/>
 reportwarning = yes<br/>
 logfile = /var/log/backupninja.log<br/>
 configdirectory = /etc/backup.d<br/>
 scriptdirectory = /usr/share/backupninja<br/>
 usecolors = yes<br/>
 when = everyday at 01:00<br/>
 vservers = no</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-backupninja/">backupninja</a></code>(1), <code><a href="/docs/linux/man/1-ninjahelper/">ninjahelper</a></code>(1), <code><a href="/docs/linux/man/5-backup-d/">backup.d</a></code>(5),</p>
<h2>Author</h2>
<p>BACKUPNINJA was written by the riseup.net collective.</p>
