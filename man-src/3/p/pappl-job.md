---
title: "pappl-job(3)"
name: "pappl-job"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-job/"
description: "pappl-job – pappl job functions"
---

<p>pappl-job – pappl job functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
typedef struct _pappl_job_s pappl_job_t;
void
papplJobCancel(pappl_job_t *job);
bool
papplJobFilterImage(pappl_job_t *job, pappl_device_t *device, pappl_joptions_t *options, const unsigned char *pixels, unsigned width, unsigned height, unsigned depth, bool smoothing);
ipp_attribute_t *
papplJobGetAttribute(pappl_job_t *job, const char *name);
void *
papplJobGetData(pappl_job_t *job);
const char *
papplJobGetFilename(pappl_job_t *job);
const char *
papplJobGetFormat(pappl_job_t *job);
int
papplJobGetID(pappl_job_t *job);
int
papplJobGetImpressions(pappl_job_t *job);
int
papplJobGetImpressionsCompleted(pappl_job_t *job);
const char *
papplJobGetMessage(pappl_job_t *job);
const char *
papplJobGetName(pappl_job_t *job);
pappl_joptions_t *
papplJobGetOptions(pappl_job_t *job, pappl_joptions_t *options, unsigned num_pages, bool color);
pappl_printer_t *
papplJobGetPrinter(pappl_job_t *job);
pappl_jreason_t
papplJobGetReasons(pappl_job_t *job);
ipp_jstate_t
papplJobGetState(pappl_job_t *job);
time_t
papplJobGetTimeCompleted(pappl_job_t *job);
time_t
papplJobGetTimeCreated(pappl_job_t *job);
time_t
papplJobGetTimeProcessed(pappl_job_t *job);
const char *
papplJobGetUsername(pappl_job_t *job);
bool
papplJobIsCanceled(pappl_job_t *job);
int
papplJobOpenFile(pappl_job_t *job, char *fname, size_t fnamesize, const char *directory, const char *ext, const char *mode);
void
papplJobSetData(pappl_job_t *job, void *data);
void
papplJobSetImpressions(pappl_job_t *job, int impressions);
void
papplJobSetImpressionsCompleted(pappl_job_t *job, int add);
void
papplJobSetMessage(pappl_job_t *job, const char *message, ...);
void
papplJobSetReasons(pappl_job_t *job, pappl_jreason_t add, pappl_jreason_t remove);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> job functions provide access to the job object. Jobs and the life cycle of the <b>pappl_job_t</b> objects are managed automatically by the system object for the printer application.</p>
<p>The <b>papplJobGet</b> functions get the current values associated with a job while the <b>papplJobSet</b> functions set the current values associated with a job.</p>
<p>The <b>papplJobCancel</b> function cancels processing of a job, while the <b>papplJobIsCanceled</b> function returns whether a job is in the canceled state (<i>IPP_JSTATE_CANCELED</i>) or is in the process of being canceled (<i>IPP_JSTATE_PROCESSING</i> and <i>PAPPL_JREASON_PROCESSING_TO_STOP_POINT</i>).</p>
<p>The <b>papplJobOpenFile</b> function opens a file associated with the job. The file descriptor must be closed by the caller using the <b><a href="/docs/linux/man/2-close/">close</a></b>(2) system call.</p>
<p>The <b>papplJobFilterImage</b> function converts raw image data to raster data suitable for the printer.</p> <h2>ENUMERATIONS</h2> <h3>pappl_jreason_e</h3>
<p>IPP &quot;job-state-reasons&quot; bit values</p>
<dl> 
<dt>PAPPL_JREASON_ABORTED_BY_SYSTEM</dt> 
<dd>´aborted-by-system'</dd> 
<dt>PAPPL_JREASON_COMPRESSION_ERROR</dt> 
<dd>´compression-error'</dd> 
<dt>PAPPL_JREASON_DOCUMENT_FORMAT_ERROR</dt> 
<dd>´document-format-error'</dd> 
<dt>PAPPL_JREASON_DOCUMENT_PASSWORD_ERROR</dt> 
<dd>´document-password-error'</dd> 
<dt>PAPPL_JREASON_DOCUMENT_PERMISSION_ERROR</dt> 
<dd>´document-permission-error'</dd> 
<dt>PAPPL_JREASON_DOCUMENT_UNPRINTABLE_ERROR</dt> 
<dd>´document-unprintable-error'</dd> 
<dt>PAPPL_JREASON_ERRORS_DETECTED</dt> 
<dd>´errors-detected'</dd> 
<dt>PAPPL_JREASON_JOB_CANCELED_AFTER_TIMEOUT</dt> 
<dd>´job-canceled-after-timeout'</dd> 
<dt>PAPPL_JREASON_JOB_CANCELED_AT_DEVICE</dt> 
<dd>´job-canceled-at-device'</dd> 
<dt>PAPPL_JREASON_JOB_CANCELED_BY_USER</dt> 
<dd>´job-canceled-by-user'</dd> 
<dt>PAPPL_JREASON_JOB_COMPLETED_SUCCESSFULLY</dt> 
<dd>´job-completed-successfully'</dd> 
<dt>PAPPL_JREASON_JOB_COMPLETED_WITH_ERRORS</dt> 
<dd>´job-completed-with-errors'</dd> 
<dt>PAPPL_JREASON_JOB_COMPLETED_WITH_WARNINGS</dt> 
<dd>´job-completed-with-warnings'</dd> 
<dt>PAPPL_JREASON_JOB_DATA_INSUFFICIENT</dt> 
<dd>´job-data-insufficient'</dd> 
<dt>PAPPL_JREASON_JOB_FETCHABLE</dt> 
<dd>´job-fetchable'</dd> 
<dt>PAPPL_JREASON_JOB_HOLD_UNTIL_SPECIFIED</dt> 
<dd>´job-hold-until-specified'</dd> 
<dt>PAPPL_JREASON_JOB_INCOMING</dt> 
<dd>´job-incoming'</dd> 
<dt>PAPPL_JREASON_JOB_PRINTING</dt> 
<dd>´job-printing'</dd> 
<dt>PAPPL_JREASON_JOB_QUEUED</dt> 
<dd>´job-queued'</dd> 
<dt>PAPPL_JREASON_JOB_SPOOLING</dt> 
<dd>´job-spooling'</dd> 
<dt>PAPPL_JREASON_JOB_SUSPENDED_FOR_APPROVAL</dt> 
<dd>´job-suspended-for-approval'</dd> 
<dt>PAPPL_JREASON_NONE</dt> 
<dd>´none'</dd> 
<dt>PAPPL_JREASON_PRINTER_STOPPED</dt> 
<dd>´printer-stopped'</dd> 
<dt>PAPPL_JREASON_PRINTER_STOPPED_PARTLY</dt> 
<dd>´printer-stopped-partly'</dd> 
<dt>PAPPL_JREASON_PROCESSING_TO_STOP_POINT</dt> 
<dd>´processing-to-stop-point'</dd> 
<dt>PAPPL_JREASON_QUEUED_IN_DEVICE</dt> 
<dd>´queued-in-device'</dd> 
<dt>PAPPL_JREASON_WARNINGS_DETECTED</dt> 
<dd>´warnings-detected'</dd>
</dl> <h2>FUNCTIONS</h2> <h3>papplJobCancel</h3>
<p>Cancel a job.</p>

