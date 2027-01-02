---
title: "libgearman(3)"
name: "libgearman"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libgearman/"
description: "libgearman – Gearmand Documentation, http://gearman.info/"
---

<p>libgearman – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><p>Link -lgearman</p><h2>DESCRIPTION</h2>
<p>Gearman Client/Worker Library is a small, thread-safe client library for the gearman protocol. The code has all been written with an eye to allow for both web and embedded usage. It handles the work behind routing particular keys to specific servers that you specify (and values are matched based on server order as supplied by you). It implements both the client and worker interfaces.</p>
<p>All operations are performed against either a client, ie <b>gearman_client_st</b> or worker, ie <b>gearman_worker_st</b>.</p>
<p>Client and Worker structures can either be dynamically allocated or statically allocated. They must then b initialized by <b>gearman_client_create()</b> or <b>gearman_worker_create()</b>.</p>
<p>Functions have been written in order to encapsulate all structures in the library. It is recommended that you do not operate directly against the structure.</p>
<p>Nearly all functions return a <b>gearman_return_t</b> value. This value can be translated to a printable string with <b>gearman_strerror()</b>.</p>
<p><b>gearman_client_st</b> and <b>gearman_worker_st</b> structures are thread-safe, but each thread must contain its own structure (that is, if you want to share these among threads you must provide your own locking). No global variables are used in this library.</p>
<p>If you are working with GNU autotools you will want to add the following to your configure.ac to properly include libgearman in your application.</p>
<p>PKG_CHECK_MODULES(DEPS, libgearman &gt;= 0.8.0) AC_SUBST(DEPS_CFLAGS) AC_SUBST(DEPS_LIBS)</p>
<p>Hope you enjoy it!</p> <h2>CONSTANTS</h2>
<p>A number of constants have been provided for in the library.</p> <dl> 
<dt><b>GEARMAN_DEFAULT_TCP_PORT</b></dt> 

</dl><p>The default port used by gearmand(3).</p> <dl> 
<dt><b>GEARMAN_DEFAULT_TCP_PORT</b></dt> 

</dl><p>The default service used by gearmand(3).</p> <dl> 
<dt><b>LIBGEARMAN_VERSION_STRING</b></dt> 

</dl><p>String value of the libgearman version such as &quot;0.20.4&quot;</p> <dl> 
<dt><b>LIBGEARMAN_VERSION_HEX</b></dt> 

</dl><p>Hex value of the version number. &quot;0x00048000&quot; This can be used for comparing versions based on number.</p> <dl> 
<dt><b>GEARMAN_UNIQUE_SIZE</b></dt> 

</dl><p>Largest number of characters that can be used for a unique value.</p> <dl> 
<dt><b>GEARMAN_JOB_HANDLE_SIZE</b></dt> 

</dl><p>Largest number of characters that can will be used for a job handle. Please see <b>gearman_job_handle_t</b> for additional information.</p> <h2>THREADS AND PROCESSES</h2>
<p>When using threads or forked processes it is important to keep an instance of <b>gearman_client_st</b> or <b>gearman_worker_st</b> per process or thread. Without creating your own locking structures you can not share a single <b>gearman_client_st</b> or <b>gearman_worker_st</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;https://github.com/gearman/gearmand&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman_examples(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
