---
title: "mdb_copy(3)"
name: "mdb_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_copy/"
description: "mdb_copy – Copy Flags"
---

<p>mdb_copy – Copy Flags</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Return Codes</p><h3>Data Structures</h3><p>struct MDB_stat Statistics for a database in the environment. struct MDB_envinfo Information about the environment.</p><h3>Macros</h3><pre><code>#define MDB_CP_COMPACT 0x01
#define mdb_open(txn, name, flags, dbi)
#define mdb_close(env, dbi)</code></pre><h3>Typedefs</h3><pre><code>typedef void MDB_assert_func(MDB_env *env, const char *msg)
A callback function for most LMDB assert() failures, called before printing the message and aborting. typedef int MDB_msg_func(const char *msg, void *ctx)
A callback function used to print a message from the library.</code></pre><h3>Enumerations</h3><p>enum MDB_cursor_op { MDB_FIRST, MDB_FIRST_DUP, MDB_GET_BOTH, MDB_GET_BOTH_RANGE, MDB_GET_CURRENT, MDB_GET_MULTIPLE, MDB_LAST, MDB_LAST_DUP, MDB_NEXT, MDB_NEXT_DUP, MDB_NEXT_MULTIPLE, MDB_NEXT_NODUP, MDB_PREV, MDB_PREV_DUP, MDB_PREV_NODUP, MDB_SET, MDB_SET_KEY, MDB_SET_RANGE, MDB_PREV_MULTIPLE } Cursor Get operations.</p><h3>Functions</h3><p>char * mdb_version (int *major, int *minor, int *patch) Return the LMDB library version information. char * mdb_strerror (int err) Return a string describing a given error code. int mdb_env_create (MDB_env **env) Create an LMDB environment handle. int mdb_env_open (MDB_env *env, const char *path, unsigned int flags, mdb_mode_t mode) Open an environment handle. int mdb_env_copy (MDB_env *env, const char *path) Copy an LMDB environment to the specified path. int mdb_env_copyfd (MDB_env *env, mdb_filehandle_t fd) Copy an LMDB environment to the specified file descriptor. int mdb_env_copy2 (MDB_env *env, const char *path, unsigned int flags) Copy an LMDB environment to the specified path, with options. int mdb_env_copyfd2 (MDB_env *env, mdb_filehandle_t fd, unsigned int flags) Copy an LMDB environment to the specified file descriptor, with options. int mdb_env_stat (MDB_env *env, MDB_stat *stat) Return statistics about the LMDB environment. int mdb_env_info (MDB_env *env, MDB_envinfo *stat) Return information about the LMDB environment. int mdb_env_sync (MDB_env *env, int force) Flush the data buffers to disk. void mdb_env_close (MDB_env *env) Close the environment and release the memory map. int mdb_env_set_flags (MDB_env *env, unsigned int flags, int onoff) Set environment flags. int mdb_env_get_flags (MDB_env *env, unsigned int *flags) Get environment flags. int mdb_env_get_path (MDB_env *env, const char **path) Return the path that was used in mdb_env_open(). int mdb_env_get_fd (MDB_env *env, mdb_filehandle_t *fd) Return the filedescriptor for the given environment. int mdb_env_set_mapsize (MDB_env *env, size_t size) Set the size of the memory map to use for this environment. int mdb_env_set_maxreaders (MDB_env *env, unsigned int readers) Set the maximum number of threads/reader slots for the environment. int mdb_env_get_maxreaders (MDB_env *env, unsigned int *readers) Get the maximum number of threads/reader slots for the environment. int mdb_env_set_maxdbs (MDB_env *env, MDB_dbi dbs) Set the maximum number of named databases for the environment. int mdb_env_get_maxkeysize (MDB_env *env) Get the maximum size of keys and MDB_DUPSORT data we can write. int mdb_env_set_userctx (MDB_env *env, void *ctx) Set application information associated with the MDB_env. void * mdb_env_get_userctx (MDB_env *env) Get the application information associated with the MDB_env. int mdb_env_set_assert (MDB_env *env, MDB_assert_func *func) int mdb_txn_begin (MDB_env *env, MDB_txn *parent, unsigned int flags, MDB_txn **txn) Create a transaction for use with the environment. MDB_env * mdb_txn_env (MDB_txn *txn) Returns the transaction's MDB_env. size_t mdb_txn_id (MDB_txn *txn) Return the transaction's ID. int mdb_txn_commit (MDB_txn *txn) Commit all the operations of a transaction into the database. void mdb_txn_abort (MDB_txn *txn) Abandon all the operations of the transaction instead of saving them. void mdb_txn_reset (MDB_txn *txn) Reset a read-only transaction. int mdb_txn_renew (MDB_txn *txn) Renew a read-only transaction. int mdb_dbi_open (MDB_txn *txn, const char *name, unsigned int flags, MDB_dbi *dbi) Open a database in the environment. int mdb_stat (MDB_txn *txn, MDB_dbi dbi, MDB_stat *stat) Retrieve statistics for a database. int mdb_dbi_flags (MDB_txn *txn, MDB_dbi dbi, unsigned int *flags) Retrieve the DB flags for a database handle. void mdb_dbi_close (MDB_env *env, MDB_dbi dbi) Close a database handle. Normally unnecessary. Use with care: int mdb_drop (MDB_txn *txn, MDB_dbi dbi, int del) Empty or delete+close a database. int mdb_set_compare (MDB_txn *txn, MDB_dbi dbi, MDB_cmp_func *cmp) Set a custom key comparison function for a database. int mdb_set_dupsort (MDB_txn *txn, MDB_dbi dbi, MDB_cmp_func *cmp) Set a custom data comparison function for a MDB_DUPSORT database. int mdb_set_relfunc (MDB_txn *txn, MDB_dbi dbi, MDB_rel_func *rel) Set a relocation function for a MDB_FIXEDMAP database. int mdb_set_relctx (MDB_txn *txn, MDB_dbi dbi, void *ctx) Set a context pointer for a MDB_FIXEDMAP database's relocation function. int mdb_get (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data) Get items from a database. int mdb_put (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data, unsigned int flags) Store items into a database. int mdb_del (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data) Delete items from a database. int mdb_cursor_open (MDB_txn *txn, MDB_dbi dbi, MDB_cursor **cursor) Create a cursor handle. void mdb_cursor_close (MDB_cursor *cursor) Close a cursor handle. int mdb_cursor_renew (MDB_txn *txn, MDB_cursor *cursor) Renew a cursor handle. MDB_txn * mdb_cursor_txn (MDB_cursor *cursor) Return the cursor's transaction handle. MDB_dbi mdb_cursor_dbi (MDB_cursor *cursor) Return the cursor's database handle. int mdb_cursor_get (MDB_cursor *cursor, MDB_val *key, MDB_val *data, MDB_cursor_op op) Retrieve by cursor. int mdb_cursor_put (MDB_cursor *cursor, MDB_val *key, MDB_val *data, unsigned int flags) Store by cursor. int mdb_cursor_del (MDB_cursor *cursor, unsigned int flags) Delete current key/data pair. int mdb_cursor_count (MDB_cursor *cursor, size_t *countp) Return count of duplicates for current key. int mdb_cmp (MDB_txn *txn, MDB_dbi dbi, const MDB_val *a, const MDB_val *b) Compare two data items according to a particular database. int mdb_dcmp (MDB_txn *txn, MDB_dbi dbi, const MDB_val *a, const MDB_val *b) Compare two data items according to a particular database. int mdb_reader_list (MDB_env *env, MDB_msg_func *func, void *ctx) Dump the entries in the reader lock table. int mdb_reader_check (MDB_env *env, int *dead) Check for stale entries in the reader lock table.</p>  <h2>struct MDB_stat</h2>
<p>Statistics for a database in the environment.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> unsigned int <b>ms_psize</b> <br/> unsigned int <b>ms_depth</b> <br/> size_t <b>ms_branch_pages</b> <br/> size_t <b>ms_leaf_pages</b> <br/> size_t <b>ms_overflow_pages</b> <br/> size_t <b>ms_entries</b> <br/> <br/>
</p> <h2>struct MDB_envinfo</h2>
<p>Information about the environment.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> void * <b>me_mapaddr</b> <br/> size_t <b>me_mapsize</b> <br/> size_t <b>me_last_pgno</b> <br/> size_t <b>me_last_txnid</b> <br/> unsigned int <b>me_maxreaders</b> <br/> unsigned int <b>me_numreaders</b> <br/> <br/>
</p> <h2>Macro Definition Documentation</h2> <h3>#define MDB_CP_COMPACT 0x01</h3>
<p>Compacting copy: Omit free space from copy, and renumber all pages sequentially.</p> <h3>#define mdb_open( txn, name, flags, dbi)</h3>
<p><b>Value:</b></p>
<pre>mdb_dbi_open(txn,name,flags,dbi)</pre>

