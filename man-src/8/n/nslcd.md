---
title: "nslcd(8)"
name: "nslcd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nslcd/"
description: "nslcd – local LDAP name service daemon"
---

<p>nslcd – local LDAP name service daemon</p> <h2>SYNOPSIS</h2>
<pre><code>nslcd
[options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nslcd</b> is a daemon that will do LDAP queries for local processes that want to do user, group and other naming lookups (NSS) or do user authentication, authorisation or password modification (PAM).</p>
<p><b>nslcd</b> is configured through a configuration file (see <b><a href="/docs/linux/man/5-nslcd-conf/">nslcd.conf</a></b>(5)).</p>
<p>See the included README for information on configuring the LDAP server.</p> <h2>OPTIONS</h2>
<p><b>nslcd</b> accepts the following options:</p>
<dl> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check if the daemon is running. This causes <b>nslcd</b> to return 0 if the daemon is already running and 1 if it is not.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debugging mode. <b>nslcd</b> will not put itself in the background and sends verbose debugging info to stderr. <b>nslcd</b> will handle connections as usual. This option is for debugging purposes only. Specify this option multiple times to also include more detailed logging from the LDAP library.</dd> 
<dt><b>-n</b>, <b>--nofork</b></dt> 
<dd>Do not fork or daemonise and run <b>nslcd</b> in the foreground.</dd> 
<dt><b>-f</b>, <b>--config</b> <i>FILE</i></dt> 
<dd>Parse the supplied configuration file in place of the default <i>/etc/nslcd.conf</i> file.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Validate the configuration and exit. This performs syntax checking of the configuration, checks for presence of files referred in the configuration and does some minimal other sanity checking. This causes <b>nslcd</b> to return 0 if the configuration appears valid and 1 if it is not.</dd> 
<dt><b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM</b>/<b>SIGINT</b></dt> 
<dd>Cancel any running queries and exit.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Cause <b>nslcd</b> to retry any failing connections to the LDAP server, regardless of the <b>reconnect_sleeptime</b> and <b>reconnect_retrytime</b> options.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/nslcd.conf</i> - the configuration file (see <b><a href="/docs/linux/man/5-nslcd-conf/">nslcd.conf</a></b>(5))</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-nslcd-conf/">nslcd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>This manual was written by Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
