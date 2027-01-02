---
title: "gearman_worker_set_namespace(3)"
name: "gearman_worker_set_namespace"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_set_namespace/"
description: "gearman_worker_set_namespace – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_set_namespace – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>void gearman_client_set_namespace(gearman_client_st *self, const char *namespace_key, size_t namespace_key_size)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_namespace(gearman_worker_st *self, const char *namespace_key, size_t namespace_key_size)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p>gearman_client_set_namespace() and gearman_worker_set_namespace() set a &quot;namespace&quot; for a given set of functions. Only clients and workers sharing a namespace_key can see one anothers workloads and functions.</p>
<p>By setting namespace_key to NULL you can disable the namespace.</p> <h2>RETURN</h2>
<p>None</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