<pre>void papplJobCancel (
    pappl_job_t *job
);</pre>
<p>This function cancels the specified job. If the job is currently being printed, it will be stopped at a convenient time (usually the end of a page) so that the printer will be left in a known state.</p> <h3>papplJobCreatePrintOptions</h3>
<p>Create the printer options for a job.</p>

<pre>pappl_pr_options_t * papplJobCreatePrintOptions (
    pappl_job_t *job,
    unsigned num_pages,
    bool color
);</pre>
<p>This function allocates a printer options structure and computes the print options for a job based upon the Job Template attributes submitted in the print request and the default values set in the printer driver data.</p>
<p>The &quot;num_pages&quot; and &quot;color&quot; arguments specify the number of pages and whether the document contains non-grayscale colors - this information typically comes from parsing the job file.</p> <h3>papplJobCreateWithFile</h3>
<p>Create a job with a local file.</p>

<pre>pappl_job_t * papplJobCreateWithFile (
    pappl_printer_t *printer,
    const char *username,
    const char *format,
    const char *job_name,
    int num_options,
    cups_option_t *options,
    const char *filename
);</pre>
<p>This function creates a new print job with a local file. The &quot;num_options&quot; and &quot;options&quot; parameters specify additional print options, as needed. The file specified by &quot;filename&quot; is removed automatically if it resides in the spool directory.</p> <h3>papplJobDeletePrintOptions</h3>
<p>Delete a job options structure.</p>

