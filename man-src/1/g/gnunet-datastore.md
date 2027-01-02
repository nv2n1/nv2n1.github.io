---
title: "gnunet-datastore(1)"
name: "gnunet-datastore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-datastore/"
description: "gnunet-datastore – dump or insert (restore) GNUnet datastore databases"
---

<p><code>gnunet-datastore</code> – dump or insert (restore) GNUnet datastore databases</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-datastore</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> | <code>--dump</code>] [<code>-f</code> <var>FILENAME</var> | <code>--file=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> | <code>--insert</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-datastore</code> can be used to backup and restore or merge GNUnet datastores. This is useful if a datastore is to be migrated between SQL databases, e.g. from sqlite to postgres or vice versa. gnunet-datastore will dump the entire contents of the database or insert a dump file into the database.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Configuration file to use</dd> 
<dt><code>-d</code> | <code>--dump</code></dt> 
<dd>Dump all records to a file</dd> 
<dt><code>-f</code> <var>FILENAME</var> | <code>--file=</code><var>FILENAME</var></dt> 
<dd>File to dump to or insert from. Otherwise stdin/stdout are used.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-i</code> | <code>--insert</code></dt> 
<dd>Insert from dump file.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to FILENAME</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-publish(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
