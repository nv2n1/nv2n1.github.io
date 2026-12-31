---
title: "ovdb_init(8)"
name: "ovdb_init"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovdb_init/"
description: "ovdb_init – Prepare ovdb database for use"
---

<p>ovdb_init – Prepare ovdb database for use</p> <h2>SYNOPSIS</h2>
<pre><code>ovdb_init [-r|-u]</code></pre><h2>DESCRIPTION</h2>
<p>This command must be run before any other process can access the overview database. <b>ovdb_init</b> is normally invoked automatically by <b>rc.news</b> when starting the news system.</p>
<p><b>ovdb_init</b> performs the following steps:</p>
<dl> 
<dt>1.</dt> 
<dd>Creates the database environment, if necessary.</dd> 
<dt>2.</dt> 
<dd>If the database is idle (and if the <b>-u</b> option is not specified), it performs a normal recovery. The recovery will remove stale locks, recreate the memory pool cache, and repair any damage caused by a system crash or improper shutdown.</dd> 
<dt>3.</dt> 
<dd>If the <b>-u</b> option is specified, it performs any necessary upgrades to the database. See the &quot;UPGRADING&quot; section below.</dd> 
<dt>4.</dt> 
<dd>Starts the database housekeeping processes (<b>ovdb_monitor</b>) if they are not already running. (Unless the <b>-r</b> option is specified.)</dd> 
<dt>5.</dt> 
<dd>Starts the ovdb readserver processes (<b>ovdb_server</b>) if <i>readserver</i> in <i>ovdb.conf</i> is true, and if they are not already running. (Unless the <b>-r</b> option is specified.)</dd>
</dl>
<p>Returns exit status of &quot;0&quot; if all steps were completed successfully. In the event of an error, messages are written to syslog and/or stderr.</p>
<p>If a recovery was attempted but failed, the database may be damaged beyond repair, requiring a rebuild with <b>makehistory</b>.</p>
<p>This command can be run multiple times.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Perform recovery only. <b>ovdb_monitor</b> is not started.</dd> 
<dt><b>-u</b></dt> 
<dd>Perform any needed upgrades. Recovery is not attempted. <b>ovdb_monitor</b> is started if the upgrade succeeded. <p>This option can be used even if no upgrades are needed.</p> </dd>
</dl> <h2>UPGRADING</h2>
<p>There are two situations in which the database will need to be upgraded:</p>
<ul> <li>You upgrade the Berkeley DB library to a newer version, for example from 2.7.7 to 3.1.17. In this case, the Berkeley DB &quot;db-&gt;upgrade()&quot; method is used.</li> <li>You upgrade ovdb to a newer major version; i.e., ovdb-1.0 (shipped with INN 2.3.0 up to INN 2.3.5) to ovdb-2.0 (since INN 2.4.0).</li>
</ul>
<p>In both of these cases, the database is upgraded in-place; and the upgrade cannot be undone. Do not interrupt the upgrade process once it has started, because there is a risk of irreparable corruption. The upgrade may take several minutes to complete. If an upgrade does get interrupted, try running the upgrade again.</p>
<p>Here's an example procedure to upgrade a database created with Berkeley DB 2.7.7 to use Berkeley DB 3.1.17:</p>
<dl> 
<dt>1.</dt> 
<dd>Build and install the Berkeley DB 3.1.17 version;</dd> 
<dt>2.</dt> 
<dd>Run <b>configure</b> in the INN source tree and make sure it picks up the right Berkeley DB directory (e.g., <i>/usr/local/BerkeleyDB.3.1</i>);</dd> 
<dt>3.</dt> 
<dd>Do a &quot;make&quot;;</dd> 
<dt>4.</dt> 
<dd>Shut down INN (e.g., with &quot;rc.news stop&quot;) and be sure to kill all instances of <b>nnrpd</b> as well;</dd> 
<dt>5.</dt> 
<dd>Do a &quot;make update&quot; to install the new binaries;</dd> 
<dt>6.</dt> 
<dd>Run &quot;ovdb_init -u&quot; as the news user;</dd> 
<dt>7.</dt> 
<dd>Start INN with the &quot;rc.news&quot; command.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Heath Kehoe &lt;hakehoe@avalon.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-ovdb/">ovdb</a>(5), <a href="/docs/linux/man/8-makehistory/">makehistory</a>(8), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8).</p>