<p>Compat with version &lt;= 0.9.4, avoid clash with libmdb from MDB Tools project</p> <h3>#define mdb_close( env, dbi)</h3>
<p><b>Value:</b></p>
<pre>mdb_dbi_close(env,dbi)</pre>

<p>Compat with version &lt;= 0.9.4, avoid clash with libmdb from MDB Tools project</p> <h2>Typedef Documentation</h2> <h3>typedef void MDB_assert_func(<b>MDB_env</b> *env, const char *msg)</h3>
<p>A callback function for most LMDB assert() failures, called before printing the message and aborting.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>.
<br/>
<i>msg</i> The assertion message, not including newline.</p> <h3>typedef int MDB_msg_func(const char *msg, void *ctx)</h3>
<p>A callback function used to print a message from the library.</p>
<p><b>Parameters</b></p>
<p><i>msg</i> The string to be printed.
<br/>
<i>ctx</i> An arbitrary context pointer for the callback.</p>
<p><b>Returns</b></p>
<p>&lt; 0 on failure, &gt;= 0 on success.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>MDB_cursor_op</b></h3>
<p>Cursor Get operations. This is the set of all operations for retrieving data using a cursor.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>MDB_FIRST </i></b></dt> 
<dd>Position at first key/data item</dd> 
<dt><b><i>MDB_FIRST_DUP </i></b></dt> 
<dd>Position at first data item of current key. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_GET_BOTH </i></b></dt> 
<dd>Position at key/data pair. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_GET_BOTH_RANGE </i></b></dt> 
<dd>position at key, nearest data. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_GET_CURRENT </i></b></dt> 
<dd>Return key/data at current cursor position</dd> 
<dt><b><i>MDB_GET_MULTIPLE </i></b></dt> 
<dd>Return up to a page of duplicate data items from current cursor position. Move cursor to prepare for <b>MDB_NEXT_MULTIPLE</b>. Only for <b>MDB_DUPFIXED</b></dd> 
<dt><b><i>MDB_LAST </i></b></dt> 
<dd>Position at last key/data item</dd> 
<dt><b><i>MDB_LAST_DUP </i></b></dt> 
<dd>Position at last data item of current key. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_NEXT </i></b></dt> 
<dd>Position at next data item</dd> 
<dt><b><i>MDB_NEXT_DUP </i></b></dt> 
<dd>Position at next data item of current key. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_NEXT_MULTIPLE </i></b></dt> 
<dd>Return up to a page of duplicate data items from next cursor position. Move cursor to prepare for <b>MDB_NEXT_MULTIPLE</b>. Only for <b>MDB_DUPFIXED</b></dd> 
<dt><b><i>MDB_NEXT_NODUP </i></b></dt> 
<dd>Position at first data item of next key</dd> 
<dt><b><i>MDB_PREV </i></b></dt> 
<dd>Position at previous data item</dd> 
<dt><b><i>MDB_PREV_DUP </i></b></dt> 
<dd>Position at previous data item of current key. Only for <b>MDB_DUPSORT</b></dd> 
<dt><b><i>MDB_PREV_NODUP </i></b></dt> 
<dd>Position at last data item of previous key</dd> 
<dt><b><i>MDB_SET </i></b></dt> 
<dd>Position at specified key</dd> 
<dt><b><i>MDB_SET_KEY </i></b></dt> 
<dd>Position at specified key, return key + data</dd> 
<dt><b><i>MDB_SET_RANGE </i></b></dt> 
<dd>Position at first key greater than or equal to specified key.</dd> 
<dt><b><i>MDB_PREV_MULTIPLE </i></b></dt> 
<dd>Position at previous page and return up to a page of duplicate data items. Only for <b>MDB_DUPFIXED</b></dd>
</dl> <h2>Function Documentation</h2> <h3>char * mdb_version (int * major, int * minor, int * patch)</h3>
<p>Return the LMDB library version information.</p>
<p><b>Parameters</b></p>
<p><i>major</i> if non-NULL, the library major version number is copied here
<br/>
<i>minor</i> if non-NULL, the library minor version number is copied here
<br/>
<i>patch</i> if non-NULL, the library patch version number is copied here</p>
<p><b>Return values</b></p>
<p><i>version string</i> The library version as a string</p>
<p>Return the library version info.</p> <h3>char * mdb_strerror (int err)</h3>
<p>Return a string describing a given error code. This function is a superset of the ANSI C X3.159-1989 (ANSI C) <a href="/docs/linux/man/3-strerror/">strerror</a>(3) function. If the error code is greater than or equal to 0, then the string returned by the system function <a href="/docs/linux/man/3-strerror/">strerror</a>(3) is returned. If the error code is less than 0, an error string corresponding to the LMDB library error is returned. See <b>Return Codes</b> for a list of LMDB-specific error codes.</p>
<p><b>Parameters</b></p>
<p><i>err</i> The error code</p>
<p><b>Return values</b></p>
<p><i>error message</i> The description of the error</p> <h3>int mdb_env_create (<b>MDB_env</b> ** env)</h3>
<p>Create an LMDB environment handle. This function allocates memory for a <b>MDB_env</b> structure. To release the allocated memory and discard the handle, call <b>mdb_env_close()</b>. Before the handle may be used, it must be opened using <b>mdb_env_open()</b>. Various other options may also need to be set before opening the handle, e.g. <b>mdb_env_set_mapsize()</b>, <b>mdb_env_set_maxreaders()</b>, <b>mdb_env_set_maxdbs()</b>, depending on usage requirements.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The address where the new handle will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_env_open (<b>MDB_env</b> * env, const char * path, unsigned int flags, <b>mdb_mode_t</b> mode)</h3>
<p>Open an environment handle. If this function fails, <b>mdb_env_close()</b> must be called to discard the <b>MDB_env</b> handle.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>path</i> The directory in which the database files reside. This directory must already exist and be writable.
<br/>
<i>flags</i> Special options for this environment. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here. Flags set by <b>mdb_env_set_flags()</b> are also used.</p><ul> <li><b>MDB_FIXEDMAP</b> use a fixed address for the mmap region. This flag must be specified when creating the environment, and is stored persistently in the environment. If successful, the memory map will always reside at the same virtual address and pointers used to reference data items in the database will be constant across multiple invocations. This option may not always work, depending on how the operating system has allocated memory to shared libraries and other uses. The feature is highly experimental.</li> <li><b>MDB_NOSUBDIR</b> By default, LMDB creates its environment in a directory whose pathname is given in <b>path</b>, and creates its data and lock files under that directory. With this option, <b>path</b> is used as-is for the database main data file. The database lock file is the <b>path</b> with &quot;-lock&quot; appended.</li> <li><b>MDB_RDONLY</b> Open the environment in read-only mode. No write operations will be allowed. LMDB will still modify the lock file - except on read-only filesystems, where LMDB does not use locks.</li> <li><b>MDB_WRITEMAP</b> Use a writeable memory map unless MDB_RDONLY is set. This uses fewer mallocs but loses protection from application bugs like wild pointer writes and other bad updates into the database. This may be slightly faster for DBs that fit entirely in RAM, but is slower for DBs larger than RAM. Incompatible with nested transactions. Do not mix processes with and without MDB_WRITEMAP on the same environment. This can defeat durability (<b>mdb_env_sync</b> etc).</li> <li><b>MDB_NOMETASYNC</b> Flush system buffers to disk only once per transaction, omit the metadata flush. Defer that until the system flushes files to disk, or next non-MDB_RDONLY commit or <b>mdb_env_sync()</b>. This optimization maintains database integrity, but a system crash may undo the last committed transaction. I.e. it preserves the ACI (atomicity, consistency, isolation) but not D (durability) database property. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_NOSYNC</b> Don't flush system buffers to disk when committing a transaction. This optimization means a system crash can corrupt the database or lose the last transactions if buffers are not yet flushed to disk. The risk is governed by how often the system flushes dirty buffers to disk and how often <b>mdb_env_sync()</b> is called. However, if the filesystem preserves write order and the <b>MDB_WRITEMAP</b> flag is not used, transactions exhibit ACI (atomicity, consistency, isolation) properties and only lose D (durability). I.e. database integrity is maintained, but a system crash may undo the final transactions. Note that (<b>MDB_NOSYNC</b> | <b>MDB_WRITEMAP</b>) leaves the system with no hint for when to write transactions to disk, unless <b>mdb_env_sync()</b> is called. (<b>MDB_MAPASYNC</b> | <b>MDB_WRITEMAP</b>) may be preferable. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_MAPASYNC</b> When using <b>MDB_WRITEMAP</b>, use asynchronous flushes to disk. As with <b>MDB_NOSYNC</b>, a system crash can then corrupt the database or lose the last transactions. Calling <b>mdb_env_sync()</b> ensures on-disk database integrity until next commit. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_NOTLS</b> Don't use Thread-Local Storage. Tie reader locktable slots to <b>MDB_txn</b> objects instead of to threads. I.e. <b>mdb_txn_reset()</b> keeps the slot reserved for the <b>MDB_txn</b> object. A thread may use parallel read-only transactions. A read-only transaction may span threads if the user synchronizes its use. Applications that multiplex many user threads over individual OS threads need this option. Such an application must also serialize the write transactions in an OS thread, since LMDB's write locking is unaware of the user threads.</li> <li><b>MDB_NOLOCK</b> Don't do any locking. If concurrent access is anticipated, the caller must manage all concurrency itself. For proper operation the caller must enforce single-writer semantics, and must ensure that no readers are using old transactions while a writer is active. The simplest approach is to use an exclusive lock so that no readers may be active at all when a writer begins.</li> <li><b>MDB_NORDAHEAD</b> Turn off readahead. Most operating systems perform readahead on read requests by default. This option turns it off if the OS supports it. Turning it off may help random read performance when the DB is larger than RAM and system RAM is full. The option is not implemented on Windows.</li> <li><b>MDB_NOMEMINIT</b> Don't initialize malloc'd memory before writing to unused spaces in the data file. By default, memory for pages written to the data file is obtained using malloc. While these pages may be reused in subsequent transactions, freshly malloc'd pages will be initialized to zeroes before use. This avoids persisting leftover data from other code (that used the heap and subsequently freed the memory) into the data file. Note that many other system libraries may allocate and free memory from the heap for arbitrary uses. E.g., stdio may use the heap for file I/O buffers. This initialization step has a modest performance cost so some applications may want to disable it using this flag. This option can be a problem for applications which handle sensitive data like passwords, and it makes memory checkers like Valgrind noisy. This flag is not needed with <b>MDB_WRITEMAP</b>, which writes directly to the mmap instead of using malloc for pages. The initialization is also skipped if <b>MDB_RESERVE</b> is used; the caller is expected to overwrite all of the memory that was reserved in that case. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li>
</ul>
<p><i>mode</i> The UNIX permissions to set on created files and semaphores. This parameter is ignored on Windows.</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_VERSION_MISMATCH</b> - the version of the LMDB library doesn't match the version that created the database environment.</li> <li><b>MDB_INVALID</b> - the environment file headers are corrupted.</li> <li>ENOENT - the directory specified by the path parameter doesn't exist.</li> <li>EACCES - the user didn't have permission to access the environment files.</li> <li>EAGAIN - the environment was locked by another process.</li>
</ul> <h3>int mdb_env_copy (<b>MDB_env</b> * env, const char * path)</h3>
<p>Copy an LMDB environment to the specified path. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>path</i> The directory in which the copy will reside. This directory must already exist and be writable but must otherwise be empty.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_env_copyfd (<b>MDB_env</b> * env, <b>mdb_filehandle_t</b> fd)</h3>
<p>Copy an LMDB environment to the specified file descriptor. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>fd</i> The filedescriptor to write the copy to. It must have already been opened for Write access.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_env_copy2 (<b>MDB_env</b> * env, const char * path, unsigned int flags)</h3>
<p>Copy an LMDB environment to the specified path, with options. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>path</i> The directory in which the copy will reside. This directory must already exist and be writable but must otherwise be empty.
<br/>
<i>flags</i> Special options for this operation. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_CP_COMPACT</b> - Perform compaction while copying: omit free pages and sequentially renumber all pages in output. This option consumes more CPU and runs more slowly than the default. Currently it fails if the environment has suffered a page leak.</dd>
</dl> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_env_copyfd2 (<b>MDB_env</b> * env, <b>mdb_filehandle_t</b> fd, unsigned int flags)</h3>
<p>Copy an LMDB environment to the specified file descriptor, with options. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need. See <b>mdb_env_copy2()</b> for further details.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>fd</i> The filedescriptor to write the copy to. It must have already been opened for Write access.
<br/>
<i>flags</i> Special options for this operation. See <b>mdb_env_copy2()</b> for options.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_env_stat (<b>MDB_env</b> * env, <b>MDB_stat</b> * stat)</h3>
<p>Return statistics about the LMDB environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>stat</i> The address of an <b>MDB_stat</b> structure where the statistics will be copied</p> <h3>int mdb_env_info (<b>MDB_env</b> * env, <b>MDB_envinfo</b> * stat)</h3>
<p>Return information about the LMDB environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>stat</i> The address of an <b>MDB_envinfo</b> structure where the information will be copied</p> <h3>int mdb_env_sync (<b>MDB_env</b> * env, int force)</h3>
<p>Flush the data buffers to disk. Data is always written to disk when <b>mdb_txn_commit()</b> is called, but the operating system may keep it buffered. LMDB always flushes the OS buffers upon commit as well, unless the environment was opened with <b>MDB_NOSYNC</b> or in part <b>MDB_NOMETASYNC</b>. This call is not valid if the environment was opened with <b>MDB_RDONLY</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>force</i> If non-zero, force a synchronous flush. Otherwise if the environment has the <b>MDB_NOSYNC</b> flag set the flushes will be omitted, and with <b>MDB_MAPASYNC</b> they will be asynchronous.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - the environment is read-only.</li> <li>EINVAL - an invalid parameter was specified.</li> <li>EIO - an error occurred during synchronization.</li>
</ul> <h3>void mdb_env_close (<b>MDB_env</b> * env)</h3>
<p>Close the environment and release the memory map. Only a single thread may call this function. All transactions, databases, and cursors must already be closed before calling this function. Attempts to use any such handles after calling this function will cause a SIGSEGV. The environment handle will be freed and must not be used again after this call.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p> <h3>int mdb_env_set_flags (<b>MDB_env</b> * env, unsigned int flags, int onoff)</h3>
<p>Set environment flags. This may be used to set some flags in addition to those from <b>mdb_env_open()</b>, or to unset these flags. If several threads change the flags at the same time, the result is undefined.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>flags</i> The flags to change, bitwise OR'ed together
<br/>
<i>onoff</i> A non-zero value sets the flags, zero clears them.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_env_get_flags (<b>MDB_env</b> * env, unsigned int * flags)</h3>
<p>Get environment flags.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>flags</i> The address of an integer to store the flags</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_env_get_path (<b>MDB_env</b> * env, const char ** path)</h3>
<p>Return the path that was used in <b>mdb_env_open()</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>path</i> Address of a string pointer to contain the path. This is the actual string in the environment, not a copy. It should not be altered in any way.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_env_get_fd (<b>MDB_env</b> * env, <b>mdb_filehandle_t</b> * fd)</h3>
<p>Return the filedescriptor for the given environment. This function may be called after fork(), so the descriptor can be closed before exec*(). Other LMDB file descriptors have FD_CLOEXEC. (Until LMDB 0.9.18, only the lockfile had that.)</p>

