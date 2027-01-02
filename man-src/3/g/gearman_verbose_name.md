---
title: "gearman_verbose_name(3)"
name: "gearman_verbose_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_verbose_name/"
description: "gearman_verbose_name – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_verbose_name – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_verbose_t</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_verbose_name(gearman_verbose_t verbose)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_verbose_name()</b> takes a <b>gearman_verbose_t</b> and returns a character representation of it.</p>
<p>Possible values of <b>gearman_verbose_t</b>:</p> <dl> 
<dt><b>type GEARMAN_VERBOSE_FATAL</b></dt> 

</dl><p>Fatal errors.</p> <dl> 
<dt><b>type GEARMAN_VERBOSE_ERROR</b></dt> 

</dl><p>All errors.</p> <dl> 
<dt><b>type GEARMAN_VERBOSE_INFO</b></dt> 

</dl><p>General information state about any events.</p> <dl> 
<dt><b>type GEARMAN_VERBOSE_DEBUG</b></dt> 

</dl><p>Information calls left in the code for debugging events.</p> <h2>RETURN VALUE</h2>
<p>A character string representing the verbose leval.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
