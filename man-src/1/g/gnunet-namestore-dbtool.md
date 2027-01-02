---
title: "gnunet-namestore-dbtool(1)"
name: "gnunet-namestore-dbtool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-namestore-dbtool/"
description: "gnunet-namestore-dbtool – manipulate GNU Name System (GNS) namestore database"
---

<p><code>gnunet-namestore-dbtool</code> – manipulate GNU Name System (GNS) namestore database</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-namestore-dbtool</code></td> <td>[<code>-i</code> | <code>--initialize</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-r</code> | <code>--reset</code>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-p</code> <var>PLUGIN</var> | <code>--plugin=</code><var>PLUGIN</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-namestore-dbtool</code> can be used to initialize or reset the namestore database.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-i</code> | <code>--initialize</code></dt> 
<dd>Desired operation is initialization of a database.</dd> 
<dt><code>-p</code> <var>PLUGINNAME</var> | <code>--plugin=</code><var>PLUGINNAME</var></dt> 
<dd>Use the plugin PLUGINNAME.</dd> 
<dt><code>-r</code> | <code>--reset</code></dt> 
<dd>Desired operation is reset and reinitialization of a database</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-namestore(1)</p>
<p>The full documentation for GNUnet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
