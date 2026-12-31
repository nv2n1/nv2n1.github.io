---

title: "rancid-run(1)"
name: "rancid-run"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rancid-run/"
description: "rancid-run – run rancid for each of the groups"
---

<p>rancid-run – run rancid for each of the groups</p> <h2>SYNOPSIS</h2>
<pre><code>rancid-run [-V] [-c commit_msg] [-f rancid.conf] [-m mail_rcpt] [-r device_name] [group [group ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>rancid-run</b> is a <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) script to run <i><a href="/docs/linux/man/1-rancid/">rancid</a></i>(1) for a set of rancid group(s).</p>
<p><b>rancid-run</b> reads <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5) to configure itself, then uses <i><a href="/docs/linux/man/1-control_rancid/">control_rancid</a></i>(1) to run <i><a href="/docs/linux/man/1-rancid/">rancid</a></i>(1) for each rancid group. The set of rancid groups can either be provided as command-line arguments or via the <i>LIST_OF_GROUPS</i> variable in <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), if the group argument is omitted.</p>
<p>A lock file is maintained per-group to prevent simultaneous runs for a given group by <i><a href="/docs/linux/man/1-rancid-run/">rancid-run</a></i>(1). The lock file will be named <i>.&lt;group&gt;.run.lock</i> and will be located in <i>/var/lib/rancid</i>.</p>
<p>A log file is produced under <i>$LOGDIR/logs</i> for each rancid group processed. The file name will be &lt;group&gt;.YYYYMMDD.HHMMSS (year month day . hour minute second).</p>
<p><b>rancid-run</b> is normally used to run rancid from <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8). For example:</p>

<pre>0 * * * *      /usr/local/rancid/bin/rancid-run</pre><p>The command-line options are as follows:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Prints package name and version strings.</dd> 
<dt><b>-c commit_msg</b></dt> 
<dd>Specify an alternative SCM commit message.</dd> 
<dt><b>-f rancid.conf</b></dt> 
<dd>Specify an alternate configuration file.</dd> 
<dt><b>-m mail_rcpt</b></dt> 
<dd>Specify the recipient of diff mail, which is normally rancid-&lt;group&gt;. The argument may be a single address, multiple comma separated addresses, or <b>-m</b> may be specified multiple times.</dd> 
<dt><b>-r device_name</b></dt> 
<dd>Run rancid for a single device, <i>device_name</i>. <i>device_name</i> should be name, as it appears in a group's router.db. The device must be marked &quot;up&quot;. If a group is not specified on the command-line, rancid will be run against any group in which the device_name appears. <p>The <b>-r</b> option alters the subject line of the diff mail. It will begin with &lt;group name&gt;/&lt;device name&gt; rather than just the group name alone.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>rancid-run</b> utilizes the following environment variables from <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5).</p>
<dl> 
<dt><b>BASEDIR</b></dt> 
<dd>Location of group directories, etc. This is set to the &quot;localstatedir&quot; by the configure script at installation time.</dd> 
<dt><b>LIST_OF_GROUPS</b></dt> 
<dd>List of rancid groups to collect.</dd> 
<dt><b>PATH</b></dt> 
<dd>Search path for utilities.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory to hold temporary files.</dd>
</dl> <h2>ERRORS</h2>
<p>If rancid fails to run or collect a device's configuration, the particular group's log file (mentioned above) should be consulted. Any errors produced by the revision control system (CVS, Subversion, or git) or any of the rancid scripts should be included there, whether they be a botched cvs tree, login authentication failure, rancid configuration error, etc. If the log file produces no clues, the next debugging step should be run the commands manually. For example, can the user who runs rancid login to the device with 'clogin hostname', and so on.</p> <h2>FILES</h2>
<dl> 
<dt><b>$BASEDIR/etc/rancid.conf</b></dt> 
<dd><b>rancid-run</b> configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-control_rancid/">control_rancid</a></b>(1), <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5)</p> <h2>CAVEATS</h2>
<p>DO NOT leave temporary files in the &lt;group name&gt;/configs directory, they WILL be removed by <b><a href="/docs/linux/man/1-control_rancid/">control_rancid</a></b>(1). The subdirectory &lt;group name&gt;/configs/.old can used for this purpose.</p>
