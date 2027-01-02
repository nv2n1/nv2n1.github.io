---
title: "gnunet-namestore-fcfsd(1)"
name: "gnunet-namestore-fcfsd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-namestore-fcfsd/"
description: "gnunet-namestore-fcfsd – HTTP server for GNU Name System First-Come-First-Served name registration"
---

<p><code>gnunet-namestore-fcfsd</code> – HTTP server for GNU Name System First-Come-First-Served name registration</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-namestore-fcfsd</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] [<code>-z</code> <var>EGO</var> | <var>-zone=</var><var>EGO</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Most users will not want to run an FCFS-zone and thus will not need this program.</p>
<p><code>gnunet-namestore-fcfsd</code> runs a web server where users can register names to be mapped to their GNS zone. Names are made available on a First Come First Served basis (hence fcfs). Registered names do not expire. The HTTP server is run on the port that is specified in the configuration file in section &quot;[fcfsd]&quot; under the name &quot;HTTPPORT&quot;.</p>
<p>It is possible to manage gnunet-gns-fcfsd using gnunet-(service-arm) by starting the daemon using &quot;gnunet-arm -i fcfsd&quot; or by setting &quot;IMMEDIATE_START=YES&quot; in the &quot;fcfds&quot; section of your configuration and the &quot;-z ZONE&quot; in as the &quot;OPTION&quot;.</p>
<p>An FCFS-zone is run at <a href="http://gnunet.org/fcfs/">http://gnunet.org/fcfs/</a>. GNS users are encouraged to register their zone with the gnunet.org FCFS authority.</p>
<p>If you want to run your own FCFS registrar, you need to first create a pseudonym (using &quot;gnunet-identity -C NAME&quot;), and use it with the <code>-z</code> option. After that, you can start the FCFSD service (possibly using <a href="/docs/linux/man/1-gnunet-arm/">gnunet-arm</a>(1)).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd> 
<dt><code>-z</code> <var>EGO</var> | <var>-zone=</var><var>EGO</var></dt> 
<dd>Specifies for which <var>EGO</var> FCFSD should manage the zone.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-identity(1), gnunet-gns(1), gnunet-gns-proxy(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
