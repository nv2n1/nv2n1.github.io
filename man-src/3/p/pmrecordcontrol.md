---
title: "pmRecordControl(3)"
name: "pmrecordcontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmrecordcontrol/"
description: "pmRecordSetup, pmRecordAddHost, pmRecordControl – record mode support for PMAPI clients"
---

<p><b>pmRecordSetup</b>, <b>pmRecordAddHost</b>, <b>pmRecordControl</b> - record mode support for PMAPI clients</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmafm.h&gt;</b></p>
<p>FILE *pmRecordSetup(const char *<i>folio</i>, <br/> const char *<i>creator</i>, int <i>replay</i>); <br/> <br/> int pmRecordAddHost(const char *<i>host</i>, <br/> int <i>isdefault</i>, pmRecordHost **<i>rhp</i>); <br/> <br/> int pmRecordControl(pmRecordHost *<i>rhp</i>, <br/> int <i>request</i>, const char *<i>options</i>); <br/>
</p>
<p>cc ... -lpcp_gui</p> <h2>DESCRIPTION</h2>
<p>These routines may be used to create a Performance Co-Pilot (PCP) archive ``on the fly'' to support ``record mode'' services for PMAPI client applications.</p>
<p>Each record mode ``session'' involves one or more PCP archives each created using a dedicated <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) process, with an overall Archive Folio format as understood by <b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1), to name and collect all of the archives associated with a single recording session.</p>
<p>The <i>pmRecordHost</i> structure is used to maintain state information between the creator of the recording session and the associated <b>pmlogger</b> process(es). The structure is defined as:</p>

