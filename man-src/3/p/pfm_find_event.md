---
title: "pfm_find_event(3)"
name: "pfm_find_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_find_event/"
description: "pfm_find_event – This function is used to convert an event string passed in str into an opaque event identifier, i.e., the return value."
---

<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_find_event(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to convert an event string passed in <b>str</b> into an opaque event identifier, i.e., the return value.</p>
<p>Events are first manipulated a strings which contain the event name, sub-event names and optional filters and modifiers. This function analyzes the string and try to find the matching event.</p>
<p>The event string is a structured string and it is composed as follows:</p>
<dl> 
<dt><b>[pmu_name::]event_name[:unit_mask][:modifier|:modifier=val]</b></dt> 

</dl>
<p>The various components are separated by <b>:</b> or <b>::</b>, they are defined as follows:</p>

<dl> 
<dt><b>pmu_name</b></dt> 
<dd>This is an optional prefix to designate a specific PMU model. With the prefix the event which matches the event_name is used. In case multiple PMU models are activated, there may be conflict with identical event names to mean the same or different things. In that case, it is necessary to fully specify the event with a pmu_name. That string corresponds to what is returned by <b>pfm_get_pmu_name()</b>.</dd> 
<dt><b>event_name</b></dt> 
<dd>This is the event name and is required. The library is not case sensitive on event string. The event name must match <b>completely</b> the actual event name; it cannot be a substring.</dd> 
<dt><b>unit_mask</b></dt> 
<dd>The optional unit mask which can be considered like a sub-event of the major event. If a event has unit masks, and there is no default, then at least one unit mask must be passed in the string. Multiple unit masks may be specified for a single event.</dd> 
<dt><b>modifier</b></dt> 
<dd>A modifier is an optional filter which is provided by the hardware register hosting the event or by the underlying kernel infrastructure. Typical modifiers include privilege level filters. Some modifiers are simple boolean, in which case just passing their names is equivalent to setting their value to <b>true</b>. Other modifiers need a specific value, in which case it is provided after the equal sign. No space is tolerate around the equal sign. The list of modifiers depends on the host PMU and underlying kernel API. They are documented in PMU-specific documentation. Multiple modifiers may be passed. There is not order between unit masks and modifiers.</dd>
</dl>
<p>The library uses the generic term <b>attribute</b> to designate both unit masks and modifiers.</p>
<p>Here are a few examples of event strings:</p>
<dl> 
<dt><b>amd64::RETIRED_INSTRUCTIONS:u</b></dt> 
<dd>Event RETIRED_INSTRUCTION on AMD64 processor, measure at user privilege level only</dd> 
<dt><b>RS_UOPS_DISPATCHED:c=1:i:u</b></dt> 
<dd>Event RS_UOPS_DISPATCHED measured at user privilege level only, and with counter-mask set to 1</dd>
</dl>
<p>For the purpose of this function, only the pmu_name and event_name are considered, everything else is parsed, thus must be valid, but is ignored.</p>
<p>The function searches only for one event per call. As a convenience, the function will identify the event up to the first comma. In other words, if <b>str</b> is equal to &quot;EVENTA,EVENTB&quot;, then the function will only look at EVENTA and will not return an error because of invalid event string. This is handy when parsing constant event strings containing multiple, comma-separated, events.</p>
 <h2>RETURN</h2>
<p>The function returns the opaque event identifier that corresponds that the event string. In case of error, a negative error code is returned instead.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>PFMLIB_ERR_NOINIT</b></dt> 
<dd>The library has not been initialized properly.</dd> 
<dt><b>PFMLIB_ERR_INVAL</b></dt> 
<dd>The event string is NULL.</dd> 
<dt><b>PFMLIB_ERR_NOMEM</b></dt> 
<dd>The library ran out of memory.</dd> 
<dt><b>PFMLIB_ERR_NOTFOUND</b></dt> 
<dd>The event was not found</dd> 
<dt><b>PFMLIB_ERR_ATTR</b></dt> 
<dd>Invalid event attribute</dd> 
<dt><b>PFMLIB_ERR_ATTR_VAL</b></dt> 
<dd>Invalid event attribute value</dd> 
<dt><b>PFMLIB_ERR_TOOMANY</b></dt> 
<dd>Too many event attributes passed</dd>
</dl> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
