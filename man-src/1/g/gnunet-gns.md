---
title: "gnunet-gns(1)"
name: "gnunet-gns"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-gns/"
description: "gnunet-gns – access to GNU Name System"
---

<p><code>gnunet-gns</code> – access to GNU Name System</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-gns</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-r</code> | <code>--raw</code>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-u</code> <var>NAME</var> | <code>--lookup=</code><var>NAME</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-gns</code> can be used to lookup and process GNU Name Service names.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Write logs to FILENAME.</dd> 
<dt><code>-r</code> | <code>--raw</code></dt> 
<dd>No unneeded output. This is a quiet mode where only important information is displayed. For example a lookup for an IP address will only yield the IP address, no descriptive text.</dd> 
<dt><code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var></dt> 
<dd>Resource Record Type (TYPE) to look for. Supported TYPE's are: A, AAAA, CNAME, NS, PKEY, PSEU, TLSA, SRV, SOA, MX, LEHO, VPN, REV, PTR, TXT. Defaults to &quot;A&quot;.</dd> 
<dt><code>-u</code> <var>NAME</var> | <code>--lookup=</code><var>NAME</var></dt> 
<dd>Name to lookup. Resolve the specified name using the GNU Name System.</dd> 
<dt><code>-T</code> <var>TIMEOUT</var> | <code>--timeout=</code><var>TIMEOUT</var></dt> 
<dd>How much time to wait for a resolution to finish. Example: &quot;5s&quot; for 5 seconds or &quot;3m&quot; for 3 minutes. Defaults to &quot;forever&quot; (No timeout).</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><code>gnunet-gns</code> will return 0 on success, 1 on internal failures, 2 on launch failures, 4 if the given name is not configured to use GNS.</p> <h2>SEE ALSO</h2>
<p>gnunet-namestore(1), gnunet-identity(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