<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>fd</i> Address of a <b>mdb_filehandle_t</b> to contain the descriptor.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_env_set_mapsize (<b>MDB_env</b> * env, size_t size)</h3>
<p>Set the size of the memory map to use for this environment. The size should be a multiple of the OS page size. The default is 10485760 bytes. The size of the memory map is also the maximum size of the database. The value should be chosen as large as possible, to accommodate future growth of the database. This function should be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>. It may be called at later times if no transactions are active in this process. Note that the library does not check for this condition, the caller must ensure it explicitly.</p>

<p>The new size takes effect immediately for the current process but will not be persisted to any others until a write transaction has been committed by the current process. Also, only mapsize increases are persisted into the environment.</p>

<p>If the mapsize is increased by another process, and data has grown beyond the range of the current mapsize, <b>mdb_txn_begin()</b> will return <b>MDB_MAP_RESIZED</b>. This function may be called with a size of zero to adopt the new size.</p>

<p>Any attempt to set a size smaller than the space already consumed by the environment will be silently changed to the current size of the used space.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>size</i> The size in bytes</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment has an active write transaction.</dd>
</dl> <h3>int mdb_env_set_maxreaders (<b>MDB_env</b> * env, unsigned int readers)</h3>
<p>Set the maximum number of threads/reader slots for the environment. This defines the number of slots in the lock table that is used to track readers in the the environment. The default is 126. Starting a read-only transaction normally ties a lock table slot to the current thread until the environment closes or the thread exits. If MDB_NOTLS is in use, <b>mdb_txn_begin()</b> instead ties the slot to the <b>MDB_txn</b> object until it or the <b>MDB_env</b> object is destroyed. This function may only be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>readers</i> The maximum number of reader lock table slots</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment is already open.</dd>
</dl> <h3>int mdb_env_get_maxreaders (<b>MDB_env</b> * env, unsigned int * readers)</h3>
<p>Get the maximum number of threads/reader slots for the environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>readers</i> Address of an integer to store the number of readers</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_env_set_maxdbs (<b>MDB_env</b> * env, <b>MDB_dbi</b> dbs)</h3>
<p>Set the maximum number of named databases for the environment. This function is only needed if multiple databases will be used in the environment. Simpler applications that use the environment as a single unnamed database can ignore this option. This function may only be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>.</p>

