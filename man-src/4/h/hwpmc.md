---
title: "hwpmc(4)"
name: "hwpmc"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hwpmc/"
description: "hwpmc – Hardware Performance Monitoring Counter support"
---

<p><code>hwpmc</code> – Hardware Performance Monitoring Counter support</p> <h2>SYNOPSIS</h2>
<p>options HWPMC_HOOKS device hwpmc</p><p>Additionally, for i386 systems: device apic</p><h2>DESCRIPTION</h2>
<p>The <code>hwpmc</code> driver virtualizes the hardware performance monitoring facilities in modern CPUs and provides support for using these facilities from user level processes.</p>
<p>The driver supports multi-processor systems.</p>
<p>PMCs are allocated using the <code>PMC_OP_PMCALLOCATE</code> request. A successful <code>PMC_OP_PMCALLOCATE</code> request will return a handle to the requesting process. Subsequent operations on the allocated PMC use this handle to denote the specific PMC. A process that has successfully allocated a PMC is termed an “owner process”.</p>
<p>PMCs may be allocated with process or system scope.</p>
<dl> 
<dt><i>Process-scope</i></dt> 
<dd>The PMC is active only when a thread belonging to a process it is attached to is scheduled on a CPU.</dd> 
<dt><i>System-scope</i></dt> 
<dd>The PMC operates independently of processes and measures hardware events for the system as a whole.</dd>
</dl>
<p>PMCs may be allocated for counting or for sampling:</p>
<dl> 
<dt><i>Counting</i></dt> 
<dd>In counting modes, the PMCs count hardware events. These counts are retrievable using the <code>PMC_OP_PMCREAD</code> system call on all architectures. Some architectures offer faster methods of reading these counts.</dd> 
<dt><i>Sampling</i></dt> 
<dd>In sampling modes, the PMCs are configured to sample the CPU instruction pointer (and optionally to capture the call chain leading up to the sampled instruction pointer) after a configurable number of hardware events have been observed. Instruction pointer samples and call chain records are usually directed to a log file for subsequent analysis.</dd>
</dl>
<p>Scope and operational mode are orthogonal; a PMC may thus be configured to operate in one of the following four modes:</p>
<dl> 
<dt>Process-scope, counting</dt> 
<dd>These PMCs count hardware events whenever a thread in their attached process is scheduled on a CPU. These PMCs normally count from zero, but the initial count may be set using the <code>PMC_OP_SETCOUNT</code> operation. Applications can read the value of the PMC anytime using the <code>PMC_OP_PMCRW</code> operation.</dd> 
<dt>Process-scope, sampling</dt> 
<dd>These PMCs sample the target processes instruction pointer after they have seen the configured number of hardware events. The PMCs only count events when a thread belonging to their attached process is active. The desired frequency of sampling is set using the <code>PMC_OP_SETCOUNT</code> operation prior to starting the PMC. Log files are configured using the <code>PMC_OP_CONFIGURELOG</code> operation.</dd> 
<dt>System-scope, counting</dt> 
<dd>These PMCs count hardware events seen by them independent of the processes that are executing. The current count on these PMCs can be read using the <code>PMC_OP_PMCRW</code> request. These PMCs normally count from zero, but the initial count may be set using the <code>PMC_OP_SETCOUNT</code> operation.</dd> 
<dt>System-scope, sampling</dt> 
<dd>These PMCs will periodically sample the instruction pointer of the CPU they are allocated on, and will write the sample to a log for further processing. The desired frequency of sampling is set using the <code>PMC_OP_SETCOUNT</code> operation prior to starting the PMC. Log files are configured using the <code>PMC_OP_CONFIGURELOG</code> operation. <p>System-wide statistical sampling can only be enabled by a process with super-user privileges.</p> </dd>
</dl>
<p>Processes are allowed to allocate as many PMCs as the hardware and current operating conditions permit. Processes may mix allocations of system-wide and process-private PMCs. Multiple processes may be using PMCs simultaneously.</p>
<p>Allocated PMCs are started using the <code>PMC_OP_PMCSTART</code> operation, and stopped using the <code>PMC_OP_PMCSTOP</code> operation. Stopping and starting a PMC is permitted at any time the owner process has a valid handle to the PMC.</p>
<p>Process-private PMCs need to be attached to a target process before they can be used. Attaching a process to a PMC is done using the <code>PMC_OP_PMCATTACH</code> operation. An already attached PMC may be detached from its target process using the converse <code>PMC_OP_PMCDETACH</code> operation. Issuing a <code>PMC_OP_PMCSTART</code> operation on an as yet unattached PMC will cause it to be attached to its owner process. The following rules determine whether a given process may attach a PMC to another target process:</p>
<ul> <li>A non-jailed process with super-user privileges is allowed to attach to any other process in the system.</li> <li>Other processes are only allowed to attach to targets that they would be able to attach to for debugging (as determined by p_candebug(9)).</li>
</ul>
<p>PMCs are released using <code>PMC_OP_PMCRELEASE</code>. After a successful <code>PMC_OP_PMCRELEASE</code> operation the handle to the PMC will become invalid.</p> <h3>Modifier Flags</h3>
<p>The <code>PMC_OP_PMCALLOCATE</code> operation supports the following flags that modify the behavior of an allocated PMC:</p>
<dl> 
<dt><code>PMC_F_CALLCHAIN</code></dt> 
<dd>This modifier informs sampling PMCs to record a callchain when capturing a sample. The maximum depth to which call chains are recorded is specified by the <var>kern.hwpmc.callchaindepth</var> kernel tunable.</dd> 
<dt><code>PMC_F_DESCENDANTS</code></dt> 
<dd>This modifier is valid only for a PMC being allocated in process-private mode. It signifies that the PMC will track hardware events for its target process and the target's current and future descendants.</dd> 
<dt><code>PMC_F_KGMON</code></dt> 
<dd>This modifier is valid only for a PMC being allocated in system-wide sampling mode. It signifies that the PMC's sampling interrupt is to be used to drive kernel profiling via kgmon(8). This functionality is currently unimplemented.</dd> 
<dt><code>PMC_F_LOG_PROCCSW</code></dt> 
<dd>This modifier is valid only for a PMC being allocated in process-private mode. When this modifier is present, at every context switch, <code>hwpmc</code> will log a record containing the number of hardware events seen by the target process when it was scheduled on the CPU.</dd> 
<dt><code>PMC_F_LOG_PROCEXIT</code></dt> 
<dd>This modifier is valid only for a PMC being allocated in process-private mode. With this modifier present, <code>hwpmc</code> will maintain per-process counts for each target process attached to a PMC. At process exit time, a record containing the target process' PID and the accumulated per-process count for that process will be written to the configured log file.</dd>
</dl>
<p>Modifiers <code>PMC_F_LOG_PROCEXIT</code> and <code>PMC_F_LOG_PROCCSW</code> may be used in combination with modifier <code>PMC_F_DESCENDANTS</code> to track the behavior of complex pipelines of processes. PMCs with modifiers <code>PMC_F_LOG_PROCEXIT</code> and <code>PMC_F_LOG_PROCCSW</code> cannot be started until their owner process has configured a log file.</p> <h3>Signals</h3>
<p>The <code>hwpmc</code> driver may deliver signals to processes that have allocated PMCs:</p>
<dl> 
<dt><code>SIGIO</code></dt> 
<dd>A <code>PMC_OP_PMCRW</code> operation was attempted on a process-private PMC that does not have attached target processes.</dd> 
<dt><code>SIGBUS</code></dt> 
<dd>The <code>hwpmc</code> driver is being unloaded from the kernel.</dd>
</dl> <h3>PMC ROW DISPOSITIONS</h3>
<p>A PMC row is defined as the set of PMC resources at the same hardware address in the CPUs in a system. Since process scope PMCs need to move between CPUs following their target threads, allocation of a process scope PMC reserves all PMCs in a PMC row for use only with process scope PMCs. Accordingly a PMC row will be in one of the following dispositions:</p>
<dl> 
<dt><code>PMC_DISP_FREE</code></dt> 
<dd>Hardware counters in this row are free and may be use to satisfy either of system scope or process scope allocation requests.</dd> 
<dt><code>PMC_DISP_THREAD</code></dt> 
<dd>Hardware counters in this row are in use by process scope PMCs and are only available for process scope allocation requests.</dd> 
<dt><code>PMC_DISP_STANDALONE</code></dt> 
<dd>Some hardware counters in this row have been administratively disabled or are in use by system scope PMCs. Non-disabled hardware counters in such a row may be used for satisfying system scope allocation requests. No process scope PMCs will use hardware counters in this row.</dd>
</dl> <h2>PROGRAMMING API</h2>
<p>The recommended way for application programs to use the facilities of the <code>hwpmc</code> driver is using the API provided by the pmc(3) library.</p>
<p>The <code>hwpmc</code> driver operates using a system call number that is dynamically allotted to it when it is loaded into the kernel.</p>
<p>The <code>hwpmc</code> driver supports the following operations:</p>
<dl> 
<dt><code>PMC_OP_CONFIGURELOG</code></dt> 
<dd>Configure a log file for PMCs that require a log file. The <code>hwpmc</code> driver will write log data to this file asynchronously. If it encounters an error, logging will be stopped and the error code encountered will be saved for subsequent retrieval by a <code>PMC_OP_FLUSHLOG</code> request.</dd> 
<dt><code>PMC_OP_FLUSHLOG</code></dt> 
<dd>Transfer buffered log data inside <code>hwpmc</code> to a configured output file. This operation returns to the caller after the write operation has returned. The returned error code reflects any pending error state inside <code>hwpmc</code>.</dd> 
<dt><code>PMC_OP_GETCPUINFO</code></dt> 
<dd>Retrieve information about the highest possible CPU number for the system, and the number of hardware performance monitoring counters available per CPU.</dd> 
<dt><code>PMC_OP_GETDRIVERSTATS</code></dt> 
<dd>Retrieve module statistics (for analyzing the behavior of <code>hwpmc</code> itself).</dd> 
<dt><code>PMC_OP_GETMODULEVERSION</code></dt> 
<dd>Retrieve the version number of API.</dd> 
<dt><code>PMC_OP_GETPMCINFO</code></dt> 
<dd>Retrieve information about the current state of the PMCs on a given CPU.</dd> 
<dt><code>PMC_OP_PMCADMIN</code></dt> 
<dd>Set the administrative state (i.e., whether enabled or disabled) for the hardware PMCs managed by the <code>hwpmc</code> driver. The invoking process needs to possess the <code>PRIV_PMC_MANAGE</code> privilege.</dd> 
<dt><code>PMC_OP_PMCALLOCATE</code></dt> 
<dd>Allocate and configure a PMC. On successful allocation, a handle to the PMC (a 32 bit value) is returned.</dd> 
<dt><code>PMC_OP_PMCATTACH</code></dt> 
<dd>Attach a process mode PMC to a target process. The PMC will be active whenever a thread in the target process is scheduled on a CPU. <p>If the <code>PMC_F_DESCENDANTS</code> flag had been specified at PMC allocation time, then the PMC is attached to all current and future descendants of the target process.</p> </dd> 
<dt><code>PMC_OP_PMCDETACH</code></dt> 
<dd>Detach a PMC from its target process.</dd> 
<dt><code>PMC_OP_PMCRELEASE</code></dt> 
<dd>Release a PMC.</dd> 
<dt><code>PMC_OP_PMCRW</code></dt> 
<dd>Read and write a PMC. This operation is valid only for PMCs configured in counting modes.</dd> 
<dt><code>PMC_OP_SETCOUNT</code></dt> 
<dd>Set the initial count (for counting mode PMCs) or the desired sampling rate (for sampling mode PMCs).</dd> 
<dt><code>PMC_OP_PMCSTART</code></dt> 
<dd>Start a PMC.</dd> 
<dt><code>PMC_OP_PMCSTOP</code></dt> 
<dd>Stop a PMC.</dd> 
<dt><code>PMC_OP_WRITELOG</code></dt> 
<dd>Insert a timestamped user record into the log file.</dd>
</dl> <h3>i386 Specific API</h3>
<p>Some i386 family CPUs support the RDPMC instruction which allows a user process to read a PMC value without needing to invoke a <code>PMC_OP_PMCRW</code> operation. On such CPUs, the machine address associated with an allocated PMC is retrievable using the <code>PMC_OP_PMCX86GETMSR</code> system call.</p>
<dl> 
<dt><code>PMC_OP_PMCX86GETMSR</code></dt> 
<dd>Retrieve the MSR (machine specific register) number associated with the given PMC handle. <p>The PMC needs to be in process-private mode and allocated without the <code>PMC_F_DESCENDANTS</code> modifier flag, and should be attached only to its owner process at the time of the call.</p> </dd>
</dl> <h3>amd64 Specific API</h3>
<p>AMD64 CPUs support the RDPMC instruction which allows a user process to read a PMC value without needing to invoke a <code>PMC_OP_PMCRW</code> operation. The machine address associated with an allocated PMC is retrievable using the <code>PMC_OP_PMCX86GETMSR</code> system call.</p>
<dl> 
<dt><code>PMC_OP_PMCX86GETMSR</code></dt> 
<dd>Retrieve the MSR (machine specific register) number associated with the given PMC handle. <p>The PMC needs to be in process-private mode and allocated without the <code>PMC_F_DESCENDANTS</code> modifier flag, and should be attached only to its owner process at the time of the call.</p> </dd>
</dl> <h2>SYSCTL VARIABLES AND LOADER TUNABLES</h2>
<p>The behavior of <code>hwpmc</code> is influenced by the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) and loader(8) tunables:</p>
<dl> 
<dt><var>kern.hwpmc.callchaindepth</var> (integer, read-only)</dt> 
<dd>The maximum number of call chain records to capture per sample. The default is 8.</dd> 
<dt><var>kern.hwpmc.debugflags</var> (string, read-write)</dt> 
<dd>(Only available if the <code>hwpmc</code> driver was compiled with <code>-DDEBUG</code>.) Control the verbosity of debug messages from the <code>hwpmc</code> driver.</dd> 
<dt><var>kern.hwpmc.hashsize</var> (integer, read-only)</dt> 
<dd>The number of rows in the hash tables used to keep track of owner and target processes. The default is 16.</dd> 
<dt><var>kern.hwpmc.logbuffersize</var> (integer, read-only)</dt> 
<dd>The size in kilobytes of each log buffer used by <code>hwpmc</code>'s logging function. The default buffer size is 4KB.</dd> 
<dt><var>kern.hwpmc.mtxpoolsize</var> (integer, read-only)</dt> 
<dd>The size of the spin mutex pool used by the PMC driver. The default is 32.</dd> 
<dt><var>kern.hwpmc.nbuffers</var> (integer, read-only)</dt> 
<dd>The number of log buffers used by <code>hwpmc</code> for logging. The default is 64.</dd> 
<dt><var>kern.hwpmc.nsamples</var> (integer, read-only)</dt> 
<dd>The number of entries in the per-CPU ring buffer used during sampling. The default is 512.</dd> 
<dt><var>security.bsd.unprivileged_syspmcs</var> (boolean, read-write)</dt> 
<dd>If set to non-zero, allow unprivileged processes to allocate system-wide PMCs. The default value is 0.</dd> 
<dt><var>security.bsd.unprivileged_proc_debug</var> (boolean, read-write)</dt> 
<dd>If set to 0, the <code>hwpmc</code> driver will only allow privileged processes to attach PMCs to other processes.</dd>
</dl>
<p>These variables may be set in the kernel environment using kenv(1) before <code>hwpmc</code> is loaded.</p> <h2>IMPLEMENTATION NOTES</h2> <h3>SMP Symmetry</h3>
<p>The kernel driver requires all physical CPUs in an SMP system to have identical performance monitoring counter hardware.</p> <h3>Sparse CPU Numbering</h3>
<p>On platforms that sparsely number CPUs and which support hot-plugging of CPUs, requests that specify non-existent or disabled CPUs will fail with an error. Applications allocating system-scope PMCs need to be aware of the possibility of such transient failures.</p> <h3>x86 TSC Handling</h3>
<p>Historically, on the x86 architecture, FreeBSD has permitted user processes running at a processor CPL of 3 to read the TSC using the RDTSC instruction. The <code>hwpmc</code> driver preserves this behavior.</p> <h3>Intel P4/HTT Handling</h3>
<p>On CPUs with HTT support, Intel P4 PMCs are capable of qualifying only a subset of hardware events on a per-logical CPU basis. Consequently, if HTT is enabled on a system with Intel Pentium P4 PMCs, then the <code>hwpmc</code> driver will reject allocation requests for process-private PMCs that request counting of hardware events that cannot be counted separately for each logical CPU.</p> <h3>Intel Pentium-Pro Handling</h3>
<p>Writing a value to the PMC MSRs found in Intel Pentium-Pro style PMCs (found in Intel Pentium Pro, Pentium II, Pentium III, Pentium M and Celeron processors) will replicate bit 31 of the value being written into the upper 8 bits of the MSR, bringing down the usable width of these PMCs to 31 bits. For process-virtual PMCs, the <code>hwpmc</code> driver implements a workaround in software and makes the corrected 64 bit count available via the <code>PMC_OP_RW</code> operation. Processes that intend to use RDPMC instructions directly or that intend to write values larger than 2^31 into these PMCs with <code>PMC_OP_RW</code> need to be aware of this hardware limitation.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>hwpmc: [class/npmc/capabilities]...</dt> 
<dd>Announce the presence of <var>npmc</var> PMCs of class <var>class</var>, with capabilities described by bit string <var>capabilities</var>.</dd> 
<dt>hwpmc: kernel version (0x%x) does not match module version (0x%x).</dt> 
<dd>The module loading process failed because a version mismatch was detected between the currently executing kernel and the module being loaded.</dd> 
<dt>hwpmc: this kernel has not been compiled with 'options HWPMC_HOOKS'.</dt> 
<dd>The module loading process failed because the currently executing kernel was not configured with the required configuration option <code>HWPMC_HOOKS</code>.</dd> 
<dt>hwpmc: tunable hashsize=%d must be greater than zero.</dt> 
<dd>A negative value was supplied for tunable <var>kern.hwpmc.hashsize</var>.</dd> 
<dt>hwpmc: tunable logbuffersize=%d must be greater than zero.</dt> 
<dd>A negative value was supplied for tunable <var>kern.hwpmc.logbuffersize</var>.</dd> 
<dt>hwpmc: tunable nlogbuffers=%d must be greater than zero.</dt> 
<dd>A negative value was supplied for tunable <var>kern.hwpmc.nlogbuffers</var>.</dd> 
<dt>hwpmc: tunable nsamples=%d out of range.</dt> 
<dd>The value for tunable <var>kern.hwpmc.nsamples</var> was negative or greater than 65535.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>The <code>hwpmc</code> driver is currently under development. The API and ABI documented in this manual page may change in the future. The recommended method of accessing this driver is using the pmc(3) API.</p> <h2>ERRORS</h2>
<p>A command issued to the <code>hwpmc</code> driver may fail with the following errors:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>Helper process creation failed for a <code>PMC_OP_CONFIGURELOG</code> request due to a temporary resource shortage in the kernel.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A <code>PMC_OP_CONFIGURELOG</code> operation was requested while an existing log was active.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A DISABLE operation was requested using the <code>PMC_OP_PMCADMIN</code> request for a set of hardware resources currently in use for process-private PMCs.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A <code>PMC_OP_PMCADMIN</code> operation was requested on an active system mode PMC.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A <code>PMC_OP_PMCATTACH</code> operation was requested for a target process that already had another PMC using the same hardware resources attached to it.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A <code>PMC_OP_PMCRW</code> request writing a new value was issued on a PMC that was active.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A <code>PMC_OP_PMCSETCOUNT</code> request was issued on a PMC that was active.</dd> 
<dt>[<code>EDOOFUS</code>]</dt> 
<dd>A <code>PMC_OP_PMCSTART</code> operation was requested without a log file being configured for a PMC allocated with <code>PMC_F_LOG_PROCCSW</code> and <code>PMC_F_LOG_PROCEXIT</code> modifiers.</dd> 
<dt>[<code>EDOOFUS</code>]</dt> 
<dd>A <code>PMC_OP_PMCSTART</code> operation was requested on a system-wide sampling PMC without a log file being configured.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>A <code>PMC_OP_PMCATTACH</code> request was reissued for a target process that already is the target of this PMC.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>A bad address was passed in to the driver.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid PMC handle was specified.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid CPU number was passed in for a <code>PMC_OP_GETPMCINFO</code> operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A <code>PMC_OP_CONFIGURELOG</code> request to de-configure a log file was issued without a log file being configured.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A <code>PMC_OP_FLUSHLOG</code> request was issued without a log file being configured.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid CPU number was passed in for a <code>PMC_OP_PMCADMIN</code> operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid operation request was passed in for a <code>PMC_OP_PMCADMIN</code> operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid PMC ID was passed in for a <code>PMC_OP_PMCADMIN</code> operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A suitable PMC matching the parameters passed in to a <code>PMC_OP_PMCALLOCATE</code> request could not be allocated.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid PMC mode was requested during a <code>PMC_OP_PMCALLOCATE</code> request.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid CPU number was specified during a <code>PMC_OP_PMCALLOCATE</code> request.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A CPU other than <code>PMC_CPU_ANY</code> was specified in a <code>PMC_OP_PMCALLOCATE</code> request for a process-private PMC.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A CPU number of <code>PMC_CPU_ANY</code> was specified in a <code>PMC_OP_PMCALLOCATE</code> request for a system-wide PMC.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>pm_flags</var> argument to an <code>PMC_OP_PMCALLOCATE</code> request contained unknown flags.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>(On Intel Pentium 4 CPUs with HTT support) A <code>PMC_OP_PMCALLOCATE</code> request for a process-private PMC was issued for an event that does not support counting on a per-logical CPU basis.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A PMC allocated for system-wide operation was specified with a <code>PMC_OP_PMCATTACH</code> or <code>PMC_OP_PMCDETACH</code> request.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>pm_pid</var> argument to a <code>PMC_OP_PMCATTACH</code> or <code>PMC_OP_PMCDETACH</code> request specified an illegal process ID.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A <code>PMC_OP_PMCDETACH</code> request was issued for a PMC not attached to the target process.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Argument <var>pm_flags</var> to a <code>PMC_OP_PMCRW</code> request contained illegal flags.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A <code>PMC_OP_PMCX86GETMSR</code> operation was requested for a PMC not in process-virtual mode, or for a PMC that is not solely attached to its owner process, or for a PMC that was allocated with flag <code>PMC_F_DESCENDANTS</code>.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A <code>PMC_OP_WRITELOG</code> request was issued for an owner process without a log file configured.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The system was not able to allocate kernel memory.</dd> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>(On i386 and amd64 architectures) A <code>PMC_OP_PMCX86GETMSR</code> operation was requested for hardware that does not support reading PMCs directly with the RDPMC instruction.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>A <code>PMC_OP_GETPMCINFO</code> operation was requested for an absent or disabled CPU.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>A <code>PMC_OP_PMCALLOCATE</code> operation specified allocation of a system-wide PMC on an absent or disabled CPU.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>A <code>PMC_OP_PMCSTART</code> or <code>PMC_OP_PMCSTOP</code> request was issued for a system-wide PMC that was allocated on a CPU that is currently absent or disabled.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>A <code>PMC_OP_PMCALLOCATE</code> request was issued for PMC capabilities not supported by the specified PMC class.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>(i386 architectures) A sampling mode PMC was requested on a CPU lacking an APIC.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A <code>PMC_OP_PMCADMIN</code> request was issued by a process without super-user privilege or by a jailed super-user process.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A <code>PMC_OP_PMCATTACH</code> operation was issued for a target process that the current process does not have permission to attach to.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>(i386 and amd64 architectures) A <code>PMC_OP_PMCATTACH</code> operation was issued on a PMC whose MSR has been retrieved using <code>PMC_OP_PMCX86GETMSR</code>.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>A process issued a PMC operation request without having allocated any PMCs.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>A process issued a PMC operation request after the PMC was detached from all of its target processes.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>A <code>PMC_OP_PMCATTACH</code> or <code>PMC_OP_PMCDETACH</code> request specified a non-existent process ID.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The target process for a <code>PMC_OP_PMCDETACH</code> operation is not being monitored by <code>hwpmc</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kenv(1), pmc(3), pmclog(3), kgmon(8), kldload(8), pmccontrol(8), pmcstat(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), kproc_create(9), p_candebug(9)</p> <h2>HISTORY</h2>
<p>The <code>hwpmc</code> driver first appeared in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>hwpmc</code> driver was written by Joseph Koshy &lt;<a href="mailto:jkoshy@FreeBSD.org">jkoshy@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The driver samples the state of the kernel's logical processor support at the time of initialization (i.e., at module load time). On CPUs supporting logical processors, the driver could misbehave if logical processors are subsequently enabled or disabled while the driver is active.</p>
<p>On the i386 architecture, the driver requires that the local APIC on the CPU be enabled for sampling mode to be supported. Many single-processor motherboards keep the APIC disabled in BIOS; on such systems <code>hwpmc</code> will not support sampling PMCs.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>PMCs may be used to monitor the actual behavior of the system on hardware. In situations where this constitutes an undesirable information leak, the following options are available:</p>
<ol> <li>Set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunable <var>security.bsd.unprivileged_syspmcs</var> to 0. This ensures that unprivileged processes cannot allocate system-wide PMCs and thus cannot observe the hardware behavior of the system as a whole. This tunable may also be set at boot time using loader(8), or with kenv(1) prior to loading the <code>hwpmc</code> driver into the kernel.</li> <li>Set the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunable <var>security.bsd.unprivileged_proc_debug</var> to 0. This will ensure that an unprivileged process cannot attach a PMC to any process other than itself and thus cannot observe the hardware behavior of other processes with the same credentials.</li>
</ol>
<p>System administrators should note that on IA-32 platforms FreeBSD makes the content of the IA-32 TSC counter available to all processes via the RDTSC instruction.</p>
