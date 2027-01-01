---
title: "pg_upgradecluster(1)"
name: "pg_upgradecluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_upgradecluster/"
description: "pg_upgradecluster – upgrade an existing PostgreSQL cluster to a new major version."
---

<p>pg_upgradecluster – upgrade an existing PostgreSQL cluster to a new major version.</p> <h2>SYNOPSIS</h2>
<pre><code>pg_upgradecluster [-v newversion] oldversion name [newdatadir]</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_upgradecluster</b> upgrades an existing PostgreSQL server cluster (i. e. a collection of databases served by a <b>postgres</b> instance) to a new version specified by <i>newversion</i> (default: latest available version). The configuration files of the old version are copied to the new cluster and adjusted for the new version.</p>
<p>By default, <b><a href="/docs/linux/man/1-pg_dump/">pg_dump</a></b>(1) is used to migrate data and indexes to the new cluster. This is slow, but safe. Upgrade variants based on <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1) can be selected using the <b>--method=upgrade</b> parameter. This is faster, but care must be taken when using it in the context of an operating system upgrade. The sorting order (&quot;collation&quot;) used in indexes is determined by <b>libc</b> and <b>libicu</b>, and new versions of these libraries might have a differ ordering, <b>requiring index rebuilds after the upgrade</b>, or acknowledging that the ordering did not change using the <b>ALTER COLLATION REFRESH VERSION</b> command. This step is not automated by <b>pg_upgradecluster</b>.</p>
<p>The cluster of the old version will be configured to use a previously unused port since the upgraded one will use the original port. The old cluster is not automatically removed. After upgrading, please verify that the new cluster indeed works as expected; if so, you should remove the old cluster with <b>pg_dropcluster</b>(8). Please note that the old cluster is set to &quot;manual&quot; startup mode, in order to avoid inadvertently changing it; this means that it will not be started automatically on system boot, and you have to use <b>pg_ctlcluster</b>(8) to start/stop it. See section &quot;STARTUP CONTROL&quot; in <b>pg_createcluster</b>(8) for details.</p>
<p>The <i>newdatadir</i> argument can be used to specify a non-default data directory of the upgraded cluster. It is passed to <b>pg_createcluster</b>. If not specified, this defaults to /var/lib/postgresql/<i>newversion</i>/<i>name</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> <i>newversion</i></dt> 
<dd>Set the version to upgrade to (default: latest available).</dd> 
<dt><b>--check</b></dt> 
<dd>Check if all packages required for the upgrade are installed.</dd> 
<dt><b>--force-packages</b></dt> 
<dd>Proceed with upgrading even when not all packages from the old PostgreSQL version are installed for the new version as well.</dd> 
<dt><b>--logfile</b> <i>filel</i></dt> 
<dd>Set a custom log file path for the upgraded database cluster.</dd> 
<dt><b>--locale=</b><i>locale</i></dt> 
<dd>Set the default locale for the upgraded database cluster. If this option is not specified, the locale is inherited from the old cluster. <p>When upgrading to PostgreSQL 11 or newer, this option no longer allows switching the encoding of individual databases. (<b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1) was changed to retain database encodings.)</p> </dd> 
<dt><b>--lc-collate=</b><i>locale</i></dt> 
 
<dt><b>--lc-ctype=</b><i>locale</i></dt> 
 
<dt><b>--lc-messages=</b><i>locale</i></dt> 
 
<dt><b>--lc-monetary=</b><i>locale</i></dt> 
 
<dt><b>--lc-numeric=</b><i>locale</i></dt> 
 