<pre>typedef struct {
    FILE   *f_config;    /* caller writes pmlogger configuration here */
    int    fd_ipc;       /* IPC channel to pmlogger */
    char   *logfile;     /* full pathname for pmlogger error logfile */
    pid_t  pid;          /* process id for pmlogger */
    int    status;       /* exit status, -1 if unknown */
} pmRecordHost;
</pre>
<p>The routines are used in combination to create a recording session as follows.</p>
<dl> 
<dt>1.</dt> 
<dd>Call <b>pmRecordSetup</b> to establish a new recording session. A new Archive Folio will be created using the name <i>folio</i>; if the file or directory <i>folio</i> already exists, or the file <i>folio</i> cannot be created, this is an error. The application that is creating the session is identified by <i>creator</i> (most often this would be the same as the global PMAPI application name, as returned by <b>pmGetProgname</b>(3)). If the application knows how to create its own configuration file to replay the recorded session, then <i>replay</i> should be non-zero.</dd>
</dl> <p><b>pmRecordSetup</b> returns a <i>stdio</i> stream onto which the application should write the text of the required replay configuration file, if any.</p> <dl> 
<dt>2.</dt> 
<dd>For each <i>host</i> that is to be included in the recording session, call <b>pmRecordAddHost</b>. A new <i>pmRecordHost</i> structure is returned via <i>rhp</i>. It is assumed that <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) is running on <i>host</i> as this is how <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) will retrieve the required performance metrics.</dd>
</dl> <p>If this <i>host</i> is the default host for this recording session, then <i>isdefault</i> should be non-zero. This will ensure that the corresponding archive appears first in the PCP archive folio, and hence the tools used to replay the archive folio will make the correct determination of the archive associated with the default host. At most one <i>host</i> per recording session may be nominated as the default host.</p>
<p>The calling application should write the desired <b>pmlogger</b> configuration onto the <i>stdio</i> stream returned via the <i>f_config</i> field in the <i>pmRecordHost</i> structure.</p> <dl> 
<dt>3.</dt> 
<dd>Optionally add arguments to the command line that will be used to launch <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) by calling <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_SETARG</b>. The argument is passed via <i>options</i> and one call to <b>pmRecordControl</b> is required for each distinct argument.</dd>
</dl> <p>An argument may be added for a particular <b>pmlogger</b> instance identified by <i>rhp</i>, or if the <i>rhp</i> argument is NULL the argument is added for all <b>pmlogger</b> instances that will be launched in the current recording session.</p>
<p>Independent of any calls to <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_SETARG</b>, each <b>pmlogger</b> instance will automatically be launched with the following arguments: <b>-c</b>, <b>-h</b>, <b>-l</b>, <b>-x</b> and the basename for the PCP archive.</p> <dl> 
<dt>4.</dt> 
<dd>To commence the recording session, call <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_ON</b>, and <i>rhp</i> must be NULL. This will launch one <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) process for each host in the recording session, and initialize the <i>fd_ipc</i>, <i>logfile</i>, <i>pid</i> and <i>status</i> fields in the associated <i>pmRecordHost</i> structure(s).</dd> 
<dt>5.</dt> 
<dd>To terminate a <b>pmlogger</b> instance identified by <i>rhp</i>, call <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_OFF</b>. If the <i>rhp</i> argument to <b>pmRecordControl</b> is NULL, the termination request is broadcast to all <b>pmlogger</b> processes in the current recording session.</dd>
</dl> <p>An informative dialog is generated directly by each <b>pmlogger</b> process and hence note the comments on the disposition of output from <b>pmlogger</b> below.</p>
<p>Alternatively, <b>pmlogger</b> can be started with options to limit the duration of logging, e.g. the <b>-T</b> or <b>-s</b> arguments, in which case there is no need to call <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_OFF</b> and no dialog is generated.</p> <dl> 
<dt>6.</dt> 
<dd>To display the current status of the <b>pmlogger</b> instance identified by <i>rhp</i>, call <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_STATUS</b>. If the <i>rhp</i> argument to <b>pmRecordControl</b> is NULL, the status request is broadcast to all <b>pmlogger</b> processes in the current recording session.</dd>
</dl> <p>The display is generated directly by each <b>pmlogger</b> process and hence note the comments on the disposition of output from <b>pmlogger</b> below.</p> <dl> 
<dt>7.</dt> 
<dd>To detach a <b>pmlogger</b> instance identified by <i>rhp</i> and allow it to continue independent of the application that launched the recording session, call <b>pmRecordControl</b> with a <i>request</i> of <b>PM_REC_DETACH</b>. If the <i>rhp</i> argument to <b>pmRecordControl</b> is NULL, the detach request is broadcast to all <b>pmlogger</b> processes in the current recording session.</dd>
</dl> <p>An informative dialog is generated directly by each <b>pmlogger</b> process and hence note the comments on the disposition of output from <b>pmlogger</b> below.</p> <p>The calling application should not close any of the returned <i>stdio</i> streams; this will be done by <b>pmRecordControl</b> when recording is commenced.</p>
<p>Once <b>pmlogger</b> has been started for a recording session, then <b>pmlogger</b> will assume responsibility for any dialog with the user in the event that the application that launched the recording session should exit, particularly without terminating the recording session.</p>
<p>By default, information and dialogs from <b>pmlogger</b> will be displayed using <b><a href="/docs/linux/man/1-pmquery/">pmquery</a></b>(1) on the assumption that most applications wishing to launch a recording session are GUI-based. In the event that <b>pmquery</b> fails to display the information (for example, because the <b>DISPLAY</b> environment variable is not set), <b>pmlogger</b> will write on its own <i>stderr</i> stream (<b>not</b> the <i>stderr</i> stream of the launching process); the output will be assigned to the <i>XXXXXX.host.<b>log</b></i> file described in the FILES section below. For convenience, the full pathname to this file is provided via the <i>logfile</i> field in the <i>pmRecordHost</i> structure.</p>
<p>If the <i>options</i> argument to <b>pmRecordControl</b> is not NULL, this string may be used to pass additional arguments to <b><a href="/docs/linux/man/1-pmquery/">pmquery</a></b>(1) in those cases where a dialog is to be displayed. One use of this capability would be to provide a <b>-geometry</b> string to control the placement of the dialog.</p>
<p>Premature termination of a launched <b>pmlogger</b> process may be determined using the <i>pmRecordHost</i> structure, by calling <b><a href="/docs/linux/man/2-select/">select</a></b>(2) on the <i>fd_ipc</i> field or polling the <i>status</i> field that will contain the termination status from <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) if known, else -1.</p> <h2>DIAGNOSTICS</h2>
<p><b>pmRecordSetup</b> may return <b>NULL</b> in the event of an error. Check <i>errno</i> for the real cause, but the value <b>EINVAL</b> typically means that the order of calls to these routines is not correct (there is obvious state associated with the current recording session that is maintained across calls to these routines). For example the following calls would produce this <b>EINVAL</b> error; calling <b>pmRecordControl</b> before calling <b>pmRecordAddHost</b> at least once, or calling <b>pmRecordAddHost</b> before calling <b>pmRecordSetup</b>.</p>
<p><b>pmRecordControl</b> and <b>pmRecordAddHost</b> both return 0 on success, else a value less than 0 suitable for decoding with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) on failure. The value <b>-EINVAL</b> has the same interpretation as <i>errno</i> being set to <b>EINVAL</b> as described above.</p>
<p><b>pmRecordControl</b> will return <b>PM_ERR_IPC</b> if the associated <b>pmlogger</b> process has already exited.</p> <h2>FILES</h2>
<p>These routines create a number of files in the <b>same directory</b> as the <i>folio</i> file named in the call to <b>pmRecordSetup</b>. In all cases, the ``XXXXXX'' component is the result of calling <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3).</p>
<dl> 
<dt><i>XXXXXX</i></dt> 
<dd>If <i>replay</i> is non-zero, this is the creator's replay configuration file, else an empty control file, used to guarantee uniqueness.</dd> 
<dt><i>folio</i></dt> 
<dd>The PCP Archive Folio, suitable for use with <b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1).</dd> 
<dt><i>XXXXXX.host.<b>config</b></i></dt> 
<dd>The <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration for each <i>host</i> - if the same <i>host</i> is used in different calls to <b>pmRecordAddHost</b> within the same recording session then one of the letters ``a'' through ``z'' will be appended to the ``XXXXXX'' part of all associated file names to ensure uniqueness.</dd> 
<dt><i>XXXXXX.host.<b>log</b></i></dt> 
<dd><i>stdout</i> and <i>stderr</i> for the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance for each <i>host</i>.</dd> 
<dt><i>XXXXXX.host.{<b>0</b>,<b>meta</b>,<b>index</b>}</i></dt> 
<dd>The files comprising a single PCP archive for each <i>host</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmquery/">pmquery</a></b>(1) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
