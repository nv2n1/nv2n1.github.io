---
title: "BerkeleyDB(3)"
name: "berkeleydb"
section: "3"
letter: "b"
url: "/docs/linux/man/3-berkeleydb/"
description: "BerkeleyDB – Perl extension for Berkeley DB version 2, 3, 4, 5 or 6"
---

<p>BerkeleyDB – Perl extension for Berkeley DB version 2, 3, 4, 5 or 6</p> <h2>SYNOPSIS</h2>
<pre><code>  use BerkeleyDB;
  $env = new BerkeleyDB::Env [OPTIONS] ;
  $db  = tie %hash, 'BerkeleyDB::Hash', [OPTIONS] ;
  $db  = new BerkeleyDB::Hash [OPTIONS] ;
  $db  = tie %hash, 'BerkeleyDB::Btree', [OPTIONS] ;
  $db  = new BerkeleyDB::Btree [OPTIONS] ;
  $db  = tie @array, 'BerkeleyDB::Recno', [OPTIONS] ;
  $db  = new BerkeleyDB::Recno [OPTIONS] ;
  $db  = tie @array, 'BerkeleyDB::Queue', [OPTIONS] ;
  $db  = new BerkeleyDB::Queue [OPTIONS] ;
  $db  = new BerkeleyDB::Heap [OPTIONS] ;
  $db  = new BerkeleyDB::Unknown [OPTIONS] ;
  $status = BerkeleyDB::db_remove [OPTIONS]
  $status = BerkeleyDB::db_rename [OPTIONS]
  $status = BerkeleyDB::db_verify [OPTIONS]
  $hash{$key} = $value ;
  $value = $hash{$key} ;
  each %hash ;
  keys %hash ;
  values %hash ;
  $env = $db-&gt;Env()
  $status = $db-&gt;db_get()
  $status = $db-&gt;db_exists() ;
  $status = $db-&gt;db_put() ;
  $status = $db-&gt;db_del() ;
  $status = $db-&gt;db_sync() ;
  $status = $db-&gt;db_close() ;
  $status = $db-&gt;db_pget()
  $hash_ref = $db-&gt;db_stat() ;
  $status = $db-&gt;db_key_range();
  $type = $db-&gt;type() ;
  $status = $db-&gt;status() ;
  $boolean = $db-&gt;byteswapped() ;
  $status = $db-&gt;truncate($count) ;
  $status = $db-&gt;compact($start, $stop, $c_data, $flags, $end);
  $status = $db-&gt;get_blob_threshold($t1) ;
  $status = $db-&gt;get_blob_dir($dir) ;
  $bool = $env-&gt;cds_enabled();
  $bool = $db-&gt;cds_enabled();
  $lock = $db-&gt;cds_lock();
  $lock-&gt;cds_unlock();
  ($flag, $old_offset, $old_length) = $db-&gt;partial_set($offset, $length) ;
  ($flag, $old_offset, $old_length) = $db-&gt;partial_clear() ;
  $cursor = $db-&gt;db_cursor([$flags]) ;
  $newcursor = $cursor-&gt;c_dup([$flags]);
  $status = $cursor-&gt;c_get() ;
  $status = $cursor-&gt;c_put() ;
  $status = $cursor-&gt;c_del() ;
  $status = $cursor-&gt;c_count() ;
  $status = $cursor-&gt;c_pget() ;
  $status = $cursor-&gt;status() ;
  $status = $cursor-&gt;c_close() ;
  $stream = $cursor-&gt;db_stream() ;
  $cursor = $db-&gt;db_join() ;
  $status = $cursor-&gt;c_get() ;
  $status = $cursor-&gt;c_close() ;
  $status = $stream-&gt;size($S);
  $status = $stream-&gt;read($data, $offset, $size);
  $status = $stream-&gt;write($data, $offset);
  $status = $env-&gt;txn_checkpoint()
  $hash_ref = $env-&gt;txn_stat()
  $status = $env-&gt;set_mutexlocks()
  $status = $env-&gt;set_flags()
  $status = $env-&gt;set_timeout()
  $status = $env-&gt;lock_detect()
  $status = $env-&gt;lsn_reset()
  $status = $env-&gt;get_blob_threshold($t1) ;
  $status = $env-&gt;get_blob_dir($dir) ;
  $txn = $env-&gt;txn_begin() ;
  $db-&gt;Txn($txn);
  $txn-&gt;Txn($db1, $db2,...);
  $status = $txn-&gt;txn_prepare()
  $status = $txn-&gt;txn_commit()
  $status = $txn-&gt;txn_abort()
  $status = $txn-&gt;txn_id()
  $status = $txn-&gt;txn_discard()
  $status = $txn-&gt;set_timeout()
  $status = $env-&gt;set_lg_dir();
  $status = $env-&gt;set_lg_bsize();
  $status = $env-&gt;set_lg_max();
  $status = $env-&gt;set_data_dir() ;
  $status = $env-&gt;set_tmp_dir() ;
  $status = $env-&gt;set_verbose() ;
  $db_env_ptr = $env-&gt;DB_ENV() ;
  $BerkeleyDB::Error
  $BerkeleyDB::db_version
  # DBM Filters
  $old_filter = $db-&gt;filter_store_key  ( sub { ... } ) ;
  $old_filter = $db-&gt;filter_store_value( sub { ... } ) ;
  $old_filter = $db-&gt;filter_fetch_key  ( sub { ... } ) ;
  $old_filter = $db-&gt;filter_fetch_value( sub { ... } ) ;
  # deprecated, but supported
  $txn_mgr = $env-&gt;TxnMgr();
  $status = $txn_mgr-&gt;txn_checkpoint()
  $hash_ref = $txn_mgr-&gt;txn_stat()
  $txn = $txn_mgr-&gt;txn_begin() ;</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE: This document is still under construction. Expect it to be</b> <b>incomplete in places.</b></p>
<p>This Perl module provides an interface to most of the functionality available in Berkeley DB versions 2, 3, 5 and 6. In general it is safe to assume that the interface provided here to be identical to the Berkeley DB interface. The main changes have been to make the Berkeley DB API work in a Perl way. Note that if you are using Berkeley DB 2.x, the new features available in Berkeley DB 3.x or later are not available via this module.</p>
<p>The reader is expected to be familiar with the Berkeley DB documentation. Where the interface provided here is identical to the Berkeley DB library and the... TODO</p>
<p>The <b>db_appinit</b>, <b>db_cursor</b>, <b>db_open</b> and <b>db_txn</b> man pages are particularly relevant.</p>
<p>The interface to Berkeley DB is implemented with a number of Perl classes.</p> <h2>The BerkeleyDB::Env Class</h2>
<p>The <b>BerkeleyDB::Env</b> class provides an interface to the Berkeley DB function <b>db_appinit</b> in Berkeley DB 2.x or <b>db_env_create</b> and <b>DBENV-&gt;open</b> in Berkeley DB 3.x (or later). Its purpose is to initialise a number of sub-systems that can then be used in a consistent way in all the databases you make use of in the environment.</p>
<p>If you don't intend using transactions, locking or logging, then you shouldn't need to make use of <b>BerkeleyDB::Env</b>.</p>
<p>Note that an environment consists of a number of files that Berkeley DB manages behind the scenes for you. When you first use an environment, it needs to be explicitly created. This is done by including &quot;DB_CREATE&quot; with the &quot;Flags&quot; parameter, described below.</p> <h3>Synopsis</h3>
<pre>    $env = new BerkeleyDB::Env
             [ -Home         =&gt; $path, ]
             [ -Server       =&gt; $name, ]
             [ -CacheSize    =&gt; $number, ]
             [ -Config       =&gt; { name =&gt; value, name =&gt; value }, ]
             [ -ErrFile      =&gt; filename, ]
             [ -MsgFile      =&gt; filename, ]
             [ -ErrPrefix    =&gt; &quot;string&quot;, ]
             [ -Flags        =&gt; number, ]
             [ -SetFlags     =&gt; bitmask, ]
             [ -LockDetect   =&gt; number, ]
             [ -TxMax        =&gt; number, ]
             [ -LogConfig    =&gt; number, ]
             [ -MaxLockers   =&gt; number, ]
             [ -MaxLocks     =&gt; number, ]
             [ -MaxObjects   =&gt; number, ]
             [ -SharedMemKey =&gt; number, ]
             [ -Verbose      =&gt; boolean, ]
             [ -BlobThreshold=&gt; $number, ]
             [ -BlobDir      =&gt; directory, ]
             [ -Encrypt      =&gt; { Password =&gt; &quot;string&quot;,
                                  Flags    =&gt; number }, ]
</pre>
<p>All the parameters to the BerkeleyDB::Env constructor are optional.</p>
<dl> 
<dt>-Home</dt> 
<dd>If present, this parameter should point to an existing directory. Any files that <i>aren't</i> specified with an absolute path in the sub-systems that are initialised by the BerkeleyDB::Env class will be assumed to live in the <b>Home</b> directory. <p>For example, in the code fragment below the database &quot;fred.db&quot; will be opened in the directory &quot;/home/databases&quot; because it was specified as a relative path, but &quot;joe.db&quot; will be opened in &quot;/other&quot; because it was part of an absolute path.</p>  <pre>    $env = new BerkeleyDB::Env
             -Home         =&gt; &quot;/home/databases&quot;
    ...
    $db1 = new BerkeleyDB::Hash
             -Filename =&gt; &quot;fred.db&quot;,
             -Env =&gt; $env
    ...
    $db2 = new BerkeleyDB::Hash
             -Filename =&gt; &quot;/other/joe.db&quot;,
             -Env =&gt; $env
    ...
    </pre> </dd> 
<dt>-Server</dt> 
<dd>If present, this parameter should be the hostname of a server that is running the Berkeley DB RPC server. All databases will be accessed via the RPC server.</dd> 
<dt>-Encrypt</dt> 
<dd>If present, this parameter will enable encryption of all data before it is written to the database. This parameters must be given a hash reference. The format is shown below.  <pre>    -Encrypt =&gt; { -Password =&gt; &quot;abc&quot;, Flags =&gt; DB_ENCRYPT_AES }
    </pre> <p>Valid values for the Flags are 0 or &quot;DB_ENCRYPT_AES&quot;.</p> <p>This option requires Berkeley DB 4.1 or better.</p> </dd> 
