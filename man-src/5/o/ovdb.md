---
title: "ovdb(5)"
name: "ovdb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovdb/"
description: "ovdb – Overview storage method for INN"
---

<p>ovdb – Overview storage method for INN</p> <h2>DESCRIPTION</h2>
<p>The ovdb overview is a storage method that uses the Berkeley DB library to store overview data. It requires version 4.4 or later of the Berkeley DB library (4.7+ is recommended because older versions suffer from various issues).</p>
<p>The ovdb overview method makes use of the full transaction/logging/locking functionality of the Berkeley DB environment. Berkeley DB may be downloaded from &lt;https://www.oracle.com/database/technologies/related/berkeleydb.html&gt; and is needed to build the ovdb backend.</p>
<p>This method comes with a support utility which permits the manipulation of overview information. See <a href="/docs/linux/man/8-ovdb_stat/">ovdb_stat</a>(8) for more details.</p> <h2>UPGRADING</h2>
<p>There are several versions of the ovdb storage method:</p>
<ul> <li>Version 1, the initial version shipped with INN 2.3.0 up to INN 2.3.5.</li> <li>Version 2, with improved performance, since INN 2.4.0.</li> <li>Version 3, corresponding to version 2 with compression enabled, starting with INN 2.5.0.</li>
</ul>
<p>If you have a database created with a previous version of ovdb, your database will need to be upgraded using <b>ovdb_init</b>. See the <a href="/docs/linux/man/8-ovdb_init/">ovdb_init</a>(8) man page for upgrade instructions, as well as the &quot;COMPRESSION&quot; section below.</p>
<p>Note that when the Berkeley DB library is updated to a newer version, the ovdb database also needs being upgraded.</p> <h2>INSTALLATION</h2>
<p>If the Berkeley DB library is found at configure time, INN will be built with Berkeley DB support unless the <b>--without-bdb</b> flag is explicitly passed to configure. By default, configure will search for Berkeley DB in standard locations; there will be a message in the configure output indicating the pathname that will be used.</p>
<p>You can override this pathname by adding a path to the option, for instance <b>--with-bdb=/usr/BerkeleyDB.4.4</b>. This directory is expected to have subdirectories <i>include</i> and <i>lib</i> (<i>lib32</i> and <i>lib64</i> are also checked), containing respectively <i>db.h</i>, and the library itself. In case non-standard paths to the Berkeley DB libraries are used, one or both of the options <b>--with-bdb-include</b> and <b>--with-bdb-lib</b> can be given to configure with a path.</p>
<p>The ovdb database may take up more disk space for a given spool than the other overview methods. Plan on needing at least 1.1 KB for every article in your spool (not counting crossposts). So, if you have 5 million articles, you'll need at least 5.5 GB of disk space for ovdb. With compression enabled, this estimate changes to 0.9 KB per article, so you'll need at least 4.5 GB of disk space for 5 million articles. See the &quot;COMPRESSION&quot; section below. Plus, you'll need additional space for transaction logs: at least 100 MB. By default, the transaction logs go in the same directory as the database. To improve performance, they can be placed on a different disk -- see the &quot;DB_CONFIG&quot; section.</p> <h2>CONFIGURATION</h2>
<p>To enable the ovdb overview method, set the <i>ovmethod</i> parameter in <i>inn.conf</i> to &quot;ovdb&quot;. The ovdb database is stored in the directory specified by the <i>pathoverview</i> parameter in <i>inn.conf</i>. This is the &quot;DB_HOME&quot; directory. To start out, this directory should be empty (other than an optional <i>DB_CONFIG</i> file; see &quot;DB_CONFIG&quot; for details), and <b>innd</b> (or <b>makehistory</b>) will create the files as necessary in that directory. Also, make sure the directory is owned by the news user.</p>
<p>Other parameters for configuring ovdb are in the <i>ovdb.conf</i> configuration file. The following parameters can be set in that file:</p>
<dl> 
<dt><i>compress</i></dt> 
<dd>If INN was compiled with zlib, and this <i>compress</i> parameter is true, ovdb will compress overview records that are longer than 600 bytes. See the &quot;COMPRESSION&quot; section below.</dd> 
<dt><i>cachesize</i></dt> 
<dd>Size of the memory pool cache, in kilobytes. The cache will have a backing store file in the DB directory which will be at least as big. In general, the bigger the cache, the better. Use &quot;ovdb_stat -m&quot; to see cache hit percentages. To make a change of this parameter take effect, shut down and restart INN (be sure to kill all of the <b>nnrpd</b> processes when shutting down). Default is &quot;8000&quot; (KB), which is adequate for small to medium-sized servers. Large servers will probably need at least &quot;20000&quot; (KB).</dd> 
<dt><i>ncache</i></dt> 
<dd>Number of regions across which to split the cache. The region size is equal to <i>cachesize</i> divided by <i>ncache</i>. Default is &quot;1&quot; for <i>ncache</i>, that is to say the cache will be allocated contiguously in memory.</dd> 
<dt><i>numdbfiles</i></dt> 
<dd>Overview data is split between this many files. Currently, <b>innd</b> will keep all of the files open, so don't set this too high or <b>innd</b> may run out of file descriptors. <b>nnrpd</b> only opens one at a time, regardless. May be set to one, or just a few, but only do that if your OS supports large (&gt; 2 GB) files. Changing this parameter has no effect on an already-established database. Default is &quot;32&quot;.</dd> 
<dt><i>txn_nosync</i></dt> 
<dd>If txn_nosync is set to false, Berkeley DB flushes the log after every transaction. This minimizes the number of transactions that may be lost in the event of a crash, but results in significantly degraded performance. Default is true, in which case <b>ovdb_monitor</b> flushes the transaction logs every 30 seconds.</dd> 
<dt><i>useshm</i></dt> 
<dd>If <i>useshm</i> is set to true, Berkeley DB will use shared memory instead of mmap for its environment regions (cache, lock, etc). With some platforms, this may improve performance. Default is false.</dd> 
<dt><i>shmkey</i></dt> 
<dd>Sets the shared memory key used by Berkeley DB when <i>useshm</i> is true. Berkeley DB will create several (usually 5) shared memory segments, using sequentially numbered keys starting with &quot;shmkey&quot;. Choose a key that does not conflict with any existing shared memory segments on your system. Default is &quot;6400&quot;.</dd> 
<dt><i>pagesize</i></dt> 
<dd>Sets the page size for the DB files (in bytes). Must be a power of 2. Best choices are &quot;4096&quot; or &quot;8192&quot;. The default is &quot;8192&quot;. Changing this parameter has no effect on an already-established database.</dd> 
<dt><i>minkey</i></dt> 
<dd>Sets the minimum number of keys per page. See the Berkeley DB documentation for more information. Default is based on page size and whether compression is enabled:  <pre>   default_minkey = MAX(2, pagesize / 2600) if compress is false
   default_minkey = MAX(2, pagesize / 1500) if compress is true
    </pre> <p>The lowest allowed <i>minkey</i> is &quot;2&quot;. Setting <i>minkey</i> higher than the default is not recommended, as it will cause the databases to have a lot of overflow pages. Changing this parameter has no effect on an already-established database.</p> </dd> 
