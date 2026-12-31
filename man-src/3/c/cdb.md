---

title: "cdb(3)"
name: "cdb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdb/"
description: "cdb – Constant DataBase library"
---

<p>cdb – Constant DataBase library</p>
 <h2>SYNOPSYS</h2>
<pre><b> #include &lt;cdb.h&gt;</b>
<b> cc ... -lcdb</b>
</pre>
 <h2>DESCRIPTION</h2>
<p><b>cdb</b> is a library to create and access Constant DataBase files. File stores (key,value) pairs and used to quickly find a value based on a given key. Cdb files are create-once files, that is, once created, file cannot be updated but recreated from scratch -- this is why database is called <i>constant</i>. Cdb file is optimized for quick access. Format of such file described in <i><a href="/docs/linux/man/5-cdb/">cdb</a></i>(5) manpage. This manual page corresponds to version <b>0.81</b> of <b>tinycdb</b> package.</p>
<p>Library defines two non-interlaced interfaces: for querying existing cdb file data (read-only mode) and for creating such a file (almost write-only). Strictly speaking, those modes allows very limited set of opposite operation as well (i.e. in query mode, it is possible to update key's value).</p>
<p>All routines in this library are thread-safe as no global data used, except of <i>errno</i> variable for error indication.</p>
<p><b>cdb</b> datafiles may be moved between systems safely, since format does not depend on architecture.</p>
 <h2>QUERY MODE</h2>
<p>There are two query modes available. First uses a structure that represents a cdb database, just like <b>FILE</b> structure in stdio library, and another works with plain filedescriptor. First mode is more sophisticated and flexible, and usually somewhat faster. It uses <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) internally. This mode may look more &quot;natural&quot; or object-oriented compared to second one.</p>
<p>The following routines works with any mode:</p>

<pre>unsigned <b>cdb_unpack</b>(<i>buf</i>)
   const unsigned char <i>buf</i>[4];</pre>
<p>helper routine to convert 32-bit integer from internal representation to machine format. May be used to handle application integers in a portable way. There is no error return.</p>
 <h3>Query Mode 1</h3>
<p>All query operations in first more deals with common data structure, <b>struct cdb</b>, associated with an open file descriptor. This structure is opaque to application.</p>
<p>The following routines exists for accessing <b>cdb</b> database:</p>

<pre>int <b>cdb_init</b>(<i>cdbp</i>, <i>fd</i>)
   struct cdb *<i>cdbp</i>;
   int <i>fd</i>;</pre>
<p>initializes structure given by <i>cdbp</i> pointer and associates it with opened file descriptor <i>fd</i>. Memory allocation for structure itself if needed and file open operation should be done by application. File <i>fd</i> should be opened at least read-only, and should be seekable. Routine returns 0 on success or negative value on error.</p>

<pre>void <b>cdb_free</b>(<i>cdbp</i>)
   struct cdb *<i>cdbp</i>;</pre>
<p>frees internal resources held by structure. Note that this routine does <i>not</i> closes a file.</p>

<pre>int <b>cdb_fileno</b>(<i>cdbp</i>)
  const struct cdb *<i>cdbp</i>;</pre>
<p>returns filedescriptor associated with cdb (as was passed to <b>cdb_init</b>()).</p>

<pre>int <b>cdb_read</b>(<i>cdbp</i>, <i>buf</i>, <i>len</i>, <i>pos</i>)
int <b>cdb_readdata</b>(<i>cdbp</i>, <i>buf</i>, <i>len</i>, <i>pos</i>)
int <b>cdb_readkey</b>(<i>cdbp</i>, <i>buf</i>, <i>len</i>, <i>pos</i>)
   const struct cdb *<i>cdbp</i>;
   void *<i>buf</i>;
   unsigned <i>len</i>;
   unsigned <i>pos</i>;</pre>
<p>reads a data from cdb file, starting at position <i>pos</i> of length <i>len</i>, placing result to <i>buf</i>. This routine may be used to get actual value found by <b>cdb_find</b>() or other routines that returns position and length of a data. Returns 0 on success or negative value on error. Routines <b>cdb_readdata</b>() and <b>cdb_readkey</b>() are shorthands to read current (after e.g. <b>cdb_find</b>()) data and key respectively, using <b>cdb_read</b>().</p>

