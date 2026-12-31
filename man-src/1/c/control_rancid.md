---

title: "control_rancid(1)"
name: "control_rancid"
section: "1"
letter: "c"
url: "/docs/linux/man/1-control_rancid/"
description: "control_rancid – run rancid for devices of a group"
---

<p>control_rancid – run rancid for devices of a group</p> <h2>SYNOPSIS</h2>
<pre><code>control_rancid [-V] [-c commit_msg] [-f config_file] [-m mail_rcpt] [-r device_name] group</code></pre><h2>DESCRIPTION</h2>
<p><b>control_rancid</b> is a <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) script to parse a group's <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5), run rancid for each of the devices, possibly re-run rancid for devices that failed collection, e-mail diffs, and e-mail error reports.</p>
<p><b>control_rancid</b> also creates and/or re-creates the .cvsignore/.gitignore files for each group. For the configs sub-directory, it includes &quot;.old&quot;, where a user may keep files they would like to be ignored.</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Prints package name and version strings.</dd> 
<dt><b>-c commit_msg</b></dt> 
<dd>Specify an alternative SCM commit message.</dd> 
<dt><b>-f group_config_file</b></dt> 
<dd>Specify an alternative rancid.conf. The global rancid.conf file is read by <b>rancid-run,</b> which calls <b>control_rancid</b> for each group, and <b>control_rancid</b> reads the group-specific rancid.conf, thereby overriding the global file. <p>The group-specific rancid.conf may not exist.</p> <p>Default: &lt;BASEDIR&gt;/&lt;group&gt;/rancid.conf</p> </dd> 
<dt><b>-m mail_rcpt</b></dt> 
<dd>Specify the recipient of diff mail, which is normally rancid-&lt;group&gt;. The argument may be a single address, multiple comma separated addresses, or <b>-m</b> may be specified multiple times.</dd> 
<dt><b>-r device_name</b></dt> 
<dd>Specify the name, as it appears in the router.db, of a particular device to collect and generate diffs for. The device must be marked &quot;up&quot;. <p>The <b>-r</b> option alters the subject line of the diff mail. It will begin with &lt;group name&gt;/&lt;device name&gt; rather than just the group name alone.</p> </dd>
</dl>
<p><b>control_rancid</b> is normally (and best) run via <b><a href="/docs/linux/man/1-rancid-run/">rancid-run</a></b>(1) which provides a locking mechanism on a group basis and saves output in a log file for each group.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rancid-run/">rancid-run</a></b>(1), <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), <b><a href="/docs/linux/man/5-router-db/">router.db</a></b>(5)</p>
