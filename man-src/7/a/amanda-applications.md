---
title: "amanda-applications(7)"
name: "amanda-applications"
section: "7"
letter: "a"
url: "/docs/linux/man/7-amanda-applications/"
description: "amanda-applications – Application-api for amanda"
---

<p>amanda-applications – Application-api for amanda</p> <h2>DESCRIPTION</h2>
<p>Describe how to use application with Amanda</p> <h2>APPLICATIONS</h2>
<p>This section lists the applications included with Amanda. See the individual man pages for instructions on using them. For complete How-To information, consult the Amanda wiki at http://wiki.zmanda.com.</p>

<p>•<b><a href="/docs/linux/man/8-amgtar/">amgtar</a></b>(8), - use GNU Tar to backup and restore data.</p>

<p>•<b><a href="/docs/linux/man/8-ampgsql/">ampgsql</a></b>(8), - use PostgreSQL's continuous WAL archiving.</p>

<p>•<b><a href="/docs/linux/man/8-amraw/">amraw</a></b>(8), - use open and read to read the data.</p>

<p>•<b><a href="/docs/linux/man/8-amsamba/">amsamba</a></b>(8), - use smbclient to backup and restore data.</p>

<p>•<b><a href="/docs/linux/man/8-amstar/">amstar</a></b>(8), - use star to backup and restore data.</p>

<p>•<b><a href="/docs/linux/man/8-amsuntar/">amsuntar</a></b>(8), - use native tar on Solaris to backup and restore data.</p>

<p>•<b><a href="/docs/linux/man/8-amzfs-sendrecv/">amzfs-sendrecv</a></b>(8), - use zfs to create a snapshot and use 'zfs send' to generate the backup.</p>

<p>•<b><a href="/docs/linux/man/8-amzfs-snapshot/">amzfs-snapshot</a></b>(8), - use zfs to create a snapshot and for use with other applications (e.g. amgtar)</p> <h2>DEFINING APPLICATIONS</h2>
<p>An application is defined in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5) as follows:</p>

<pre>define application-tool $appconfigname {
   plugin &quot;$pluginname&quot;
   property &quot;$PROPERTY_NAME&quot; &quot;$PROPERTY_VALUE&quot;
   ...
}</pre><p>and then referenced in a dumptype as</p>
<pre>define dumptype $dumptypename {
   ...
   program &quot;APPLICATION&quot;
   application &quot;$appconfigname&quot;
}</pre>
<p>Application properties, like Amanda configuration parameters, are insensitive to case, and - (dash) and _ (underscore) may be used interchangeably.</p>
<p>See the individual plugin documentation for properties applicable to each plugin.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
