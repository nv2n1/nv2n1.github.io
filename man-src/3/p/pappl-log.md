---
title: "pappl-log(3)"
name: "pappl-log"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-log/"
description: "pappl-log – pappl logging functions"
---

<p>pappl-log – pappl logging functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
void
papplLog(pappl_system_t *system, pappl_loglevel_t level, const char *message, ...);
void
papplLogClient(pappl_client_t *client, pappl_loglevel_t level, const char *message, ...);
void
papplLogJob(pappl_job_t *job, pappl_loglevel_t level, const char *message, ...);
void
papplLogPrinter(pappl_printer_t *printer, pappl_loglevel_t level, const char *message, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> logging functions record messages to the configured log file.</p>
<p><b>papplLog</b> records messages applying to the system as a whole.</p>
<p><b>papplLogClient,</b> <b>papplLogJob,</b> and <b>papplLogPrinter</b> record messages specific to a client connection, print job, or printer respectively.</p>
<p>The <i>level</i> argument specifies a log level from debugging (<i>PAPPL_LOGLEVEL_DEBUG</i>) to fatal (<i>PAPPL_LOGLEVEL_FATAL</i>) and is used to determine whether the message is recorded to the log.</p>
<p>The <i>message</i> argument specifies the message using a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string.</p> <h2>ENUMERATIONS</h2> <h3>pappl_loglevel_e</h3>
<p>Log levels</p>
<dl> 
<dt>PAPPL_LOGLEVEL_DEBUG</dt> 
<dd>Debug message</dd> 
<dt>PAPPL_LOGLEVEL_ERROR</dt> 
<dd>Error message</dd> 
<dt>PAPPL_LOGLEVEL_FATAL</dt> 
<dd>Fatal message</dd> 
<dt>PAPPL_LOGLEVEL_INFO</dt> 
<dd>Informational message</dd> 
<dt>PAPPL_LOGLEVEL_UNSPEC</dt> 
<dd>Not specified</dd> 
<dt>PAPPL_LOGLEVEL_WARN</dt> 
<dd>Warning message</dd>
</dl> <h2>FUNCTIONS</h2> <h3>papplLog</h3>
<p>Log a message for the system.</p>

<pre>void papplLog (
    pappl_system_t *system,
    pappl_loglevel_t level,
    const char *message,
    ...
);</pre>
<p>This function sends a message to the system's log file. The &quot;level&quot; argument specifies the urgency of the message:</p>
<ul> <li><b>PAPPL_LOGLEVEL_DEBUG</b>: A debugging message.</li> <li><b>PAPPL_LOGLEVEL_ERROR</b>: An error message.</li> <li><b>PAPPL_LOGLEVEL_FATAL</b>: A fatal error message.</li> <li><b>PAPPL_LOGLEVEL_INFO</b>: An informational message.</li> <li><b>PAPPL_LOGLEVEL_WARN</b>: A warning message.</li>
</ul>
<p>The &quot;message&quot; argument specifies a <b>printf</b>-style format string. Values logged using the &quot;%c&quot; and &quot;%s&quot; format specifiers are sanitized to not contain control characters.</p> <h3>papplLogClient</h3>
<p>Log a message for a client.</p>

<pre>void papplLogClient (
    pappl_client_t *client,
    pappl_loglevel_t level,
    const char *message,
    ...
);</pre>
<p>This function sends a client message to the system's log file. The &quot;level&quot; argument specifies the urgency of the message:</p>
<ul> <li><b>PAPPL_LOGLEVEL_DEBUG</b>: A debugging message.</li> <li><b>PAPPL_LOGLEVEL_ERROR</b>: An error message.</li> <li><b>PAPPL_LOGLEVEL_FATAL</b>: A fatal error message.</li> <li><b>PAPPL_LOGLEVEL_INFO</b>: An informational message.</li> <li><b>PAPPL_LOGLEVEL_WARN</b>: A warning message.</li>
</ul>
<p>The &quot;message&quot; argument specifies a <b>printf</b>-style format string. Values logged using the &quot;%c&quot; and &quot;%s&quot; format specifiers are sanitized to not contain control characters.</p> <h3>papplLogDevice</h3>
<p>Log a device error for the system...</p>

<pre>void papplLogDevice (
    const char *message,
    void *data
);</pre>
<p>This function sends a device error message to the system's log file.</p> <h3>papplLogJob</h3>
<p>Log a message for a job.</p>

<pre>void papplLogJob (
    pappl_job_t *job,
    pappl_loglevel_t level,
    const char *message,
    ...
);</pre>
<p>This function sends a job message to the system's log file. The &quot;level&quot; argument specifies the urgency of the message:</p>
<ul> <li><b>PAPPL_LOGLEVEL_DEBUG</b>: A debugging message.</li> <li><b>PAPPL_LOGLEVEL_ERROR</b>: An error message.</li> <li><b>PAPPL_LOGLEVEL_FATAL</b>: A fatal error message.</li> <li><b>PAPPL_LOGLEVEL_INFO</b>: An informational message.</li> <li><b>PAPPL_LOGLEVEL_WARN</b>: A warning message.</li>
</ul>
<p>The &quot;message&quot; argument specifies a <b>printf</b>-style format string. Values logged using the &quot;%c&quot; and &quot;%s&quot; format specifiers are sanitized to not contain control characters.</p> <h3>papplLogPrinter</h3>
<p>Log a message for a printer.</p>

<pre>void papplLogPrinter (
    pappl_printer_t *printer,
    pappl_loglevel_t level,
    const char *message,
    ...
);</pre>
<p>This function sends a printer message to the system's log file. The &quot;level&quot; argument specifies the urgency of the message:</p>
<ul> <li><b>PAPPL_LOGLEVEL_DEBUG</b>: A debugging message.</li> <li><b>PAPPL_LOGLEVEL_ERROR</b>: An error message.</li> <li><b>PAPPL_LOGLEVEL_FATAL</b>: A fatal error message.</li> <li><b>PAPPL_LOGLEVEL_INFO</b>: An informational message.</li> <li><b>PAPPL_LOGLEVEL_WARN</b>: A warning message.</li>
</ul>
<p>The &quot;message&quot; argument specifies a <b>printf</b>-style format string. Values logged using the &quot;%c&quot; and &quot;%s&quot; format specifiers are sanitized to not contain control characters.</p> <h2>TYPES</h2> <h3>pappl_loglevel_t</h3>
<p>Log levels</p>

<pre>typedef enum pappl_loglevel_e pappl_loglevel_t;</pre> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
