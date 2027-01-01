---
title: "log4c_rollingfile_udata_set_files_prefix(3)"
name: "log4c_rollingfile_udata_set_files_prefix"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_rollingfile_udata_set_files_prefix/"
description: "appender_type_rollingfile.h – Log4c rolling file appender interface."
---

<p>appender_type_rollingfile.h – Log4c rolling file appender interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/appender.h&gt;
#include &lt;log4c/rollingpolicy.h&gt;</code></pre><h3>Functions</h3><pre><code>rollingfile_udata_t * rollingfile_make_udata (void)
int rollingfile_udata_set_logdir (rollingfile_udata_t *rfudatap, const char *logdir)
int rollingfile_udata_set_files_prefix (rollingfile_udata_t *rfudatap, const char *prefix)
int rollingfile_udata_set_policy (rollingfile_udata_t *rfudatap, log4c_rollingpolicy_t *policyp)
const char * rollingfile_udata_get_logdir (rollingfile_udata_t *rfudatap)
const char * rollingfile_udata_get_files_prefix (rollingfile_udata_t *rfudatap)
long rollingfile_get_current_file_size (rollingfile_udata_t *rfudatap)</code></pre><h3>Variables</h3><p>__LOG4C_BEGIN_DECLS const log4c_appender_type_t log4c_appender_type_rollingfile</p><h2>Detailed Description</h2>
<p>Log4c rolling file appender interface.</p>
<p>The rolling file appender implements a logging mechanism of a list of files up to a maximum number.</p>

<p>The files are written by default to the current directory with logging names folowing the pattern log.1, log.2 etc. These parameters may be changed using the appropriate setter functions.</p>

<p>If the appender fails to open logfiles for writing then the messages are logged to stderr--it will continue to try to open the zero-th file for writing at rollover events so if it succeeds at some point to open that file the messages will start to appear therein and will no longer be sent to stderr.</p>

<p>Switching from logging from one file to the next is referred to as a 'rollover event'.</p>

<p>The policy that determines when a rollover event should happen is called a 'rolling policy'.</p>

<p>A mechanism is provided to allow different rolling policies to be defined.</p>

<p>Log4c ships with (and defaults to) the classic size-window rollover policy: this triggers rollover when files reach a maximum size. The first file in the list is always the current file; when a rollover event occurs files are shifted up by one position in the list--if the number of files in the list has already reached the max then the oldest file is rotated out of the window.</p>

<p>See the documentation in the <b>rollingpolicy_type_sizewin.h</b> file for more details on the size-win rollover policy.</p> <h2>Function Documentation</h2> <h3>long rollingfile_get_current_file_size (rollingfile_udata_t * rfudatap)</h3>
<p>Get the prefix string in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.</p>
<p><b>Returns</b></p>
<p>the current size of the file being logged to.</p> <h3>rollingfile_udata_t * rollingfile_make_udata (void )</h3>
<p>Get a new rolling file appender configuration object.</p>
<p><b>Returns</b></p>
<p>a new rolling file appender configuration object, otherwise NULL.</p> <h3>const char * rollingfile_udata_get_files_prefix (rollingfile_udata_t * rfudatap)</h3>
<p>Get the prefix string in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.</p>
<p><b>Returns</b></p>
<p>the prefix.</p> <h3>const char * rollingfile_udata_get_logdir (rollingfile_udata_t * rfudatap)</h3>
<p>Get the logging directory in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.</p>
<p><b>Returns</b></p>
<p>the logging directory.</p> <h3>int rollingfile_udata_set_files_prefix (rollingfile_udata_t * rfudatap, const char * prefix)</h3>
<p>Set the prefix string in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.
<br/>
<i>prefix</i> the logging files prfix to use.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>int rollingfile_udata_set_logdir (rollingfile_udata_t * rfudatap, const char * logdir)</h3>
<p>Set the logging directory in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.
<br/>
<i>logdir</i> the logging directory to set.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>int rollingfile_udata_set_policy (rollingfile_udata_t * rfudatap, <b>log4c_rollingpolicy_t</b> * policyp)</h3>
<p>Set the rolling policy in this rolling file appender configuration.</p>
<p><b>Parameters</b></p>
<p><i>rfudatap</i> the rolling file appender configuration object.
<br/>
<i>policyp</i> the logging files prfix to use.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h2>Variable Documentation</h2> <h3>__LOG4C_BEGIN_DECLS const <b>log4c_appender_type_t</b> log4c_appender_type_rollingfile</h3>
<p>rollingfile appender type definition.</p>

<p>This should be used as a parameter to the log4c_appender_set_type() routine to set the type of the appender.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