<dt>-Cachesize</dt> 
<dd>If present, this parameter sets the size of the environments shared memory buffer pool.</dd> 
<dt>-TxMax</dt> 
<dd>If present, this parameter sets the number of simultaneous transactions that are allowed. Default 100. This default is definitely too low for programs using the MVCC capabilities.</dd> 
<dt>-LogConfig</dt> 
<dd>If present, this parameter is used to configure log options.</dd> 
<dt>-MaxLockers</dt> 
<dd>If present, this parameter is used to configure the maximum number of processes doing locking on the database. Default 1000.</dd> 
<dt>-MaxLocks</dt> 
<dd>If present, this parameter is used to configure the maximum number of locks on the database. Default 1000. This is often lower than required.</dd> 
<dt>-MaxObjects</dt> 
<dd>If present, this parameter is used to configure the maximum number of locked objects. Default 1000. This is often lower than required.</dd> 
<dt>-SharedMemKey</dt> 
<dd>If present, this parameter sets the base segment ID for the shared memory region used by Berkeley DB. <p>This option requires Berkeley DB 3.1 or better.</p> <p>Use &quot;$env-&gt;get_shm_key($id)&quot; to find out the base segment ID used once the environment is open.</p> </dd> 
<dt>-ThreadCount</dt> 
<dd>If present, this parameter declares the approximate number of threads that will be used in the database environment. This parameter is only necessary when the $env-&gt;failchk method will be used. It does not actually set the maximum number of threads but rather is used to determine memory sizing. <p>This option requires Berkeley DB 4.4 or better. It is only supported on Unix/Linux.</p> </dd> 
<dt>-BlobThreshold</dt> 
<dd>Sets the size threshold that will be used to decide when data is stored as a BLOB. This option must be set for a blobs to be used. <p>This option requires Berkeley DB 6.0 or better.</p> </dd> 
<dt>-BlobDir</dt> 
<dd>The directory where the BLOB objects are stored. <p>If not specified blob files are stores in the environment directoy.</p> <p>This option requires Berkeley DB 6.0 or better.</p> </dd> 
<dt>-Config</dt> 
<dd>This is a variation on the &quot;-Home&quot; parameter, but it allows finer control of where specific types of files will be stored. <p>The parameter expects a reference to a hash. Valid keys are: <b>DB_DATA_DIR</b>, <b>DB_LOG_DIR</b> and <b>DB_TMP_DIR</b></p> <p>The code below shows an example of how it can be used.</p>  <pre>    $env = new BerkeleyDB::Env
             -Config =&gt; { DB_DATA_DIR =&gt; &quot;/home/databases&quot;,
                          DB_LOG_DIR  =&gt; &quot;/home/logs&quot;,
                          DB_TMP_DIR  =&gt; &quot;/home/tmp&quot;
                        }
    ...
    </pre> </dd> 
<dt>-ErrFile</dt> 
<dd>Expects a filename or filehandle. Any errors generated internally by Berkeley DB will be logged to this file. A useful debug setting is to open environments with either  <pre>    -ErrFile =&gt; *STDOUT
    </pre> <p>or</p>  <pre>    -ErrFile =&gt; *STDERR
    </pre> </dd> 
<dt>-ErrPrefix</dt> 
<dd>Allows a prefix to be added to the error messages before they are sent to <b>-ErrFile</b>.</dd> 
<dt>-Flags</dt> 
<dd>The <b>Flags</b> parameter specifies both which sub-systems to initialise, as well as a number of environment-wide options. See the Berkeley DB documentation for more details of these options. <p>Any of the following can be specified by OR'ing them:</p> <p><b>DB_CREATE</b></p> <p>If any of the files specified do not already exist, create them.</p> <p><b>DB_INIT_CDB</b></p> <p>Initialise the Concurrent Access Methods</p> <p><b>DB_INIT_LOCK</b></p> <p>Initialise the Locking sub-system.</p> <p><b>DB_INIT_LOG</b></p> <p>Initialise the Logging sub-system.</p> <p><b>DB_INIT_MPOOL</b></p> <p>Initialize the shared memory buffer pool subsystem. This subsystem should be used whenever an application is using any Berkeley DB access method.</p> <p><b>DB_INIT_TXN</b></p> <p>Initialize the transaction subsystem. This subsystem should be used when recovery and atomicity of multiple operations are important. The DB_INIT_TXN flag implies the DB_INIT_LOG flag.</p> <p><b>DB_MPOOL_PRIVATE</b></p> <p>Create a private memory pool; see memp_open. Ignored unless DB_INIT_MPOOL is also specified.</p> <p><b>DB_INIT_MPOOL</b> is also specified.</p> <p><b>DB_NOMMAP</b></p> <p>Do not map this database into process memory.</p> <p><b>DB_RECOVER</b></p> <p>Run normal recovery on this environment before opening it for normal use. If this flag is set, the DB_CREATE flag must also be set since the regions will be removed and recreated.</p> <p>The db_appinit function returns successfully if DB_RECOVER is specified and no log files exist, so it is necessary to ensure all necessary log files are present before running recovery.</p> <p><b>DB_PRIVATE</b></p> <p><b>DB_RECOVER_FATAL</b></p> <p>Run catastrophic recovery on this environment before opening it for normal use. If this flag is set, the DB_CREATE flag must also be set since the regions will be removed and recreated.</p> <p>The db_appinit function returns successfully if DB_RECOVER_FATAL is specified and no log files exist, so it is necessary to ensure all necessary log files are present before running recovery.</p> <p><b>DB_THREAD</b></p> <p>Ensure that handles returned by the Berkeley DB subsystems are useable by multiple threads within a single process, i.e., that the system is free-threaded.</p> <p><b>DB_TXN_NOSYNC</b></p> <p>On transaction commit, do not synchronously flush the log; see txn_open. Ignored unless DB_INIT_TXN is also specified.</p> <p><b>DB_USE_ENVIRON</b></p> <p>The Berkeley DB process' environment may be permitted to specify information to be used when naming files; see Berkeley DB File Naming. As permitting users to specify which files are used can create security problems, environment information will be used in file naming for all users only if the DB_USE_ENVIRON flag is set.</p> <p><b>DB_USE_ENVIRON_ROOT</b></p> <p>The Berkeley DB process' environment may be permitted to specify information to be used when naming files; see Berkeley DB File Naming. As permitting users to specify which files are used can create security problems, if the DB_USE_ENVIRON_ROOT flag is set, environment information will be used for file naming only for users with a user-ID matching that of the superuser (specifically, users for whom the <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2) system call returns the user-ID 0).</p> </dd> 
<dt>-SetFlags</dt> 
<dd>Calls ENV-&gt;set_flags with the supplied bitmask. Use this when you need to make use of DB_ENV-&gt;set_flags before DB_ENV-&gt;open is called. <p>Only valid when Berkeley DB 3.x or better is used.</p> </dd> 
<dt>-LockDetect</dt> 
<dd>Specifies what to do when a lock conflict occurs. The value should be one of <p><b>DB_LOCK_DEFAULT</b></p> <p>Use the default policy as specified by db_deadlock.</p> <p><b>DB_LOCK_OLDEST</b></p> <p>Abort the oldest transaction.</p> <p><b>DB_LOCK_RANDOM</b></p> <p>Abort a random transaction involved in the deadlock.</p> <p><b>DB_LOCK_YOUNGEST</b></p> <p>Abort the youngest transaction.</p> </dd> 
<dt>-Verbose</dt> 
<dd>Add extra debugging information to the messages sent to <b>-ErrFile</b>.</dd>
</dl> <h3>Methods</h3>
<p>The environment class has the following methods:</p>
<dl> 
<dt>$env-&gt;errPrefix(&quot;string&quot;) ;</dt> 
<dd>This method is identical to the <b>-ErrPrefix</b> flag. It allows the error prefix string to be changed dynamically.</dd> 
<dt>$env-&gt;set_flags(bitmask, 1|0);</dt> 
 
<dt>$txn = $env-&gt;<b>TxnMgr()</b></dt> 
<dd>Constructor for creating a <b>TxnMgr</b> object. See &quot;TRANSACTIONS&quot; for more details of using transactions. <p>This method is deprecated. Access the transaction methods using the <b>txn_</b> methods below from the environment object directly.</p> </dd> 
<dt>$env-&gt;<b>txn_begin()</b></dt> 
<dd>TODO</dd> 
<dt>$env-&gt;<b>txn_stat()</b></dt> 
<dd>TODO</dd> 
<dt>$env-&gt;<b>txn_checkpoint()</b></dt> 
<dd>TODO</dd> 
<dt>$env-&gt;<b>status()</b></dt> 
<dd>Returns the status of the last BerkeleyDB::Env method.</dd> 
<dt>$env-&gt;<b>DB_ENV()</b></dt> 
<dd>Returns a pointer to the underlying DB_ENV data structure that Berkeley DB uses.</dd> 
<dt>$env-&gt;get_shm_key($id)</dt> 
<dd>Writes the base segment ID for the shared memory region used by the Berkeley DB environment into $id. Returns 0 on success. <p>This option requires Berkeley DB 4.2 or better.</p> <p>Use the &quot;-SharedMemKey&quot; option when opening the environmet to set the base segment ID.</p> </dd> 
<dt>$env-&gt;<b>set_isalive()</b></dt> 
<dd>Set the callback that determines if the thread of control, identified by the pid and tid arguments, is still running. This method should only be used in combination with $env-&gt;failchk. <p>This option requires Berkeley DB 4.4 or better.</p> </dd> 
<dt>$env-&gt;failchk($flags)</dt> 
<dd>The $env-&gt;failchk method checks for threads of control (either a true thread or a process) that have exited while manipulating Berkeley DB library data structures, while holding a logical database lock, or with an unresolved transaction (that is, a transaction that was never aborted or committed). <p>If $env-&gt;failchk determines a thread of control exited while holding database read locks, it will release those locks. If $env-&gt;failchk determines a thread of control exited with an unresolved transaction, the transaction will be aborted.</p> <p>Applications calling the $env-&gt;failchk method must have already called the $env-&gt;set_isalive method, on the same DB environment, and must have configured their database environment using the -ThreadCount flag. The ThreadCount flag cannot be used on an environment that wasn't previously initialized with it.</p> <p>This option requires Berkeley DB 4.4 or better.</p> </dd> 
<dt>$env-&gt;stat_print</dt> 
<dd>Prints statistical information. <p>If the &quot;MsgFile&quot; option is specified the output will be sent to the file. Otherwise output is sent to standard output.</p> <p>This option requires Berkeley DB 4.3 or better.</p> </dd> 
<dt>$env-&gt;lock_stat_print</dt> 
<dd>Prints locking subsystem statistics. <p>If the &quot;MsgFile&quot; option is specified the output will be sent to the file. Otherwise output is sent to standard output.</p> <p>This option requires Berkeley DB 4.3 or better.</p> </dd> 
<dt>$env-&gt;mutex_stat_print</dt> 
<dd>Prints mutex subsystem statistics. <p>If the &quot;MsgFile&quot; option is specified the output will be sent to the file. Otherwise output is sent to standard output.</p> <p>This option requires Berkeley DB 4.4 or better.</p> </dd> 
<dt>$status = $env-&gt;get_blob_threshold($t1) ;</dt> 
<dd>Sets the parameter $t1 to the threshold value (in bytes) that is used to determine when a data item is stored as a Blob.</dd> 
<dt>$status = $env-&gt;get_blob_dir($dir) ;</dt> 
<dd>Sets the $dir parameter to the directory where blob files are stored.</dd> 
<dt>$env-&gt;set_timeout($timeout, $flags)</dt> 
 
<dt>$env-&gt;<b>status()</b></dt> 
<dd>Returns the status of the last BerkeleyDB::Env method.</dd>
</dl> <h3>Examples</h3>
<p>TODO.</p> <h2>Global Classes</h2>
<pre>  $status = BerkeleyDB::db_remove [OPTIONS]
  $status = BerkeleyDB::db_rename [OPTIONS]
  $status = BerkeleyDB::db_verify [OPTIONS]