<pre>const void *<b>cdb_get</b>(<i>cdbp</i>, <i>len</i>, <i>pos</i>)
const void *<b>cdb_getdata</b>(<i>cdbp</i>)
const void *<b>cdb_getkey</b>(<i>cdbp</i>)
   const struct cdb *<i>cdbp</i>;
   unsigned <i>len</i>;
   unsigned <i>pos</i>;</pre>
<p>Internally, cdb library uses memory-mmaped region to access the on-disk database. <b>cdb_get</b>() allows one to access internal memory in a way similar to <b>cdb_read</b>() but without extra copying and buffer allocation. Returns pointer to actual data on success or NULL on error (position points to outside of the database). Routines <b>cdb_getdata</b>() and <b>cdb_getkey</b>() are shorthands to access current (after e.g. <b>cdb_find</b>()) data and key respectively, using <b>cdb_get</b>().</p>

<pre>int <b>cdb_find</b>(<i>cdbp</i>, <i>key</i>, <i>klen</i>)
unsigned <b>cdb_datapos</b>(<i>cdbp</i>)
unsigned <b>cdb_datalen</b>(<i>cdbp</i>)
unsigned <b>cdb_keypos</b>(<i>cdbp</i>)
unsigned <b>cdb_keylen</b>(<i>cdbp</i>)
   struct cdb *<i>cdbp</i>;
   const void *<i>key</i>;
   unsigned <i>klen</i>;</pre>
<p>attempts to find a key given by (<i>key</i>,<i>klen</i>) parameters. If key exists in database, routine returns 1 and places position and length of value associated with this key to internal fields inside <i>cdbp</i> structure, to be accessible by <b>cdb_datapos</b>(<i>cdbp</i>) and <b>cdb_datalen</b>(<i>cdbp</i>) routines. If key is not in database, <b>cdb_find</b>() returns 0. On error, negative value is returned. Data pointers (available via <b>cdb_datapos</b>() and <b>cdb_datalen</b>()) gets updated only in case of successful search. Note that using <b>cdb_find</b>() it is possible to lookup only <i>first</i> record with a given key.</p>

<pre>int <b>cdb_findinit(</b><i>cdbfp</i>, <i>cdbp</i>, <i>key</i>, <i>klen</i>)
int <b>cdb_findnext</b>(<i>cdbfp</i>)
  struct cdb_find *<i>cdbfp</i>;
  const struct cdb *<i>cdbp</i>;
  const void *<i>key</i>;
  unsigned <i>klen</i>;</pre>
<p>sequential-find routines that used separate structure. It is possible to have more than one record with the same key in a database, and these routines allows one to enumerate all them. <b>cdb_findinit</b>() initializes search structure pointed to by <i>cdbfp</i>. It will return negative value on error or non-negative value on success. <b>cdb_findnext</b>() attempts to find next (first when called right after <b>cdb_findinit</b>()) matching key, setting value position and length in <i>cdbfp</i> structure. It will return positive value if given key was found, 0 if there is no more such key(s), or negative value on error. To access value position and length after successful call to <b>cdb_findnext</b>() (when it returned positive result), use <b>cdb_datapos</b>(<i>cdbp</i>) and <b>cdb_datalen</b>(<i>cdbp</i>) routines. It is error to continue using <b>cdb_findnext</b>() after it returned 0 or error condition (<b>cdb_findinit</b>() should be called again). Current data pointers (available via <b>cdb_datapos</b>() and <b>cdb_datalen</b>()) gets updated only on successful search.</p>

<pre>void <b>cdb_seqinit</b>(<i>cptr</i>, <i>cdbp</i>)
int <b>cdb_seqnext</b>(<i>cptr</i>, <i>cdbp</i>)
  unsigned *<i>cptr</i>;
  struct cdb *<i>cdbp</i>;</pre>