<p>Currently a moderate number of slots are cheap but a huge number gets expensive: 7-120 words per transaction, and every <b>mdb_dbi_open()</b> does a linear search of the opened slots.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dbs</i> The maximum number of databases</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment is already open.</dd>
</dl> <h3>int mdb_env_get_maxkeysize (<b>MDB_env</b> * env)</h3>
<p>Get the maximum size of keys and <b>MDB_DUPSORT</b> data we can write. Depends on the compile-time constant <b>MDB_MAXKEYSIZE</b>. Default 511. See <b>MDB_val</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p>
<p><b>Returns</b></p>
<p>The maximum size of a key we can write</p> <h3>int mdb_env_set_userctx (<b>MDB_env</b> * env, void * ctx)</h3>
<p>Set application information associated with the <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>ctx</i> An arbitrary pointer for whatever the application needs.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>void * mdb_env_get_userctx (<b>MDB_env</b> * env)</h3>
<p>Get the application information associated with the <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p>
<p><b>Returns</b></p>
<p>The pointer set by <b>mdb_env_set_userctx()</b>.</p> <h3>int mdb_env_set_assert (<b>MDB_env</b> * env, <b>MDB_assert_func</b> * func)</h3>
<p>Set or reset the assert() callback of the environment. Disabled if liblmdb is built with NDEBUG.</p>
<p><b>Note</b></p>
<p>This hack should become obsolete as lmdb's error handling matures.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>.
<br/>
<i>func</i> An <b>MDB_assert_func</b> function, or 0.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_txn_begin (<b>MDB_env</b> * env, <b>MDB_txn</b> * parent, unsigned int flags, <b>MDB_txn</b> ** txn)</h3>
<p>Create a transaction for use with the environment. The transaction handle may be discarded using <b>mdb_txn_abort()</b> or <b>mdb_txn_commit()</b>.</p>
<p><b>Note</b></p>
<p>A transaction and its cursors must only be used by a single thread, and a thread may only have a single transaction at a time. If <b>MDB_NOTLS</b> is in use, this does not apply to read-only transactions.</p>
<p>Cursors may not span transactions.</p> <p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>parent</i> If this parameter is non-NULL, the new transaction will be a nested transaction, with the transaction indicated by <b>parent</b> as its parent. Transactions may be nested to any level. A parent transaction and its cursors may not issue any other operations than mdb_txn_commit and mdb_txn_abort while it has active child transactions.
<br/>
<i>flags</i> Special options for this transaction. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_RDONLY</b> This transaction will not perform any write operations.</dd>
</dl>
<p><i>txn</i> Address where the new <b>MDB_txn</b> handle will be stored</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_PANIC</b> - a fatal error occurred earlier and the environment must be shut down.</li> <li><b>MDB_MAP_RESIZED</b> - another process wrote data beyond this <b>MDB_env</b>'s mapsize and this environment's map must be resized as well. See <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_READERS_FULL</b> - a read-only transaction was requested and the reader lock table is full. See <b>mdb_env_set_maxreaders()</b>.</li> <li>ENOMEM - out of memory.</li>
</ul> <h3><b>MDB_env</b> * mdb_txn_env (<b>MDB_txn</b> * txn)</h3>
<p>Returns the transaction's <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>size_t mdb_txn_id (<b>MDB_txn</b> * txn)</h3>
<p>Return the transaction's ID. This returns the identifier associated with this transaction. For a read-only transaction, this corresponds to the snapshot being read; concurrent readers will frequently have the same transaction ID.</p>