</pre> <h2>THE DATABASE CLASSES</h2>
<p><b>BerkeleyDB</b> supports the following database formats:</p>
<dl> 
<dt><b>BerkeleyDB::Hash</b></dt> 
<dd>This database type allows arbitrary key/value pairs to be stored in data files. This is equivalent to the functionality provided by other hashing packages like DBM, NDBM, ODBM, GDBM, and SDBM. Remember though, the files created using <b>BerkeleyDB::Hash</b> are not compatible with any of the other packages mentioned. <p>A default hashing algorithm, which will be adequate for most applications, is built into BerkeleyDB. If you do need to use your own hashing algorithm it is possible to write your own in Perl and have <b>BerkeleyDB</b> use it instead.</p> </dd> 
<dt><b>BerkeleyDB::Btree</b></dt> 
<dd>The Btree format allows arbitrary key/value pairs to be stored in a B+tree. <p>As with the <b>BerkeleyDB::Hash</b> format, it is possible to provide a user defined Perl routine to perform the comparison of keys. By default, though, the keys are stored in lexical order.</p> </dd> 
<dt><b>BerkeleyDB::Recno</b></dt> 
<dd>TODO.</dd> 
<dt><b>BerkeleyDB::Queue</b></dt> 
<dd>TODO.</dd> 
<dt><b>BerkeleyDB::Heap</b></dt> 
<dd>TODO.</dd> 
<dt><b>BerkeleyDB::Unknown</b></dt> 
<dd>This isn't a database format at all. It is used when you want to open an existing Berkeley DB database without having to know what type is it.</dd>
</dl>
<p>Each of the database formats described above is accessed via a corresponding <b>BerkeleyDB</b> class. These will be described in turn in the next sections.</p> <h2>BerkeleyDB::Hash</h2>
<p>Equivalent to calling <b>db_open</b> with type <b>DB_HASH</b> in Berkeley DB 2.x and calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_HASH</b> in Berkeley DB 3.x or greater.</p>
<p>Two forms of constructor are supported:</p>

<pre>    $db = new BerkeleyDB::Hash
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                [ -BlobThreshold=&gt; $number, ]
                [ -BlobDir      =&gt; directory, ]
                # BerkeleyDB::Hash specific
                [ -Ffactor       =&gt; number,]
                [ -Nelem         =&gt; number,]
                [ -Hash          =&gt; code reference,]
                [ -DupCompare    =&gt; code reference,]
</pre>
<p>and this</p>

<pre>    [$db =] tie %hash, 'BerkeleyDB::Hash',
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                [ -BlobThreshold=&gt; $number, ]
                [ -BlobDir      =&gt; directory, ]
                # BerkeleyDB::Hash specific
                [ -Ffactor       =&gt; number,]
                [ -Nelem         =&gt; number,]
                [ -Hash          =&gt; code reference,]
                [ -DupCompare    =&gt; code reference,]
</pre>
<p>When the &quot;tie&quot; interface is used, reading from and writing to the database is achieved via the tied hash. In this case the database operates like a Perl associative array that happens to be stored on disk.</p>
<p>In addition to the high-level tied hash interface, it is possible to make use of the underlying methods provided by Berkeley DB</p> <h3>Options</h3>
<p>In addition to the standard set of options (see &quot;COMMON OPTIONS&quot;) <b>BerkeleyDB::Hash</b> supports these options:</p>
<dl> 
<dt>-Property</dt> 
<dd>Used to specify extra flags when opening a database. The following flags may be specified by bitwise OR'ing together one or more of the following values: <p><b>DB_DUP</b></p> <p>When creating a new database, this flag enables the storing of duplicate keys in the database. If <b>DB_DUPSORT</b> is not specified as well, the duplicates are stored in the order they are created in the database.</p> <p><b>DB_DUPSORT</b></p> <p>Enables the sorting of duplicate keys in the database. Ignored if <b>DB_DUP</b> isn't also specified.</p> </dd> 
<dt>-Ffactor</dt> 
 
<dt>-Nelem</dt> 
<dd>See the Berkeley DB documentation for details of these options.</dd> 
<dt>-Hash</dt> 
<dd>Allows you to provide a user defined hash function. If not specified, a default hash function is used. Here is a template for a user-defined hash function  <pre>    sub hash
    {
        my ($data) = shift ;
        ...
        # return the hash value for $data
        return $hash ;
    }
    tie %h, &quot;BerkeleyDB::Hash&quot;,
        -Filename =&gt; $filename,
        -Hash     =&gt; \&amp;hash,
        ...
    </pre> <p>See &quot;&quot; for an example.</p> </dd> 
<dt>-DupCompare</dt> 
<dd>Used in conjunction with the <b>DB_DUPOSRT</b> flag.  <pre>    sub compare
    {
        my ($key, $key2) = @_ ;
        ...
        # return  0 if $key1 eq $key2
        #        -1 if $key1 lt $key2
        #         1 if $key1 gt $key2
        return (-1 , 0 or 1) ;
    }
    tie %h, &quot;BerkeleyDB::Hash&quot;,
        -Filename   =&gt; $filename,
        -Property   =&gt; DB_DUP|DB_DUPSORT,
        -DupCompare =&gt; \&amp;compare,
        ...
    </pre> </dd>
</dl> <h3>Methods</h3>
<p><b>BerkeleyDB::Hash</b> only supports the standard database methods. See &quot;COMMON DATABASE METHODS&quot;.</p> <h3>A Simple Tied Hash Example</h3>
<pre>    use strict ;
    use BerkeleyDB ;
    use vars qw( %h $k $v ) ;
    my $filename = &quot;fruit&quot; ;
    unlink $filename ;
    tie %h, &quot;BerkeleyDB::Hash&quot;,
                -Filename =&gt; $filename,
                -Flags    =&gt; DB_CREATE
        or die &quot;Cannot open file $filename: $! $BerkeleyDB::Error\n&quot; ;
    # Add a few key/value pairs to the file
    $h{&quot;apple&quot;} = &quot;red&quot; ;
    $h{&quot;orange&quot;} = &quot;orange&quot; ;
    $h{&quot;banana&quot;} = &quot;yellow&quot; ;
    $h{&quot;tomato&quot;} = &quot;red&quot; ;
    # Check for existence of a key
    print &quot;Banana Exists\n\n&quot; if $h{&quot;banana&quot;} ;
    # Delete a key/value pair.
    delete $h{&quot;apple&quot;} ;
    # print the contents of the file
    while (($k, $v) = each %h)
      { print &quot;$k -&gt; $v\n&quot; }
    untie %h ;
</pre>
<p>here is the output:</p>

<pre>    Banana Exists
    orange -&gt; orange
    tomato -&gt; red
    banana -&gt; yellow
</pre>
<p>Note that the like ordinary associative arrays, the order of the keys retrieved from a Hash database are in an apparently random order.</p> <h3>Another Simple Hash Example</h3>
<p>Do the same as the previous example but not using tie.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;fruit&quot; ;
    unlink $filename ;
    my $db = new BerkeleyDB::Hash
                -Filename =&gt; $filename,
                -Flags    =&gt; DB_CREATE
        or die &quot;Cannot open file $filename: $! $BerkeleyDB::Error\n&quot; ;
    # Add a few key/value pairs to the file
    $db-&gt;db_put(&quot;apple&quot;, &quot;red&quot;) ;
    $db-&gt;db_put(&quot;orange&quot;, &quot;orange&quot;) ;
    $db-&gt;db_put(&quot;banana&quot;, &quot;yellow&quot;) ;
    $db-&gt;db_put(&quot;tomato&quot;, &quot;red&quot;) ;
    # Check for existence of a key
    print &quot;Banana Exists\n\n&quot; if $db-&gt;db_get(&quot;banana&quot;, $v) == 0;
    # Delete a key/value pair.
    $db-&gt;db_del(&quot;apple&quot;) ;
    # print the contents of the file
    my ($k, $v) = (&quot;&quot;, &quot;&quot;) ;
    my $cursor = $db-&gt;db_cursor() ;
    while ($cursor-&gt;c_get($k, $v, DB_NEXT) == 0)
      { print &quot;$k -&gt; $v\n&quot; }
    undef $cursor ;
    undef $db ;
</pre> <h3>Duplicate keys</h3>
<p>The code below is a variation on the examples above. This time the hash has been inverted. The key this time is colour and the value is the fruit name. The <b>DB_DUP</b> flag has been specified to allow duplicates.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;fruit&quot; ;
    unlink $filename ;
    my $db = new BerkeleyDB::Hash
                -Filename =&gt; $filename,
                -Flags    =&gt; DB_CREATE,
                -Property  =&gt; DB_DUP
        or die &quot;Cannot open file $filename: $! $BerkeleyDB::Error\n&quot; ;
    # Add a few key/value pairs to the file
    $db-&gt;db_put(&quot;red&quot;, &quot;apple&quot;) ;
    $db-&gt;db_put(&quot;orange&quot;, &quot;orange&quot;) ;
    $db-&gt;db_put(&quot;green&quot;, &quot;banana&quot;) ;
    $db-&gt;db_put(&quot;yellow&quot;, &quot;banana&quot;) ;
    $db-&gt;db_put(&quot;red&quot;, &quot;tomato&quot;) ;
    $db-&gt;db_put(&quot;green&quot;, &quot;apple&quot;) ;
    # print the contents of the file
    my ($k, $v) = (&quot;&quot;, &quot;&quot;) ;
    my $cursor = $db-&gt;db_cursor() ;
    while ($cursor-&gt;c_get($k, $v, DB_NEXT) == 0)
      { print &quot;$k -&gt; $v\n&quot; }
    undef $cursor ;
    undef $db ;
</pre>
<p>here is the output:</p>

<pre>    orange -&gt; orange
    yellow -&gt; banana
    red -&gt; apple
    red -&gt; tomato
    green -&gt; banana
    green -&gt; apple
</pre> <h3>Sorting Duplicate Keys</h3>
<p>In the previous example, when there were duplicate keys, the values are sorted in the order they are stored in. The code below is identical to the previous example except the <b>DB_DUPSORT</b> flag is specified.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;fruit&quot; ;
    unlink $filename ;
    my $db = new BerkeleyDB::Hash
                -Filename =&gt; $filename,
                -Flags    =&gt; DB_CREATE,
                -Property  =&gt; DB_DUP | DB_DUPSORT
        or die &quot;Cannot open file $filename: $! $BerkeleyDB::Error\n&quot; ;
    # Add a few key/value pairs to the file
    $db-&gt;db_put(&quot;red&quot;, &quot;apple&quot;) ;
    $db-&gt;db_put(&quot;orange&quot;, &quot;orange&quot;) ;
    $db-&gt;db_put(&quot;green&quot;, &quot;banana&quot;) ;
    $db-&gt;db_put(&quot;yellow&quot;, &quot;banana&quot;) ;
    $db-&gt;db_put(&quot;red&quot;, &quot;tomato&quot;) ;
    $db-&gt;db_put(&quot;green&quot;, &quot;apple&quot;) ;
    # print the contents of the file
    my ($k, $v) = (&quot;&quot;, &quot;&quot;) ;
    my $cursor = $db-&gt;db_cursor() ;
    while ($cursor-&gt;c_get($k, $v, DB_NEXT) == 0)
      { print &quot;$k -&gt; $v\n&quot; }
    undef $cursor ;
    undef $db ;
