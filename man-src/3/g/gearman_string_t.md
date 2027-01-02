---
title: "gearman_string_t(3)"
name: "gearman_string_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_string_t/"
description: "gearman_string_t – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_string_t – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_string_t</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_size(gearman_string_t)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_c_str(gearman_string_t)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p>The <b>gearman_string_t</b> is a simple type representing a &quot;string&quot;. Once created <b>gearman_string_t</b> are not mutable once created. They only point to the strings that define them and require no deallocation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
