---
title: "gearman_client_do_high_background(3)"
name: "gearman_client_do_high_background"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_do_high_background/"
description: "gearman_client_do_high_background – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_do_high_background – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_priority_t</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_client_do_background(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, char *job_handle)</b></dt> 

</dl><p>Changed in version 0.21: GEARMAN_PAUSE will no longer be returned. A do operation will now run until it has been submitted.</p><dl> 
<dt><b>gearman_return_t gearman_client_do_high_background(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_job_handle_t job_handle)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_client_do_low_background(gearman_client_st *client, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_job_handle_t job_handle)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gearman_client_do_background()</b> executes a single request to the gearmand server and returns the status via <b>gearman_return_t</b>.</p>
<p><b>gearman_client_add_task_high_background()</b> and <b>gearman_client_add_task_low_background()</b> are identical to <b>gearman_client_do_background()</b>, only they set the <b>gearman_priority_t</b> to either high or low.</p>
<p>If job_handle is not NULL, it will be populated with the name of the job_handle for the task created. The job handle needs to be the size of <b>GEARMAN_JOB_HANDLE_SIZE</b>. Please see <b>gearman_job_handle_t</b> for more information.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b></p> <h2>EXAMPLE</h2> 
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
#include &lt;stdio.h&gt;
#include &lt;libgearman-1.0/gearman.h&gt;
int main(void)
{
  gearman_client_st *client= gearman_client_create(NULL);
  gearman_return_t ret= gearman_client_add_server(client, &quot;localhost&quot;, 0);
  if (gearman_failed(ret))
  {
    return EXIT_FAILURE;
  }
  gearman_job_handle_t job_handle;
  gearman_return_t rc= gearman_client_do_background(client,
                                                    &quot;reverse_function&quot;,
                                                    &quot;unique_value&quot;,
                                                    &quot;my string to reverse&quot;, strlen(&quot;my string to reverse&quot;),
                                                    job_handle);
  if (gearman_success(rc))
  {
    // Make use of value
    printf(&quot;%s\n&quot;, job_handle);
  }
  gearman_client_free(client);
  return 0;
}
</pre>
<h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_strerror(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