</pre>
<p>Notice that in the output below the duplicate values are sorted.</p>

<pre>    orange -&gt; orange
    yellow -&gt; banana
    red -&gt; apple
    red -&gt; tomato
    green -&gt; apple
    green -&gt; banana
</pre> <h3>Custom Sorting Duplicate Keys</h3>
<p>Another variation</p>
<p>TODO</p> <h3>Changing the hash</h3>
<p>TODO</p> <h3>Using db_stat</h3>
<p>TODO</p> <h2>BerkeleyDB::Btree</h2>
<p>Equivalent to calling <b>db_open</b> with type <b>DB_BTREE</b> in Berkeley DB 2.x and calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_BTREE</b> in Berkeley DB 3.x or greater.</p>
<p>Two forms of constructor are supported:</p>

<pre>    $db = new BerkeleyDB::Btree
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                [ -BlobThreshold=&gt; $number, ]
                [ -BlobDir      =&gt; directory, ]
                # BerkeleyDB::Btree specific
                [ -Minkey        =&gt; number,]
                [ -Compare       =&gt; code reference,]
                [ -DupCompare    =&gt; code reference,]
                [ -Prefix        =&gt; code reference,]
</pre>
<p>and this</p>

<pre>    [$db =] tie %hash, 'BerkeleyDB::Btree',
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                [ -BlobThreshold=&gt; $number, ]
                [ -BlobDir      =&gt; directory, ]
                # BerkeleyDB::Btree specific
                [ -Minkey        =&gt; number,]
                [ -Compare       =&gt; code reference,]
                [ -DupCompare    =&gt; code reference,]
                [ -Prefix        =&gt; code reference,]
</pre> <h3>Options</h3>
<p>In addition to the standard set of options (see &quot;COMMON OPTIONS&quot;) <b>BerkeleyDB::Btree</b> supports these options:</p>
<dl> 
<dt>-Property</dt> 
<dd>Used to specify extra flags when opening a database. The following flags may be specified by bitwise OR'ing together one or more of the following values: <p><b>DB_DUP</b></p> <p>When creating a new database, this flag enables the storing of duplicate keys in the database. If <b>DB_DUPSORT</b> is not specified as well, the duplicates are stored in the order they are created in the database.</p> <p><b>DB_DUPSORT</b></p> <p>Enables the sorting of duplicate keys in the database. Ignored if <b>DB_DUP</b> isn't also specified.</p> </dd> 
<dt>Minkey</dt> 
<dd>TODO</dd> 
<dt>Compare</dt> 
<dd>Allow you to override the default sort order used in the database. See &quot;Changing the sort order&quot; for an example.  <pre>    sub compare
    {
        my ($key, $key2) = @_ ;
        ...
        # return  0 if $key1 eq $key2
        #        -1 if $key1 lt $key2
        #         1 if $key1 gt $key2
        return (-1 , 0 or 1) ;
    }
    tie %h, &quot;BerkeleyDB::Hash&quot;,
        -Filename   =&gt; $filename,
        -Compare    =&gt; \&amp;compare,
        ...
    </pre> </dd> 
<dt>Prefix</dt> 
<dd> <pre>    sub prefix
    {
        my ($key, $key2) = @_ ;
        ...
        # return number of bytes of $key2 which are
        # necessary to determine that it is greater than $key1
        return $bytes ;
    }
    tie %h, &quot;BerkeleyDB::Hash&quot;,
        -Filename   =&gt; $filename,
        -Prefix     =&gt; \&amp;prefix,
        ...
=item DupCompare
    sub compare
    {
        my ($key, $key2) = @_ ;
        ...
        # return  0 if $key1 eq $key2
        #        -1 if $key1 lt $key2
        #         1 if $key1 gt $key2
        return (-1 , 0 or 1) ;
    }
    tie %h, &quot;BerkeleyDB::Hash&quot;,
        -Filename   =&gt; $filename,
        -DupCompare =&gt; \&amp;compare,
        ...
    </pre> </dd> 
<dt>set_bt_compress</dt> 
<dd>Enabled compression of the btree data. The callback interface is not supported at present. Need Berkeley DB 4.8 or better.</dd>
</dl> <h3>Methods</h3>
<p><b>BerkeleyDB::Btree</b> supports the following database methods. See also &quot;COMMON DATABASE METHODS&quot;.</p>
<p>All the methods below return 0 to indicate success.</p>
<dl> 
<dt>$status = $db-&gt;db_key_range($key, $less, $equal, $greater [, $flags])</dt> 
<dd>Given a key, $key, this method returns the proportion of keys less than $key in $less, the proportion equal to $key in $equal and the proportion greater than $key in $greater. <p>The proportion is returned as a double in the range 0.0 to 1.0.</p> </dd>
</dl> <h3>A Simple Btree Example</h3>
<p>The code below is a simple example of using a btree database.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;tree&quot; ;
    unlink $filename ;
    my %h ;
    tie %h, 'BerkeleyDB::Btree',
                -Filename   =&gt; $filename,
                -Flags      =&gt; DB_CREATE
      or die &quot;Cannot open $filename: $! $BerkeleyDB::Error\n&quot; ;
    # Add a key/value pair to the file
    $h{'Wall'} = 'Larry' ;
    $h{'Smith'} = 'John' ;
    $h{'mouse'} = 'mickey' ;
    $h{'duck'}  = 'donald' ;
    # Delete
    delete $h{&quot;duck&quot;} ;
    # Cycle through the keys printing them in order.
    # Note it is not necessary to sort the keys as
    # the btree will have kept them in order automatically.
    foreach (keys %h)
      { print &quot;$_\n&quot; }
    untie %h ;
</pre>
<p>Here is the output from the code above. The keys have been sorted using Berkeley DB's default sorting algorithm.</p>

<pre>    Smith
    Wall
    mouse
</pre> <h3>Changing the sort order</h3>
<p>It is possible to supply your own sorting algorithm if the one that Berkeley DB used isn't suitable. The code below is identical to the previous example except for the case insensitive compare function.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;tree&quot; ;
    unlink $filename ;
    my %h ;
    tie %h, 'BerkeleyDB::Btree',
                -Filename   =&gt; $filename,
                -Flags      =&gt; DB_CREATE,
                -Compare    =&gt; sub { lc $_[0] cmp lc $_[1] }
      or die &quot;Cannot open $filename: $!\n&quot; ;
    # Add a key/value pair to the file
    $h{'Wall'} = 'Larry' ;
    $h{'Smith'} = 'John' ;
    $h{'mouse'} = 'mickey' ;
    $h{'duck'}  = 'donald' ;
    # Delete
    delete $h{&quot;duck&quot;} ;
    # Cycle through the keys printing them in order.
    # Note it is not necessary to sort the keys as
    # the btree will have kept them in order automatically.
    foreach (keys %h)
      { print &quot;$_\n&quot; }
    untie %h ;
</pre>
<p>Here is the output from the code above.</p>

<pre>    mouse
    Smith
    Wall
</pre>
<p>There are a few point to bear in mind if you want to change the ordering in a BTREE database:</p>
<dl> 
<dt>1.</dt> 
<dd>The new compare function must be specified when you create the database.</dd> 
<dt>2.</dt> 
<dd>You cannot change the ordering once the database has been created. Thus you must use the same compare function every time you access the database.</dd>
</dl> <h3>Using db_stat</h3>
<p>TODO</p> <h2>BerkeleyDB::Recno</h2>
<p>Equivalent to calling <b>db_open</b> with type <b>DB_RECNO</b> in Berkeley DB 2.x and calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_RECNO</b> in Berkeley DB 3.x or greater.</p>
<p>Two forms of constructor are supported:</p>

<pre>    $db = new BerkeleyDB::Recno
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                # BerkeleyDB::Recno specific
                [ -Delim           =&gt; byte,]
                [ -Len             =&gt; number,]
                [ -Pad             =&gt; byte,]
                [ -Source          =&gt; filename,]
</pre>
<p>and this</p>

<pre>    [$db =] tie @arry, 'BerkeleyDB::Recno',
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                # BerkeleyDB::Recno specific
                [ -Delim           =&gt; byte,]
                [ -Len             =&gt; number,]
                [ -Pad             =&gt; byte,]
                [ -Source          =&gt; filename,]
