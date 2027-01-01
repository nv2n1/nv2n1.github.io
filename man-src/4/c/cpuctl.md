---
title: "cpuctl(4)"
name: "cpuctl"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cpuctl/"
description: "cpuctl – cpuctl pseudo device"
---

<p><code>cpuctl</code> – cpuctl pseudo device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device cpuctl</p><p>Alternatively, to load the driver as a module at boot time, place the following in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>cpuctl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The special device /dev/cpuctl presents interface to the system CPU. It provides functionality to retrieve CPUID information, read/write machine specific registers (MSR) and perform CPU firmware updates.</p>
<p>For each CPU present in the system, the special device /dev/cpuctl%d with the appropriate index will be created. For multicore CPUs such a special device will be created for each core.</p>
<p>Currently, only i386 and amd64 processors are supported.</p> <h2>IOCTL INTERFACE</h2>
<p>All of the supported operations are invoked using the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call. Currently, the following ioctls are defined:</p>
<dl> 
<dt><code>CPUCTL_RDMSR</code> <var>cpuctl_msr_args_t *args</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>CPUCTL_WRMSR</code> <var>cpuctl_msr_args_t *args</var></dt> 
<dd>Read/write CPU machine specific register. The <var>cpuctl_msr_args_t</var> structure is defined in <code>&lt;sys/cpuctl.h&gt;</code> as: <pre>typedef struct {
	int		msr;	/* MSR to read */
	uint64_t	data;
} cpuctl_msr_args_t;</pre> </dd> 
<dt><code>CPUCTL_MSRSBIT</code> <var>cpuctl_msr_args_t *args</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>CPUCTL_MSRCBIT</code> <var>cpuctl_msr_args_t *args</var></dt> 
<dd>Set/clear MSR bits according to the mask given in the <var>data</var> field.</dd> 
<dt><code>CPUCTL_CPUID</code> <var>cpuctl_cpuid_args_t *args</var></dt> 
<dd>Retrieve CPUID information. Arguments are supplied in the following structure: <pre>typedef struct {
	int		level;		/* CPUID level */
	uint32_t	data[4];
} cpuctl_cpuid_args_t;</pre> It is equivalent to the <code>CPUCTL_CPUID_COUNT</code> request with <var>level_type</var> set to 0.</dd> 
<dt><code>CPUCTL_CPUID_COUNT</code> <var>cpuctl_cpuid_count_args_t *args</var></dt> 
<dd>Retrieve CPUID information. Arguments are supplied in the following structure: <pre>typedef struct {
	int		level;		/* CPUID level */
	int		level_type;	/* CPUID level type */
	uint32_t	data[4];
} cpuctl_cpuid_count_args_t;</pre> The <var>level</var> field indicates the CPUID level to retrieve, it is loaded into the <var>%eax</var> register before the CPUID instruction is executed, The <var>level_type</var> field indicates the CPUID level type to retrieve, it is loaded into the <var>%ecx</var> register. <p>The <var>data</var> field is used to store the received CPUID data. That is, <var>data[0]</var> contains the value of <var>%eax</var> register after the CPUID instruction is executed, <var>data[1]</var> is for <var>%ebx</var>, <var>data[2]</var> for <var>%ecx</var>, and <var>data[3]</var> for <var>%edx</var>.</p> </dd> 
<dt><code>CPUCTL_UPDATE cpuctl_update_args_t *args</code></dt> 
<dd>Update CPU firmware (microcode). The structure is defined in <code>&lt;sys/cpuctl.h&gt;</code> as: <pre>typedef struct {
	void	*data;
	size_t	size;
} cpuctl_update_args_t;</pre> <p>The <var>data</var> field should point to the firmware image of size <var>size</var>.</p> </dd>
</dl>
<p>For additional information refer to cpuctl.h.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/cpuctl</dt> <dd style="width: auto;"> </dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>The operation requested is not supported by the device (e.g., unsupported architecture or the CPU is disabled).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Incorrect request was supplied, or microcode image is not correct.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>No physical memory was available to complete the request.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The firmware image address points outside the process address space.</dd>
</dl> <h2>SEE ALSO</h2>
<p>hwpmc(4), cpucontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>cpuctl</code> driver first appeared in FreeBSD 7.2.</p> <h2>AUTHORS</h2>
<p>The <code>cpuctl</code> module and this manual page were written by Stanislav Sedov &lt;<a href="mailto:stas@FreeBSD.org">stas@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Yes, probably, report if any.</p>
