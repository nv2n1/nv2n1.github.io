---
title: "cpu_id_t(3)"
name: "cpu_id_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_id_t/"
description: "cpu_id_t – This contains the recognized CPU features/info."
---

<p>cpu_id_t – This contains the recognized CPU features/info.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcpuid.h&gt;</code></pre><h3>Data Fields</h3><p>cpu_architecture_t architecture cpu_feature_level_t feature_level char vendor_str [VENDOR_STR_MAX] char brand_str [BRAND_STR_MAX] cpu_vendor_t vendor uint8_t flags [CPU_FLAGS_MAX] int32_t family int32_t model int32_t stepping int32_t ext_family int32_t ext_model union { struct x86_id_t x86 struct arm_id_t arm }; int32_t num_cores int32_t num_logical_cpus int32_t total_logical_cpus int32_t l1_data_cache int32_t l1_instruction_cache int32_t l2_cache int32_t l3_cache int32_t l4_cache int32_t l1_assoc int32_t l1_data_assoc int32_t l1_instruction_assoc int32_t l2_assoc int32_t l3_assoc int32_t l4_assoc int32_t l1_cacheline int32_t l1_data_cacheline int32_t l1_instruction_cacheline int32_t l2_cacheline int32_t l3_cacheline int32_t l4_cacheline int32_t l1_data_instances int32_t l1_instruction_instances int32_t l2_instances int32_t l3_instances int32_t l4_instances char cpu_codename [CODENAME_STR_MAX] int32_t sse_size uint8_t detection_hints [CPU_HINTS_MAX] struct cpu_sgx_t sgx cpu_affinity_mask_t affinity_mask cpu_purpose_t purpose char technology_node [TECHNOLOGY_STR_MAX]</p><h2>Detailed Description</h2>
<p>This contains the recognized CPU features/info.</p> <h2>Field Documentation</h2> <h3>union { ... } <b>cpu_id_t</b></h3>
<p>contains architecture specific info. Use <b>cpu_id_t::architecture</b> to know which member is valid.</p> <h3><b>cpu_affinity_mask_t</b> cpu_id_t::affinity_mask</h3>
<p>bitmask of the affinity ids this processor type is occupying</p> <h3><b>cpu_architecture_t</b> cpu_id_t::architecture</h3>
<p>contains the CPU architecture ID (e.g. ARCHITECTURE_X86)</p> <h3>char cpu_id_t::brand_str[BRAND_STR_MAX]</h3>
<p>contains the brand string, e.g. 'Intel(R) Xeon(TM) CPU 2.40GHz'</p> <h3>char cpu_id_t::cpu_codename[CODENAME_STR_MAX]</h3>
<p>The brief and human-friendly CPU codename, which was recognized. <br/> Examples:</p>

