---
title: "gnunet-fs(1)"
name: "gnunet-fs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-fs/"
description: "gnunet-fs – measure and control the FS subsystem"
---

<p><code>gnunet-fs</code> – measure and control the FS subsystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-fs</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> | <code>--list-indexed</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-fs</code> is a tool to access various functions of GNUnet's FS subsystem from the command-line. Most of these are not expected to be useful for end-users. gnunet-fs can currently only be used to obtain a list of indexed files. Other functions should be added in the near future.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Configuration file to use.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-i</code> | <code>--list-indexed</code></dt> 
<dd>Print information about files that are currently indexed by file-sharing.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-publish(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
