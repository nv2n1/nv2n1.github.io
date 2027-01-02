---
title: "gearman_client_do_high(3)"
name: "gearman_client_do_high"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_do_high/"
description: "gearman_client_do_high – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_do_high – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>void *gearman_client_do(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, size_t *result_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><p>Changed in version 0.21: GEARMAN_PAUSE will no longer be returned. A do operation will now run till completion or error.</p><dl> 
<dt><b>void *gearman_client_do_high(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, size_t *result_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_client_do_low(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, size_t *result_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gearman_client_do()</b> executes a single request to the gearmand server and waits for a reply.</p>
<p><b>gearman_client_do_high()</b> and <b>gearman_client_do_low()</b> are identical to <b>gearman_client_do()</b>, only they set the priority to either high or low.</p>
<p>All of the functions will block until either a response or an error is returned.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_client_do()</b> returns a pointer to a value that the caller must release. If ret_ptr is provided any errors that have occurred will be stored in it. Since a NULL/zero value is a valid value, you will always need to check ret_ptr if you are concerned with errors.</p> <h2>EXAMPLE</h2> 
<pre>/*
# Gearman server and library
# Copyright (C) 2012 Data Differential, http://datadifferential.com/
# All rights reserved.
#
# Use and distribution licensed under the BSD license.  See
# the COPYING file in this directory for full text.
*/
#include &lt;string.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;libgearman/gearman.h&gt;
int main(void)
{
  gearman_client_st *client= gearman_client_create(NULL);
  gearman_return_t ret= gearman_client_add_server(client, &quot;localhost&quot;, 0);
  if (gearman_failed(ret))
  {
    return EXIT_FAILURE;
  }
  size_t result_size;
  gearman_return_t rc;
  void *value= gearman_client_do(client, &quot;reverse_function&quot;, &quot;unique_value&quot;, 
                                 &quot;my string to reverse&quot;, strlen(&quot;my string to reverse&quot;), 
                                 &amp;result_size, &amp;rc);
  if (gearman_success(rc))
  {
    // Make use of value
  }
  free(value);
  gearman_client_free(client);
  return 0;
}
</pre>
<h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_strerror(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
