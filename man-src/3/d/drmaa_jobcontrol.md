---

title: "drmaa_jobcontrol(3)"
name: "drmaa_jobcontrol"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drmaa_jobcontrol/"
description: "drmaa_job_ps, drmaa_control – Monitor and control jobs"
---

<p>drmaa_job_ps, drmaa_control – Monitor and control jobs</p> <h2>SYNOPSIS</h2>
<pre><code>#include "drmaa.h"
int drmaa_job_ps(
const char *job_id,
int *remote_ps,
char *error_diagnosis,
size_t error_diag_len

);
int drmaa_control(
const char *jobid,
int action,
char *error_diagnosis,
size_t error_diag_len

);</code></pre><h2>DESCRIPTION</h2>
<p>The drmaa_job_ps() function returns the status of the Grid Engine job <i>job_id</i> into the integer pointed to by <i>remote_ps</i>. Possible return values are listed below. See <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5) for the correspondence between them and the Grid Engine status.</p>
 <table> <tr> <td>DRMAA_PS_UNDETERMINED </td> <td> job status cannot be determined</td> </tr> <tr> <td>DRMAA_PS_QUEUED_ACTIVE </td> <td> job is queued and active</td> </tr> <tr> <td>DRMAA_PS_SYSTEM_ON_HOLD </td> <td> job is queued and in system hold</td> </tr> <tr> <td>DRMAA_PS_USER_ON_HOLD </td> <td> job is queued and in user hold</td> </tr> <tr> <td>DRMAA_PS_USER_SYSTEM_ON_HOLD </td> <td> job is queued and in user and system hold</td> </tr> <tr> <td>DRMAA_PS_RUNNING </td> <td> job is running</td> </tr> <tr> <td>DRMAA_PS_SYSTEM_SUSPENDED </td> <td> job is system suspended</td> </tr> <tr> <td>DRMAA_PS_USER_SUSPENDED </td> <td> job is user suspended</td> </tr> <tr> <td>DRMAA_PS_DONE </td> <td> job finished normally</td> </tr> <tr> <td>DRMAA_PS_FAILED </td> <td> job finished, but failed</td> </tr>
</table> <p>Jobs' user hold and user suspend states can be controlled via <i>drmaa_control</i>(3). For affecting system hold and system suspend states the appropriate Grid Engine interfaces must be used.</p> <h3>drmaa_control()</h3>
<p>The drmaa_control() function applies control operations on Grid Engine jobs. <i>jobid</i> may contain either an Grid Engine jobid or `DRMAA_JOB_IDS_SESSION_ALL' to refer to all jobs submitted during the DRMAA session opened using <i>drmaa_init</i>(3). Legal values for <i>action</i> and their meanings are:</p>
 <table> <tr> <td>DRMAA_CONTROL_SUSPEND </td> <td> suspend the job</td> </tr> <tr> <td>DRMAA_CONTROL_RESUME </td> <td> resume the job</td> </tr> <tr> <td>DRMAA_CONTROL_HOLD </td> <td> put the job on-hold</td> </tr> <tr> <td>DRMAA_CONTROL_RELEASE </td> <td> release the hold on the job</td> </tr> <tr> <td>DRMAA_CONTROL_TERMINATE </td> <td> kill the job</td> </tr>
</table> <p>The DRMAA suspend/resume operations are equivalent to the use of <b>-sj </b><i>jobid</i> and <b>-usj </b><i>jobid</i> options with Grid Engine <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1). The DRMAA hold/release operations are equivalent to the use of Grid Engine <i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1) and <i><a href="/docs/linux/man/1-qrls/">qrls</a></i>(1). The DRMAA terminate operation is equivalent to the use of Grid Engine <i><a href="/docs/linux/man/1-qdel/">qdel</a></i>(1). Only user hold and user suspend can be controlled via <i>drmaa_control</i>(3). For affecting system hold and system suspend states the appropriate Grid Engine interfaces must be used.</p> <h2>ENVIRONMENTAL VARIABLES</h2>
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
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, drmaa_job_ps(), and drmaa_control() return DRMAA_ERRNO_SUCCESS. Other values indicate an error. Up to <i>error_diag_len</i> characters of error related diagnosis information is then provided in the buffer, <i>error_diagnosis</i>.</p> <h2>ERRORS</h2>
<p>The drmaa_job_ps() and drmaa_control() functions may fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_INTERNAL_ERROR</b></dt> 
<dd>Unexpected or internal DRMAA error, like system call failure, etc.</dd> 
<dt><b>DRMAA_ERRNO_DRM_COMMUNICATION_FAILURE</b></dt> 
<dd>Could not contact DRM system for this request.</dd> 
<dt><b>DRMAA_ERRNO_AUTH_FAILURE</b></dt> 
<dd>The specified request was not processed successfully due to authorization failure.</dd> 
<dt><b>DRMAA_ERRNO_INVALID_ARGUMENT</b></dt> 
<dd>The input value for an argument is invalid.</dd> 
<dt><b>DRMAA_ERRNO_NO_ACTIVE_SESSION</b></dt> 
<dd>Failed because there is no active session.</dd> 
<dt><b>DRMAA_ERRNO_NO_MEMORY</b></dt> 
<dd>Failed allocating memory.</dd> 
<dt><b>DRMAA_ERRNO_INVALID_JOB</b></dt> 
<dd>The specified job does not exist.</dd>
</dl>
<p>The drmaa_control() function may fail with:</p>
<dl> 
<dt><b>DRMAA_ERRNO_RESUME_INCONSISTENT_STATE</b></dt> 
<dd>The job is not suspended. The resume request will not be processed.</dd> 
<dt><b>DRMAA_ERRNO_SUSPEND_INCONSISTENT_STATE</b></dt> 
<dd>The job is not running and thus cannot be suspended.</dd> 
<dt><b>DRMAA_ERRNO_HOLD_INCONSISTENT_STATE</b></dt> 
<dd>The job cannot be moved to a hold state.</dd> 
<dt><b>DRMAA_ERRNO_RELEASE_INCONSISTENT_STATE</b></dt> 
<dd>The job is not in a hold state.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-drmaa_submit/">drmaa_submit</a></i>(3), <i><a href="/docs/linux/man/3-drmaa_wait/">drmaa_wait</a></i>(3), <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5).</p>