<dt><i>maxlocks</i></dt> 
<dd>Sets the Berkeley DB <i>lk_max</i> parameter, which is the maximum number of locks that can exist in the database at the same time. Default is &quot;4000&quot;.</dd> 
<dt><i>nocompact</i></dt> 
<dd>The <i>nocompact</i> parameter affects the behaviour of <b>expireover</b>. The <b>expireover</b> function in ovdb can do its job in one of two ways: by simply deleting expired records from the database; or by re-writing the overview records into a different location leaving out the expired records. The first method is faster, but it leaves 'holes' that result in space that can not immediately be reused. The second method 'compacts' the records by rewriting them. <p>If this parameter is set to &quot;0&quot;, <b>expireover</b> will compact all newsgroups; if set to &quot;1&quot;, <b>expireover</b> will not compact any newsgroups; and if set to a value greater than one, <b>expireover</b> will only compact groups that have less than that number of articles.</p> <p>Experience has shown that compacting has minimal effect (other than making <b>expireover</b> take longer) so the default is &quot;1&quot;. This parameter will probably be removed in the future.</p> </dd> 
<dt><i>readserver</i></dt> 
<dd>When the <i>readserver</i> parameter is set to false, each <b>nnrpd</b> process directly accesses the Berkeley DB environment. The process of attaching to the database (and detaching when finished) is fairly expensive, and can result in high loads in situations when there are lots of reader connections of relatively short duration. <p>When the <i>readserver</i> parameter is set to true, the <b>nnrpd</b> processes will access overview via a helper server (<b>ovdb_server</b> -- which is started by <b>ovdb_init</b>). All ovdb reads will then be funnelled through a single process with a cleaner interface to the underlying Berkeley DB database. This will result in cleaner shutdowns for the database, improving stability and avoiding deadlocks, timing issues and corrupted databases. That's why you should try to set this parameter to true if you are experiencing any instability in the ovdb overview method.</p> <p>Default value is true.</p> </dd> 
<dt><i>numrsprocs</i></dt> 
<dd>This parameter is only used when <i>readserver</i> is true. It sets the number of <b>ovdb_server</b> processes. As each <b>ovdb_server</b> can process only one transaction at a time, running more servers can improve reader response times. Default is &quot;5&quot;.</dd> 
<dt><i>maxrsconn</i></dt> 
<dd>This parameter is only used when <i>readserver</i> is true. It sets a maximum number of readers that a given <b>ovdb_server</b> process will serve at one time. This means the maximum number of readers for all of the <b>ovdb_server</b> processes is (<i>numrsprocs</i> * <i>maxrsconn</i>). This does <i>not</i> limit the actual number of readers, since <b>nnrpd</b> will fall back to opening the database directly if it can't connect to an <b>ovdb_server</b>. Default is &quot;0&quot;, which means an unlimited number of connections is allowed.</dd>
</dl> <h2>COMPRESSION</h2>
<p>The ovdb storage method has the ability to compress overview data before it is stored into the database. In addition to consuming less disk space, compression keeps the average size of the database keys smaller. This in turn increases the average number of keys per page, which can significantly improve performance and also helps keep the database more compact. This feature requires that INN be built with zlib. Only records larger than 600 bytes get compressed, because that is the point at which compression starts to become significant.</p>
<p>If compression is not enabled (either from the <i>compress</i> option in <i>ovdb.conf</i> or INN was not built with zlib support), the database will be backward compatible with older versions of ovdb. However, if compression is enabled, the database is marked with a newer version that will prevent older versions of ovdb from opening the database.</p>
<p>You can upgrade an existing database to use compression simply by setting <i>compress</i> to true in <i>ovdb.conf</i>. Note that existing records in the database will remain uncompressed; only new records added after enabling compression will be compressed.</p>
<p>If you disable compression on a database that previously had it enabled, new records will be stored uncompressed, but the database will still be incompatible with older versions of ovdb (and will also be incompatible with this version of ovdb if INN was not built with zlib support). So to downgrade to a completely uncompressed database, you will have to rebuild the database using <b>makehistory</b>.</p> <h2>DB_CONFIG</h2>
<p>A file called <i>DB_CONFIG</i> may be placed in the database directory (<i>pathoverview</i> in <i>inn.conf</i>) to customize where the various database files and transaction logs are written. By default, all of the files are written in the &quot;DB_HOME&quot; directory. One way to improve performance is to put the transaction logs on a different disk. To do this, put:</p>