<p>sequential enumeration of all records stored in cdb file. <b>cdb_seqinit</b>() initializes access current data pointer <i>cptr</i> to point before first record in a cdb file. <b>cdb_seqnext</b>() updates data pointers in <i>cdbp</i> to point to the next record and updates <i>cptr</i>, returning positive value on success, 0 on end of data condition and negative value on error. Current record will be available after successful operation using <b>cdb_datapos</b>(<i>cdbp</i>) and <b>cdb_datalen</b>(<i>cdbp</i>) (for the data) and <b>cdb_keypos</b>(<i>cdbp</i>) and <b>cdb_keylen</b>(<i>cdbp</i>) (for the key of the record). Data pointers gets updated only in case of successful operation.</p>
 <h3>Query Mode 2</h3>
<p>In this mode, one need to open a <b>cdb</b> file using one of standard system calls (such as <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) to obtain a filedescriptor, and then pass that filedescriptor to cdb routines. Available methods to query a cdb database using only a filedescriptor include:</p>

<pre>int <b>cdb_seek</b>(<i>fd</i>, <i>key</i>, <i>klen</i>, <i>dlenp</i>)
  int <i>fd</i>;
  const void *<i>key</i>;
  unsigned <i>klen</i>;
  unsigned *<i>dlenp</i>;</pre>
<p>searches a cdb database (as pointed to by <i>fd</i> filedescriptor) for a key given by (<i>key</i>, <i>klen</i>), and positions file pointer to start of data associated with that key if found, so that next read operation from this filedescriptor will read that value, and places length of value, in bytes, to variable pointed to by <i>dlenp</i>. Returns positive value if operation was successful, 0 if key was not found, or negative value on error. To read the data from a cdb file, <b>cdb_bread</b>() routine below can be used.</p>

<pre>int <b>cdb_bread</b>(<i>fd</i>, <i>buf</i>, <i>len</i>)
  int <i>fd</i>;
  void *<i>buf</i>;
  int <i>len</i>;</pre>
<p>reads data from a file (as pointed to by <i>fd</i> filedescriptor) and places <i>len</i> bytes from this file to a buffer pointed to by <i>buf</i>. Returns 0 if exactly <i>len</i> bytes was read, or a negative value in case of error or end-of-file. This routine ignores interrupt errors (EINTR). Sets errno variable to <b>EIO</b> in case of end-of-file condition (when there is less than <i>len</i> bytes available to read).</p>
 <h3>Notes</h3>
<p>Note that <i>value</i> of any given key may be updated in place by another value of the same size, by writing to file at position found by <b>cdb_find</b>() or <b>cdb_seek</b>(). However one should be very careful when doing so, since write operation may not succeed in case of e.g. power failure, thus leaving corrupted data. When database is (re)created, one can guarantee that no incorrect data will be written to database, but not with inplace update. Note also that it is not possible to update any key or to change length of value.</p>
 <h2>CREATING MODE</h2>
<p><b>cdb</b> database file should usually be created in two steps: first, temporary file created and written to disk, and second, that temporary file is renamed to permanent place. Unix <a href="/docs/linux/man/2-rename/">rename</a>(2) call is atomic operation, it removes destination file if any AND renaes another file in one step. This way it is guaranteed that readers will not see incomplete database. To prevent multiple simultaneous updates, locking may also be used.</p>
<p>All routines used to create <b>cdb</b> database works with <b>struct cdb_make</b> object that is opaque to application. Application may assume that <b>struct cdb_make</b> has at least the same member(s) as published in <b>struct cdb</b> above.</p>

<pre>int <b>cdb_make_start</b>(<i>cdbmp</i>, <i>fd</i>)
   struct cdb_make *<i>cdbmp</i>;
   int <i>fd</i>;</pre>
<p>initializes structure to create a database. File <i>fd</i> should be opened read-write and should be seekable. Returns 0 on success or negative value on error.</p>

