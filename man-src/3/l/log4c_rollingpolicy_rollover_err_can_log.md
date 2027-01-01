---
title: "log4c_ROLLINGPOLICY_ROLLOVER_ERR_CAN_LOG(3)"
name: "log4c_rollingpolicy_rollover_err_can_log"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_rollingpolicy_rollover_err_can_log/"
description: "rollingpolicy.h – Log4c rolling policy interface. Defines the interface for managing and providing rolling policies."
---

<p>rollingpolicy.h – Log4c rolling policy interface. Defines the interface for managing and providing rolling policies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;log4c/defs.h&gt;
#include &lt;log4c/layout.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_rollingpolicy_type log4c rollingpolicy type. Defines the interface a specific policy must provide to the rollingfile appender.</p><h3>Macros</h3><pre><code>#define ROLLINGPOLICY_ROLLOVER_ERR_CAN_LOG 0x05</code></pre><h3>Typedefs</h3><pre><code>typedef struct __log4c_rollingpolicy log4c_rollingpolicy_t
typedef struct log4c_rollingpolicy_type log4c_rollingpolicy_type_t
log4c rollingpolicy type. Defines the interface a specific policy must provide to the rollingfile appender.</code></pre><h3>Functions</h3><pre><code>log4c_rollingpolicy_t * log4c_rollingpolicy_get (const char *policy_name)
const log4c_rollingpolicy_type_t * log4c_rollingpolicy_type_set (const log4c_rollingpolicy_type_t *a_type)
void log4c_rollingpolicy_set_udata (log4c_rollingpolicy_t *policyp, void *udatap)
int log4c_rollingpolicy_init (log4c_rollingpolicy_t *policyp, rollingfile_udata_t *rfup)
int log4c_rollingpolicy_fini (log4c_rollingpolicy_t *policyp)
int log4c_rollingpolicy_is_triggering_event (log4c_rollingpolicy_t *policyp, const log4c_logging_event_t *evtp, long current_file_size)
const log4c_rollingpolicy_type_t * log4c_rollingpolicy_set_type (log4c_rollingpolicy_t *a_rollingpolicy, const log4c_rollingpolicy_type_t *a_type)
const log4c_rollingpolicy_type_t * log4c_rollingpolicy_type_get (const char *a_name)
void * log4c_rollingpolicy_get_udata (const log4c_rollingpolicy_t *policyp)
rollingfile_udata_t * log4c_rollingpolicy_get_rfudata (const log4c_rollingpolicy_t *policyp)</code></pre><h2>Detailed Description</h2>
<p>Log4c rolling policy interface. Defines the interface for managing and providing rolling policies.</p>
<p>A rolling policy is used to confogure a rollingfile appender to tell it when to trigger a rolover event.</p> <h2>Macro Definition Documentation</h2> <h3>#define ROLLINGPOLICY_ROLLOVER_ERR_CAN_LOG 0x05</h3>
<p>Effect a rollover according to policyp on the given file stream.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy
<br/>
<i>fp</i> filestream to rollover.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise. The policy can return an indication that something went wrong but that the rollingfile appender can stull go ahead and log by returning an error code &lt;= ROLLINGPOLICY_ROLLOVER_ERR_CAN_LOG. Anything greater than means that the rolling file appender will not try to log it's message.</p> <h2>Typedef Documentation</h2> <h3>typedef struct __log4c_rollingpolicy <b>log4c_rollingpolicy_t</b></h3>
<p>log4c rollingpolicy type</p> <h3>typedef struct <b>log4c_rollingpolicy_type</b> <b>log4c_rollingpolicy_type_t</b></h3>
<p>log4c rollingpolicy type. Defines the interface a specific policy must provide to the rollingfile appender. Attributes description:</p>