<pre>    DB_LOG_DIR /path/to/logs
</pre>
<p>in the <i>DB_CONFIG</i> file. If the pathname you give starts with a &quot;/&quot;, it is treated as an absolute path; otherwise, it is relative to the &quot;DB_HOME&quot; directory. Make sure that any directories you specify exist and have proper ownership/mode before starting INN, because they won't be created automatically. Also, don't change the <i>DB_CONFIG</i> file while anything that uses ovdb is running.</p>
<p>Another thing that you can do with this file is to split the overview database across multiple disks. In the <i>DB_CONFIG</i> file, you can list directories that Berkeley DB will search when it goes to open a database.</p>
<p>For example, let's say that you have <i>pathoverview</i> set to <i>/mnt/overview</i> and you have four additional file systems created on <i>/mnt/ovX</i>. You would create a file <i>/mnt/overview/DB_CONFIG</i> containing the following lines:</p>

<pre>    set_data_dir /mnt/overview
    set_data_dir /mnt/ov1
    set_data_dir /mnt/ov2
    set_data_dir /mnt/ov3
    set_data_dir /mnt/ov4
</pre>
<p>Distribute your <i>ovNNNNN</i> files into the four filesystems (say, 8 each). When called upon to open a database file, the db library will look for it in each of the specified directories (in order). If said file is not found, one will be created in the first of those directories.</p>
<p>Whenever you change <i>DB_CONFIG</i> or move database files around, make sure all news processes that use the database are shut down first (including <b>nnrpd</b> processes).</p>
<p>The <i>DB_CONFIG</i> functionality is part of Berkeley DB itself, rather than something provided by ovdb. See the Berkeley DB documentation for complete details for the version of Berkeley DB that you're running.</p> <h2>RUNNING</h2>
<p>When starting the news system, <b>rc.news</b> will invoke the <b>ovdb_init</b> program. See the <a href="/docs/linux/man/8-ovdb_init/">ovdb_init</a>(8) man page for information about the tasks it performs. <b>ovdb_init</b> must be run before using the database.</p>
<p>And when stopping INN, <b>rc.news</b> kills the <b>ovdb_monitor</b> processes after the other INN processes have been shut down.</p> <h2>DIAGNOSTICS</h2>
<p>Problems relating to ovdb are logged to <i>news.err</i> with &quot;OVDB&quot; in the error message.</p>
<p>INN programs that use overview will fail to start up if the <b>ovdb_monitor</b> processes aren't running. Be sure to run <b>ovdb_init</b> before running anything that accesses overview.</p>
<p>Also, INN programs that use overview will fail to start up if the user running them is not the news user.</p>
<p>If a program accessing the database crashes, or otherwise exits uncleanly, it might leave a stale lock in the database. This lock could cause other processes to deadlock on that stale lock. To fix this, shut down all news processes (using &quot;kill -9&quot; if necessary) and then restart. <b>ovdb_init</b> should perform a recovery operation which will remove the locks and repair damage caused by killing the deadlocked processes.</p> <h2>FILES</h2>
<dl> 
<dt><i>pathetc</i>/inn.conf</dt> 
<dd>The <i>ovmethod</i> and <i>pathoverview</i> parameters are relevant to ovdb.</dd> 
<dt><i>pathetc</i>/ovdb.conf</dt> 
<dd>Optional configuration file for tuning. See &quot;CONFIGURATION&quot; above.</dd> 
<dt><i>pathoverview</i></dt> 
<dd>Directory where the database goes. Berkeley DB calls it the &quot;DB_HOME&quot; directory.</dd> 
<dt><i>pathoverview</i>/DB_CONFIG</dt> 
<dd>Optional file to configure the layout of the database files.</dd> 
<dt><i>pathrun</i>/ovdb.sem</dt> 
<dd>A file that gets locked by every process that is accessing the database. This is used by <b>ovdb_init</b> to determine whether the database is active or quiescent.</dd> 
<dt><i>pathrun</i>/ovdb_monitor.pid</dt> 
<dd>Contains the process ID of <b>ovdb_monitor</b>.</dd>
</dl> <h2>TO DO</h2>
<p>Implement a way to limit how many databases can be open at once (to reduce file descriptor usage); maybe using something similar to the cache code in legacy <i>ov3.c</i> file.</p> <h2>HISTORY</h2>
<p>Written by Heath Kehoe &lt;hakehoe@avalon.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-makehistory/">makehistory</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/8-ovdb_init/">ovdb_init</a>(8), <a href="/docs/linux/man/8-ovdb_monitor/">ovdb_monitor</a>(8), <a href="/docs/linux/man/8-ovdb_stat/">ovdb_stat</a>(8).</p>
<p>Berkeley DB documentation: in the <i>docs</i> directory of the Berkeley DB source distribution, or on the Oracle Berkeley DB web page (&lt;https://www.oracle.com/database/technologies/related/berkeleydb.html&gt;).</p>