<pre>void papplJobDeletePrintOptions (
    pappl_pr_options_t *options
);</pre>
<p>This function frees the memory used for a job options structure.</p> <h3>papplJobFilterImage</h3>
<p>Filter an image in memory.</p>

<pre>bool  papplJobFilterImage (
    pappl_job_t *job,
    pappl_device_t *device,
    pappl_pr_options_t *options,
    const unsigned char *pixels,
    int width,
    int height,
    int depth,
    int ppi,
    bool smoothing
);</pre>
<p>This function will print a grayscale or sRGB image using the printer's raster driver interface, scaling and positioning the image as necessary based on the job options, and printing as many copies as requested.</p>
<p>The image data is an array of grayscale (&quot;depth&quot; = <b>1</b>) or sRGB (&quot;depth&quot; = <b>3</b>) pixels starting at the top-left corner of the image.</p>
<p>The image resolution (&quot;ppi&quot;) is expressed in pixels per inch and is used for some &quot;print-scaling&quot; modes. Pass <b>0</b> if the image has no explicit resolution information.</p> <h3>papplJobGetAttribute</h3>
<p>Get an attribute from a job.</p>

<pre>ipp_attribute_t * papplJobGetAttribute (
    pappl_job_t *job,
    const char *name
);</pre>
<p>This function gets the named IPP attribute from a job. The returned attribute can be examined using the <b>ippGetXxx</b> functions.</p> <h3>papplJobGetCopies</h3>
<p>Get the number of copies in the job.</p>

<pre>int  papplJobGetCopies (
    pappl_job_t *job
);</pre>
<p>This function returns the number of copies to produce of the job's document data.</p> <h3>papplJobGetCopiesCompleted</h3>
<p>Get the number of completed copies.</p>

<pre>int  papplJobGetCopiesCompleted (
    pappl_job_t *job
);</pre>
<p>This function returns the number of copies that have been completed.</p> <h3>papplJobGetData</h3>
<p>Get per-job driver data.</p>

<pre>void * papplJobGetData (
    pappl_job_t *job
);</pre>
<p>This function returns the driver data associated with the job. It is normally only called from drivers to maintain state for the processing of the job, for example to store bitmap compression information.</p> <h3>papplJobGetFilename</h3>
<p>Get the job's filename.</p>

<pre>const char * papplJobGetFilename (
    pappl_job_t *job
);</pre>
<p>This function returns the filename for the job's document data.</p> <h3>papplJobGetFormat</h3>
<p>Get the MIME media type for the job's file.</p>

<pre>const char * papplJobGetFormat (
    pappl_job_t *job
);</pre>
<p>This function returns the MIME media type for the job's document data.</p> <h3>papplJobGetID</h3>
<p>Get the job ID value.</p>

<pre>int  papplJobGetID (
    pappl_job_t *job
);</pre>
<p>This function returns the job's unique integer identifier.</p> <h3>papplJobGetImpressions</h3>
<p>Get the number of impressions (sides) in the job.</p>

<pre>int  papplJobGetImpressions (
    pappl_job_t *job
);</pre>
<p>This function returns the number of impressions in the job's document data. An impression is one side of an output page.</p> <h3>papplJobGetImpressionsCompleted</h3>
<p>Get the number of completed impressions <br/> (sides) in the job.</p>

<pre>int  papplJobGetImpressionsCompleted (
    pappl_job_t *job
);</pre>
<p>This function returns the number of impressions that have been printed. An impression is one side of an output page.</p> <h3>papplJobGetMessage</h3>
<p>Get the current job message string, if any.</p>

