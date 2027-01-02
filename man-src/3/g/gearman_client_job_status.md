---
title: "gearman_client_job_status(3)"
name: "gearman_client_job_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_job_status/"
description: "gearman_client_job_status – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_job_status – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_client_job_status(gearman_client_st *client, gearman_job_handle_t job_handle, bool *is_known, bool *is_running, uint32_t *numerator, uint32_t *denominator)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_job_status()</b> is used to find the status of a job via its <b>gearman_job_handle_t</b>. The arguments is_known, is_running, numerator, and denominator are all optional. Unless a Gearman worker has sent numerator/denominator via <b>gearman_job_send_status()</b>, those values will be zero.</p>
<p>If the arguments is_known and is_running are omitted then the function returns state data via <b>gearman_return_t</b>.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b> will be returned. <b>GEARMAN_SUCCESS</b> will be returned upon success of the status being updated. If the arguments is_known and is_running are omitted then <b>gearman_client_job_status()</b> will return <b>GEARMAN_JOB_EXISTS</b> if the <b>gearman_job_handle_t</b> is known on the server, and <b>GEARMAN_IN_PROGRESS</b> if it is running. Knowing whether the job is running or not has higher precedence. <b>gearman_continue()</b> can be used for loops where you want to exit from the loop once the job has been completed.</p>
<p><b>Warning:</b></p> <p>For loops you should always check <b>gearman_return_t</b> with <b>gearman_continue()</b> even if you specify the argument is_known or is_running. A non-blocking IO call can return something other then <b>GEARMAN_SUCCESS</b>, in some cases you will want to treat those values not as errors.</p><h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_st(3)</b> <b>gearman_job_handle_t(3)</b> <b>gearman_continue(3</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
