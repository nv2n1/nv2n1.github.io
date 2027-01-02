---
title: "gnunet-namestore-zonefile(1)"
name: "gnunet-namestore-zonefile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-namestore-zonefile/"
description: "gnunet-namestore-zonefile – Import GNU Name System (GNS) zone data using zonefiles."
---

<p><code>gnunet-namestore-zonefile</code> – Import GNU Name System (GNS) zone data using zonefiles.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-namestore-zonefile</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] [<code>-z</code> <var>EGO</var> | <code>--zone=</code><var>EGO</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-namestore-zonefile</code> can be used to manipulate records in a GNS zone.</p>
<p>The zonefile is read from standard input.</p>
<p>$ORIGIN entries in the zonefile will be treated as ego names (without the trailing &quot;.&quot;) and created if missing.</p>
<p>To implicity give an initial $ORIGIN, use the --ego flag.</p>
<p>All records will be created public and with relative expiration times set to the value provided in $TTL entries.</p>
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
<dt><code>-z</code> <var>EGO</var> | <code>--zone=</code><var>EGO</var></dt> 
<dd>Specifies the name of the ego controlling the private key for the zone. If not provided, we will attempt to use the default identity set for the &quot;namestore&quot;. Alternatively, a private key may be passed in Base32-encoding using the GNUNET_NAMESTORE_EGO_PRIVATE_KEY environment variable. The latter is useful to improve performance of tools like Ascension as it allows the command to skip IPC with the identity management subsystem.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-namestore(1)</p>
<p>The full documentation for GNUnet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