<pre>int <b>cdb_make_add</b>(<i>cdbmp</i>, <i>key</i>, <i>klen</i>, <i>val</i>, <i>vlen</i>)
   struct cdb_make *<i>cdbmp</i>;
   const void *<i>key</i>, *<i>val</i>;
   unsigned <i>klen</i>, <i>vlen</i>;</pre>
<p>adds record with key (<i>key</i>,<i>klen</i>) and value (<i>val</i>,<i>vlen</i>) to a database. Returns 0 on success or negative value on error. Note that this routine does not checks if given key already exists, but <b>cdb_find</b>() will not see second record with the same key. It is not possible to continue building a database if <b>cdb_make_add</b>() returned error indicator.</p>

<pre>int <b>cdb_make_finish</b>(<i>cdbmp</i>)
   struct cdb_make *<i>cdbmp</i>;</pre>
<p>finalizes database file, constructing all needed indexes, and frees memory structures. It does <i>not</i> closes filedescriptor. Returns 0 on success or negative value on error.</p>

<pre>int <b>cdb_make_exists</b>(<i>cdbmp</i>, <i>key</i>, <i>klen</i>)
   struct cdb_make *<i>cdbmp</i>;
   const void *<i>key</i>;
   unsigned <i>klen</i>;</pre>
<p>This routine attempts to find given by (<i>key</i>,<i>klen</i>) key in a not-yet-complete database. It may significantly slow down the whole process, and currently it flushes internal buffer to disk on every call with key those hash value already exists in db. Returns 0 if such key doesn't exists, 1 if it is, or negative value on error. Note that database file should be opened read-write (not write-only) to use this routine. If <b>cdb_make_exists</b>() returned error, it may be not possible to continue constructing database.</p>

<pre>int <b>cdb_make_find</b>(<i>cdbmp</i>, <i>key</i>, <i>klen</i>, <i>mode</i>)
   struct cdb_make *<i>cdbmp</i>;
   const void *<i>key</i>;
   unsigned <i>klen</i>;
   int <i>mode</i>;</pre>
<p>This routine attempts to find given by (<i>key</i>,<i>klen</i>) key in the database being created. If the given key is already exists, it an action specified by <i>mode</i> will be performed:</p><dl> 
<dt><b>CDB_FIND</b></dt> 
<dd>checks whenever the given record is already in the database.</dd> 
<dt><b>CDB_FIND_REMOVE</b></dt> 
<dd>removes all matching records by re-writing the database file accordingly.</dd> 
<dt><b>CDB_FIND_FILL0</b></dt> 
<dd>fills all matching records with zeros and removes them from index so that the records in question will not be findable with <b>cdb_find</b>(). This is faster than CDB_FIND_REMOVE, but leaves zero &quot;gaps&quot; in the database. Lastly inserted records, if matched, are always removed.</dd>
</dl>
<p>If no matching keys was found, routine returns 0. In case at least one record has been found/removed, positive value will be returned. On error, negative value will be returned and <b>errno</b> will be set appropriately. When <b>cdb_make_find</b>() returned negative value in case of error, it is not possible to continue constructing the database.</p>
<p><b>cdb_make_exists</b>() is the same as calling <b>cdb_make_find</b>() with <i>mode</i> set to CDB_FIND.</p> 
<pre>int <b>cdb_make_put</b>(<i>cdbmp</i>, <i>key</i>, <i>klen</i>, <i>val</i>, <i>vlen</i>, <i>mode</i>)
   struct cdb_make *<i>cdbmp</i>;
   const void *<i>key</i>, *<i>val</i>;
   unsigned <i>klen</i>, <i>vlen</i>;
   int <i>mode</i>;</pre>