<pre>const char * papplJobGetMessage (
    pappl_job_t *job
);</pre>
<p>This function returns the current job message string, if any.</p> <h3>papplJobGetName</h3>
<p>Get the job name/title.</p>

<pre>const char * papplJobGetName (
    pappl_job_t *job
);</pre>
<p>This function returns the name or title of the job.</p> <h3>papplJobGetPrinter</h3>
<p>Get the printer for the job.</p>

<pre>pappl_printer_t * papplJobGetPrinter (
    pappl_job_t *job
);</pre>
<p>This function returns the printer containing the job.</p> <h3>papplJobGetReasons</h3>
<p>Get the current job state reasons.</p>

<pre>pappl_jreason_t  papplJobGetReasons (
    pappl_job_t *job
);</pre>
<p>This function returns the current job state reasons bitfield.</p> <h3>papplJobGetState</h3>
<p>Get the current job state.</p>

<pre>ipp_jstate_t  papplJobGetState (
    pappl_job_t *job
);</pre>
<p>This function returns the current job processing state, which is represented as an enumeration:</p>
<ul> <li><b>IPP_JSTATE_ABORTED</b>: Job has been aborted by the system due to an error.</li> <li><b>IPP_JSTATE_CANCELED</b>: Job has been canceled by a user.</li> <li><b>IPP_JSTATE_COMPLETED</b>: Job has finished printing.</li> <li><b>IPP_JSTATE_HELD</b>: Job is being held for some reason, typically because <br/> the document data is being received.</li> <li><b>IPP_JSTATE_PENDING</b>: Job is queued and waiting to be printed.</li> <li><b>IPP_JSTATE_PROCESSING</b>: Job is being printed.</li> <li><b>IPP_JSTATE_STOPPED</b>: Job is paused, typically when the printer is not <br/> ready.&lt;/li&gt; &lt;/ul&gt;</li>
</ul> <h3>papplJobGetTimeCompleted</h3>
<p>Get the job completion time, if any.</p>

<pre>time_t  papplJobGetTimeCompleted (
    pappl_job_t *job
);</pre>
<p>This function returns the date and time when the job reached the completed, canceled, or aborted states. <b>0</b> is returned if the job is not yet in one of those states.</p> <h3>papplJobGetTimeCreated</h3>
<p>Get the job creation time.</p>

<pre>time_t  papplJobGetTimeCreated (
    pappl_job_t *job
);</pre>
<p>This function returns the date and time when the job was created.</p> <h3>papplJobGetTimeProcessed</h3>
<p>Get the job processing time.</p>

<pre>time_t  papplJobGetTimeProcessed (
    pappl_job_t *job
);</pre>
<p>This function returns the date and time when the job started processing (printing).</p> <h3>papplJobGetUsername</h3>
<p>Get the name of the user that submitted the job.</p>

<pre>const char * papplJobGetUsername (
    pappl_job_t *job
);</pre>
<p>This function returns the name of the user that submitted the job.</p> <h3>papplJobHold</h3>
<p>Hold a job for printing.</p>

<pre>bool  papplJobHold (
    pappl_job_t *job,
    const char *username,
    const char *until,
    time_t until_time
);</pre>
<p>This function holds a pending job for printing at a later time.</p> <h3>papplJobIsCanceled</h3>
<p>Return whether the job is canceled.</p>

<pre>bool  papplJobIsCanceled (
    pappl_job_t *job
);</pre>
<p>This function returns <b>true</b> if the job has been canceled or aborted.</p> <h3>papplJobOpenFile</h3>
<p>Create or open a file for the document in a job.</p>

<pre>int  papplJobOpenFile (
    pappl_job_t *job,
    char *fname,
    size_t fnamesize,
    const char *directory,
    const char *ext,
    const char *mode
);</pre>
<p>This function creates or opens a file for a job. The &quot;fname&quot; and &quot;fnamesize&quot; arguments specify the location and size of a buffer to store the job filename, which incorporates the &quot;directory&quot;, printer ID, job ID, job name (title), and &quot;ext&quot; values. The job name is &quot;sanitized&quot; to only contain alphanumeric characters.</p>
<p>The &quot;mode&quot; argument is &quot;r&quot; to read an existing job file or &quot;w&quot; to write a new job file. New files are created with restricted permissions for security purposes.</p> <h3>papplJobRelease</h3>
<p>Release a job for printing.</p>

