---
title: "logcheck(8)"
name: "logcheck"
section: "8"
letter: "l"
url: "/docs/linux/man/8-logcheck/"
description: "logcheck – program to scan system logs for interesting lines"
---

<p>logcheck – program to scan system logs for interesting lines</p> <h2>SYNOPSIS</h2>
<pre><code>logcheck [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>logcheck</b> program helps spot problems and security violations in your logfiles automatically and will send the results to you periodically in an e-mail. By default logcheck runs as an hourly cronjob just off the hour and after every reboot.</p>
<p><b>logcheck</b> supports three level of filtering: &quot;paranoid&quot; is for high-security machines running as few services as possible. Don't use it if you can't handle its verbose messages. &quot;server&quot; is the default and contains rules for many different daemons. &quot;workstation&quot; is for sheltered machines and filters most of the messages. The ignore rules work in additive manner. &quot;paranoid&quot; rules are also included at level &quot;server&quot;. &quot;workstation&quot; level includes both &quot;paranoid&quot; and &quot;server&quot; rules.</p>
<p>The messages reported are sorted into three layers, system events, security events and attack alerts. The verbosity of system events is controlled by which level you choose, paranoid, server or workstation. However, security events and attack alerts are not affected by this.</p> <h2>EXAMPLES</h2>
<p><b>logcheck</b> can be invoked directly thanks to su(8) or <a href="/docs/linux/man/8-sudo/">sudo</a>(8), which change the user ID. The following example checks the logfiles without updating the offset and outputs everything to STDOUT.</p>
<p>sudo -u logcheck <b>logcheck</b> -o -t</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-c CFG</b> </dt> 
<dd>Overrule default configuration file.</dd> 
<dt><b>-d</b> </dt> 
<dd>Debug mode.</dd> 
<dt><b>-h</b> </dt> 
<dd>Show usage information.</dd> 
<dt><b>-H</b> </dt> 
<dd>Use this hostname string in the subject of logcheck mail.</dd> 
<dt><b>-l LOG</b> </dt> 
<dd>Run logfile through logcheck.</dd> 
<dt><b>-L CFG</b> </dt> 
<dd>Overrule default logfiles list.</dd> 
<dt><b>-D DIR</b> </dt> 
<dd>Overrule default logfiles lists directory.</dd> 
<dt><b>-m MAIL</b> </dt> 
<dd>Mail report to recipient.</dd> 
<dt><b>-o</b> </dt> 
<dd>STDOUT mode, not sending mail.</dd> 
<dt><b>-p</b> </dt> 
<dd>Set the report level to &quot;paranoid&quot;.</dd> 
<dt><b>-r DIR</b> </dt> 
<dd>Overrule default rules directory.</dd> 
<dt><b>-R</b> </dt> 
<dd>Adds &quot;Reboot:&quot; to the email subject line.</dd> 
<dt><b>-s</b> </dt> 
<dd>Set the report level to &quot;server&quot;.</dd> 
<dt><b>-S DIR</b> </dt> 
<dd>Overrule default state directory.</dd> 
<dt><b>-t</b> </dt> 
<dd>Testing mode does not update offset.</dd> 
<dt><b>-T</b> </dt> 
<dd>Do not remove the TMPDIR.</dd> 
<dt><b>-u</b> </dt> 
<dd>Enable syslog-summary.</dd> 
<dt><b>-v</b> </dt> 
<dd>Print current version.</dd> 
<dt><b>-w</b> </dt> 
<dd>Set the report level to &quot;workstation&quot;.</dd>
</dl> <h2>FILES</h2>
<p>/etc/logcheck/logcheck.conf is the main configuration file.</p>
<p>/etc/logcheck/logcheck.logfiles is the list of files to monitor.</p>
<p>/etc/logcheck/logcheck.logfiles.d is the directory of lists of files to monitor.</p>
<p>/usr/share/doc/logcheck-database/README.logcheck-database.gz for hints on how to write, test and maintain rules.</p> <h2>EXIT STATUS</h2>
<p>0 upon success; 1 upon failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-logtail/">logtail</a></b>(8)</p> <h2>AUTHOR</h2>
<p>logcheck is developed by Debian logcheck Team at: https://salsa.debian.org/debian/logcheck.</p>
<p>This manual page was written by Jon Middleton.</p>
