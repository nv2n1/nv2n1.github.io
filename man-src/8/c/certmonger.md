---
title: "certmonger(8)"
name: "certmonger"
section: "8"
letter: "c"
url: "/docs/linux/man/8-certmonger/"
description: "certmonger"
---

<p>certmonger</p>
 <h2>SYNOPSIS</h2>
<pre><code>certmonger [-s|-S] [-L|-l] [-P PATH] [-b TIMEOUT|-B] [-n|-f] [-d LEVEL] [-p FILE] [-F] [-c command] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>certmonger</i> daemon monitors certificates for impending expiration, and can optionally refresh soon-to-be-expired certificates with the help of a CA. If told to, it can drive the entire enrollment process from key generation through enrollment and refresh.</p>
<p>The daemon provides a control interface via the <i>org.fedorahosted.certmonger</i> service, with which client tools such as <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) interact.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--session</b></dt> 
<dd>Listen on the session bus rather than the system bus.</dd> 
<dt><b>-S</b>, <b>--system</b></dt> 
<dd>Listen on the system bus rather than the session bus. This is the default.</dd> 
<dt><b>-l</b>, <b>--listening-socket</b></dt> 
<dd>Also listen on a private socket for connections from clients running under the same UID.</dd> 
<dt><b>-L</b>, <b>--only-listening-socket</b></dt> 
<dd>Listen only on a private socket for connections from clients running under the same UID, and skip connecting to a bus.</dd> 
<dt><b>-P</b> <i>PATH</i>, <b>--listening-socket-path</b>=<i>PATH</i></dt> 
<dd>Specify a location for the private listening socket. If the location beings with a '/' character, it will be prefixed with 'unix:path=', otherwise it will be prefixed with 'unix:'. If this option is not specified, the listening socket, if one is created, will be placed in the abstract namespace.</dd> 
<dt><b>-b </b><i>TIMEOUT</i>, --bus-activation-timeout<b>=</b><i>TIMEOUT</i></dt> 
<dd>Behave as a bus-activated service: if there are no certificates to be monitored or obtained, and no requests are received within TIMEOUT seconds, exit. Not compatible with the -c option.</dd> 
<dt><b>-B</b>, <b>--no-bus-activation-timeout</b></dt> 
<dd>Don't behave as a bus-activated service. This is the default.</dd> 
<dt><b>-n</b>, <b>--nofork</b></dt> 
<dd>Don't fork, and log messages to stderr rather than syslog.</dd> 
<dt><b>-f</b>, <b>--fork</b></dt> 
<dd>Do fork, and log messages to syslog rather than stderr. This is the default.</dd> 
<dt><b>-d</b> <i>LEVEL</i>, <b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>Set debugging level. Higher values produce more debugging output. Implies -n.</dd> 
<dt><b>-p</b> <i>FILE</i>, <b>pidfile</b>=<i>FILE</i></dt> 
<dd>Store the daemon's process ID in the named file.</dd> 
<dt><b>-F</b>, <b>--fips</b></dt> 
<dd>Force NSS to be initialized in FIPS mode. The default behavior is to heed the setting stored in <i>/proc/sys/crypto/fips_enabled</i>.</dd> 
<dt><b>-c</b> <i>COMMAND</i>, <b>--command</b>=<i>COMMAND</i></dt> 
<dd>After the service has initialized, run the specified command, then shut down the service after the command exits. If the -l or -L option was also specified, the command will be run with the <i>CERTMONGER_PVT_ADDRESS</i> environment variable set to the listening socket's location. Not compatible with the -b option.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version information and exit.  </dd>
</dl> <h2>FILES</h2>
<p>The set of certificates being monitored or signed is tracked using files stored under <i>/var/lib/certmonger/requests</i>, or in a directory named by the <i>CERTMONGER_REQUESTS_DIR</i> environment variable.</p>
<p>The set of known CAs is tracked using files stored under <i>/var/lib/certmonger/cas</i>, or in a directory named by the <i>CERTMONGER_CAS_DIR</i> environment variable.</p>
<p>Temporary files will be stored in &quot;<i>/run/certmonger</i>&quot;, or in the directory named by the <i>CERTMONGER_TMPDIR</i> environment variable if that value was not given at compile time.</p>
 <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