<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A transaction ID, valid if input is an active transaction.</p> <h3>int mdb_txn_commit (<b>MDB_txn</b> * txn)</h3>
<p>Commit all the operations of a transaction into the database. The transaction handle is freed. It and its cursors must not be used again after this call, except with <b>mdb_cursor_renew()</b>.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said all cursors would be freed. Only write-transactions free cursors.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EINVAL - an invalid parameter was specified.</li> <li>ENOSPC - no more disk space.</li> <li>EIO - a low-level I/O error occurred while writing.</li> <li>ENOMEM - out of memory.</li>
</ul> <h3>void mdb_txn_abort (<b>MDB_txn</b> * txn)</h3>
<p>Abandon all the operations of the transaction instead of saving them. The transaction handle is freed. It and its cursors must not be used again after this call, except with <b>mdb_cursor_renew()</b>.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said all cursors would be freed. Only write-transactions free cursors.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>void mdb_txn_reset (<b>MDB_txn</b> * txn)</h3>
<p>Reset a read-only transaction. Abort the transaction like <b>mdb_txn_abort()</b>, but keep the transaction handle. <b>mdb_txn_renew()</b> may reuse the handle. This saves allocation overhead if the process will start a new read-only transaction soon, and also locking overhead if <b>MDB_NOTLS</b> is in use. The reader table lock is released, but the table slot stays tied to its thread or <b>MDB_txn</b>. Use <b>mdb_txn_abort()</b> to discard a reset handle, and to free its lock table slot if MDB_NOTLS is in use. Cursors opened within the transaction must not be used again after this call, except with <b>mdb_cursor_renew()</b>. Reader locks generally don't interfere with writers, but they keep old versions of database pages allocated. Thus they prevent the old pages from being reused when writers commit new data, and so under heavy load the database size may grow much more rapidly than otherwise.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>int mdb_txn_renew (<b>MDB_txn</b> * txn)</h3>
<p>Renew a read-only transaction. This acquires a new reader lock for a transaction handle that had been released by <b>mdb_txn_reset()</b>. It must be called before a reset transaction may be used again.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_PANIC</b> - a fatal error occurred earlier and the environment must be shut down.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_dbi_open (<b>MDB_txn</b> * txn, const char * name, unsigned int flags, <b>MDB_dbi</b> * dbi)</h3>
<p>Open a database in the environment. A database handle denotes the name and parameters of a database, independently of whether such a database exists. The database handle may be discarded by calling <b>mdb_dbi_close()</b>. The old database handle is returned if the database was already open. The handle may only be closed once.</p>

