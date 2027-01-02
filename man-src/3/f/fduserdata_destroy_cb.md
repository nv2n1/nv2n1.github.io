---
title: "fduserdata_destroy_cb(3)"
name: "fduserdata_destroy_cb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fduserdata_destroy_cb/"
description: "fduserdata_create, fduserdata_destroy, fduserdata_destroy_cb, fduserdata_new, fduserdata_get, fduserdata_put, fduserdata_del – associate file descriptors with user defined data"
---

<p>fduserdata_create, fduserdata_destroy, fduserdata_destroy_cb, fduserdata_new, fduserdata_get, fduserdata_put, fduserdata_del – associate file descriptors with user defined data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fduserdata.h&gt;
FDUSERDATA *fduserdata_create(int size);
void fduserdata_destroy(FDUSERDATA *fdtable);
typedef void (*fduserdata_destr_cb_t)(int fd, void *data, void *arg);
void fduserdata_destroy_cb(FDUSERDATA *fdtable, fduserdata_destr_cb_t callback, void *arg);
void *fduserdata_new(FDUSERDATA *fdtable, int fd, type);
void *fduserdata_get(FDUSERDATA *fdtable, int fd);
void fduserdata_put(void *data);
int fduserdata_del(void *data);</code></pre><h2>DESCRIPTION</h2>
<p>This library permits one to associate file descriptors with user defined data, more precisely it manages a data structure whose searching key is a file descriptor.</p>
<p><b>fduserdata_create</b> and <b>fduserdata_destroy</b> are the constructor and destructor of the data structure, respectively. The data structure has been implemented as a hash table, the argument <i>size</i> of <b>fduserdata_create</b> is the size of the hash array. When <i>size</i> is zero the hash array has its default size (64).</p>
<p><b>fduserdata_destroy_cb</b> is an alternative destructor which calls the function <i>callback</i> for each element still in the data structure.</p>
<p><b>fduserdata_new</b> creates a new element. It is a macro: <i>type</i> is the type of the user data.</p>
<p><b>fduserdata_get</b> search the user data associated to the <i>fd</i>.</p>
<p>Both <b>fduserdata_new</b> and <b>fduserdata_get</b> lock the access to the element, so that fduserdata is thread safe. <b>fduserdata_put</b> unlocks the element and makes it available for further requests.</p>
<p><b>fduserdata_del</b> can be used instead of <b>fduserdata_put</b> to delete the element.</p> <h2>RETURN VALUE</h2>
<p><b>fduserdata_create</b> returns the descriptor of the data structure (NULL in case of error).</p>
<p><b>fduserdata_new</b> returns the element of type <i>type</i> just created (NULL in case of error).</p>
<p><b>fduserdata_get</b> returns the element or NULL if no data corresponds to the file descriptor <i>fd</i>.</p>
<p><b>fduserdata_del</b> On success, zero is returned. On error, -1 is returned.</p>
<p>On error, <i>errno</i> is set appropriately.</p> <h2>EXAMPLE</h2>
<pre>fduserdata uses a trivial hash table, the optional arg is the
size of the hash table: default value = 64
    FDUSERDATA table = fduserdata_create(0);
    struct mydata {
    // fd data fields ...
    };
create a struct mydata for the file descriptor fd.
    struct mydata *data = fduserdata_new(table, fd, struct mydata);
.... set user defined data (data-&gt;fields)
    fduserdata_put(data);
search for data
there is mutual exclusion between new/put, get/put (or new/del, get/del)
so do not insert time consuming or blocking ops.
    struct mydata *fddata = fduserdata_get(table, fd);
    if (fddata) {
... read/update user defined data (data-&gt;fields)
(use fduserdata_del instead of fduserdata_put to delete the element)
          fduserdata_put(data);
    }
at the end... when table is no longer required
    fduserdata_destroy(table);</pre> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
