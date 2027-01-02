---
title: "pfm_get_perf_event_encoding(3)"
name: "pfm_get_perf_event_encoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_get_perf_event_encoding/"
description: "pfm_get_perf_event_encoding – encode event for perf_event API"
---

<p>pfm_get_perf_event_encoding – encode event for perf_event API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib_perf_event.h&gt;
int pfm_get_perf_event_encoding(const char *str, int dfl_plm, struct perf_event_attr *attr, char **fstr, int *idx);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used in conjunction with the perf_events Linux kernel API which provides access to hardware performance counters, kernel software counters and tracepoints. The function takes an event string in <b>str</b> and a default privilege level mask in <b>dfl_plm</b> and fills out the relevant parts of the perf_events specific data structure in <b>attr</b>.</p>
<p>This function is <b>deprecated</b>. It is superseded by <b>pfm_get_os_event_encoding()</b> with the OS argument set to either <b>PFM_OS_PERF_EVENT</b> or <b>PFM_OS_PERF_EVENT_EXT</b>. Using this function provides extended support for perf_events. Certain perf_event configuration option are only available through this new interface.</p>
<p>The following examples illustrates the transition:</p>

<pre>   struct perf_event_attr attr;
   int i, count = 0;
   uint64_t *codes;
   memset(&amp;attr, 0, sizeof(attr));
   ret = pfm_get_perf_event_encoding(&quot;RETIRED_INSTRUCTIONS&quot;, PFM_PLM3, &amp;attrs, NULL, NULL);
   if (ret != PFM_SUCCESS)
      err(1, &quot;cannot get encoding %s&quot;, pfm_strerror(ret));
</pre>
<p>is equivalent to:</p>

<pre>   #include &lt;perfmon/pfmlib_perf_event.h&gt;
   struct perf_event_attr attr;
   pfm_perf_encode_arg_t arg;
   memset(&amp;arg, 0, sizeof(arg));
   arg.size = sizeof(arg);
   arg.attr = &amp;attr;
   ret = pfm_get_os_event_encoding(&quot;RETIRED_INSTRUCTIONS&quot;, PFM_PLM3, PFM_OS_PERF, &amp;arg);
   if (ret != PFM_SUCCESS)
      err(1, &quot;cannot get encoding %s&quot;, pfm_strerror(ret));
The <b>dfl_plm</b> cannot be zero, though it may not necessarily be used by the event.
Depending on the event, combination of the following privilege levels may be used:</pre>
<dl> 
<dt><b>PFM_PLM3</b></dt> 
<dd> <pre>Measure at privilege level 3. This usually corresponds to user level. On X86, it corresponds
to privilege levels 3, 2, 1. Check the PMU specific man page to verify if this level
is supported by your PMU model.</pre> </dd> 
<dt><b>PFM_PLM2</b></dt> 
<dd> <pre>Measure at privilege level 2. Check the PMU specific man page to verify if this level
is supported by your PMU model.</pre> </dd> 
<dt><b>PFM_PLM1</b></dt> 
<dd> <pre>Measure at privilege level 1. Check the PMU specific man page to verify if this level
is supported by your PMU model.</pre> </dd> 
<dt><b>PFM_PLM0</b></dt> 
<dd> <pre>Measure at privilege level 0. This usually corresponds to kernel level. Check the PMU
specific man page to verify if this level is supported by your PMU model.</pre> </dd> 
<dt><b>PFM_PLMH</b></dt> 
<dd> <pre>Measure at hypervisor privilege level. This is used in conjunction with hardware virtualization.
Check the PMU specific man page to verify if this level is supported by your PMU model.</pre> </dd>
</dl>
<pre>If <b>fstr</b> is not NULL, the function will make it point to the fully qualified event string,
i.e., a string with the event name, all unit masks set, and the value of all modifiers.
The library will allocate memory to store the event string but it is the responsibility of the
caller to eventually free that string using free().
If <b>idx</b> is not NULL, it returns the corresponding unique event identifier.
Only select fields are modified by the function, the others are untouched.
The following fields in <b>attr</b> are modified:</pre>
<dl> 
<dt><b>type</b></dt> 
<dd> <pre>The type of the event</pre> </dd> 
<dt><b>config</b></dt> 
<dd> <pre>The encoding of the event</pre> </dd> 
<dt><b>exclude_user</b></dt> 
<dd> <pre>Whether or not user level execution should be excluded from monitoring. The definition
of user is PMU model specific.</pre> </dd> 
<dt><b>exclude_kernel</b></dt> 
<dd> <pre>Whether or not kernel level execution should be excluded from monitoring. The definition
of kernel is PMU model specific.</pre> </dd> 
<dt><b>exclude_hv</b></dt> 
<dd> <pre>Whether or not hypervisor level execution should be excluded from monitoring. The definition
of hypervisor is PMU model specific.</pre> </dd>
</dl>
<pre>By default, if no privilege level modifier is specified in the event string, the library clears
<b>exclude_user</b>, <b>exclude_kernel</b> and <b>exclude_hv</b>, resulting in the event being
measured at all levels subject to hardware support.
The function is able to work on only one event at a time. For convenience, it accepts
event strings with commas. In that case, it will translate the first event up to the
first comma. This is handy in case tools gets passed events as a comma-separated list.
</pre> <h2>RETURN</h2>
<p>The function returns in <b>attr</b> the perf_event encoding which corresponds to the event string. If <b>idx</b> is not NULL, then it will contain the unique event identifier upon successful return. The value <b>PFM_SUCCESS</b> is returned if successful, otherwise a negative error code is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>PFM_ERR_TOOSMALL</b></dt> 
<dd>The <b>code</b> argument is too small for the encoding.</dd> 
<dt><b>PFM_ERR_INVAL</b></dt> 
<dd>The <b>attr</b> argument is <b>NULL</b>.</dd> 
<dt><b>PFM_ERR_NOMEM</b></dt> 
<dd>Not enough memory.</dd> 
<dt><b>PFM_ERR_NOTFOUND</b></dt> 
<dd>Event not found.</dd> 
<dt><b>PFM_ERR_ATTR</b></dt> 
<dd>Invalid event attribute (unit mask or modifier)</dd> 
<dt><b>PFM_ERR_ATTR_VAL</b></dt> 
<dd>Invalid modifier value.</dd> 
<dt><b>PFM_ERR_ATTR_SET</b></dt> 
<dd>attribute already set, cannot be changed.</dd> 
<dt><b>PFM_ERR_ATTR_UMASK</b></dt> 
<dd>Missing unit mask.</dd> 
<dt><b>PFM_ERR_ATTR_FEATCOMB</b></dt> 
<dd>Unit masks or features cannot be combined into a single event.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>pfm_get_os_event_encoding(3)</p>
