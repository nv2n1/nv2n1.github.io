---
title: "gearman_execute(3)"
name: "gearman_execute"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_execute/"
description: "gearman_execute – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_execute – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_task_st *gearman_execute(gearman_client_st *client, const char *function_name, size_t function_name_length, const char *unique, size_t unique_length, gearman_work_t *workload, gearman_argument_t *arguments, void *context)</b></dt> 

</dl><dl> 
<dt><b>gearman_task_st *gearman_execute_by_partition(gearman_client_st *client, const char *partition_function, const size_t partition_function_length, const char *function_name, const size_t function_name_length, const char *unique_str, const size_t unique_length, gearman_work_t *workload, gearman_argument_t *arguments, void *context)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_execute()</b> is used to create a new <b>gearman_task_st</b> that is executed against the function that is found via the function_name argument.</p>
<p><b>gearman_work_t</b> can be used to describe the work that will be executed, it is built with <b>gearman_argument_make()</b>. The argument unique_str is optional, but if supplied it is used for coalescence by <b>gearmand</b>.</p>
<p><b>gearman_argument_t</b> is the work that the client will send the to the server</p>
<p>If <b>gearman_execute()</b> is given a <b>gearman_work_t</b> that has been built with a reducer, it takes the <b>gearman_argument_t</b> and executes it against a function as it normally would, but it tells the function to then process the results through a reducer function that the <b>gearman_work_t</b> was created with.</p>
<p>What is happening is that the function is mappping/splitting work up into units, and then sending each of them to the reducer function. Once all work is completed, the mapper function will aggregate the work via an aggregator function, <b>gearman_aggregator_fn</b>, and return a result.</p>
<p>If any of the units of work error, the job will be aborted. The resulting value will be stored in the <b>gearman_task_st</b>.</p>
<p>The result can be obtained from the task by calling <b>gearman_task_result()</b> to gain the <b>gearman_result_st</b>.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_execute()</b> returns a c:type:<i>gearman_task_st</i>.</p> <h2>EXAMPLE</h2> 
<pre>/*
  Example code to show how to send a string to a function called &quot;reverse&quot; and print the results.
*/
/*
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
#include &lt;libgearman/gearman.h&gt;
int main(void)
{
  gearman_client_st *client= gearman_client_create(NULL);
  gearman_return_t ret= gearman_client_add_server(client, &quot;localhost&quot;, 0);
  if (gearman_failed(ret))
  {
    return EXIT_FAILURE;
  }
  gearman_argument_t value= gearman_argument_make(0, 0, &quot;Reverse Me&quot;, strlen(&quot;Reverse Me&quot;));
  gearman_task_st *task= gearman_execute(client, 
                                         &quot;reverse&quot;, strlen(&quot;reverse&quot;),  // function
                                         NULL, 0,  // no unique value provided
                                         NULL, 
                                         &amp;value, 0);
  if (task == NULL) // If gearman_execute() can return NULL on error
  {
    fprintf(stderr, &quot;Error: %s\n&quot;, gearman_client_error(client));
    gearman_client_free(client);
    return EXIT_FAILURE;
  }
  // Make sure the task was run successfully
  if (gearman_success(gearman_task_return(task)))
  {
    // Make use of value
    gearman_result_st *result= gearman_task_result(task);
    printf(&quot;%.*s\n&quot;, (int)gearman_result_size(result), gearman_result_value(result));
  }
  gearman_client_free(client);
  return EXIT_SUCCESS;
}
</pre>
<h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
