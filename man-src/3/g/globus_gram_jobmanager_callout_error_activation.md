---

title: "globus_gram_jobmanager_callout_error_activation(3)"
name: "globus_gram_jobmanager_callout_error_activation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_jobmanager_callout_error_activation/"
description: "globus_gram_jobmanager_callout_error_activation – Activation"
---

<p>globus_gram_jobmanager_callout_error_activation – Activation</p>
<p> <br/> - Activation.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_MODULE</code></pre><h2>Detailed Description</h2>
<p>Activation.</p>
<p>Globus GRAM Jobmanager Callout Error API uses standard Globus module activation and deactivation. Before any Globus GRAM Jobmanager Callout Error API functions are called, the following function must be called:</p>

<pre>globus_module_activate(GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_MODULE)</pre>
<p>This function returns GLOBUS_SUCCESS if the Globus GRAM Jobmanager Callout Error API was successfully initialized, and you are therefore allowed to subsequently call Globus GRAM Jobmanager Callout Error API functions. Otherwise, an error code is returned, and Globus GSI Credential functions should not be subsequently called. This function may be called multiple times.</p>

<p>To deactivate Globus GRAM Jobmanager Callout Error API, the following function must be called:</p>

<pre>globus_module_deactivate(GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_MODULE)</pre>
<p>This function should be called once for each time Globus GRAM Jobmanager Callout Error API was activated.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_GRAM_JOBMANAGER_CALLOUT_ERROR_MODULE</h3>
<p>Module descriptor</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gram_job_manager_callout_error from the source code.</p>