<p>The database handle will be private to the current transaction until the transaction is successfully committed. If the transaction is aborted the handle will be closed automatically. After a successful commit the handle will reside in the shared environment, and may be used by other transactions.</p>

<p>This function must not be called from multiple concurrent transactions in the same process. A transaction that uses this function must finish (either commit or abort) before any other transaction in the process may use this function.</p>

<p>To use named databases (with name != NULL), <b>mdb_env_set_maxdbs()</b> must be called before opening the environment. Database names are keys in the unnamed database, and may be read but not written.</p>

<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>name</i> The name of the database to open. If only a single database is needed in the environment, this value may be NULL.
<br/>
<i>flags</i> Special options for this database. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><ul> <li><b>MDB_REVERSEKEY</b> Keys are strings to be compared in reverse order, from the end of the strings to the beginning. By default, Keys are treated as strings and compared from beginning to end.</li> <li><b>MDB_DUPSORT</b> Duplicate keys may be used in the database. (Or, from another perspective, keys may have multiple data items, stored in sorted order.) By default keys must be unique and may have only a single data item.</li> <li><b>MDB_INTEGERKEY</b> Keys are binary integers in native byte order, either unsigned int or size_t, and will be sorted as such. The keys must all be of the same size.</li> <li><b>MDB_DUPFIXED</b> This flag may only be used in combination with <b>MDB_DUPSORT</b>. This option tells the library that the data items for this database are all the same size, which allows further optimizations in storage and retrieval. When all data items are the same size, the <b>MDB_GET_MULTIPLE</b>, <b>MDB_NEXT_MULTIPLE</b> and <b>MDB_PREV_MULTIPLE</b> cursor operations may be used to retrieve multiple items at once.</li> <li><b>MDB_INTEGERDUP</b> This option specifies that duplicate data items are binary integers, similar to <b>MDB_INTEGERKEY</b> keys.</li> <li><b>MDB_REVERSEDUP</b> This option specifies that duplicate data items should be compared as strings in reverse order.</li> <li><b>MDB_CREATE</b> Create the named database if it doesn't exist. This option is not allowed in a read-only transaction or a read-only environment.</li>
</ul>
<p><i>dbi</i> Address where the new <b>MDB_dbi</b> handle will be stored</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - the specified database doesn't exist in the environment and <b>MDB_CREATE</b> was not specified.</li> <li><b>MDB_DBS_FULL</b> - too many databases have been opened. See <b>mdb_env_set_maxdbs()</b>.</li>
</ul> <h3>int mdb_stat (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_stat</b> * stat)</h3>
<p>Retrieve statistics for a database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>stat</i> The address of an <b>MDB_stat</b> structure where the statistics will be copied</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_dbi_flags (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, unsigned int * flags)</h3>
<p>Retrieve the DB flags for a database handle.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>flags</i> Address where the flags will be returned.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>void mdb_dbi_close (<b>MDB_env</b> * env, <b>MDB_dbi</b> dbi)</h3>
<p>Close a database handle. Normally unnecessary. Use with care: This call is not mutex protected. Handles should only be closed by a single thread, and only if no other threads are going to reference the database handle or one of its cursors any further. Do not close a handle if an existing transaction has modified its database. Doing so can cause misbehavior from database corruption to errors like MDB_BAD_VALSIZE (since the DB name is gone).</p>

<p>Closing a database handle is not necessary, but lets <b>mdb_dbi_open()</b> reuse the handle value. Usually it's better to set a bigger <b>mdb_env_set_maxdbs()</b>, unless that value would be large.</p>

