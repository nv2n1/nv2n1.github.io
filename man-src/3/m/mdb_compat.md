---
title: "mdb_compat(3)"
name: "mdb_compat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_compat/"
description: "compat – Compatibility Macros"
---

<p>compat – Compatibility Macros</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_DEVEL 0
#define mdb_func_ '&lt;mdb_unknown&gt;'
#define MDB_NO_ROOT (MDB_LAST_ERRCODE + 10)
#define MDB_USE_ROBUST 1
#define THREAD_RET void *
#define THREAD_CREATE(thr, start, arg)
#define THREAD_FINISH(thr)
#define Z 'z'
#define MDB_PIDLOCK 1
#define LOCK_MUTEX0(mutex)
#define UNLOCK_MUTEX(mutex)
#define mdb_mutex_consistent(mutex)
#define ErrCode()
#define HANDLE int
#define INVALID_HANDLE_VALUE (-1)
#define GET_PAGESIZE(x)
#define MNAME_LEN (sizeof(pthread_mutex_t))</code></pre><h3>Typedefs</h3><pre><code>typedef pthread_mutex_t mdb_mutex_t[1]
typedef pthread_mutex_t * mdb_mutexref_t</code></pre><h2>Detailed Description</h2>
<p>A bunch of macros to minimize the amount of platform-specific ifdefs needed throughout the rest of the code. When the features this library needs are similar enough to POSIX to be hidden in a one-or-two line replacement, this macro approach is used.</p> <h2>Macro Definition Documentation</h2> <h3>#define MDB_DEVEL 0</h3>
<p>Features under development</p> <h3>#define mdb_func_ '&lt;mdb_unknown&gt;'</h3>
<p>Wrapper around <b>func</b>, which is a C99 feature</p> <h3>#define MDB_USE_ROBUST 1</h3>
<p>Some platforms define the EOWNERDEAD error code even though they don't support Robust Mutexes. Compile with -DMDB_USE_ROBUST=0, or use some other mechanism like -DMDB_USE_POSIX_SEM instead of -DMDB_USE_POSIX_MUTEX. (Posix semaphores are not robust.)</p> <h3>#define THREAD_CREATE( thr, start, arg)</h3>
<p><b>Value:</b></p>
<pre>pthread_create(&amp;thr,NULL,start,arg)</pre>

 <h3>#define THREAD_FINISH( thr)</h3>
<p><b>Value:</b></p>
<pre>pthread_join(thr,NULL)</pre>

 <h3>#define Z 'z'</h3>
<p>printf format modifier for size_t</p> <h3>#define MDB_PIDLOCK 1</h3>
<p>For MDB_LOCK_FORMAT: True if readers take a pid lock in the lockfile</p> <h3>#define LOCK_MUTEX0( mutex)</h3>
<p><b>Value:</b></p>
<pre>pthread_mutex_lock(mutex)</pre>

<p>Lock the reader or writer mutex. Returns 0 or a code to give mdb_mutex_failed(), as in LOCK_MUTEX().</p> <h3>#define UNLOCK_MUTEX( mutex)</h3>
<p><b>Value:</b></p>
<pre>pthread_mutex_unlock(mutex)</pre>

<p>Unlock the reader or writer mutex.</p> <h3>#define mdb_mutex_consistent( mutex)</h3>
<p><b>Value:</b></p>
<pre>pthread_mutex_consistent(mutex)</pre>

<p>Mark mutex-protected data as repaired, after death of previous owner.</p> <h3>#define ErrCode()</h3>
<p><b>Value:</b></p>
<pre>errno</pre>

<p>Get the error code for the last failed system function.</p> <h3>#define HANDLE int</h3>
<p>An abstraction for a file handle. On POSIX systems file handles are small integers. On Windows they're opaque pointers.</p> <h3>#define INVALID_HANDLE_VALUE (-1)</h3>
<p>A value for an invalid file handle. Mainly used to initialize file variables and signify that they are unused.</p> <h3>#define GET_PAGESIZE( x)</h3>
<p><b>Value:</b></p>
<pre>((x) = sysconf(_SC_PAGE_SIZE))</pre>

<p>Get the size of a memory page for the system. This is the basic size that the platform's memory manager uses, and is fundamental to the use of memory-mapped files.</p> <h2>Typedef Documentation</h2> <h3>typedef pthread_mutex_t mdb_mutex_t[1]</h3>
<p>Shared mutex/semaphore as the original is stored.</p>

<p>Not for copies. Instead it can be assigned to an <b>mdb_mutexref_t</b>. When <b>mdb_mutexref_t</b> is a pointer and <b>mdb_mutex_t</b> is not, then it is array[size 1] so it can be assigned to the pointer.</p> <h3>typedef pthread_mutex_t* <b>mdb_mutexref_t</b></h3>
<p>Reference to an <b>mdb_mutex_t</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
