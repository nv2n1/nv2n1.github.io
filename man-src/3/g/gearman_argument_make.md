---
title: "gearman_argument_make(3)"
name: "gearman_argument_make"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_argument_make/"
description: "gearman_argument_make – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_argument_make – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_argument_t</b></dt> 

</dl><dl> 
<dt><b>gearman_argument_t gearman_argument_make(const char *name, const size_t name_length, const char *value, const size_t value_size)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p>The <b>gearman_argument_make()</b> function initializes <b>gearman_argument_t</b>.</p>
<p><b>gearman_argument_t</b> is an abstraction used passing arguments too <b>gearman_execute()</b>. The arguments are not copied, so any object that is used to initialize <b>gearman_argument_t</b> must continue to exist throughout the lifetime/usage of the structure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_error()</b> or <b>gearman_worker_error()</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