<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b></p> <h3>int mdb_drop (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, int del)</h3>
<p>Empty or delete+close a database. See <b>mdb_dbi_close()</b> for restrictions about closing the DB handle.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>del</i> 0 to empty the DB, 1 to delete it from the environment and close the DB handle.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_set_compare (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cmp_func</b> * cmp)</h3>
<p>Set a custom key comparison function for a database. The comparison function is called whenever it is necessary to compare a key specified by the application with a key currently stored in the database. If no comparison function is specified, and no special key flags were specified with <b>mdb_dbi_open()</b>, the keys are compared lexically, with shorter keys collating before longer keys.</p>
<p><b>Warning</b></p>
<p>This function must be called before any data access functions are used, otherwise data corruption may occur. The same comparison function must be used by every program accessing the database, every time the database is used.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cmp</i> A <b>MDB_cmp_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_dupsort (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cmp_func</b> * cmp)</h3>
<p>Set a custom data comparison function for a <b>MDB_DUPSORT</b> database. This comparison function is called whenever it is necessary to compare a data item specified by the application with a data item currently stored in the database. This function only takes effect if the database was opened with the <b>MDB_DUPSORT</b> flag. If no comparison function is specified, and no special key flags were specified with <b>mdb_dbi_open()</b>, the data items are compared lexically, with shorter items collating before longer items.</p>
<p><b>Warning</b></p>
<p>This function must be called before any data access functions are used, otherwise data corruption may occur. The same comparison function must be used by every program accessing the database, every time the database is used.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cmp</i> A <b>MDB_cmp_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_relfunc (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_rel_func</b> * rel)</h3>
<p>Set a relocation function for a <b>MDB_FIXEDMAP</b> database.</p>
<p><b>Todo</b></p>
<p>The relocation function is called whenever it is necessary to move the data of an item to a different position in the database (e.g. through tree balancing operations, shifts as a result of adds or deletes, etc.). It is intended to allow address/position-dependent data items to be stored in a database in an environment opened with the <b>MDB_FIXEDMAP</b> option. Currently the relocation feature is unimplemented and setting this function has no effect.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>rel</i> A <b>MDB_rel_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_relctx (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, void * ctx)</h3>
<p>Set a context pointer for a <b>MDB_FIXEDMAP</b> database's relocation function. See <b>mdb_set_relfunc</b> and <b>MDB_rel_func</b> for more details.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>ctx</i> An arbitrary pointer for whatever the application needs. It will be passed to the callback function set by <b>mdb_set_relfunc</b> as its <b>relctx</b> parameter whenever the callback is invoked.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_get (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data)</h3>
<p>Get items from a database. This function retrieves key/data pairs from the database. The address and length of the data associated with the specified <b>key</b> are returned in the structure to which <b>data</b> refers. If the database supports duplicate keys (<b>MDB_DUPSORT</b>) then the first data item for the key will be returned. Retrieval of other items requires the use of <b>mdb_cursor_get()</b>.</p>

