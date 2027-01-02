---
title: "tracefs_function_notrace(3)"
name: "tracefs_function_notrace"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_function_notrace/"
description: "tracefs_function_filter, tracefs_function_notrace, tracefs_filter_functions – Functions to modify the the function trace filters"
---

<p>tracefs_function_filter, tracefs_function_notrace, tracefs_filter_functions – Functions to modify the the function trace filters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_function_filter(struct tracefs_instance *instance, const char *filter, const char *module, int flags);
int tracefs_function_notrace(struct tracefs_instance *instance, const char *filter, const char *module, int flags);
int tracefs_filter_functions(const char *filter, const char *module, char ***list);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_function_filter</b> and <b>tracefs_function_notrace</b> can be used to limit the Linux kernel functions that would be traced by the function and function-graph tracers. The <b>tracefs_function_filter</b> defines a list of functions that can be traced. The <b>tracefs_function_notrace</b> defines a list of functions that will not be traced. If a function is in both lists, it will not be traced.</p>
<p>They take an <i>instance</i> , that can be NULL for the top level tracing, <i>filter</i>, a string that represents a filter that should be applied to define what functions are to be traced, <i>module</i>, to limit the filtering on a specific module (or NULL to filter on all functions), <i>flags</i> which holds control knobs on how the filters will be handled (see <b>FLAGS</b>) section below.</p>
<p>The <b>tracefs_filter_functions</b> returns a list of functions that can be filtered on via the <i>filter</i> and <i>module</i> that are supplied. If both <i>filter</i> and <i>module</i> are NULL then, all available functions that can be filtered is returned. On success, <i>list</i> must be freed with <b>tracefs_list_free()</b>(3).</p>
<p>The <i>filter</i> may be either a straight match of a function, a glob or <a href="/docs/linux/man/3-regex/">regex</a>(3). A glob is where <i>*</i> matches zero or more characters, <i>?</i> will match zero or one character, and <i>.</i> only matches a period. If the <i>filter</i> is determined to be a regex (where it contains anything other than alpha numeric characters, or <i>.</i>, <i>*</i>, <i>?</i>) the <i>filter</i> will be processed as a <a href="/docs/linux/man/3-regex/">regex</a>(3) following the rules of <a href="/docs/linux/man/3-regex/">regex</a>(3), and <i>.</i> is not a period, but will match any one character. To force a regular expression, either prefix <i>filter</i> with a <i>^</i> or append it with a <i>$</i> as the <i>filter</i> does complete matches of the functions anyway.</p>
<p>If <i>module</i> is set and <i>filter</i> is NULL, this will imply the same as <i>filter</i> being equal to &quot;*&quot;. Which will enable all functions for a given <i>module</i>. Otherwise the <i>filter</i> may be NULL if a previous call to <b>tracefs_function_filter()</b> with the same <i>instance</i> had <b>TRACEFS_FL_CONTINUE</b> set and this call does not. This is useful to simply commit the previous filters. It may also be NULL if <b>TRACEFS_FL_RESET</b> is set and the previous call did not have the same <i>instance</i> and <b>TRACEFS_FL_CONTINUE</b> set. This is useful to just clear the filter.</p> <h2>FLAGS</h2>
<p>The <i>flags</i> parameter may have the following set, or be zero.</p>
<p><b>TRACEFS_FL_RESET</b> : If <i>flags</i> contains <b>TRACEFS_FL_RESET</b>, then it will clear the filters that are currently set before applying <i>filter</i>. Otherwise, <i>filter</i> is added to the current set of filters already enabled. If this flag is set and the previous call to tracefs_function_filter() had the same <i>instance</i> and the <b>TRACEFS_FL_CONTINUE</b> flag was set, then the function will fail with a return of -1 and errno set to EBUSY.</p>
<p><b>TRACEFS_FL_CONTINUE</b> : If <i>flags</i> contains <b>TRACEFS_FL_CONTINUE</b>, then <i>filter</i> will not take effect after a successful call to tracefs_function_filter(). This allows for multiple calls to tracefs_function_filter() to update the filter function and then a single call (one without the <b>TRACEFS_FL_CONTINUE</b> flag set) to commit all the filters. It can be called multiple times to add more filters. A call without this flag set will commit the changes before returning (if the <i>filter</i> passed in successfully matched). A tracefs_function_filter() call after one that had the <b>TRACEFS_FL_CONTINUE</b> flag set for the same instance will fail if <b>TRACEFS_FL_RESET</b> flag is set, as the reset flag is only applicable for the first filter to be added before committing.</p>
<p><b>TRACEFS_FL_FUTURE</b> : If <i>flags</i> contains <b>TRACEFS_FL_FUTURE</b> and <i>module</i> holds a string of a module, then if the module is not loaded it will attemp to write the filter with the module in the filter file. Starting in Linux v4.13 module functions could be added to the filter before they are loaded. The filter will be cached, and when the module is loaded, the filter will be set before the module executes, allowing to trace init functions of a module. This will only work if the <i>filter</i> is not a regular expression.</p> <h2>RETURN VALUE</h2>
<p>For <b>tracefs_function_filter()</b> and <b>tracefs_function_notrace()</b> a return of 0 means success. If the there is an error but the filtering was not started, then 1 is returned. If filtering was started but an error occurs, then -1 is returned. The state of the filtering may be in an unknown state.</p>
<p>If <b>TRACEFS_FL_CONTINUE</b> was set, and 0 or -1 was returned, then another call to <b>tracefs_function_filter()</b> must be done without <b>TRACEFS_FL_CONTINUE</b> set in order to commit (and close) the filtering.</p>
<p>For <b>tracefs_filter_functions()</b>, a return of 0 means success, and the <i>list</i> parameter is filled with a list of function names that matched <i>filter</i> and <i>module</i>. <i>list</i> is a string array, where the last string pointer in the array is NULL. The <i>list</i> must be freed with <b>tracefs_list_free()</b>. On failure, a negative is returned, and <i>list</i> is ignored.</p> <h2>ERRORS</h2>
<p><b>tracefs_function_filter</b>() can fail with the following errors:</p>
<p><b>EINVAL</b> The filter is invalid or did not match any functions.</p>
<p><b>EBUSY</b> The previous call of <b>tracefs_function_filter</b>() was called with the same instance and <b>TRACEFS_FL_CONTINUE</b> set and the current call had <b>TRACEFS_FL_RESET</b> set.</p>
<p>Other errors may also happen caused by internal system calls.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;errno.h&gt;
#include &lt;tracefs.h&gt;
#define INST &quot;dummy&quot;
static const char *filters[] = { &quot;run_init_process&quot;, &quot;try_to_run_init_process&quot;, &quot;dummy1&quot;, NULL };
int main(int argc, char *argv[])
{
        struct tracefs_instance *inst = tracefs_instance_create(INST);
        char **func_list;
        int ret;
        int i;
        if (!inst) {
                /* Error creating new trace instance */
        }
        if (tracefs_filter_functions(&quot;*lock*&quot;, NULL, &amp;func_list) &lt; 0) {
                printf(&quot;Failed to read filter functions\n&quot;);
                goto out;
        }
        printf(&quot;Ignoring the following functions:\n&quot;);
        for (i = 0; func_list[i]; i++)
                printf(&quot;  %s\n&quot;, func_list[i]);
        tracefs_list_free(func_list);
        /* Do not trace any function with the word &quot;lock&quot; in it */
        ret = tracefs_function_notrace(inst, &quot;*lock*&quot;, NULL, TRACEFS_FL_RESET);
        if (ret) {
                printf(&quot;Failed to set the notrace filter\n&quot;);
                goto out;
        }
        /* First reset the filter */
        ret = tracefs_function_filter(inst, NULL, NULL,
                                      TRACEFS_FL_RESET | TRACEFS_FL_CONTINUE);
        if (ret) {
                printf(&quot;Failed to reset the filter\n&quot;);
                /* Make sure it is closed, -1 means filter was started */
                if (ret &lt; 0)
                        tracefs_function_filter(inst, NULL, NULL, 0);
        }
        for (i = 0; filters[i]; i++) {
                ret = tracefs_function_filter(inst, filters[i], NULL,
                                              TRACEFS_FL_CONTINUE);
                if (ret) {
                        if (errno == EINVAL)
                                printf(&quot;Filter %s did not match\n&quot;, filters[i]);
                        else
                                printf(&quot;Failed writing %s\n&quot;, filters[i]);
                }
        }
        ret = tracefs_function_filter(inst, &quot;*&quot;, &quot;ext4&quot;, 0);
        if (ret) {
                printf(&quot;Failed to set filters for ext4\n&quot;);
                /* Force the function to commit previous filters */
                tracefs_function_filter(inst, NULL, NULL, 0);
        }
 out:
        tracefs_instance_destroy(inst);
        return ret;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>sameeruddin shaik</b> &lt;<b>sameeruddin.shaik8@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[4]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>sameeruddin.shaik8@gmail.com</dd>
</dl>
<p>mailto:sameeruddin.shaik8@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
