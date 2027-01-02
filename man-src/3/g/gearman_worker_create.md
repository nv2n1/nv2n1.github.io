---
title: "gearman_worker_create(3)"
name: "gearman_worker_create"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_create/"
description: "gearman_worker_create – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_create – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_worker_st *gearman_worker_create(gearman_worker_st *client)</b></dt> 

</dl><dl> 
<dt><b>gearman_worker_st *gearman_worker_clone(gearman_worker_st *client, const gearman_worker_st *from)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_free(gearman_worker_st *client)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p>gearman_worker_create() is used to create a <b>gearman_worker_st</b> structure that will then be used by other libgearman(3) client functions to communicate with the server. You should either pass a statically declared <b>gearman_worker_st</b> to gearman_worker_create) or a NULL. If a NULL passed in then a structure is allocated for you.</p>
<p><b>gearman_worker_clone()</b> is similar to <b>gearman_worker_create()</b> but it copies the defaults and list of servers from the source <b>gearman_worker_st</b>. If you pass a null as the argument for the source to clone, it is the same as a call to gearman_worker_create(). If the destination argument is NULL a <b>gearman_worker_st</b> will be allocated for you.</p>
<p>To clean up memory associated with a <b>gearman_worker_st</b> structure you should pass it to <b>gearman_worker_free()</b> when you are finished using it. <b>gearman_worker_free</b> is the only way to make sure all memory is deallocated when you finish using the structure.</p>
<p>You may wish to avoid using <b>gearman_worker_create()</b> or <b>gearman_worker_clone()</b> with a stack based allocation, ie the first parameter. The most common issues related to ABI safety involve heap allocated structures.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_worker_create()</b> returns a pointer to the <b>gearman_worker_st</b> that was created (or initialized). On an allocation failure, it returns NULL.</p>
<p><b>gearman_worker_clone()</b> returns a pointer to the <b>gearman_worker_st</b> that was created (or initialized). On an allocation failure, it returns NULL.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_strerror(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
