---
title: "papi_component_info_t(3)"
name: "papi_component_info_t"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_component_info_t/"
description: "PAPI_component_info_t"
---

<p>PAPI_component_info_t</p> <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>char name [128] char short_name [64] char description [128] char version [64] char support_version [64] char kernel_version [64] char disabled_reason [1024] int disabled char partially_disabled_reason [1024] int partially_disabled int initialized int CmpIdx int num_cntrs int num_mpx_cntrs int num_preset_events int num_native_events int default_domain int available_domains int default_granularity int available_granularities int hardware_intr_sig int component_type char * pmu_names [80] int reserved [8] unsigned int hardware_intr:1 unsigned int precise_intr:1 unsigned int posix1b_timers:1 unsigned int kernel_profile:1 unsigned int kernel_multiplex:1 unsigned int fast_counter_read:1 unsigned int fast_real_timer:1 unsigned int fast_virtual_timer:1 unsigned int attach:1 unsigned int attach_must_ptrace:1 unsigned int cntr_umasks:1 unsigned int cpu:1 unsigned int inherit:1 unsigned int reserved_bits:19</p><h2>Field Documentation</h2> <h3>unsigned int PAPI_component_info_t::attach</h3>
<p>Supports attach</p> <h3>unsigned int PAPI_component_info_t::attach_must_ptrace</h3>
<p>Attach must first ptrace and stop the thread/process</p> <h3>int PAPI_component_info_t::available_domains</h3>
<p>Available domains</p> <h3>int PAPI_component_info_t::available_granularities</h3>
<p>Available granularities</p> <h3>int PAPI_component_info_t::CmpIdx</h3>
<p>Index into the vector array for this component; set at init time</p> <h3>unsigned int PAPI_component_info_t::cntr_umasks</h3>
<p>counters have unit masks</p> <h3>int PAPI_component_info_t::component_type</h3>
<p>Type of component</p> <h3>unsigned int PAPI_component_info_t::cpu</h3>
<p>Supports specifying cpu number to use with event set</p> <h3>int PAPI_component_info_t::default_domain</h3>
<p>The default domain when this component is used</p> <h3>int PAPI_component_info_t::default_granularity</h3>
<p>The default granularity when this component is used</p> <h3>char PAPI_component_info_t::description[128]</h3>
<p>Description of the component</p> <h3>int PAPI_component_info_t::disabled</h3>
<p>0 if enabled, otherwise error code from initialization</p> <h3>char PAPI_component_info_t::disabled_reason[1024]</h3>
<p>Reason for failure of initialization</p> <h3>unsigned int PAPI_component_info_t::fast_counter_read</h3>
<p>Supports a user level PMC read instruction</p> <h3>unsigned int PAPI_component_info_t::fast_real_timer</h3>
<p>Supports a fast real timer</p> <h3>unsigned int PAPI_component_info_t::fast_virtual_timer</h3>
<p>Supports a fast virtual timer</p> <h3>unsigned int PAPI_component_info_t::hardware_intr</h3>
<p>hw overflow intr, does not need to be emulated in software</p> <h3>int PAPI_component_info_t::hardware_intr_sig</h3>
<p>Signal used by hardware to deliver PMC events</p> <h3>unsigned int PAPI_component_info_t::inherit</h3>
<p>Supports child processes inheriting parents counters</p> <h3>int PAPI_component_info_t::initialized</h3>
<p>Component is ready to use</p> <h3>unsigned int PAPI_component_info_t::kernel_multiplex</h3>
<p>In kernel multiplexing</p> <h3>unsigned int PAPI_component_info_t::kernel_profile</h3>
<p>Has kernel profiling support (buffered interrupts or sprofil-like)</p> <h3>char PAPI_component_info_t::kernel_version[64]</h3>
<p>Version of the kernel PMC support driver</p> <h3>char PAPI_component_info_t::name[128]</h3>
<p>Name of the component we're using</p> <h3>int PAPI_component_info_t::num_cntrs</h3>
<p>Number of hardware counters the component supports</p> <h3>int PAPI_component_info_t::num_mpx_cntrs</h3>
<p>Number of hardware counters the component or PAPI can multiplex supports</p> <h3>int PAPI_component_info_t::num_native_events</h3>
<p>Number of native events the component supports</p> <h3>int PAPI_component_info_t::num_preset_events</h3>
<p>Number of preset events the component supports</p> <h3>int PAPI_component_info_t::partially_disabled</h3>
<p>1 if component is partially disabled, 0 otherwise</p> <h3>char PAPI_component_info_t::partially_disabled_reason[1024]</h3>
<p>Reason for partial initialization</p> <h3>char* PAPI_component_info_t::pmu_names[80]</h3>
<p>list of pmu names supported by this component</p> <h3>unsigned int PAPI_component_info_t::posix1b_timers</h3>
<p>Using POSIX 1b interval timers (timer_create) instead of setitimer</p> <h3>unsigned int PAPI_component_info_t::precise_intr</h3>
<p>Performance interrupts happen precisely</p> <h3>char PAPI_component_info_t::short_name[64]</h3>
<p>Short name of component, to be prepended to event names</p> <h3>char PAPI_component_info_t::support_version[64]</h3>
<p>Version of the support library</p> <h3>char PAPI_component_info_t::version[64]</h3>
<p>Version of this component</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>
