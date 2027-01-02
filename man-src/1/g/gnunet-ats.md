---
title: "gnunet-ats(1)"
name: "gnunet-ats"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-ats/"
description: "gnunet-ats – display information about transport resource allocation"
---

<p><code>gnunet-ats</code> – display information about transport resource allocation</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-ats</code></td> <td>[<code>-a</code> | <code>--all</code>] [<code>-C</code> <var>PEERID</var> | <code>--connect=</code><var>PEERID</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> <var>PEERID</var> | <code>--id=</code><var>PEERID</var>] [<code>-k</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-n</code> | <code>--numeric</code>] [<code>-p</code> <var>PREFERENCE</var> | <code>--preference=</code><var>PREFERENCE</var>] [<code>-q</code> | <code>--quotas</code>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-u</code> | <code>--used</code>] [<code>-V</code> | <code>--verbose</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-ats</code> can be used to display information about the GNUnet's transport selection mechanism. It shows information about the addresses and the assigned input and output bandwidth.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> | <code>--all</code></dt> 
<dd>List all addresses currently known to ats.</dd> 
<dt><code>-C</code> <var>PEERID</var> | <code>--connect=</code><var>PEERID</var></dt> 
<dd>Ask ATS to suggest an address for PEERID to transport to establish a connection. Note that you can use the gnunet-transport(1) commandline tool to force disconnects.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-i</code> <var>PEERID</var> | <code>--id=</code><var>PEERID</var></dt> 
<dd>Print information for a specific peer identity only.</dd> 
<dt><code>-k</code> <var>VALUE</var> | <code>--value=</code><var>VALUE</var></dt> 
<dd>Value to set for when changing preference values.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>Monitor changes to the bandwidth assignments continuously.</dd> 
<dt><code>-n</code> | <code>--numeric</code></dt> 
<dd>Do not resolve IP addresses to hostnames.</dd> 
<dt><code>-p</code> <var>PREFERENCE</var> | <code>--preference=</code><var>PREFERENCE</var></dt> 
<dd>Set preference values, -i, -k and -t required.</dd> 
<dt><code>-q</code> | <code>--quotas</code></dt> 
<dd>Print quotas for all network types</dd> 
<dt><code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var></dt> 
<dd>Preference type to change: latency | bandwidth</dd> 
<dt><code>-u</code> | <code>--used</code></dt> 
<dd>Print addresses actively used only</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Print verbose output (include ATS address properties)</dd> 
<dt>v | -version</dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-transport(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:bug-gnunet@gnu.org">bug-gnunet@gnu.org</a>&gt;.</p>
