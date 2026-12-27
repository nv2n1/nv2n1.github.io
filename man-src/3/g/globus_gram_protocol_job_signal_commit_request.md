---
title: "globus_gram_protocol_job_signal_commit_request(3)"
name: "globus_gram_protocol_job_signal_commit_request"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_protocol_job_signal_commit_request/"
description: "globus_gram_protocol_job_signal – GRAM Signals"
---

<p>globus_gram_protocol_job_signal – GRAM Signals</p>
<p> <br/> - GRAM Signals.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_gram_protocol_job_signal_t { GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_CANCEL =1, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_SUSPEND =2, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_RESUME =3, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_PRIORITY =4, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_REQUEST =5, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_EXTEND =6, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STDIO_UPDATE =7, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STDIO_SIZE =8, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STOP_MANAGER =9, GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_END =10 }</p><h2>Detailed Description</h2>
<p>GRAM Signals.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_gram_protocol_job_signal_t</b></h3>
<p>GRAM Signals</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_CANCEL </i></b></dt> 
<dd>Cancel a job</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_SUSPEND </i></b></dt> 
<dd>Suspend a job</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_RESUME </i></b></dt> 
<dd>Resume a previously suspended job</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_PRIORITY </i></b></dt> 
<dd>Change the priority of a job</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_REQUEST </i></b></dt> 
<dd>Signal the job manager to commence with a job submission if the job request was accompanied by the (two_state=yes) RSL attribute.</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_EXTEND </i></b></dt> 
<dd>Signal the job manager to wait an additional number of seconds (specified by an integer value string as the signal's argument) before timing out a two-phase job commit.</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STDIO_UPDATE </i></b></dt> 
<dd>Signal the job manager to change the way it is currently handling standard output and/or standard error. The argument for this signal is an RSL containing new <i>stdout</i>, <i>stderr</i>, <i>stdout_position</i>, <i>stderr_position</i>, or <i>remote_io_url</i> relations.</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STDIO_SIZE </i></b></dt> 
<dd>Signal the job manager to verify that streamed I/O has been completely received. The argument to this signal contains the number of bytes of stdout and stderr received, separated by a space. The reply to this signal will be a SUCCESS message if these matched the amount sent by the job manager. Otherwise, an error reply indicating GLOBUS_GRAM_PROTOCOL_ERROR_STDIO_SIZE is returned. If standard output and standard error are merged, only one number should be sent as an argument to this signal. An argument of -1 for either stream size indicates that the client is not interested in the size of that stream.</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_STOP_MANAGER </i></b></dt> 
<dd>Signal the job manager to stop managing the current job and terminate. The job continues to run as normal. The job manager will send a state change callback with the job status being FAILED and the error GLOBUS_GRAM_PROTOCOL_ERROR_JM_STOPPED.</dd> 
<dt><b><i>GLOBUS_GRAM_PROTOCOL_JOB_SIGNAL_COMMIT_END </i></b></dt> 
<dd>Signal the job manager to clean up after the completion of the job if the job RSL contained the (two-phase = yes) relation.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_protocol from the source code.</p>
