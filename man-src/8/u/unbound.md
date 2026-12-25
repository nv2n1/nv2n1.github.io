---
title: "unbound(8)"
name: "unbound"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unbound/"
description: "unbound – Unbound DNS validating resolver 1.25.1."
---

<p>unbound – Unbound DNS validating resolver 1.25.1.</p> <h2>SYNOPSIS</h2>
<pre><code>unbound [-hdpVv] [-c &lt;cfgfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>unbound</b> is a caching DNS resolver.</p>
<p>It uses a built in list of authoritative nameservers for the root zone (<b>.</b>), the so called root hints. On receiving a DNS query it will ask the root nameservers for an answer and will in almost all cases receive a delegation to a top level domain (TLD) authoritative nameserver. It will then ask that nameserver for an answer. It will recursively continue until an answer is found or no answer is available (NXDOMAIN). For performance and efficiency reasons that answer is cached for a certain time (the answer's time-to-live or TTL). A second query for the same name will then be answered from the cache. Unbound can also do DNSSEC validation.</p>
<p>To use a locally running Unbound for resolving put:</p> 
<pre>nameserver 127.0.0.1
</pre>
<p>into <i><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</i>.</p>
<p>If authoritative DNS is needed as well using <i><a href="/docs/linux/man/8-nsd/">nsd</a>(8)</i>, careful setup is required because authoritative nameservers and resolvers are using the same port number (53).</p>
<p>The available options are:</p> <dl> 
<dt><b>-h</b></dt> 
<dd>Show the version number and commandline option help, and exit.</dd>
</dl><dl> 
<dt><b>-c &lt;cfgfile&gt;</b></dt> 
<dd>Set the config file with settings for unbound to read instead of reading the file at the default location, <b>/etc/unbound/unbound.conf</b>. The syntax is described in <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Debug flag: do not fork into the background, but stay attached to the console. This flag will also delay writing to the log file until the thread-spawn time, so that most config and setup errors appear on stderr. If given twice or more, logging does not switch to the log file or to syslog, but the log messages are printed to stderr all the time.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Don't use a pidfile. This argument should only be used by supervision systems which can ensure that only one instance of Unbound will run concurrently.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity. If given multiple times, more information is logged. This is in addition to the verbosity (if any) from the config file.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Show the version number and build options, and exit.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-unbound-checkconf/">unbound-checkconf</a>(8)</i>, <i><a href="/docs/linux/man/8-nsd/">nsd</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>Unbound developers are mentioned in the CREDITS file in the distribution.</p> <h2>COPYRIGHT</h2>
<p>1999-2026, NLnet Labs</p>
