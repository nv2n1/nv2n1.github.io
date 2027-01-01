---
title: "sa-check_spamd(1)"
name: "sa-check_spamd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sa-check_spamd/"
description: "sa-check_spamd – spamd monitoring script for use with Nagios, etc."
---

<p>sa-check_spamd – spamd monitoring script for use with Nagios, etc.</p> <h2>SYNOPSIS</h2>
<p>sa-check_spamd [options]</p><p>Options:</p><pre><code> -c secs, --critical=secs          Critical ping response threshold
 -h, -?, --help                    Print usage message
 -H hostname, --hostname=hostname  Hostname of spamd service to ping
 -p port, --port=port              Port of spamd service to ping
 --socketpath=path                 Connect to given UNIX domain socket
 -t secs, --timeout=secs           Max time to wait for a ping response
 -v, --verbose                     Verbose debug output
 -V, --version                     Output version info
 -w secs, --warning=secs           Warning ping response threshold</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this program is to provide a tool to monitor the status of &quot;spamd&quot; server processes. spamd is the daemonized version of the spamassassin executable, both provided in the SpamAssassin distribution.</p>
<p>This program is designed for use, as a plugin, with the Nagios service monitoring software available from http://nagios.org. It might be compatible with other service monitoring packages. It is also useful as a command line utility or as a component of a custom shell script.</p> <h2>OPTIONS</h2>
<p>Options of the long form can be shortened as long as the remain unambiguous (i.e. <b>--host</b> can be used instead of <b>--hostname</b>).</p>
<dl> 
<dt><b>-c</b> <i>secs</i>, <b>--critical</b>=<i>secs</i></dt> 
<dd>Critical ping response threshold in seconds. If a spamd ping response takes longer than the value specified (in seconds) the program will exit with a value of 2 to indicate the critical status. <p>This value must be at least as long as the value specified for <b>warning</b> and less than the value specified for <b>timeout</b>.</p> </dd> 
<dt><b>-h</b>, <b>-?</b>, <b>--help</b></dt> 
<dd>Prints this usage message and exits.</dd> 
<dt><b>-H</b> <i>hostname</i>, <b>--hostname</b>=<i>hostname</i></dt> 
<dd>The hostname, or IP address, of the spamd service to ping. By default the hostname <b>localhost</b> is used. If <b>--socketpath</b> is set this value will be ignored.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>The port of the spamd service to ping. By default port <b>783</b> (the spamd default port number) is used. If <b>--socketpath</b> is set this value will be ignored.</dd> 
<dt><b>--socketpath</b>=<i>path</i></dt> 
<dd>Connect to given UNIX domain socket. Use instead of a hostname and TCP port. When set, any hostname and TCP port specified will be ignored.</dd> 
<dt><b>-t</b> <i>secs</i>, <b>--timeout</b>=<i>secs</i></dt> 
<dd>The maximum time to wait for a ping response. Once exceeded the program will exit with a value of 2 to indicate the critical status. The default timeout value is 45 seconds. The timeout must be no less than 1 second. <p>This value must be greater than the values specified for both the <b>critical</b> and <b>warning</b> values.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose debug output on STDOUT.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version info on STDOUT.</dd> 
<dt><b>-w</b> <i>secs</i>, <b>--warning</b>=<i>secs</i></dt> 
<dd>Warning ping response threshold in seconds. If a spamd ping response takes longer than the value specified (in seconds), and does not exceed the <b>critical</b> threshold value, the program will exit with a value of 1 to indicate the warning status. <p>This value must be no longer than the value specified for <b>critical</b> and less than the value specified for <b>timeout</b>.</p> </dd>
</dl> <h2>EXIT CODES</h2>
<p>The program will indicate the status of the spamd process being monitored by exiting with one of these values:</p>
<dl> 
<dt>0</dt> 
<dd>OK: A spamd ping response was received within all threshold times.</dd> 
<dt>1</dt> 
<dd>WARNING: A spamd ping response exceeded the warning threshold but not the critical threshold.</dd> 
<dt>2</dt> 
<dd>CRITICAL: A spamd ping response exceeded either the critical threshold or the timeout value.</dd> 
<dt>3</dt> 
<dd>UNKNOWN: An error, probably caused by a missing dependency or an invalid configuration parameter being supplied, occurred in the sa-check_spamd program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) <b><a href="/docs/linux/man/1-spamd/">spamd</a></b>(1) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1)</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot; version 3.1.1 or higher (3.1.6 or higher recommended)</p> <h2>AUTHOR</h2>
<p>Daryl C. W. O'Shea, DOS Technologies &lt;spamassassin@dostech.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>sa-check_spamd is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the Apache SpamAssassin distribution and available at http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Copyright (C) 2015 The Apache Software Foundation</p>
