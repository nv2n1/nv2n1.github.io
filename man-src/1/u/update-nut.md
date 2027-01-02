---
title: "update-nut(1)"
name: "update-nut"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-nut/"
description: "update-nut – create or upgrade NUT database"
---

<p><b>update-nut</b> - create or upgrade NUT database</p> <h2>SYNOPSIS</h2>
<pre><code>update-nut</code></pre><h2>DESCRIPTION</h2>
<p>Download the full ascii version of the USDA Nutrient Database, available from http://www.ars.usda.gov/nutrientdata or from http://nut.sourceforge.net, and unzip it in some directory.</p>
<p>Then, run &quot;update-nut&quot; to create or upgrade the <b>NUT</b> code in the SQLite database that runs the application in the same directory as the USDA Nutrient Database. If upgrading, you have to be in the same directory as the &quot;nut.db&quot; file. After this step, &quot;update-nut&quot; is not required for anything. Updating the <b>NUT</b> code with &quot;update-nut&quot; is independent of updating the USDA database, although it is certainly possible that the USDA could change the format of their tables, so that a later version of &quot;update-nut&quot; would be required in order to read their tables or display new nutrients. The main idea is that your personal data is permanent, even though the application code and USDA tables can change as necessary.</p> <h2>FILES</h2>
<pre>nut.db        All personal data, the USDA Nutrient Database, and Tcl scripts
nut.db-shm    Database shared memory area
nut.db-wal    Database write-ahead log
update-nut    Tcl script to create or update the NUT code in the database
nut           Tcl script to start the NUTsqlite program</pre> <h2>AUTHOR</h2>
<pre>Jim Jozwiak (jozwiak@gmail.com, av832@lafn.org)
http://nut.sourceforge.net/</pre> <h2>COPYING</h2>
<p>Copyright (C) 1996-2016 by Jim Jozwiak. This manual page was written by Étienne Mollier &lt;etienne.mollier@mailoo.org&gt; for the Debian distribution.</p>