<ul> <li>name rollingpolicy type name</li> <li>init() init the rollingpolicy</li> <li>is_triggering_event()</li> <li>rollover()</li>
</ul> <h2>Function Documentation</h2> <h3>int log4c_rollingpolicy_fini (<b>log4c_rollingpolicy_t</b> * policyp)</h3>
<p>Call the un initialization code of a rolling policy. This will call the fini routine of the particular rollingpolicy type to allow it to free up resources. If the call to fini in the rollingpolicy type fails then the rollingpolicy is not uninitialized. Try again later model...</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3><b>log4c_rollingpolicy_t</b> * log4c_rollingpolicy_get (const char * policy_name)</h3>
<p>Get a new rolling policy</p>
<p><b>Parameters</b></p>
<p><i>policy_name</i> a name for the policy</p>
<p><b>Returns</b></p>
<p>a new rolling policy, otherwise NULL.</p> <h3>rollingfile_udata_t * log4c_rollingpolicy_get_rfudata (const <b>log4c_rollingpolicy_t</b> * policyp)</h3>
<p>Get the rollingfile appender associated with this policy.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy</p>
<p><b>Returns</b></p>
<p>pointer to the rolling file appender associated with this policy</p> <h3>void * log4c_rollingpolicy_get_udata (const <b>log4c_rollingpolicy_t</b> * policyp)</h3>
<p>Get the rolling policy configuration.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy</p>
<p><b>Returns</b></p>
<p>pointer to the rolling policy configuration.</p> <h3>int log4c_rollingpolicy_init (<b>log4c_rollingpolicy_t</b> * policyp, rollingfile_udata_t * rfup)</h3>
<p>Call the initialization code of a rolling policy.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy
<br/>
<i>rfup</i> the rolling appender user data this policy is used with</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>int log4c_rollingpolicy_is_triggering_event (<b>log4c_rollingpolicy_t</b> * policyp, const <b>log4c_logging_event_t</b> * evtp, long current_file_size)</h3>
<p>Determine if a logging event should trigger a rollover according to the given policy.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy
<br/>
<i>evtp</i> the logging event pointer.
<br/>
<i>current_file_size</i> the size of the current file being logged to.</p>
<p><b>Returns</b></p>
<p>non-zero if rollover required, zero otherwise.</p> <h3>const <b>log4c_rollingpolicy_type_t</b> * log4c_rollingpolicy_set_type (<b>log4c_rollingpolicy_t</b> * a_rollingpolicy, const <b>log4c_rollingpolicy_type_t</b> * a_type)</h3>
<p>sets the rolling policy type</p>

<p><b>Parameters</b></p>
<p><i>a_rollingpolicy</i> the <b>log4c_rollingpolicy_t</b> object
<br/>
<i>a_type</i> the new rollingpolicy type</p>
<p><b>Returns</b></p>
<p>the previous appender type</p> <h3>void log4c_rollingpolicy_set_udata (<b>log4c_rollingpolicy_t</b> * policyp, void * udatap)</h3>
<p>Configure a rolling policy with a specific policy.</p>
<p><b>Parameters</b></p>
<p><i>policyp</i> pointer to the rolling policy
<br/>
<i>udatap</i> a specific policy type, for example sizewin.</p>
<p><b>Returns</b></p>
<p>zero if successful, non-zero otherwise.</p> <h3>const <b>log4c_rollingpolicy_type_t</b> * log4c_rollingpolicy_type_get (const char * a_name)</h3>
<p>Get a pointer to an existing rollingpolicy type.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the name of the rollingpolicy type to return.</p> <p><b>Returns</b></p>
<p>a pointer to an existing rollingpolicy type, or NULL if no rollingpolicy type with the specified name exists.</p> <h3>const <b>log4c_rollingpolicy_type_t</b> * log4c_rollingpolicy_type_set (const <b>log4c_rollingpolicy_type_t</b> * a_type)</h3>
<p>Use this function to register a rollingpolicy type with log4c. Once this is done you may refer to this type by name both programmatically and in the log4c configuration file.</p>

<p><b>Parameters</b></p>
<p><i>a_type</i> a pointer to the new rollingpolicy type to register.</p>
<p><b>Returns</b></p>
<p>a pointer to the previous rollingpolicy type of same name.</p>
<p>Example code fragment:</p>

<pre>const log4c_rollingpolicy_type_t log4c_rollingpolicy_type_sizewin = {
  &quot;sizewin&quot;,
  sizewin_init,
  sizewin_is_triggering_event,
  sizewin_rollover
};
log4c_rollingpolicy_type_set(&amp;log4c_rollingpolicy_type_sizewin);
</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