<pre>+--------+--------+-------+-------+-------+---------------------------------------+-----------------------+
| Vendor | Family | Model | Step. | Cache |       Brand String                    | cpu_id_t.cpu_codename |
+--------+--------+-------+-------+-------+---------------------------------------+-----------------------+
| AMD    |      6 |     8 |     0 |   256 | (not available - will be ignored)     | &quot;K6-2&quot;                |
| Intel  |     15 |     2 |     5 |   512 | &quot;Intel(R) Xeon(TM) CPU 2.40GHz&quot;       | &quot;Xeon (Prestonia)&quot;    |
| Intel  |      6 |    15 |    11 |  4096 | &quot;Intel(R) Core(TM)2 Duo CPU E6550...&quot; | &quot;Conroe (Core 2 Duo)&quot; |
| AMD    |     15 |    35 |     2 |  1024 | &quot;Dual Core AMD Opteron(tm) Proces...&quot; | &quot;Opteron (Dual Core)&quot; |
+--------+--------+-------+-------+-------+---------------------------------------+-----------------------+
</pre> <h3>uint8_t cpu_id_t::detection_hints[CPU_HINTS_MAX]</h3>
<p>contain miscellaneous detection information. Used to test about specifics of certain detected features. See <b>CPU_HINT_*</b> macros below.</p>
<p><b>See also</b></p>
<p>Hints</p> <h3>int32_t cpu_id_t::ext_family</h3>
<p>CPU display ('true') family (computed as BaseFamily[3:0]+ExtendedFamily[7:0])</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::ext_family</b> (prefix member with x86.<b>, e.g. id.x86.ext_family</b>)</p> <h3>int32_t cpu_id_t::ext_model</h3>
<p>CPU display ('true') model (computed as (ExtendedModel[3:0]&lt;&lt;4) + BaseModel[3:0]) For detailed discussion about what BaseModel / ExtendedModel / Model are, see Github issue #150.</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::ext_model</b> (prefix member with x86.<b>, e.g. id.x86.ext_model</b>)</p> <h3>int32_t cpu_id_t::family</h3>
<p>CPU family (BaseFamily[3:0])</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::family</b> (prefix member with x86.<b>, e.g. id.x86.family</b>)</p> <h3><b>cpu_feature_level_t</b> cpu_id_t::feature_level</h3>
<p>contains the CPU feature level, also know as microarchitecture levels (x86) and architecture version (ARM)</p> <h3>uint8_t cpu_id_t::flags[CPU_FLAGS_MAX]</h3>
<p>contain CPU flags. Used to test for features. See the <b>CPU_FEATURE_*</b> macros below.</p>
<p><b>See also</b></p>
<p>Features</p> <h3>int32_t cpu_id_t::l1_assoc</h3>
<p>Cache associativity for the L1 data cache. -1 if undetermined</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>cpu_id_t::l1_data_assoc</b></p> <h3>int32_t cpu_id_t::l1_cacheline</h3>
<p>Cache-line size for L1 data cache. -1 if undetermined</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>cpu_id_t::l1_data_cacheline</b></p> <h3>int32_t cpu_id_t::l1_data_assoc</h3>
<p>Cache associativity for the L1 data cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l1_data_cache</h3>
<p>L1 data cache size in KB. Could be zero, if the CPU lacks cache. If the size cannot be determined, it will be -1.</p> <h3>int32_t cpu_id_t::l1_data_cacheline</h3>
<p>Cache-line size for L1 data cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l1_data_instances</h3>
<p>Number of L1 data cache instances. -1 if undetermined</p> <h3>int32_t cpu_id_t::l1_instruction_assoc</h3>
<p>Cache associativity for the L1 instruction cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l1_instruction_cache</h3>
<p>L1 instruction cache size in KB. Could be zero, if the CPU lacks cache. If the size cannot be determined, it will be -1.</p>
<p><b>Note</b></p>
<p>On some Intel CPUs, whose instruction cache is in fact a trace cache, the size will be expressed in K uOps.</p> <h3>int32_t cpu_id_t::l1_instruction_cacheline</h3>
<p>Cache-line size for L1 instruction cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l1_instruction_instances</h3>
<p>Number of L1 instruction cache instances. -1 if undetermined</p> <h3>int32_t cpu_id_t::l2_assoc</h3>
<p>Cache associativity for the L2 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l2_cache</h3>
<p>L2 cache size in KB. Could be zero, if the CPU lacks L2 cache. If the size of the cache could not be determined, it will be -1</p> <h3>int32_t cpu_id_t::l2_cacheline</h3>
<p>Cache-line size for L2 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l2_instances</h3>
<p>Number of L2 cache instances. -1 if undetermined</p> <h3>int32_t cpu_id_t::l3_assoc</h3>
<p>Cache associativity for the L3 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l3_cache</h3>
<p>L3 cache size in KB. Zero on most systems</p> <h3>int32_t cpu_id_t::l3_cacheline</h3>
<p>Cache-line size for L3 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l3_instances</h3>
<p>Number of L3 cache instances. -1 if undetermined</p> <h3>int32_t cpu_id_t::l4_assoc</h3>
<p>Cache associativity for the L4 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l4_cache</h3>
<p>L4 cache size in KB. Zero on most systems</p> <h3>int32_t cpu_id_t::l4_cacheline</h3>
<p>Cache-line size for L4 cache. -1 if undetermined</p> <h3>int32_t cpu_id_t::l4_instances</h3>
<p>Number of L4 cache instances. -1 if undetermined</p> <h3>int32_t cpu_id_t::model</h3>
<p>CPU model (BaseModel[3:0])</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::model</b> (prefix member with x86.<b>, e.g. id.x86.model</b>)</p> <h3>int32_t cpu_id_t::num_cores</h3>
<p>Number of CPU cores on the current processor</p> <h3>int32_t cpu_id_t::num_logical_cpus</h3>
<p>Number of logical processors on the current processor. Could be more than the number of physical cores, e.g. when the processor has HyperThreading.</p> <h3><b>cpu_purpose_t</b> cpu_id_t::purpose</h3>
<p>processor type purpose, relevant in case of hybrid CPU (e.g. PURPOSE_PERFORMANCE)</p> <h3>struct <b>cpu_sgx_t</b> cpu_id_t::sgx</h3>
<p>contains information about SGX features if the processor, if present</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::sgx</b> (prefix member with x86.<b>, e.g. id.x86.sgx</b>)</p> <h3>int32_t cpu_id_t::sse_size</h3>
<p>SSE execution unit size (64 or 128; -1 if N/A)</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::sse_size</b> (prefix member with x86.<b>, e.g. id.x86.sse_size</b>)</p> <h3>int32_t cpu_id_t::stepping</h3>
<p>CPU stepping</p>
<p><b>Deprecated</b></p>
<p>replaced by <b>x86_id_t::stepping</b> (prefix member with x86.<b>, e.g. id.x86.stepping</b>)</p> <h3>char cpu_id_t::technology_node[TECHNOLOGY_STR_MAX]</h3>
<p>contains the technology node string, e.g. '32 nm'</p> <h3>int32_t cpu_id_t::total_logical_cpus</h3>
<p>The total number of logical processors. The same value is available through <b>cpuid_get_total_cpus</b>.</p>
<p>This is num_logical_cpus * {total physical processors in the system} (but only on a real system, under a VM this number may be lower).</p>
<p>If you're writing a multithreaded program and you want to run it on all CPUs, this is the number of threads you need.</p>
<p><b>Note</b></p>
<p>in a VM, this will exactly match the number of CPUs set in the VM's configuration.</p> <h3><b>cpu_vendor_t</b> cpu_id_t::vendor</h3>
<p>contains the recognized CPU vendor</p> <h3>char cpu_id_t::vendor_str[VENDOR_STR_MAX]</h3>
<p>contains the CPU vendor string, e.g. 'GenuineIntel'</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libcpuid from the source code.</p>
