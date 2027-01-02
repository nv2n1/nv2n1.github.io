---
title: "gearman_client_remove_options(3)"
name: "gearman_client_remove_options"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_remove_options/"
description: "gearman_client_remove_options – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_remove_options – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_client_options_t</b></dt> 

</dl><dl> 
<dt><b>gearman_client_options_t gearman_client_options(const gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_options(gearman_client_st *client, gearman_client_options_t options)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_add_options(gearman_client_st *client, gearman_client_options_t options)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_remove_options(gearman_client_st *client, gearman_client_options_t options)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_client_has_option(gearman_client_st *client, gearman_client_options_t option)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_options()</b> returns the <b>gearman_client_options_t</b> for <b>gearman_client_st</b>. You enable options via <b>gearman_client_add_options()</b> and disable options via <b>gearman_client_remove_options()</b>.</p>
<p><b>gearman_client_set_options()</b> has been DEPRECATED.</p>
<p>The currently supported options are:</p> <dl> 
<dt><b>type GEARMAN_CLIENT_NON_BLOCKING</b></dt> 

</dl><p>Run the cient in a non-blocking mode.</p> <dl> 
<dt><b>type GEARMAN_CLIENT_FREE_TASKS</b></dt> 

</dl><p>Automatically free task objects once they are complete.</p> <dl> 
<dt><b>type GEARMAN_CLIENT_UNBUFFERED_RESULT</b></dt> 

</dl><p>Allow the client to read data in chunks rather than have the library buffer the entire data result and pass that back.</p> <dl> 
<dt><b>type GEARMAN_CLIENT_GENERATE_UNIQUE</b></dt> 

</dl><p>Generate a unique id for each task created by generating a UUID.</p> <h2>RETURN VALUE</h2>
<p>Various</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
