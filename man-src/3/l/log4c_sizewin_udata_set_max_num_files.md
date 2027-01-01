---
title: "log4c_sizewin_udata_set_max_num_files(3)"
name: "log4c_sizewin_udata_set_max_num_files"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_sizewin_udata_set_max_num_files/"
description: "rollingpolicy_type_sizewin.h – Log4c rolling file size-win interface. Log4c ships with (and defaults to) the classic size-window rollover policy: this triggers rollover when files reach a maximum size. The first file..."
---

<p>rollingpolicy_type_sizewin.h – Log4c rolling file size-win interface. Log4c ships with (and defaults to) the classic size-window rollover policy: this triggers rollover when files reach a maximum size. The first file in the list is always the current file; when a rollover event occurs files are shifted up by one position in the list--if the number of files in the list has already reached the max then the oldest file is rotated out of the window.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/rollingpolicy.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef struct __sizewin_udata rollingpolicy_sizewin_udata_t</code></pre><h3>Functions</h3><pre><code>rollingpolicy_sizewin_udata_t * sizewin_make_udata (void)
int sizewin_udata_set_file_maxsize (rollingpolicy_sizewin_udata_t *swup, long max_size)
int sizewin_udata_set_max_num_files (rollingpolicy_sizewin_udata_t *swup, long max_num)
int sizewin_udata_set_appender (rollingpolicy_sizewin_udata_t *swup, log4c_appender_t *app)</code></pre><h2>Detailed Description</h2>
<p>Log4c rolling file size-win interface. Log4c ships with (and defaults to) the classic size-window rollover policy: this triggers rollover when files reach a maximum size. The first file in the list is always the current file; when a rollover event occurs files are shifted up by one position in the list--if the number of files in the list has already reached the max then the oldest file is rotated out of the window.</p>
<p>If the max file size is set to zero, this means 'no-limit'.</p>

<p>The default parameters for the size-win policy are 5 files of maximum size of 20kilobytes each. These parameters may be changed using the appropriate setter functions.</p> <h2>Typedef Documentation</h2> <h3>typedef struct __sizewin_udata <b>rollingpolicy_sizewin_udata_t</b></h3>
<p>log4c size-win rolling policy type</p> <h2>Function Documentation</h2> <h3><b>rollingpolicy_sizewin_udata_t</b> * sizewin_make_udata (void )</h3>
<p>Get a new size-win rolling policy</p>
<p><b>Returns</b></p>
<p>a new size-win rolling policy, otherwise NULL.</p> <h3>int sizewin_udata_set_appender (<b>rollingpolicy_sizewin_udata_t</b> * swup, <b>log4c_appender_t</b> * app)</h3>
<p>Set the rolling file appender in this rolling policy configuration.</p>
<p><b>Parameters</b></p>
<p><i>swup</i> the size-win configuration object.
<br/>
<i>app</i> the rolling file appender to set.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>int sizewin_udata_set_file_maxsize (<b>rollingpolicy_sizewin_udata_t</b> * swup, long max_size)</h3>
<p>Set the maximum file size in this rolling policy configuration.</p>
<p><b>Parameters</b></p>
<p><i>swup</i> the size-win configuration object.
<br/>
<i>max_size</i> the approximate maximum size any logging file will attain. If you set zero then it means 'no-limit' and so only one file of unlimited size will be used for logging.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>int sizewin_udata_set_max_num_files (<b>rollingpolicy_sizewin_udata_t</b> * swup, long max_num)</h3>
<p>Set the maximum number of filesin this rolling policy configuration.</p>
<p><b>Parameters</b></p>
<p><i>swup</i> the size-win configuration object.
<br/>
<i>max_num</i> the maximum number of files in the list.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
