---
title: "gnunet-namecache(1)"
name: "gnunet-namecache"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-namecache/"
description: "gnunet-namecache – inspect namecache"
---

<p><code>gnunet-namecache</code> – inspect namecache</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-namecache</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var>] [<code>-v</code> | <code>--version</code>] [<code>-z</code> <var>PKEY</var> | <code>--zone=</code><var>PKEY</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-namecache</code> can be used to inspect values in the namecache. It is passed the mandatory option 'z' ('--zone=') with the argument PKEY, and the mandatory option 'n' ('--name=') with the argument NAME.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var></dt> 
<dd>Name (label) of the record to display (mandatory option).</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd> 
<dt><code>-z</code> <var>PKEY</var> | <code>--zone=</code><var>PKEY</var></dt> 
<dd>Specifies the public key of the zone to inspect (mandatory option)</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-gns(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