</pre> <h3>A Recno Example</h3>
<p>Here is a simple example that uses RECNO (if you are using a version of Perl earlier than 5.004_57 this example won't work -- see &quot;Extra RECNO Methods&quot; for a workaround).</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my $filename = &quot;text&quot; ;
    unlink $filename ;
    my @h ;
    tie @h, 'BerkeleyDB::Recno',
                -Filename   =&gt; $filename,
                -Flags      =&gt; DB_CREATE,
                -Property   =&gt; DB_RENUMBER
      or die &quot;Cannot open $filename: $!\n&quot; ;
    # Add a few key/value pairs to the file
    $h[0] = &quot;orange&quot; ;
    $h[1] = &quot;blue&quot; ;
    $h[2] = &quot;yellow&quot; ;
    push @h, &quot;green&quot;, &quot;black&quot; ;
    my $elements = scalar @h ;
    print &quot;The array contains $elements entries\n&quot; ;
    my $last = pop @h ;
    print &quot;popped $last\n&quot; ;
    unshift @h, &quot;white&quot; ;
    my $first = shift @h ;
    print &quot;shifted $first\n&quot; ;
    # Check for existence of a key
    print &quot;Element 1 Exists with value $h[1]\n&quot; if $h[1] ;
    untie @h ;
</pre>
<p>Here is the output from the script:</p>

<pre>    The array contains 5 entries
    popped black
    shifted white
    Element 1 Exists with value blue
    The last element is green
    The 2nd last element is yellow
</pre> <h2>BerkeleyDB::Queue</h2>
<p>Equivalent to calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_QUEUE</b> in Berkeley DB 3.x or greater. This database format isn't available if you use Berkeley DB 2.x.</p>
<p>Two forms of constructor are supported:</p>

<pre>    $db = new BerkeleyDB::Queue
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                # BerkeleyDB::Queue specific
                [ -Len             =&gt; number,]
                [ -Pad             =&gt; byte,]
                [ -ExtentSize    =&gt; number, ]
</pre>
<p>and this</p>

<pre>    [$db =] tie @arry, 'BerkeleyDB::Queue',
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                # BerkeleyDB::Queue specific
                [ -Len             =&gt; number,]
                [ -Pad             =&gt; byte,]
</pre> <h2>BerkeleyDB::Heap</h2>
<p>Equivalent to calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_HEAP</b> in Berkeley DB 5.2.x or greater. This database format isn't available if you use an older version of Berkeley DB.</p>
<p>One form of constructor is supported:</p>

<pre>    $db = new BerkeleyDB::Heap
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
                [ -BlobThreshold=&gt; $number, ]
                [ -BlobDir      =&gt; directory, ]
                # BerkeleyDB::Heap specific
                [ -HeapSize      =&gt; number, ]
                [ -HeapSizeGb    =&gt; number, ]
</pre> <h2>BerkeleyDB::Unknown</h2>
<p>This class is used to open an existing database.</p>
<p>Equivalent to calling <b>db_open</b> with type <b>DB_UNKNOWN</b> in Berkeley DB 2.x and calling <b>db_create</b> followed by <b>DB-&gt;open</b> with type <b>DB_UNKNOWN</b> in Berkeley DB 3.x or greater.</p>
<p>The constructor looks like this:</p>

<pre>    $db = new BerkeleyDB::Unknown
                [ -Filename      =&gt; &quot;filename&quot;, ]
                [ -Subname       =&gt; &quot;sub-database name&quot;, ]
                [ -Flags         =&gt; flags,]
                [ -Property      =&gt; flags,]
                [ -Mode          =&gt; number,]
                [ -Cachesize     =&gt; number,]
                [ -Lorder        =&gt; number,]
                [ -Pagesize      =&gt; number,]
                [ -Env           =&gt; $env,]
                [ -Txn           =&gt; $txn,]
                [ -Encrypt       =&gt; { Password =&gt; &quot;string&quot;,
                                      Flags    =&gt; number }, ],
</pre> <h3>An example</h3> <h2>COMMON OPTIONS</h2>
<p>All database access class constructors support the common set of options defined below. All are optional.</p>
<dl> 
<dt>-Filename</dt> 
<dd>The database filename. If no filename is specified, a temporary file will be created and removed once the program terminates.</dd> 
<dt>-Subname</dt> 
<dd>Specifies the name of the sub-database to open. This option is only valid if you are using Berkeley DB 3.x or greater.</dd> 
<dt>-Flags</dt> 
<dd>Specify how the database will be opened/created. The valid flags are: <p><b>DB_CREATE</b></p> <p>Create any underlying files, as necessary. If the files do not already exist and the <b>DB_CREATE</b> flag is not specified, the call will fail.</p> <p><b>DB_NOMMAP</b></p> <p>Not supported by BerkeleyDB.</p> <p><b>DB_RDONLY</b></p> <p>Opens the database in read-only mode.</p> <p><b>DB_THREAD</b></p> <p>Not supported by BerkeleyDB.</p> <p><b>DB_TRUNCATE</b></p> <p>If the database file already exists, remove all the data before opening it.</p> </dd> 
<dt>-Mode</dt> 
<dd>Determines the file protection when the database is created. Defaults to 0666.</dd> 
<dt>-Cachesize</dt> 
 
<dt>-Lorder</dt> 
 
<dt>-Pagesize</dt> 
 
<dt>-Env</dt> 
<dd>When working under a Berkeley DB environment, this parameter <p>Defaults to no environment.</p> </dd> 
<dt>-Encrypt</dt> 
<dd>If present, this parameter will enable encryption of all data before it is written to the database. This parameters must be given a hash reference. The format is shown below.  <pre>    -Encrypt =&gt; { -Password =&gt; &quot;abc&quot;, Flags =&gt; DB_ENCRYPT_AES }
    </pre> <p>Valid values for the Flags are 0 or &quot;DB_ENCRYPT_AES&quot;.</p> <p>This option requires Berkeley DB 4.1 or better.</p> </dd> 
<dt>-Txn</dt> 
<dd>TODO.</dd>
</dl> <h2>COMMON DATABASE METHODS</h2>
<p>All the database interfaces support the common set of methods defined below.</p>
<p>All the methods below return 0 to indicate success.</p> <h3>$env = $db-&gt;<b>Env()</b>;</h3>
<p>Returns the environment object the database is associated with or &quot;undef&quot; when no environment was used when opening the database.</p> <h3>$status = $db-&gt;db_get($key, $value [, $flags])</h3>
<p>Given a key ($key) this method reads the value associated with it from the database. If it exists, the value read from the database is returned in the $value parameter.</p>
<p>The <b>$flags</b><b></b> parameter is optional. If present, it must be set to <b>one</b> of the following values:</p>
<dl> 
<dt><b>DB_GET_BOTH</b></dt> 
<dd>When the <b>DB_GET_BOTH</b> flag is specified, <b>db_get</b> checks for the existence of <b>both</b> the $key <b>and</b> $value in the database.</dd> 
<dt><b>DB_SET_RECNO</b></dt> 
<dd>TODO.</dd>
</dl>
<p>In addition, the following value may be set by bitwise OR'ing it into the <b>$flags</b><b></b> parameter:</p>
<dl> 
<dt><b>DB_RMW</b></dt> 
<dd>TODO</dd>
</dl>
<p>The variant &quot;db_pget&quot; allows you to query a secondary database:</p>

<pre>        $status = $sdb-&gt;db_pget($skey, $pkey, $value);
</pre>
<p>using the key $skey in the secondary db to lookup $pkey and $value from the primary db.</p> <h3>$status = $db-&gt;db_exists($key [, $flags])</h3>
<p>This method checks for the existence of the given key ($key), but does not read the value. If the key is not found, <b>db_exists</b> will return <b>DB_NOTFOUND</b>. Requires BDB 4.6 or better.</p> <h3>$status = $db-&gt;db_put($key, $value [, $flags])</h3>
<p>Stores a key/value pair in the database.</p>
<p>The <b>$flags</b><b></b> parameter is optional. If present it must be set to <b>one</b> of the following values:</p>
<dl> 
<dt><b>DB_APPEND</b></dt> 
<dd>This flag is only applicable when accessing a <b>BerkeleyDB::Recno</b> database. <p>TODO.</p> </dd> 
<dt><b>DB_NOOVERWRITE</b></dt> 
<dd>If this flag is specified and $key already exists in the database, the call to <b>db_put</b> will return <b>DB_KEYEXIST</b>.</dd>
</dl> <h3>$status = $db-&gt;db_del($key [, $flags])</h3>
<p>Deletes a key/value pair in the database associated with $key. If duplicate keys are enabled in the database, <b>db_del</b> will delete <b>all</b> key/value pairs with key $key.</p>
<p>The <b>$flags</b><b></b> parameter is optional and is currently unused.</p> <h3>$status = $env-&gt;stat_print([$flags])</h3>
<p>Prints statistical information.</p>
<p>If the &quot;MsgFile&quot; option is specified the output will be sent to the file. Otherwise output is sent to standard output.</p>
<p>This option requires Berkeley DB 4.3 or better.</p> <h3>$status = $db-&gt;<b>db_sync()</b></h3>
<p>If any parts of the database are in memory, write them to the database.</p> <h3>$cursor = $db-&gt;db_cursor([$flags])</h3>
<p>Creates a cursor object. This is used to access the contents of the database sequentially. See CURSORS for details of the methods available when working with cursors.</p>
<p>The <b>$flags</b><b></b> parameter is optional. If present it must be set to <b>one</b> of the following values:</p>
<dl> 
<dt><b>DB_RMW</b></dt> 
<dd>TODO.</dd>
</dl> <h3>($flag, $old_offset, $old_length) = $db-&gt;partial_set($offset, $length) ;</h3>
<p>TODO</p> <h3>($flag, $old_offset, $old_length) = $db-&gt;<b>partial_clear()</b> ;</h3>
<p>TODO</p> <h3>$db-&gt;<b>byteswapped()</b></h3>
<p>TODO</p> <h3>$status = $db-&gt;get_blob_threshold($t1) ;</h3>
<p>Sets the parameter $t1 to the threshold value (in bytes) that is used to determine when a data item is stored as a Blob.</p> <h3>$status = $db-&gt;get_blob_dir($dir) ;</h3>
<p>Sets the $dir parameter to the directory where blob files are stored.</p> <h3>$db-&gt;<b>type()</b></h3>
<p>Returns the type of the database. The possible return code are <b>DB_HASH</b> for a <b>BerkeleyDB::Hash</b> database, <b>DB_BTREE</b> for a <b>BerkeleyDB::Btree</b> database and <b>DB_RECNO</b> for a <b>BerkeleyDB::Recno</b> database. This method is typically used when a database has been opened with <b>BerkeleyDB::Unknown</b>.</p> <h3>$bool = $env-&gt;<b>cds_enabled()</b>;</h3>
<p>Returns true if the Berkeley DB environment $env has been opened on CDS mode.</p> <h3>$bool = $db-&gt;<b>cds_enabled()</b>;</h3>
<p>Returns true if the database $db has been opened on CDS mode.</p> <h3>$lock = $db-&gt;<b>cds_lock()</b>;</h3>
<p>Creates a CDS write lock object $lock.</p>
<p>It is a fatal error to attempt to create a cds_lock if the Berkeley DB environment has not been opened in CDS mode.</p> <h3>$lock-&gt;<b>cds_unlock()</b>;</h3>
<p>Removes a CDS lock. The destruction of the CDS lock object automatically calls this method.</p>
<p>Note that if multiple CDS lock objects are created, the underlying write lock will not be released until all CDS lock objects are either explicitly unlocked with this method, or the CDS lock objects have been destroyed.</p> <h3>$ref = $db-&gt;<b>db_stat()</b></h3>
<p>Returns a reference to an associative array containing information about the database. The keys of the associative array correspond directly to the names of the fields defined in the Berkeley DB documentation. For example, in the DB documentation, the field <b>bt_version</b> stores the version of the Btree database. Assuming you called <b>db_stat</b> on a Btree database the equivalent field would be accessed as follows:</p>

<pre>    $version = $ref-&gt;{'bt_version'} ;
</pre>
<p>If you are using Berkeley DB 3.x or better, this method will work will all database formats. When DB 2.x is used, it only works with <b>BerkeleyDB::Btree</b>.</p> <h3>$status = $db-&gt;<b>status()</b></h3>
<p>Returns the status of the last $db method called.</p> <h3>$status = $db-&gt;truncate($count)</h3>
<p>Truncates the database and returns the number or records deleted in $count.</p> <h3>$status = $db-&gt;compact($start, $stop, $c_data, $flags, $end);</h3>
<p>Compacts the database $db.</p>
<p>All the parameters are optional - if only want to make use of some of them, use &quot;undef&quot; for those you don't want. Trailing unused parameters can be omitted. For example, if you only want to use the $c_data parameter to set the &quot;compact_fillpercent&quot;, write you code like this</p>

<pre>    my %hash;
    $hash{compact_fillpercent} = 50;
    $db-&gt;compact(undef, undef, \%hash);
</pre>
<p>The parameters operate identically to the C equivalent of this method. The $c_data needs a bit of explanation - it must be a hash reference. The values of the following keys can be set before calling &quot;compact&quot; and will affect the operation of the compaction.</p>
<ul> <li>compact_fillpercent</li> <li>compact_timeout</li>
</ul>
<p>The following keys, along with associated values, will be created in the hash reference if the &quot;compact&quot; operation was successful.</p>
<ul> <li>compact_deadlock</li> <li>compact_levels</li> <li>compact_pages_free</li> <li>compact_pages_examine</li> <li>compact_pages_truncated</li>
</ul>
<p>You need to be running Berkeley DB 4.4 or better if you want to make use of &quot;compact&quot;.</p> <h3>$status = $db-&gt;associate($secondary, \&amp;key_callback)</h3>
<p>Associate $db with the secondary DB $secondary</p>
<p>New key/value pairs inserted to the database will be passed to the callback which must set its third argument to the secondary key to allow lookup. If an array reference is set multiple keys secondary keys will be associated with the primary database entry.</p>
<p>Data may be retrieved fro the secondary database using &quot;db_pget&quot; to also obtain the primary key.</p>
<p>Secondary databased are maintained automatically.</p> <h3>$status = $db-&gt;associate_foreign($secondary, callback, $flags)</h3>
<p>Associate a foreign key database $db with the secondary DB $secondary.</p>
<p>The second parameter must be a reference to a sub or &quot;undef&quot;.</p>
<p>The $flags parameter must be either &quot;DB_FOREIGN_CASCADE&quot;, &quot;DB_FOREIGN_ABORT&quot; or &quot;DB_FOREIGN_NULLIFY&quot;.</p>
<p>When the flags parameter is &quot;DB_FOREIGN_NULLIFY&quot; the second parameter is a reference to a sub of the form</p>

<pre>    sub foreign_cb
    {
        my $key = \$_[0];
        my $value = \$_[1];
        my $foreignkey = \$_[2];
        my $changed = \$_[3] ;
        # for ... set $$value and set $$changed to 1
        return 0;
    }
    $foreign_db-&gt;associate_foreign($secondary, \&amp;foreign_cb, DB_FOREIGN_NULLIFY);
</pre> <h2>CURSORS</h2>
<p>A cursor is used whenever you want to access the contents of a database in sequential order. A cursor object is created with the &quot;db_cursor&quot;</p>
<p>A cursor object has the following methods available:</p> <h3>$newcursor = $cursor-&gt;c_dup($flags)</h3>
<p>Creates a duplicate of $cursor. This method needs Berkeley DB 3.0.x or better.</p>
<p>The $flags parameter is optional and can take the following value:</p>
<dl> 
<dt>DB_POSITION</dt> 
<dd>When present this flag will position the new cursor at the same place as the existing cursor.</dd>
</dl> <h3>$status = $cursor-&gt;c_get($key, $value, $flags)</h3>
<p>Reads a key/value pair from the database, returning the data in $key and $value. The key/value pair actually read is controlled by the $flags parameter, which can take <b>one</b> of the following values:</p>
<dl> 
<dt><b>DB_FIRST</b></dt> 
<dd>Set the cursor to point to the first key/value pair in the database. Return the key/value pair in $key and $value.</dd> 
<dt><b>DB_LAST</b></dt> 
<dd>Set the cursor to point to the last key/value pair in the database. Return the key/value pair in $key and $value.</dd> 
<dt><b>DB_NEXT</b></dt> 
<dd>If the cursor is already pointing to a key/value pair, it will be incremented to point to the next key/value pair and return its contents. <p>If the cursor isn't initialised, <b>DB_NEXT</b> works just like <b>DB_FIRST</b>.</p> <p>If the cursor is already positioned at the last key/value pair, <b>c_get</b> will return <b>DB_NOTFOUND</b>.</p> </dd> 
<dt><b>DB_NEXT_DUP</b></dt> 
<dd>This flag is only valid when duplicate keys have been enabled in a database. If the cursor is already pointing to a key/value pair and the key of the next key/value pair is identical, the cursor will be incremented to point to it and their contents returned.</dd> 
<dt><b>DB_PREV</b></dt> 
<dd>If the cursor is already pointing to a key/value pair, it will be decremented to point to the previous key/value pair and return its contents. <p>If the cursor isn't initialised, <b>DB_PREV</b> works just like <b>DB_LAST</b>.</p> <p>If the cursor is already positioned at the first key/value pair, <b>c_get</b> will return <b>DB_NOTFOUND</b>.</p> </dd> 
<dt><b>DB_CURRENT</b></dt> 
<dd>If the cursor has been set to point to a key/value pair, return their contents. If the key/value pair referenced by the cursor has been deleted, <b>c_get</b> will return <b>DB_KEYEMPTY</b>.</dd> 
<dt><b>DB_SET</b></dt> 
<dd>Set the cursor to point to the key/value pair referenced by <b>$key</b><b></b> and return the value in <b></b><b>$value</b><b></b>.</dd> 
<dt><b>DB_SET_RANGE</b></dt> 
<dd>This flag is a variation on the <b>DB_SET</b> flag. As well as returning the value, it also returns the key, via <b>$key</b><b></b>. When used with a <b>BerkeleyDB::Btree</b> database the key matched by <b>c_get</b> will be the shortest key (in length) which is greater than or equal to the key supplied, via <b></b><b>$key</b><b></b>. This allows partial key searches. See ??? for an example of how to use this flag.</dd> 
<dt><b>DB_GET_BOTH</b></dt> 
<dd>Another variation on <b>DB_SET</b>. This one returns both the key and the value.</dd> 
<dt><b>DB_SET_RECNO</b></dt> 
<dd>TODO.</dd> 
<dt><b>DB_GET_RECNO</b></dt> 
<dd>TODO.</dd>
</dl>
<p>In addition, the following value may be set by bitwise OR'ing it into the <b>$flags</b><b></b> parameter:</p>
<dl> 
<dt><b>DB_RMW</b></dt> 
<dd>TODO.</dd>
</dl> <h3>$status = $cursor-&gt;c_put($key, $value, $flags)</h3>
<p>Stores the key/value pair in the database. The position that the data is stored in the database is controlled by the $flags parameter, which must take <b>one</b> of the following values:</p>
<dl> 
<dt><b>DB_AFTER</b></dt> 
<dd>When used with a Btree or Hash database, a duplicate of the key referenced by the current cursor position will be created and the contents of <b>$value</b><b></b> will be associated with it - <b></b><b>$key</b><b></b> is ignored. The new key/value pair will be stored immediately after the current cursor position. Obviously the database has to have been opened with <b>DB_DUP</b>. <p>When used with a Recno ... TODO</p> </dd> 
<dt><b>DB_BEFORE</b></dt> 
<dd>When used with a Btree or Hash database, a duplicate of the key referenced by the current cursor position will be created and the contents of <b>$value</b><b></b> will be associated with it - <b></b><b>$key</b><b></b> is ignored. The new key/value pair will be stored immediately before the current cursor position. Obviously the database has to have been opened with <b>DB_DUP</b>. <p>When used with a Recno ... TODO</p> </dd> 
<dt><b>DB_CURRENT</b></dt> 
<dd>If the cursor has been initialised, replace the value of the key/value pair stored in the database with the contents of <b>$value</b><b></b>.</dd> 
<dt><b>DB_KEYFIRST</b></dt> 
<dd>Only valid with a Btree or Hash database. This flag is only really used when duplicates are enabled in the database and sorted duplicates haven't been specified. In this case the key/value pair will be inserted as the first entry in the duplicates for the particular key.</dd> 
<dt><b>DB_KEYLAST</b></dt> 
<dd>Only valid with a Btree or Hash database. This flag is only really used when duplicates are enabled in the database and sorted duplicates haven't been specified. In this case the key/value pair will be inserted as the last entry in the duplicates for the particular key.</dd>
</dl> <h3>$status = $cursor-&gt;c_del([$flags])</h3>
<p>This method deletes the key/value pair associated with the current cursor position. The cursor position will not be changed by this operation, so any subsequent cursor operation must first initialise the cursor to point to a valid key/value pair.</p>
<p>If the key/value pair associated with the cursor have already been deleted, <b>c_del</b> will return <b>DB_KEYEMPTY</b>.</p>
<p>The <b>$flags</b><b></b> parameter is not used at present.</p> <h3>$status = $cursor-&gt;c_count($cnt [, $flags])</h3>
<p>Stores the number of duplicates at the current cursor position in <b>$cnt</b><b></b>.</p>
<p>The <b>$flags</b><b></b> parameter is not used at present. This method needs Berkeley DB 3.1 or better.</p> <h3>$status = $cursor-&gt;<b>status()</b></h3>
<p>Returns the status of the last cursor method as a dual type.</p> <h3>$status = $cursor-&gt;<b>c_pget()</b> ;</h3>
<p>See &quot;db_pget&quot;</p> <h3>$status = $cursor-&gt;<b>c_close()</b></h3>
<p>Closes the cursor <b>$cursor</b><b></b>.</p> <h3>$stream = $cursor-&gt;db_stream($flags);</h3>
<p>Create a BerkeleyDB::DbStream object to read the blob at the current cursor location. See Blob for details of the the BerkeleyDB::DbStream object.</p>
<p>$flags must be one or more of the following OR'ed together</p>
<p>DB_STREAM_READ DB_STREAM_WRITE DB_STREAM_SYNC_WRITE</p>
<p>For full information on the flags refer to the Berkeley DB Reference Guide.</p> <h3>Cursor Examples</h3>
<p>TODO</p>
<p>Iterating from first to last, then in reverse.</p>
<p>examples of each of the flags.</p> <h2>JOIN</h2>
<p>Join support for BerkeleyDB is in progress. Watch this space.</p>
<p>TODO</p> <h2>TRANSACTIONS</h2>
<p>Transactions are created using the &quot;txn_begin&quot; method on BerkeleyDB::Env:</p>

<pre>        my $txn = $env-&gt;txn_begin;
</pre>
<p>If this is a nested transaction, supply the parent transaction as an argument:</p>

<pre>        my $child_txn = $env-&gt;txn_begin($parent_txn);
</pre>
<p>Then in order to work with the transaction, you must set it as the current transaction on the database handles you want to work with:</p>

<pre>        $db-&gt;Txn($txn);
</pre>
<p>Or for multiple handles:</p>

<pre>        $txn-&gt;Txn(@handles);
</pre>
<p>The current transaction is given by BerkeleyDB each time to the various BDB operations. In the C api it is required explicitly as an argument to every operation.</p>
<p>To commit a transaction call the &quot;commit&quot; method on it:</p>

<pre>        $txn-&gt;txn_commit;
</pre>
<p>and to roll back call abort:</p>

<pre>        $txn-&gt;txn_abort
</pre>
<p>After committing or aborting a child transaction you need to set the active transaction again using &quot;Txn&quot;.</p> <h2>BerkeleyDBB::DbStream -- support for BLOB</h2>
<p>Blob support is available in Berkeley DB starting with version 6.0. Refer to the section &quot;Blob Support&quot; in the Berkeley DB Programmer Reference for details of how Blob supports works.</p>
<p>A Blob is access via a BerkeleyDBB::DbStream object. This is created via a cursor object.</p>

<pre>    # Note - error handling not shown below.
    # Set the key we want
    my $k = &quot;some key&quot;;
    # Don't want the value retrieved by the cursor,
    # so use partial_set to make sure no data is retrieved.
    my $v = '';
    $cursor-&gt;partial_set(0,0) ;
    $cursor-&gt;c_get($k, $v, DB_SET) ;
    $cursor-&gt;partial_clear() ;
    # Now create a stream to the blob
    my $stream = $cursor-&gt;db_stream(DB_STREAM_WRITE) ;
    # get the size of the blob
    $stream-&gt;size(my $s) ;
    # Read the first 1k of data from the blob
    my $data ;
    $stream-&gt;read($data, 0, 1024);
</pre>
<p>A BerkeleyDB::DbStream object has the following methods available:</p> <h3>$status = $stream-&gt;size($SIZE);</h3>
<p>Outputs the length of the Blob in the $SIZE parameter.</p> <h3>$status = $stream-&gt;read($data, $offset, $size);</h3>
<p>Read from the blob. $offset is the number of bytes from the start of the blob to read from. $size if the number of bytes to read.</p> <h3>$status = $stream-&gt;write($data, $offset, $flags);</h3>
<p>Write $data to the blob, starting at offset $offset.</p>
<p>Example</p>
<p>Below is an example of how to walk through a database when you don't know beforehand which entries are blobs and which are not.</p>

<pre>    while (1)
    {
        my $k = '';
        my $v = '';
        $cursor-&gt;partial_set(0,0) ;
        my $status = $cursor-&gt;c_get($k, $v, DB_NEXT) ;
        $cursor-&gt;partial_clear();
        last if $status != 0 ;
        my $stream = $cursor-&gt;db_stream(DB_STREAM_WRITE);
        if (defined $stream)
        {
            # It's a Blob
            $stream-&gt;size(my $s) ;
        }
        else
        {
            # Not a Blob
            $cursor-&gt;c_get($k, $v, DB_CURRENT) ;
        }
    }
</pre> <h2>Berkeley DB Concurrent Data Store (CDS)</h2>
<p>The Berkeley DB <i>Concurrent Data Store</i> (CDS) is a lightweight locking mechanism that is useful in scenarios where transactions are overkill.</p> <h3>What is CDS?</h3>
<p>The Berkeley DB CDS interface is a simple lightweight locking mechanism that allows safe concurrent access to Berkeley DB databases. Your application can have multiple reader and write processes, but Berkeley DB will arrange it so that only one process can have a write lock against the database at a time, i.e. multiple processes can read from a database concurrently, but all write processes will be serialised.</p> <h3>Should I use it?</h3>
<p>Whilst this simple locking model is perfectly adequate for some applications, it will be too restrictive for others. Before deciding on using CDS mode, you need to be sure that it is suitable for the expected behaviour of your application.</p>
<p>The key features of this model are</p>
<ul> <li>All writes operations are serialised.</li> <li>A write operation will block until all reads have finished.</li>
</ul>
<p>There are a few of the attributes of your application that you need to be aware of before choosing to use CDS.</p>
<p>Firstly, if you application needs either recoverability or transaction support, then CDS will not be suitable.</p>
<p>Next what is the ratio of read operation to write operations will your application have?</p>
<p>If it is carrying out mostly read operations, and very few writes, then CDS may be appropriate.</p>
<p>What is the expected throughput of reads/writes in your application?</p>
<p>If you application does 90% writes and 10% reads, but on average you only have a transaction every 5 seconds, then the fact that all writes are serialised will not matter, because there will hardly ever be multiple writes processes blocking.</p>
<p>In summary CDS mode may be appropriate for your application if it performs mostly reads and very few writes or there is a low throughput. Also, if you do not need to be able to roll back a series of database operations if an error occurs, then CDS is ok.</p>
<p>If any of these is not the case you will need to use Berkeley DB transactions. That is outside the scope of this document.</p> <h3>Locking Used</h3>
<p>Berkeley DB implements CDS mode using two kinds of lock behind the scenes - namely read locks and write locks. A read lock allows multiple processes to access the database for reading at the same time. A write lock will only get access to the database when there are no read or write locks active. The write lock will block until the process holding the lock releases it.</p>
<p>Multiple processes with read locks can all access the database at the same time as long as no process has a write lock. A process with a write lock can only access the database if there are no other active read or write locks.</p>
<p>The majority of the time the Berkeley DB CDS mode will handle all locking without your application having to do anything. There are a couple of exceptions you need to be aware of though - these will be discussed in &quot;Safely Updating Records&quot; and &quot;Implicit Cursors&quot; below.</p>
<p>A Berkeley DB Cursor (created with &quot;$db-&gt;db_cursor&quot;) will by hold a lock on the database until it is either explicitly closed or destroyed. This means the lock has the potential to be long lived.</p>
<p>By default Berkeley DB cursors create a read lock, but it is possible to create a cursor that holds a write lock, thus</p>

<pre>    $cursor = $db-&gt;db_cursor(DB_WRITECURSOR);
</pre>
<p>Whilst either a read or write cursor is active, it will block any other processes that wants to write to the database.</p>
<p>To avoid blocking problems, only keep cursors open as long as they are needed. The same is true when you use the &quot;cursor&quot; method or the &quot;cds_lock&quot; method.</p>
<p>For full information on CDS see the &quot;Berkeley DB Concurrent Data Store applications&quot; section in the Berkeley DB Reference Guide.</p> <h3>Opening a database for CDS</h3>
<p>Here is the typical signature that is used when opening a database in CDS mode.</p>

<pre>    use BerkeleyDB ;
    my $env = new BerkeleyDB::Env
                  -Home   =&gt; &quot;./home&quot; ,
                  -Flags  =&gt; DB_CREATE| DB_INIT_CDB | DB_INIT_MPOOL
        or die &quot;cannot open environment: $BerkeleyDB::Error\n&quot;;
    my $db  = new BerkeleyDB::Hash
                -Filename       =&gt; 'test1.db',
                -Flags          =&gt; DB_CREATE,
                -Env            =&gt; $env
        or die &quot;cannot open database: $BerkeleyDB::Error\n&quot;;
</pre>
<p>or this, if you use the tied interface</p>

<pre>    tie %hash, &quot;BerkeleyDB::Hash&quot;,
                -Filename       =&gt; 'test2.db',
                -Flags          =&gt; DB_CREATE,
                -Env            =&gt; $env
        or die &quot;cannot open database: $BerkeleyDB::Error\n&quot;;
</pre>
<p>The first thing to note is that you <b>MUST</b> always use a Berkeley DB environment if you want to use locking with Berkeley DB.</p>
<p>Remember, that apart from the actual database files you explicitly create yourself, Berkeley DB will create a few behind the scenes to handle locking - they usually have names like &quot;__db.001&quot;. It is therefore a good idea to use the &quot;-Home&quot; option, unless you are happy for all these files to be written in the current directory.</p>
<p>Next, remember to include the &quot;DB_CREATE&quot; flag when opening the environment for the first time. A common mistake is to forget to add this option and then wonder why the application doesn't work.</p>
<p>Finally, it is vital that all processes that are going to access the database files use the same Berkeley DB environment.</p> <h3>Safely Updating a Record</h3>
<p>One of the main gotchas when using CDS is if you want to update a record in a database, i.e. you want to retrieve a record from a database, modify it in some way and put it back in the database.</p>
<p>For example, say you are writing a web application and you want to keep a record of the number of times your site is accessed in a Berkeley DB database. So your code will have a line of code like this (assume, of course, that %hash has been tied to a Berkeley DB database):</p>

<pre>    $hash{Counter} ++ ;
</pre>
<p>That may look innocent enough, but there is a race condition lurking in there. If I rewrite the line of code using the low-level Berkeley DB API, which is what will actually be executed, the race condition may be more apparent:</p>

<pre>    $db-&gt;db_get(&quot;Counter&quot;, $value);
    ++ $value ;
    $db-&gt;db_put(&quot;Counter&quot;, $value);
</pre>
<p>Consider what happens behind the scenes when you execute the commands above. Firstly, the existing value for the key &quot;Counter&quot; is fetched from the database using &quot;db_get&quot;. A read lock will be used for this part of the update. The value is then incremented, and the new value is written back to the database using &quot;db_put&quot;. This time a write lock will be used.</p>
<p>Here's the problem - there is nothing to stop two (or more) processes executing the read part at the same time. Remember multiple processes can hold a read lock on the database at the same time. So both will fetch the same value, let's say 7, from the database. Both increment the value to 8 and attempt to write it to the database. Berkeley DB will ensure that only one of the processes gets a write lock, while the other will be blocked. So the process that happened to get the write lock will store the value 8 to the database and release the write lock. Now the other process will be unblocked, and it too will write the value 8 to the database. The result, in this example, is we have missed a hit in the counter.</p>
<p>To deal with this kind of scenario, you need to make the update atomic. A convenience method, called &quot;cds_lock&quot;, is supplied with the BerkeleyDB module for this purpose. Using &quot;cds_lock&quot;, the counter update code can now be rewritten thus:</p>

<pre>    my $lk = $dbh-&gt;cds_lock() ;
    $hash{Counter} ++ ;
    $lk-&gt;cds_unlock;
</pre>
<p>or this, where scoping is used to limit the lifetime of the lock object</p>

<pre>    {
        my $lk = $dbh-&gt;cds_lock() ;
        $hash{Counter} ++ ;
    }
</pre>
<p>Similarly, &quot;cds_lock&quot; can be used with the native Berkeley DB API</p>

<pre>    my $lk = $dbh-&gt;cds_lock() ;
    $db-&gt;db_get(&quot;Counter&quot;, $value);
    ++ $value ;
    $db-&gt;db_put(&quot;Counter&quot;, $value);
    $lk-&gt;unlock;
</pre>
<p>The &quot;cds_lock&quot; method will ensure that the current process has exclusive access to the database until the lock is either explicitly released, via the &quot;$lk-&gt;cds_unlock()&quot; or by the lock object being destroyed.</p>
<p>If you are interested, all that &quot;cds_lock&quot; does is open a &quot;write&quot; cursor. This has the useful side-effect of holding a write-lock on the database until the cursor is deleted. This is how you create a write-cursor</p>

<pre>    $cursor = $db-&gt;db_cursor(DB_WRITECURSOR);
</pre>
<p>If you have instantiated multiple &quot;cds_lock&quot; objects for one database within a single process, that process will hold a write-lock on the database until <i>ALL</i> &quot;cds_lock&quot; objects have been destroyed.</p>
<p>As with all write-cursors, you should try to limit the scope of the &quot;cds_lock&quot; to as short a time as possible. Remember the complete database will be locked to other process whilst the write lock is in place.</p> <h3>Cannot write with a read cursor while a write cursor is active</h3>
<p>This issue is easier to demonstrate with an example, so consider the code below. The intention of the code is to increment the values of all the elements in a database by one.</p>

<pre>    # Assume $db is a database opened in a CDS environment.
    # Create a write-lock
    my $lock = $db-&gt;db_cursor(DB_WRITECURSOR);
    # or
    # my $lock = $db-&gt;cds_lock();
    my $cursor = $db-&gt;db_cursor();
    # Now loop through the database, and increment
    # each value using c_put.
    while ($cursor-&gt;c_get($key, $value, DB_NEXT) == 0)
    {
         $cursor-&gt;c_put($key, $value+1, DB_CURRENT) == 0
             or die &quot;$BerkeleyDB::Error\n&quot;;
    }
</pre>
<p>When this code is run, it will fail on the &quot;c_put&quot; line with this error</p>

<pre>    Write attempted on read-only cursor
</pre>
<p>The read cursor has automatically disallowed a write operation to prevent a deadlock.</p>
<p>So the rule is -- you <b>CANNOT</b> carry out a write operation using a read-only cursor (i.e. you cannot use &quot;c_put&quot; or &quot;c_del&quot;) whilst another write-cursor is already active.</p>
<p>The workaround for this issue is to just use &quot;db_put&quot; instead of &quot;c_put&quot;, like this</p>

<pre>    # Assume $db is a database opened in a CDS environment.
    # Create a write-lock
    my $lock = $db-&gt;db_cursor(DB_WRITECURSOR);
    # or
    # my $lock = $db-&gt;cds_lock();
    my $cursor = $db-&gt;db_cursor();
    # Now loop through the database, and increment
    # each value using c_put.
    while ($cursor-&gt;c_get($key, $value, DB_NEXT) == 0)
    {
         $db-&gt;db_put($key, $value+1) == 0
             or die &quot;$BerkeleyDB::Error\n&quot;;
    }
</pre> <h3>Implicit Cursors</h3>
<p>All Berkeley DB cursors will hold either a read lock or a write lock on the database for the existence of the cursor. In order to prevent blocking of other processes you need to make sure that they are not long lived.</p>
<p>There are a number of instances where the Perl interface to Berkeley DB will create a cursor behind the scenes without you being aware of it. Most of these are very short-lived and will not affect the running of your script, but there are a few notable exceptions.</p>
<p>Consider this snippet of code</p>

<pre>    while (my ($k, $v) = each %hash)
    {
        # do something
    }
</pre>
<p>To implement the &quot;each&quot; functionality, a read cursor will be created behind the scenes to allow you to iterate through the tied hash, %hash. While that cursor is still active, a read lock will obviously be held against the database. If your application has any other writing processes, these will be blocked until the read cursor is closed. That won't happen until the loop terminates.</p>
<p>To avoid blocking problems, only keep cursors open as long as they are needed. The same is true when you use the &quot;cursor&quot; method or the &quot;cds_lock&quot; method.</p>
<p>The locking behaviour of the &quot;values&quot; or &quot;keys&quot; functions, shown below, is subtly different.</p>

<pre>    foreach my $k (keys %hash)
    {
        # do something
    }
    foreach my $v (values %hash)
    {
        # do something
    }
</pre>
<p>Just as in the &quot;each&quot; function, a read cursor will be created to iterate over the database in both of these cases. Where &quot;keys&quot; and &quot;values&quot; differ is the place where the cursor carries out the iteration through the database. Whilst &quot;each&quot; carried out a single iteration every time it was invoked, the &quot;keys&quot; and &quot;values&quot; functions will iterate through the entire database in one go -- the complete database will be read into memory before the first iteration of the loop.</p>
<p>Apart from the fact that a read lock will be held for the amount of time required to iterate through the database, the use of &quot;keys&quot; and &quot;values&quot; is <b>not</b> recommended because it will result in the complete database being read into memory.</p> <h3>Avoiding Deadlock with multiple databases</h3>
<p>If your CDS application uses multiple database files, and you need to write to more than one of them, you need to be careful you don't create a deadlock.</p>
<p>For example, say you have two databases, D1 and D2, and two processes, P1 and P2. Assume you want to write a record to each database. If P1 writes the records to the databases in the order D1, D2 while process P2 writes the records in the order D2, D1, there is the potential for a deadlock to occur.</p>
<p>This scenario can be avoided by either always acquiring the write locks in exactly the same order in your application code, or by using the &quot;DB_CDB_ALLDB&quot; flag when opening the environment. This flag will make a write-lock apply to all the databases in the environment.</p>
<p>Add example here</p> <h2>DBM Filters</h2>
<p>A DBM Filter is a piece of code that is be used when you <i>always</i> want to make the same transformation to all keys and/or values in a DBM database. All of the database classes (BerkeleyDB::Hash, BerkeleyDB::Btree and BerkeleyDB::Recno) support DBM Filters.</p>
<p>An example is when you need to encode your data in UTF-8 before writing to the database and then decode the UTF-8 when reading from the database file.</p>
<p>There are two ways to use a DBM Filter.</p>
<dl> 
<dt>1.</dt> 
<dd>Using the low-level API defined below.</dd> 
<dt>2.</dt> 
<dd>Using the DBM_Filter module. This module hides the complexity of the API defined below and comes with a number of &quot;canned&quot; filters that cover some of the common use-cases.</dd>
</dl>
<p>Use of the DBM_Filter module is recommended.</p> <h3>DBM Filter Low-level API</h3>
<p>There are four methods associated with DBM Filters. All work identically, and each is used to install (or uninstall) a single DBM Filter. Each expects a single parameter, namely a reference to a sub. The only difference between them is the place that the filter is installed.</p>
<p>To summarise:</p>
<dl> 
<dt><b>filter_store_key</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you write a key to a DBM database.</dd> 
<dt><b>filter_store_value</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you write a value to a DBM database.</dd> 
<dt><b>filter_fetch_key</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you read a key from a DBM database.</dd> 
<dt><b>filter_fetch_value</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you read a value from a DBM database.</dd>
</dl>
<p>You can use any combination of the methods, from none, to all four.</p>
<p>All filter methods return the existing filter, if present, or &quot;undef&quot; in not.</p>
<p>To delete a filter pass &quot;undef&quot; to it.</p> <h3>The Filter</h3>
<p>When each filter is called by Perl, a local copy of $_ will contain the key or value to be filtered. Filtering is achieved by modifying the contents of $_. The return code from the filter is ignored.</p> <h3>An Example -- the NULL termination problem.</h3>
<p>Consider the following scenario. You have a DBM database that you need to share with a third-party C application. The C application assumes that <i>all</i> keys and values are NULL terminated. Unfortunately when Perl writes to DBM databases it doesn't use NULL termination, so your Perl application will have to manage NULL termination itself. When you write to the database you will have to use something like this:</p>

<pre>    $hash{&quot;$key\0&quot;} = &quot;$value\0&quot; ;
</pre>
<p>Similarly the NULL needs to be taken into account when you are considering the length of existing keys/values.</p>
<p>It would be much better if you could ignore the NULL terminations issue in the main application code and have a mechanism that automatically added the terminating NULL to all keys and values whenever you write to the database and have them removed when you read from the database. As I'm sure you have already guessed, this is a problem that DBM Filters can fix very easily.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my %hash ;
    my $filename = &quot;filt.db&quot; ;
    unlink $filename ;
    my $db = tie %hash, 'BerkeleyDB::Hash',
                -Filename   =&gt; $filename,
                -Flags      =&gt; DB_CREATE
      or die &quot;Cannot open $filename: $!\n&quot; ;
    # Install DBM Filters
    $db-&gt;filter_fetch_key  ( sub { s/\0$//    } ) ;
    $db-&gt;filter_store_key  ( sub { $_ .= &quot;\0&quot; } ) ;
    $db-&gt;filter_fetch_value( sub { s/\0$//    } ) ;
    $db-&gt;filter_store_value( sub { $_ .= &quot;\0&quot; } ) ;
    $hash{&quot;abc&quot;} = &quot;def&quot; ;
    my $a = $hash{&quot;ABC&quot;} ;
    # ...
    undef $db ;
    untie %hash ;
</pre>
<p>Hopefully the contents of each of the filters should be self-explanatory. Both &quot;fetch&quot; filters remove the terminating NULL, and both &quot;store&quot; filters add a terminating NULL.</p> <h3>Another Example -- Key is a C int.</h3>
<p>Here is another real-life example. By default, whenever Perl writes to a DBM database it always writes the key and value as strings. So when you use this:</p>

<pre>    $hash{12345} = &quot;something&quot; ;
</pre>
<p>the key 12345 will get stored in the DBM database as the 5 byte string &quot;12345&quot;. If you actually want the key to be stored in the DBM database as a C int, you will have to use &quot;pack&quot; when writing, and &quot;unpack&quot; when reading.</p>
<p>Here is a DBM Filter that does it:</p>

<pre>    use strict ;
    use BerkeleyDB ;
    my %hash ;
    my $filename = &quot;filt.db&quot; ;
    unlink $filename ;
    my $db = tie %hash, 'BerkeleyDB::Btree',
                -Filename   =&gt; $filename,
                -Flags      =&gt; DB_CREATE
      or die &quot;Cannot open $filename: $!\n&quot; ;
    $db-&gt;filter_fetch_key  ( sub { $_ = unpack(&quot;i&quot;, $_) } ) ;
    $db-&gt;filter_store_key  ( sub { $_ = pack (&quot;i&quot;, $_) } ) ;
    $hash{123} = &quot;def&quot; ;
    # ...
    undef $db ;
    untie %hash ;
</pre>
<p>This time only two filters have been used -- we only need to manipulate the contents of the key, so it wasn't necessary to install any value filters.</p> <h2>Using BerkeleyDB with MLDBM</h2>
<p>Both BerkeleyDB::Hash and BerkeleyDB::Btree can be used with the MLDBM module. The code fragment below shows how to open associate MLDBM with BerkeleyDB::Btree. To use BerkeleyDB::Hash just replace BerkeleyDB::Btree with BerkeleyDB::Hash.</p>

<pre>    use strict ;
    use BerkeleyDB ;
    use MLDBM qw(BerkeleyDB::Btree) ;
    use Data::Dumper;
    my $filename = 'testmldbm' ;
    my %o ;
    unlink $filename ;
    tie %o, 'MLDBM', -Filename =&gt; $filename,
                     -Flags    =&gt; DB_CREATE
                    or die &quot;Cannot open database '$filename: $!\n&quot;;
</pre>
<p>See the MLDBM documentation for information on how to use the module and for details of its limitations.</p> <h2>EXAMPLES</h2>
<p>TODO.</p> <h2>HINTS &amp; TIPS</h2> <h3>Sharing Databases With C Applications</h3>
<p>There is no technical reason why a Berkeley DB database cannot be shared by both a Perl and a C application.</p>
<p>The vast majority of problems that are reported in this area boil down to the fact that C strings are NULL terminated, whilst Perl strings are not. See &quot;An Example -- the NULL termination problem.&quot; in the DBM FILTERS section for a generic way to work around this problem.</p> <h3>The untie Gotcha</h3>
<p>TODO</p> <h2>COMMON QUESTIONS</h2>
<p>This section attempts to answer some of the more common questions that I get asked.</p> <h3>Relationship with DB_File</h3>
<p>Before Berkeley DB 2.x was written there was only one Perl module that interfaced to Berkeley DB. That module is called <b>DB_File</b>. Although <b>DB_File</b> can be build with Berkeley DB 1.x, 2.x, 3.x or 4.x, it only provides an interface to the functionality available in Berkeley DB 1.x. That means that it doesn't support transactions, locking or any of the other new features available in DB 2.x or better.</p> <h3>How do I store Perl data structures with BerkeleyDB?</h3>
<p>See &quot;Using BerkeleyDB with MLDBM&quot;.</p> <h2>HISTORY</h2>
<p>See the Changes file.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/BerkeleyDB/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=BerkeleyDB&gt;.</p> <h2>AVAILABILITY</h2>
<p>The most recent version of <b>BerkeleyDB</b> can always be found on CPAN (see &quot;CPAN&quot; in perlmod for details), in the directory <i>modules/by-module/BerkeleyDB</i>.</p>
<p>The official web site for Berkeley DB is <i>http://www.oracle.com/technology/products/berkeley-db/db/index.html</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2024 Paul Marquess. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Although <b>BerkeleyDB</b> is covered by the Perl license, the library it makes use of, namely Berkeley DB, is not. Berkeley DB has its own copyright and its own license. See AGPL &lt;https://www.oracle.com/downloads/licenses/berkeleydb-oslicense.html&gt; for more details. Please take the time to read the Berkeley DB license and decide how it impacts your use of this Perl module.</p> <h2>AUTHOR</h2>
<p>Paul Marquess &lt;pmqs@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), DB_File, Berkeley DB.</p>