<dt><b>--lc-time=</b><i>locale</i></dt> 
<dd>Like <b>--locale</b>, but only sets the locale in the specified category.</dd> 
<dt><b>-m</b>, <b>--method=</b><b>dump</b>|<b>upgrade</b>|<b>link</b>|<b>clone</b></dt> 
<dd>Specify the upgrade method. <b>dump</b> uses <b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1), <b>upgrade</b> uses <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1). The default is <b>dump</b>. <p><b>link</b> and <b>clone</b> are shorthands for <b>-m upgrade --link</b> and <b>-m upgrade --clone</b>, respectively.</p> </dd> 
<dt><b>-k</b>, <b>--link</b></dt> 
<dd>In pg_upgrade mode, use hard links instead of copying files to the new cluster. This option is merely passed on to pg_upgrade. See <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1) for details.</dd> 
<dt><b>--clone</b></dt> 
<dd>In pg_upgrade mode, use efficient file cloning (also known as &quot;reflinks&quot; on some systems) instead of copying files to the new cluster. This option is merely passed on to pg_upgrade. See <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1) for details.</dd> 
<dt><b>--data-checksums</b>, <b>--no-data-checksums</b></dt> 
<dd>By default, the new cluster is set up to use data page checksums if the old cluster already uses them. Additionally, when using the <b>dump</b> upgrade method, the new cluster will use data page checksums when upgrading to PostgreSQL 18 or later (which enables data page checksums by default). <p>The <b>--method=dump</b> behavior can explictly be controlled by the <b>--data-checksums</b> and <b>--no-data-checksums</b> options.</p> </dd> 
<dt><b>-j</b>, <b>--jobs</b></dt> 
<dd>In pg_upgrade mode, number of simultaneous processes to use. This option is passed on to pg_upgrade. See <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1) for details. It is also used by the <b>analyze</b> upgrade hook (via the <b>PGJOBS</b> environment variable).</dd> 
<dt><b>--keep-port</b></dt> 
<dd>By default, the old cluster is moved to a new port, and the new cluster is moved to the original port so clients will see the upgraded cluster. This option disables that.</dd> 
<dt><b>--rename=</b><i>new cluster name</i></dt> 
<dd>Use a different name for the upgraded cluster.</dd> 
<dt><b>--old-bindir=</b><i>directory</i></dt> 
<dd>Passed to <b>pg_upgrade</b>.</dd> 
<dt><b>--maintenance-db=</b><i>database</i></dt> 
<dd>Database to connect to for maintenance queries. The default is <b>template1</b>.</dd> 
<dt><b>--[no-]start</b></dt> 
<dd>Start the new database cluster after upgrading. The default is to start the new cluster if the old cluster was running, or if upgrade hook scripts are present.</dd> 
<dt><b>--keep-on-error</b></dt> 
<dd>If upgrading fails, the newly created cluster is removed. This option disables that.</dd>
</dl> <h2>HOOK SCRIPTS</h2>
<p>Some PostgreSQL extensions like PostGIS need metadata in auxiliary tables which must not be upgraded from the old version, but rather initialized for the new version before copying the table data. For this purpose, extensions (as well as administrators, of course) can drop upgrade hook scripts into /etc/postgresql-common/pg_upgradecluster.d/. Script file names must consist entirely of upper and lower case letters, digits, underscores, and hyphens; in particular, dots (i. e. file extensions) are not allowed.</p>
<p>Scripts in that directory will be called with the following arguments:</p>
<p>&lt;old version&gt; &lt;cluster name&gt; &lt;new version&gt; &lt;phase&gt;</p>
<p>Phases:</p>
<dl> 
<dt><b>init</b></dt> 
<dd>A virgin cluster of version <i>new version</i> has been created, i. e. this new cluster will already have <b>template1</b> and <b>postgres</b>, but no user databases. Please note that you should not create tables in this phase, since they will be overwritten by the dump/restore or <b>pg_upgrade</b> operation.</dd> 
<dt><b>finish</b></dt> 
<dd>All data from the old version cluster has been restored into the new one. The old cluster still exists, but is not running.</dd>
</dl>
<p>Failing scripts will abort the upgrade. The scripts are called as the user who owns the database.</p> <h2>SEE ALSO</h2>
<p><b>pg_createcluster</b>(8), <b>pg_dropcluster</b>(8), <b>pg_lsclusters</b>(1), <b><a href="/docs/linux/man/1-pg_wrapper/">pg_wrapper</a></b>(1), <b><a href="/docs/linux/man/1-pg_dumpall/">pg_dumpall</a></b>(1), <b><a href="/docs/linux/man/1-pg_upgrade/">pg_upgrade</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;, Christoph Berg &lt;myon@debian.org&gt;</p>
