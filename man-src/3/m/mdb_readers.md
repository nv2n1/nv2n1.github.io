---
title: "mdb_readers(3)"
name: "mdb_readers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_readers/"
description: "readers – Reader Lock Table"
---

<p>readers – Reader Lock Table</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MDB_rxbody struct MDB_reader struct MDB_txbody struct MDB_txninfo</p><h3>Macros</h3><pre><code>#define DEFAULT_READERS 126
#define CACHELINE 64
#define MDB_LOCK_FORMAT</code></pre><h2>Detailed Description</h2>
<p>Readers don't acquire any locks for their data access. Instead, they simply record their transaction ID in the reader table. The reader mutex is needed just to find an empty slot in the reader table. The slot's address is saved in thread-specific data so that subsequent read transactions started by the same thread need no further locking to proceed.</p>

<p>If <b>MDB_NOTLS</b> is set, the slot address is not saved in thread-specific data.</p>

<p>No reader table is used if the database is on a read-only filesystem, or if <b>MDB_NOLOCK</b> is set.</p>

<p>Since the database uses multi-version concurrency control, readers don't actually need any locking. This table is used to keep track of which readers are using data from which old transactions, so that we'll know when a particular old transaction is no longer in use. Old transactions that have discarded any data pages can then have those pages reclaimed for use by a later write transaction.</p>

<p>The lock table is constructed such that reader slots are aligned with the processor's cache line size. Any slot is only ever used by one thread. This alignment guarantees that there will be no contention or cache thrashing as threads update their own slot info, and also eliminates any need for locking when accessing a slot.</p>

<p>A writer thread will scan every slot in the table to determine the oldest outstanding reader transaction. Any freed pages older than this will be reclaimed by the writer. The writer doesn't use any locks when scanning this table. This means that there's no guarantee that the writer will see the most up-to-date reader info, but that's not required for correct operation - all we need is to know the upper bound on the oldest reader, we don't care at all about the newest reader. So the only consequence of reading stale information here is that old pages might hang around a while longer before being reclaimed. That's actually good anyway, because the longer we delay reclaiming old pages, the more likely it is that a string of contiguous pages can be found after coalescing old pages from many old transactions together.</p>  <h2>struct MDB_rxbody</h2>
<p>The information we store in a single slot of the reader table. In addition to a transaction ID, we also record the process and thread ID that owns a slot, so that we can detect stale information, e.g. threads or processes that went away without cleaning up.</p>
<p><b>Note</b></p>
<p>We currently don't check for stale records. We simply re-init the table when we know that we're the only process opening the lock file.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> volatile <b>txnid_t</b> <b>mrb_txnid</b> <br/> volatile MDB_PID_T <b>mrb_pid</b> <br/> volatile MDB_THR_T <b>mrb_tid</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>volatile <b>txnid_t</b> MDB_rxbody::mrb_txnid</h3>
<p>Current Transaction ID when this transaction began, or (<b>txnid_t</b>)-1. Multiple readers that start at the same time will probably have the same ID here. Again, it's not important to exclude them from anything; all we need to know is which version of the DB they started from so we can avoid overwriting any data used in that particular version.</p> <h3>volatile MDB_PID_T MDB_rxbody::mrb_pid</h3>
<p>The process ID of the process owning this reader txn.</p> <h3>volatile MDB_THR_T MDB_rxbody::mrb_tid</h3>
<p>The thread ID of the thread owning this txn.</p> <h2>struct MDB_reader</h2>
<p>The actual reader record, with cacheline padding.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> union { <br/> <b>MDB_rxbody</b> <b>mrx</b> <br/> char <b>pad</b> [(sizeof(<b>MDB_rxbody</b>)+<b>CACHELINE</b>-1) <br/> &amp;~(<b>CACHELINE</b>-1)]&quot; <br/> } <b>mru</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>char MDB_reader::pad[(sizeof(<b>MDB_rxbody</b>)+<b>CACHELINE</b>-1) &amp;~(<b>CACHELINE</b>-1)]</h3>
<p>cache line alignment</p> <h2>struct MDB_txbody</h2>
<p>The header for the reader table. The table resides in a memory-mapped file. (This is a different file than is used for the main database.)</p>

<p>For POSIX the actual mutexes reside in the shared memory of this mapped file. On Windows, mutexes are named objects allocated by the kernel; we store the mutex names in this mapped file so that other processes can grab them. This same approach is also used on MacOSX/Darwin (using named semaphores) since MacOSX doesn't support process-shared POSIX mutexes. For these cases where a named object is used, the object name is derived from a 64 bit FNV hash of the environment pathname. As such, naming collisions are extremely unlikely. If a collision occurs, the results are unpredictable.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> uint32_t <b>mtb_magic</b> <br/> uint32_t <b>mtb_format</b> <br/> <b>mdb_mutex_t</b> <b>mtb_rmutex</b> <br/> volatile <b>txnid_t</b> <b>mtb_txnid</b> <br/> volatile unsigned <b>mtb_numreaders</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>uint32_t MDB_txbody::mtb_magic</h3>
<p>Stamp identifying this as an LMDB file. It must be set to <b>MDB_MAGIC</b>.</p> <h3>uint32_t MDB_txbody::mtb_format</h3>
<p>Format of this lock file. Must be set to <b>MDB_LOCK_FORMAT</b>.</p> <h3><b>mdb_mutex_t</b> MDB_txbody::mtb_rmutex</h3>
<p>Mutex protecting access to this table. This is the reader table lock used with LOCK_MUTEX().</p> <h3>volatile <b>txnid_t</b> MDB_txbody::mtb_txnid</h3>
<p>The ID of the last transaction committed to the database. This is recorded here only for convenience; the value can always be determined by reading the main database meta pages.</p> <h3>volatile unsigned MDB_txbody::mtb_numreaders</h3>
<p>The number of slots that have been used in the reader table. This always records the maximum count, it is not decremented when readers release their slots.</p> <h2>struct MDB_txninfo</h2>
<p>The actual reader table definition.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> union { <br/> <b>MDB_txbody</b> <b>mtb</b> <br/> char <b>pad</b> [(sizeof(<b>MDB_txbody</b>)+<b>CACHELINE</b>-1) <br/> &amp;~(<b>CACHELINE</b>-1)]&quot; <br/> } <b>mt1</b> <br/> union { <br/> <b>mdb_mutex_t</b> <b>mt2_wmutex</b> <br/> char <b>pad</b> [(MNAME_LEN+<b>CACHELINE</b>-1) <br/> &amp;~(<b>CACHELINE</b>-1)]&quot; <br/> } <b>mt2</b> <br/> <b>MDB_reader</b> <b>mti_readers</b> [1] <br/> <br/>
</p> <h2>Macro Definition Documentation</h2> <h3>#define DEFAULT_READERS 126</h3>
<p>Number of slots in the reader table. This value was chosen somewhat arbitrarily. 126 readers plus a couple mutexes fit exactly into 8KB on my development machine. Applications should set the table size using <b>mdb_env_set_maxreaders()</b>.</p> <h3>#define CACHELINE 64</h3>
<p>The size of a CPU cache line in bytes. We want our lock structures aligned to this size to avoid false cache line sharing in the lock table. This value works for most CPUs. For Itanium this should be 128.</p> <h3>#define MDB_LOCK_FORMAT</h3>
<p><b>Value:</b></p>
<pre>    ((uint32_t) \
     ((MDB_LOCK_VERSION) \
      /* Flags which describe functionality */ \
      + (((MDB_PIDLOCK) != 0) &lt;&lt; 16)))</pre>

<p>Lockfile format signature: version, features and field layout</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