<p>This is a somewhat combined <b>cdb_make_exists</b>() and <b>cdb_make_add</b>() routines. <i>mode</i> argument controls how repeated (already existing) keys will be treated:</p><dl> 
<dt><b>CDB_PUT_ADD</b></dt> 
<dd>no duplicate checking will be performed. This mode is the same as <b>cdb_make_add</b>() routine does.</dd> 
<dt><b>CDB_PUT_REPLACE</b></dt> 
<dd>If the key already exists, it will be removed from the database before adding new key,value pair. This requires moving data in the file, and can be quite slow if the file is large. All matching old records will be removed this way. This is the same as calling <b>cdb_make_find</b>() with CDB_FIND_REMOVE <i>mode</i> argument followed by calling <b>cdb_make_add</b>().</dd> 
<dt><b>CDB_PUT_REPLACE0</b></dt> 
<dd>If the key already exists and it isn't the last record in the file, old record will be zeroed out before adding new key,value pair. This is a lot faster than CDB_PUT_REPLACE, but some extra data will still be present in the file. The data -- old record -- will not be accessible by normal searches, but will appear in sequential database traversal. This is the same as calling <b>cdb_make_find</b>() with CDB_FIND_FILL0 <i>mode</i> argument followed by <b>cdb_make_add</b>().</dd> 
<dt><b>CDB_PUT_INSERT</b></dt> 
<dd>add key,value pair only if such key does not exists in a database. Note that since query (see query mode above) will find first added record, this mode is somewhat useless (but allows one to reduce database size in case of repeated keys). This is the same as calling <b>cdb_make_exists</b>(), followed by <b>cdb_make_add</b>() if the key was not found.</dd> 
<dt><b>CDB_PUT_WARN</b></dt> 
<dd>add key,value pair unconditionally, but also check if this key already exists. This is equivalent of <b>cdb_make_exists</b>() to check existence of the given key, unconditionally followed by <b>cdb_make_add</b>().</dd>
</dl>
<p>If any error occurred during operations, the routine will return negative integer and will set global variable <b>errno</b> to indicate reason of failure. In case of successful operation and no duplicates found, routine will return 0. If any duplicates has been found or removed (which, in case of CDB_PUT_INSERT mode, indicates that the new record was not added), routine will return positive value. If an error occurred and <b>cdb_make_put</b>() returned negative error, it is not possible to continue database construction process.</p>
<p>As with <b>cdb_make_exists</b>() and <b>cdb_make_find</b>(), usage of this routine with any but CDB_PUT_ADD mode can significantly slow down database creation process, especially when <i>mode</i> is equal to CDB_PUT_REPLACE0.</p>
 <pre>void <b>cdb_pack</b>(<i>num</i>, <i>buf</i>)
   unsigned <i>num</i>;
   unsigned char <i>buf</i>[4];</pre>
<p>helper routine that used internally to convert machine integer <i>n</i> to internal form to be stored in datafile. 32-bit integer is stored in 4 bytes in network byte order. May be used to handle application data. There is no error return.</p>

<pre>unsigned <b>cdb_hash</b>(<i>buf</i>, <i>len</i>)
   const void *<i>buf</i>;
   unsigned <i>len</i>;</pre>
<p>helper routine that calculates cdb hash value of given bytes. CDB hash function is
<br/> hash[n] = (hash[n-1] + (hash[n-1] &lt;&lt; 5)) ^ buf[n]
<br/>
starting with
<br/> hash[-1] = 5381
</p>
 <h2>ERRORS</h2>
<p><b>cdb</b> library may set <b>errno</b> to following on error:</p>

<dl> 
<dt>EPROTO</dt> 
<dd>database file is corrupted in some way</dd> 
<dt>EINVAL</dt> 
<dd>the same as EPROTO above if system lacks EPROTO constant</dd> 
<dt>EINVAL</dt> 
<dd><i>flag</i> argument for <b>cdb_make_put</b>() is invalid</dd> 
<dt>EEXIST</dt> 
<dd><i>flag</i> argument for <b>cdb_make_put</b>() is CDB_PUT_INSERT, and key already exists</dd> 
<dt>ENOMEM</dt> 
<dd>not enough memory to complete operation (<b>cdb_make_finish</b> and <b>cdb_make_add</b>)</dd> 
<dt>EIO</dt> 
<dd>set by <b>cdb_bread</b> and <b>cdb_seek</b> if a cdb file is shorter than expected or corrupted in some other way.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Note: in all examples below, error checking is not shown for brewity.</p>
 <h3>Query Mode</h3>
