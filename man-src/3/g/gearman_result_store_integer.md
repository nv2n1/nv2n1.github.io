---
title: "gearman_result_store_integer(3)"
name: "gearman_result_store_integer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_result_store_integer/"
description: "gearman_result_store_integer – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_result_store_integer – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_result_st</b></dt> 

</dl><dl> 
<dt><b>gearman_result_st *gearman_task_result(gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>int64_t gearman_result_integer(const gearman_result_st *self)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_result_boolean(const gearman_result_st *self)</b></dt> 

</dl><dl> 
<dt><b>gearman_string_t gearman_result_string(const gearman_result_st *self)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_result_store_string(gearman_result_st *self, gearman_string_t arg)</b></dt> 

</dl><dl> 
<dt><b>void gearman_result_store_integer(gearman_result_st *self, int64_t value)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_result_store_value(gearman_result_st *self, const void *value, size_t size)</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_result_size(const gearman_result_st *self)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_result_value(const gearman_result_st *self)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_result_is_null(const gearman_result_st *self)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p>The <b>gearman_result_st</b> type represents a result set. <b>gearman_aggregator_fn</b> is passed on these types which it uses to create a final result that is returned to the client.</p>
<p><b>gearman_task_result()</b> returns <b>gearman_result_st</b> from a <b>gearman_task_st</b>.</p>
<p>A <b>gearman_result_st</b> can return the resulting value as either a char pointer, boolean, <b>gearman_string_t</b>, or int64_t.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_error()</b> or <b>gearman_worker_error()</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
