---
title: "pfm_get_event_info(3)"
name: "pfm_get_event_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_get_event_info/"
description: "pfm_get_event_info – get event information"
---

<p>pfm_get_event_info – get event information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_get_event_info(int idx, pfm_os_t os, pfm_event_info_t *info);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns in <b>info</b> information about a specific event designated by its opaque unique identifier in <b>idx</b> for the operating system specified in <b>os</b>.</p>
<p>The <b>pfm_event_info_t</b> structure is defined as follows:</p>
<pre>typedef struct {
        const char              *name;
        const char              *desc;
        const char              *equiv;
        size_t			size;
        uint64_t                code;
        pfm_pmu_t               pmu;
        pfm_dtype_t             dtype
        int                     idx;
        int                     nattrs;
        struct {
          unsigned int is_precise:1;
          unsigned int reserved_bits:31;
        };
} pfm_event_info_t;</pre>
<p>The fields of this structure are defined as follows:</p>
<dl> 
<dt><b>name</b></dt> 
<dd>This is the name of the event. This is a read-only string.</dd> 
<dt><b>desc</b></dt> 
<dd>This is the description of the event. This is a read-only string. It may contain multiple sentences.</dd> 
<dt><b>equiv</b></dt> 
<dd>Certain events may be just variations of actual events. They may be provided as handy shortcuts to avoid supplying a long list of attributes. For those events, this field is not NULL and contains the complete equivalent event string.</dd> 
<dt><b>code</b></dt> 
<dd>This is the raw event code. It should not be confused with the encoding of the event. This field represents only the event selection code, it does not include any unit mask or attribute settings.</dd> 
<dt><b>pmu</b></dt> 
<dd>This is the identification of the PMU model this event belongs to. It is of type <b>pfm_pmu_t</b>. Using this value and the <b>pfm_get_pmu_info</b> function, it is possible to get PMU information.</dd> 
<dt><b>dtype</b></dt> 
<dd>This field returns the representation of the event data. By default, it is <b>PFM_DATA_UINT64</b>. <p><b>idx</b> This is the event unique opaque identifier. It is identical to the idx passed to the call and is provided for completeness.</p> </dd> 
<dt><b>nattrs</b></dt> 
<dd>This is the number of attributes supported by this event. Attributes may be unit masks or modifiers. If the event has not attribute, then the value of this field is simply 0.</dd> 
<dt><b>size</b></dt> 
<dd>This field contains the size of the struct passed. This field is used to provide for extensibility of the struct without compromising backward compatibility. The value should be set to <b>sizeof(pfm_event_info_t)</b>. If instead, a value of <b>0</b> is specified, the library assumes the struct passed is identical to the first ABI version which size is <b>PFM_EVENT_INFO_ABI0</b>. Thus, if fields were added after the first ABI, they will not be set by the library. The library does check that bytes beyond what is implemented are zeroes.</dd> 
<dt><b>is_precise</b></dt> 
<dd>This bitfield indicates whether or not the event support precise sampling. Precise sampling is a hardware mechanism that avoids instruction address skid when using interrupt-based sampling. When the event has umasks, this field means that at least one umask supports precise sampling. On Intel X86 processors, this indicates whether the event supports Precise Event-Based Sampling (PEBS).</dd> 
<dt><b>is_speculative</b></dt> 
<dd>This bitfield indicates whether or not the event includes occurrences happening during speculative execution for both wrong and correct path. Given that this kind of event information is not always available from vendors, this field uses multiple bits. A value of <b>PFM_EVENT_INFO_SPEC_NA</b> indicates that speculation information is not available. A value of <b>PFM_EVENT_INFO_SPEC_TRUE</b> indicates that the event count during speculative execution. A value of <b>PFM_EVENT_INFO_SPEC_FALS</b> indicates that the event does not count during speculative execution.</dd>
</dl>
<p>The <b>pfm_os_t</b> enumeration provides the following choices:</p>
<dl> 
<dt><b>PFM_OS_NONE</b></dt> 
<dd>The returned information pertains only to what the PMU hardware exports. No operating system attributes is taken into account.</dd> 
<dt><b>PFM_OS_PERF_EVENT</b></dt> 
<dd>The returned information includes the actual PMU hardware and the additional attributes exported by the perf_events kernel interface. The perf_event attributes pertain only the PMU hardware. In case perf_events is not detected, an error is returned.</dd> 
<dt><b>PFM_OS_PERF_EVENT_EXT</b></dt> 
<dd>The returned information includes all of what is already provided by <b>PFM_OS_PERF_EVENT</b> plus all the software attributes controlled by perf_events, such as sampling period, precise sampling.</dd>
</dl> <h2>RETURN</h2>
<p>If successful, the function returns <b>PFM_SUCCESS</b> and event information in <b>info</b>, otherwise it returns an error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>PFMLIB_ERR_NOINIT</b></dt> 
<dd>Library has not been initialized properly.</dd> 
<dt><b>PFMLIB_ERR_INVAL</b></dt> 
<dd>The <b>idx</b> argument is invalid or <b>info</b> is <b>NULL</b> or <b>size</b> is not zero.</dd> 
<dt><b>PFMLIB_ERR_NOTSUPP</b></dt> 
<dd>The requested <b>os</b> is not detected or supported.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