<pre> int fd;
 struct cdb cdb;
 char *key, *data;
 unsigned keylen, datalen;
 /* opening the database */
 fd = open(filename, O_RDONLY);
 cdb_init(&amp;cdb, fd);
 /* initialize key and keylen here */
 /* single-record search. */
 if (cdb_find(&amp;cdb, key, keylen) &gt; 0) {
   datalen = cdb_datalen(&amp;cdb);
   data = malloc(datalen + 1);
   cdb_read(&amp;cdb, data, datalen, cdb_datapos(&amp;cdb));
   data[datalen] = '\0';
   printf(&quot;key=%s data=%s\n&quot;, key, data);
   free(data);
 }
 else
   printf(&quot;key=%s not found\n&quot;, key);
 /* multiple record search */
 struct cdb_find cdbf;
 int n;
 cdb_findinit(&amp;cdbf, &amp;cdb, key, keylen);
 n = 0;
 while(cdb_findnext(&amp;cdbf) &gt; 0) {
   datalen = cdb_datalen(&amp;cdb);
   data = malloc(datalen + 1);
   cdb_read(&amp;cdb, data, datalen, cdb_datapos(&amp;cdb));
   data[datalen] = '\0';
   printf(&quot;key=%s data=%s\n&quot;, key, data);
   free(data);
   ++n;
 }
 printf(&quot;key=%s %d records found\n&quot;, n);
 /* sequential database access */
 unsigned pos;
 int n;
 cdb_seqinit(&amp;pos, &amp;cdb);
 n = 0;
 while(cdb_seqnext(&amp;pos, &amp;cdb) &gt; 0) {
   keylen = cdb_keylen(&amp;cdb);
   key = malloc(keylen + 1);
   cdb_read(&amp;cdb, key, keylen, cdb_keypos(&amp;cdb));
   key[keylen] = '\0';
   datalen = cdb_datalen(&amp;cdb);
   data = malloc(datalen + 1);
   cdb_read(&amp;cdb, data, datalen, cdb_datapos(&amp;cdb));
   data[datalen] = '\0';
   ++n;
   printf(&quot;record %n: key=%s data=%s\n&quot;, n, key, data);
   free(data); free(key);
 }
 printf(&quot;total records found: %d\n&quot;, n);
 /* close the database */
 cdb_free(&amp;cdb);
 close(fd);
 /* simplistic query mode */
 fd = open(filename, O_RDONLY);
 if (cdb_seek(fd, key, keylen, &amp;datalen) &gt; 0) {
   data = malloc(datalen + 1);
   cdb_bread(fd, data, datalen);
   data[datalen] = '\0';
   printf(&quot;key=%s data=%s\n&quot;, key, data);
 }
 else
   printf(&quot;key=%s not found\n&quot;, key);
 close(fd);</pre>
 <h3>Create Mode</h3>
<pre> int fd;
 struct cdb_make cdbm;
 char *key, *data;
 unsigned keylen, datalen;
 /* initialize the database */
 fd = open(filename, O_RDWR|O_CREAT|O_TRUNC, 0644);
 cdb_make_start(&amp;cdbm, fd);
 while(have_more_data()) {
   /* initialize key and data */
   if (cdb_make_exists(&amp;cdbm, key, keylen) == 0)
     cdb_make_add(&amp;cdbm, key, keylen, data, datalen);
   /* or use cdb_make_put() with appropriate flags */
 }
 /* finalize and close the database */
 cdb_make_finish(&amp;cdbm);
 close(fd);</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-cdb/">cdb</a>(5), <a href="/docs/linux/man/1-cdb/">cdb</a>(1), dbm(3), <a href="/docs/linux/man/3-db/">db</a>(3), <a href="/docs/linux/man/2-open/">open</a>(2).</p>
 <h2>AUTHOR</h2>
<p>The <b>tinycdb</b> package written by Michael Tokarev &lt;mjt+cdb@corpit.ru&gt;, based on ideas and shares file format with original cdb library by Dan Bernstein.</p>
 <h2>LICENSE</h2>
<p>Tinycdb is licensed under MIT license.</p>