<pre>bool  papplJobRelease (
    pappl_job_t *job,
    const char *username
);</pre>
<p>This function releases a held job for printing.</p> <h3>papplJobResume</h3>
<p>Resume processing of a job.</p>

<pre>void papplJobResume (
    pappl_job_t *job,
    pappl_jreason_t remove
);</pre> <h3>papplJobRetain</h3>
<p>Retain a completed job until the specified time.</p>

<pre>bool  papplJobRetain (
    pappl_job_t *job,
    const char *username,
    const char *until,
    int until_interval,
    time_t until_time
);</pre> <h3>papplJobSetCopiesCompleted</h3>
<p>Add completed copies to the job.</p>

<pre>void papplJobSetCopiesCompleted (
    pappl_job_t *job,
    int add
);</pre>
<p>This function updates the number of completed impressions in a job. An impression is one side of an output page.</p> <h3>papplJobSetData</h3>
<p>Set the per-job driver data pointer.</p>

<pre>void papplJobSetData (
    pappl_job_t *job,
    void *data
);</pre>
<p>This function sets the driver data for the specified job. It is normally only called from drivers to maintain state for the processing of the job, for example to store bitmap compression information.</p> <h3>papplJobSetImpressions</h3>
<p>Set the number of impressions (sides) in a job.</p>

<pre>void papplJobSetImpressions (
    pappl_job_t *job,
    int impressions
);</pre>
<p>This function sets the number of impressions in a job. An impression is one side of an output page.</p> <h3>papplJobSetImpressionsCompleted</h3>
<p>Add completed impressions (sides) to <br/> the job.</p>

<pre>void papplJobSetImpressionsCompleted (
    pappl_job_t *job,
    int add
);</pre>
<p>This function updates the number of completed impressions in a job. An impression is one side of an output page.</p> <h3>papplJobSetMessage</h3>
<p>Set the job message string.</p>

<pre>void papplJobSetMessage (
    pappl_job_t *job,
    const char *message,
    ...
);</pre>
<p>This function sets the job message string using a <b>printf</b>-style format string.</p>
<dl> 
<dt>5</dt> 
<dd>Note: The maximum length of the job message string is 1023 bytes.</dd>
</dl> <h3>papplJobSetReasons</h3>
<p>Set the job state reasons bit values.</p>

<pre>void papplJobSetReasons (
    pappl_job_t *job,
    pappl_jreason_t add,
    pappl_jreason_t remove
);</pre>
<p>This function updates the job state reasons bitfield. The &quot;remove&quot; bits are cleared first, then the &quot;add&quot; bits are set.</p> <h3>papplJobSuspend</h3>
<p>Temporarily stop processing of a job.</p>

<pre>void papplJobSuspend (
    pappl_job_t *job,
    pappl_jreason_t add
);</pre> <h3>papplPrinterFindJob</h3>
<p>Find a job.</p>

<pre>pappl_job_t * papplPrinterFindJob (
    pappl_printer_t *printer,
    int job_id
);</pre>
<p>This function finds a job submitted to a printer using its integer ID value.</p> <h3>papplSystemCleanJobs</h3>
<p>Clean out old (completed) jobs.</p>

<pre>void papplSystemCleanJobs (
    pappl_system_t *system
);</pre>
<p>This function deletes all old (completed) jobs above the limit set by the <i>papplPrinterSetMaxCompletedJobs</i> function. The level may temporarily exceed this limit if the jobs were completed within the last 60 seconds.</p>
<dl> 
<dt>5</dt> 
<dd>Note: This function is normally called automatically from the</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i> function.</dd>
</dl> <h2>TYPES</h2> <h3>pappl_jreason_t</h3>
<p>Bitfield for IPP &quot;job-state-reasons&quot; values</p>

<pre>typedef unsigned int pappl_jreason_t;</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
