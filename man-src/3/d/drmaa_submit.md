---

title: "drmaa_submit(3)"
name: "drmaa_submit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drmaa_submit/"
description: "drmaa_run_job, drmaa_run_bulk_jobs, drmaa_get_next_job_id, drmaa_get_num_job_ids, drmaa_release_job_ids – Job submission"
---

<p>drmaa_run_job, drmaa_run_bulk_jobs, drmaa_get_next_job_id, drmaa_get_num_job_ids, drmaa_release_job_ids – Job submission</p> <h2>SYNOPSIS</h2>
<pre><code>#include "drmaa.h"
int drmaa_run_job(
char *job_id,
size_t job_id_len,
drmaa_job_template_t *jt,
char *error_diagnosis,
size_t error_diag_len

);
int drmaa_run_bulk_jobs(
drmaa_job_ids_t **jobids,
drmaa_job_template_t *jt,
int start,
int end,
int incr,
char *error_diagnosis,
size_t error_diag_len

);
int drmaa_get_next_job_id(
drmaa_job_ids_t *values,
char *value,
int value_len

);
int drmaa_get_num_job_ids(
drmaa_job_ids_t *values,
int *size

);
void drmaa_release_job_ids(
drmaa_job_ids_t *values

);</code></pre><h2>DESCRIPTION</h2>
<p>drmaa_run_job() submits an Grid Engine job with attributes defined in the DRMAA job template <i>jt</i>. On success up to <i>job_id_len</i> bytes of the job identifier are returned into the buffer, <i>job_id</i>. Note the effect of the <b>SGE_DRMAA_ALLOW_JOB_ERROR_STATE</b> environment variable, as below.</p> <h3>drmaa_run_bulk_jobs()</h3>
<p>The drmaa_run_bulk_jobs() submits a Grid Engine array job very much as if the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) option `-t <i>start</i>-<i>end</i>:<i>incr</i>' had been used along with the additional attributes defined in the DRMAA job template, <i>jt</i>. The same constraints regarding value ranges are also in effect for the parameters <i>start</i>, <i>end</i>, and <i>incr</i> as for <i>qsub</i>(5) -t. On success a DRMAA job id string vector containing job identifiers for each array job task is returned into <i>jobids</i>. The job identifiers in the job id string vector can be extracted using <i>drmaa_get_next_job_id</i>(3). The number of identifiers in the job id string vector can be determined using <i>drmaa_get_num_job_ids</i>(3). Note that this function is only available in the 1.0 implementation. The caller is responsible for releasing the job id string vector returned into <i>jobids</i> using <i>drmaa_release_job_ids</i>(3).</p> <h3>drmaa_get_next_job_id()</h3>
<p>Each time drmaa_get_next_job_id() is called it returns into the buffer, <i>value</i>, up to <i>value_len</i> bytes of the next entry stored in the DRMAA job id string vector, <i>values</i>. Once the job ids list has been exhausted, DRMAA_ERRNO_NO_MORE_ELEMENTS is returned.</p> <h3>drmaa_get_num_job_ids()</h3>
<p>The drmaa_get_num_job_ids() returns into <i>size</i> the number of entries in the DRMAA job ids string vector. This function is only available in the 1.0 implementation.</p> <h3>drmaa_release_job_ids()</h3>
<p>The drmaa_release_attr_job_id() function releases all resources associated with the DRMAA job id string vector, <i>values</i>. This operation has no effect on the actual Grid Engine array job tasks.</p> <h2>ENVIRONMENTAL VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell to be used. To address a Grid Engine cell Grid Engine uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry instead to define that port.</dd> 
<dt><b>SGE_DRMAA_ALLOW_JOB_ERROR_STATE</b></dt> 
<dd>If set, in case of job errors the job will enter the error state. By default DRMAA jobs are not allowed to enter the job error state since an error state does not exist in DRMAA, so jobs with, say, a wrong input path specification, must fail when doing drmaa_wait().</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, drmaa_run_job(), drmaa_run_bulk_jobs(), and drmaa_get_next_job_id() return DRMAA_ERRNO_SUCCESS. Other values indicate an error. Up to <i>error_diag_len</i> characters of error related diagnosis information is then provided in the buffer <i>error_diagnosis</i>.</p> <h2>ERRORS</h2>
<p>The drmaa_run_job(), drmaa_run_bulk_jobs(), and drmaa_get_next_job_id() functions can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_INTERNAL_ERROR</b></dt> 
<dd>Unexpected or internal DRMAA error, like system call failure, etc.</dd> 
<dt><b>DRMAA_ERRNO_DRM_COMMUNICATION_FAILURE</b></dt> 
<dd>Could not contact DRM system for this request.</dd> 
<dt><b>DRMAA_ERRNO_AUTH_FAILURE</b></dt> 
<dd>The specified request is not processed successfully due to authorization failure.</dd> 
<dt><b>DRMAA_ERRNO_INVALID_ARGUMENT</b></dt> 
<dd>The input value for an argument is invalid.</dd> 
<dt><b>DRMAA_ERRNO_NO_ACTIVE_SESSION</b></dt> 
<dd>Failed because there is no active session.</dd> 
<dt><b>DRMAA_ERRNO_NO_MEMORY</b></dt> 
<dd>Failed allocating memory.</dd>
</dl>
<p>The drmaa_run_job() and drmaa_run_bulk_jobs() functions can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_TRY_LATER</b></dt> 
<dd>The DRM system indicated that it is too busy to accept the job. A retry may succeed, however.</dd> 
<dt><b>DRMAA_ERRNO_DENIED_BY_DRM</b></dt> 
<dd>The DRM system rejected the job. The job will never be accepted due to DRM configuration or job template settings.</dd>
</dl>
<p>The drmaa_get_next_job_id() function can fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_INVALID_ATTRIBUTE_VALUE</b></dt> 
<dd>When there are no more entries in the vector.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-drmaa_attributes/">drmaa_attributes</a></i>(3), <i><a href="/docs/linux/man/3-drmaa_jobtemplate/">drmaa_jobtemplate</a></i>(3).</p>
