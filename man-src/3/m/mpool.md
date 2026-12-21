---
title: "mpool(3)"
name: "mpool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpool/"
description: "mpool – shared memory buffer pool"
---

<p>mpool – shared memory buffer pool</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;db.h&gt;
#include &lt;mpool.h&gt;
MPOOL *mpool_open(DBT *key, int fd, pgno_t pagesize, pgno_t maxcache);
void mpool_filter(MPOOL *mp,
                  typeof(void (void *, pgno_t, void *)) *pgin,
                  typeof(void (void *, pgno_t, void *)) *pgout,
                  void *pgcookie);
void *mpool_new(MPOOL *mp, pgno_t *pgnoaddr);
void *mpool_get(MPOOL *mp, pgno_t pgno, unsigned int flags);
int mpool_put(MPOOL *mp, void *pgaddr, unsigned int flags);
int mpool_sync(MPOOL *mp);
int mpool_close(MPOOL *mp);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note well</i>: This page documents interfaces provided up until glibc 2.1. Since glibc 2.2, glibc no longer provides these interfaces. Probably, you are looking for the APIs provided by the <i>libdb</i> library instead.</p>
<p><i>Mpool</i> is the library interface intended to provide page oriented buffer management of files. The buffers may be shared between processes.</p>
<p>The function <b>mpool_open</b>() initializes a memory pool. The <i>key</i> argument is the byte string used to negotiate between multiple processes wishing to share buffers. If the file buffers are mapped in shared memory, all processes using the same key will share the buffers. If <i>key</i> is NULL, the buffers are mapped into private memory. The <i>fd</i> argument is a file descriptor for the underlying file, which must be seekable. If <i>key</i> is non-NULL and matches a file already being mapped, the <i>fd</i> argument is ignored.</p>
<p>The <i>pagesize</i> argument is the size, in bytes, of the pages into which the file is broken up. The <i>maxcache</i> argument is the maximum number of pages from the underlying file to cache at any one time. This value is not relative to the number of processes which share a file's buffers, but will be the largest value specified by any of the processes sharing the file.</p>
<p>The <b>mpool_filter</b>() function is intended to make transparent input and output processing of the pages possible. If the <i>pgin</i> function is specified, it is called each time a buffer is read into the memory pool from the backing file. If the <i>pgout</i> function is specified, it is called each time a buffer is written into the backing file. Both functions are called with the <i>pgcookie</i> pointer, the page number and a pointer to the page to being read or written.</p>
<p>The function <b>mpool_new</b>() takes an <i>MPOOL</i> pointer and an address as arguments. If a new page can be allocated, a pointer to the page is returned and the page number is stored into the <i>pgnoaddr</i> address. Otherwise, NULL is returned and <i>errno</i> is set.</p>
<p>The function <b>mpool_get</b>() takes an <i>MPOOL</i> pointer and a page number as arguments. If the page exists, a pointer to the page is returned. Otherwise, NULL is returned and <i>errno</i> is set. The <i>flags</i> argument is not currently used.</p>
<p>The function <b>mpool_put</b>() unpins the page referenced by <i>pgaddr</i>. <i>pgaddr</i> must be an address previously returned by <b>mpool_get</b>() or <b>mpool_new</b>(). The flag value is specified by ORing any of the following values:</p>
<dl> 
<dt><b>MPOOL_DIRTY</b></dt> 
<dd>The page has been modified and needs to be written to the backing file.</dd>
</dl>
<p><b>mpool_put</b>() returns 0 on success and -1 if an error occurs.</p>
<p>The function <b>mpool_sync</b>() writes all modified pages associated with the <i>MPOOL</i> pointer to the backing file. <b>mpool_sync</b>() returns 0 on success and -1 if an error occurs.</p>
<p>The <b>mpool_close</b>() function free's up any allocated memory associated with the memory pool cookie. Modified pages are <b>not</b> written to the backing file. <b>mpool_close</b>() returns 0 on success and -1 if an error occurs.</p> <h2>ERRORS</h2>
<p>The <b>mpool_open</b>() function may fail and set <i>errno</i> for any of the errors specified for the library routine <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>The <b>mpool_get</b>() function may fail and set <i>errno</i> for the following:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The requested record doesn't exist.</dd>
</dl>
<p>The <b>mpool_new</b>() and <b>mpool_get</b>() functions may fail and set <i>errno</i> for any of the errors specified for the library routines <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>The <b>mpool_sync</b>() function may fail and set <i>errno</i> for any of the errors specified for the library routine <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</p>
<p>The <b>mpool_close</b>() function may fail and set <i>errno</i> for any of the errors specified for the library routine <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-btree/">btree</a></b>(3), <b><a href="/docs/linux/man/3-dbopen/">dbopen</a></b>(3), <b><a href="/docs/linux/man/3-hash/">hash</a></b>(3), <b><a href="/docs/linux/man/3-recno/">recno</a></b>(3)</p>