<p><b>Note</b></p>
<p>The memory pointed to by the returned values is owned by the database. The caller need not dispose of the memory, and may not modify it in any way. For values returned in a read-only transaction any modification attempts will cause a SIGSEGV.</p>
<p>Values returned from the database are valid only until a subsequent update operation, or the end of the transaction.</p> <p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to search for in the database
<br/>
<i>data</i> The data corresponding to the key</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - the key was not in the database.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_put (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data, unsigned int flags)</h3>
<p>Store items into a database. This function stores key/data pairs in the database. The default behavior is to enter the new key/data pair, replacing any previously existing key if duplicates are disallowed, or adding a duplicate data item if duplicates are allowed (<b>MDB_DUPSORT</b>).</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to store in the database
<br/>
<i>data</i> The data to store
<br/>
<i>flags</i> Special options for this operation. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><ul> <li><b>MDB_NODUPDATA</b> - enter the new key/data pair only if it does not already appear in the database. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>. The function will return <b>MDB_KEYEXIST</b> if the key/data pair already appears in the database.</li> <li><b>MDB_NOOVERWRITE</b> - enter the new key/data pair only if the key does not already appear in the database. The function will return <b>MDB_KEYEXIST</b> if the key already appears in the database, even if the database supports duplicates (<b>MDB_DUPSORT</b>). The <b>data</b> parameter will be set to point to the existing item.</li> <li><b>MDB_RESERVE</b> - reserve space for data of the given size, but don't copy the given data. Instead, return a pointer to the reserved space, which the caller can fill in later - before the next update operation or the transaction ends. This saves an extra memcpy if the data is being generated later. LMDB does nothing else with this memory, the caller is expected to modify all of the space requested. This flag must not be specified if the database was opened with <b>MDB_DUPSORT</b>.</li> <li><b>MDB_APPEND</b> - append the given key/data pair to the end of the database. This option allows fast bulk loading when keys are already known to be in the correct order. Loading unsorted keys with this flag will cause a <b>MDB_KEYEXIST</b> error.</li> <li><b>MDB_APPENDDUP</b> - as above, but for sorted dup data.</li>
</ul> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_MAP_FULL</b> - the database is full, see <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_TXN_FULL</b> - the transaction has too many dirty pages.</li> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_del (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data)</h3>
<p>Delete items from a database. This function removes key/data pairs from the database. If the database does not support sorted duplicate data items (<b>MDB_DUPSORT</b>) the data parameter is ignored. If the database supports sorted duplicates and the data parameter is NULL, all of the duplicate data items for the key will be deleted. Otherwise, if the data parameter is non-NULL only the matching data item will be deleted. This function will return <b>MDB_NOTFOUND</b> if the specified key/data pair is not in the database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to delete from the database
<br/>
<i>data</i> The data to delete</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_open (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cursor</b> ** cursor)</h3>
<p>Create a cursor handle. A cursor is associated with a specific transaction and database. A cursor cannot be used when its database handle is closed. Nor when its transaction has ended, except with <b>mdb_cursor_renew()</b>. It can be discarded with <b>mdb_cursor_close()</b>. A cursor in a write-transaction can be closed before its transaction ends, and will otherwise be closed when its transaction ends. A cursor in a read-only transaction must be closed explicitly, before or after its transaction ends. It can be reused with <b>mdb_cursor_renew()</b> before finally closing it.</p>
<p><b>Note</b></p>
<p>Earlier documentation said that cursors in every transaction were closed when the transaction committed or aborted.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cursor</i> Address where the new <b>MDB_cursor</b> handle will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>void mdb_cursor_close (<b>MDB_cursor</b> * cursor)</h3>
<p>Close a cursor handle. The cursor handle will be freed and must not be used again after this call. Its transaction must still be live if it is a write-transaction.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3>int mdb_cursor_renew (<b>MDB_txn</b> * txn, <b>MDB_cursor</b> * cursor)</h3>
<p>Renew a cursor handle. A cursor is associated with a specific transaction and database. Cursors that are only used in read-only transactions may be re-used, to avoid unnecessary malloc/free overhead. The cursor may be associated with a new read-only transaction, and referencing the same database handle as it was created with. This may be done whether the previous transaction is live or dead.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3><b>MDB_txn</b> * mdb_cursor_txn (<b>MDB_cursor</b> * cursor)</h3>
<p>Return the cursor's transaction handle.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3><b>MDB_dbi</b> mdb_cursor_dbi (<b>MDB_cursor</b> * cursor)</h3>
<p>Return the cursor's database handle.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3>int mdb_cursor_get (<b>MDB_cursor</b> * cursor, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>MDB_cursor_op</b> op)</h3>
<p>Retrieve by cursor. This function retrieves key/data pairs from the database. The address and length of the key are returned in the object to which <b>key</b> refers (except for the case of the <b>MDB_SET</b> option, in which the <b>key</b> object is unchanged), and the address and length of the data are returned in the object to which <b>data</b> refers. See <b>mdb_get()</b> for restrictions on using the output values.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>key</i> The key for a retrieved item
<br/>
<i>data</i> The data of a retrieved item
<br/>
<i>op</i> A cursor operation <b>MDB_cursor_op</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - no matching key found.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_put (<b>MDB_cursor</b> * cursor, <b>MDB_val</b> * key, <b>MDB_val</b> * data, unsigned int flags)</h3>
<p>Store by cursor. This function stores key/data pairs into the database. The cursor is positioned at the new item, or on failure usually near it.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said errors would leave the state of the cursor unchanged.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>key</i> The key operated on.
<br/>
<i>data</i> The data operated on.
<br/>
<i>flags</i> Options for this operation. This parameter must be set to 0 or one of the values described here.</p><ul> <li><b>MDB_CURRENT</b> - replace the item at the current cursor position. The <b>key</b> parameter must still be provided, and must match it. If using sorted duplicates (<b>MDB_DUPSORT</b>) the data item must still sort into the same place. This is intended to be used when the new data is the same size as the old. Otherwise it will simply perform a delete of the old record followed by an insert.</li> <li><b>MDB_NODUPDATA</b> - enter the new key/data pair only if it does not already appear in the database. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>. The function will return <b>MDB_KEYEXIST</b> if the key/data pair already appears in the database.</li> <li><b>MDB_NOOVERWRITE</b> - enter the new key/data pair only if the key does not already appear in the database. The function will return <b>MDB_KEYEXIST</b> if the key already appears in the database, even if the database supports duplicates (<b>MDB_DUPSORT</b>).</li> <li><b>MDB_RESERVE</b> - reserve space for data of the given size, but don't copy the given data. Instead, return a pointer to the reserved space, which the caller can fill in later - before the next update operation or the transaction ends. This saves an extra memcpy if the data is being generated later. This flag must not be specified if the database was opened with <b>MDB_DUPSORT</b>.</li> <li><b>MDB_APPEND</b> - append the given key/data pair to the end of the database. No key comparisons are performed. This option allows fast bulk loading when keys are already known to be in the correct order. Loading unsorted keys with this flag will cause a <b>MDB_KEYEXIST</b> error.</li> <li><b>MDB_APPENDDUP</b> - as above, but for sorted dup data.</li> <li><b>MDB_MULTIPLE</b> - store multiple contiguous data elements in a single request. This flag may only be specified if the database was opened with <b>MDB_DUPFIXED</b>. The <b>data</b> argument must be an array of two MDB_vals. The mv_size of the first <b>MDB_val</b> must be the size of a single data element. The mv_data of the first <b>MDB_val</b> must point to the beginning of the array of contiguous data elements. The mv_size of the second <b>MDB_val</b> must be the count of the number of data elements to store. On return this field will be set to the count of the number of elements actually written. The mv_data of the second <b>MDB_val</b> is unused.</li>
</ul> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_MAP_FULL</b> - the database is full, see <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_TXN_FULL</b> - the transaction has too many dirty pages.</li> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_del (<b>MDB_cursor</b> * cursor, unsigned int flags)</h3>
<p>Delete current key/data pair. This function deletes the key/data pair to which the cursor refers. This does not invalidate the cursor, so operations such as MDB_NEXT can still be used on it. Both MDB_NEXT and MDB_GET_CURRENT will return the same record after this operation.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>flags</i> Options for this operation. This parameter must be set to 0 or one of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_NODUPDATA</b> - delete all of the data items for the current key. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>.</dd>
</dl> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_count (<b>MDB_cursor</b> * cursor, size_t * countp)</h3>
<p>Return count of duplicates for current key. This call is only valid on databases that support sorted duplicate data items <b>MDB_DUPSORT</b>.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>countp</i> Address where the count will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - cursor is not initialized, or an invalid parameter was specified.</dd>
</dl> <h3>int mdb_cmp (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, const <b>MDB_val</b> * a, const <b>MDB_val</b> * b)</h3>
<p>Compare two data items according to a particular database. This returns a comparison as if the two data items were keys in the specified database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>a</i> The first item to compare
<br/>
<i>b</i> The second item to compare</p>
<p><b>Returns</b></p>
<p>&lt; 0 if a &lt; b, 0 if a == b, &gt; 0 if a &gt; b</p> <h3>int mdb_dcmp (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, const <b>MDB_val</b> * a, const <b>MDB_val</b> * b)</h3>
<p>Compare two data items according to a particular database. This returns a comparison as if the two items were data items of the specified database. The database must have the <b>MDB_DUPSORT</b> flag.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>a</i> The first item to compare
<br/>
<i>b</i> The second item to compare</p>
<p><b>Returns</b></p>
<p>&lt; 0 if a &lt; b, 0 if a == b, &gt; 0 if a &gt; b</p> <h3>int mdb_reader_list (<b>MDB_env</b> * env, <b>MDB_msg_func</b> * func, void * ctx)</h3>
<p>Dump the entries in the reader lock table.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>func</i> A <b>MDB_msg_func</b> function
<br/>
<i>ctx</i> Anything the message function needs</p>
<p><b>Returns</b></p>
<p>&lt; 0 on failure, &gt;= 0 on success.</p> <h3>int mdb_reader_check (<b>MDB_env</b> * env, int * dead)</h3>
<p>Check for stale entries in the reader lock table.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dead</i> Number of stale slots that were cleared</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
