---
title: "xlcpupool.cfg(5)"
name: "xlcpupool-cfg"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xlcpupool-cfg/"
description: "xlcpupool.cfg – XL Cpupool Configuration File Syntax"
---

<p>xlcpupool.cfg – XL Cpupool Configuration File Syntax</p> <h2>SYNOPSIS</h2>
<pre><code> /etc/xen/xlcpupool</code></pre><h2>DESCRIPTION</h2>
<p>To create a Cpupool with xl requires the provision of a cpupool config file. Typically these live in `/etc/xen/CPUPOOL.cfg` where CPUPOOL is the name of the cpupool.</p> <h2>SYNTAX</h2>
<p>A cpupool config file consists of a series of &quot;KEY=VALUE&quot; pairs.</p>
<p>A value &quot;VALUE&quot; is one of:</p>
<dl> 
<dt><b>&quot;STRING&quot;</b></dt> 
<dd>A string, surrounded by either single or double quotes.</dd> 
<dt><b>NUMBER</b></dt> 
<dd>A number, in either decimal, octal (using a 0 prefix) or hexadecimal (using an &quot;0x&quot; prefix).</dd> 
<dt><b>[ VALUE, VALUE, ... ]</b></dt> 
<dd>A list of &quot;VALUES&quot; of the above types. Lists are homogeneous and are not nested.</dd>
</dl>
<p>The semantics of each &quot;KEY&quot; defines which form of &quot;VALUE&quot; is required.</p> <h2>OPTIONS</h2> <h3>Mandatory Configuration Items</h3>
<p>The following key is mandatory for any cpupool:</p>
<dl> 
<dt><b>name=&quot;NAME&quot;</b></dt> 
<dd>Specifies the name of the cpupool. Names of cpupools existing on a single host must be unique.</dd>
</dl> <h3>Optional Configuration Items</h3>
<p>The following options apply to guests of any type.</p>
<dl> 
<dt><b>sched=&quot;SCHED&quot;</b></dt> 
<dd>Specifies the scheduler which is used for the cpupool. Valid values for &quot;SCHED&quot; are:</dd>
</dl> <dl> 
<dt><b>credit</b></dt> 
<dd>the credit scheduler</dd> 
<dt><b>credit2</b></dt> 
<dd>the credit2 scheduler</dd> 
<dt><b>rtds</b></dt> 
<dd>the RTDS scheduler</dd>
</dl> <p>The default scheduler is the one used for &quot;Pool-0&quot; specified as boot parameter of the hypervisor.</p> <dl> 
<dt><b>nodes=&quot;NODES&quot;</b></dt> 
<dd>Specifies the cpus of the NUMA-nodes given in &quot;NODES&quot; (an integer or a list of integers) to be member of the cpupool. The free cpus in the specified nodes are allocated in the new cpupool.</dd> 
<dt><b>cpus=&quot;CPU-LIST&quot;</b></dt> 
<dd>Specifies the cpus that will be member of the cpupool. All the specified cpus must be free, or creation will fail. &quot;CPU-LIST&quot; may be specified as follows:</dd>
</dl> <dl> 
<dt>[&quot;2&quot;, &quot;3&quot;, &quot;5&quot;]</dt> 
<dd>means that cpus 2,3,5 will be member of the cpupool.</dd> 
<dt>&quot;0-3,5,^1&quot;</dt> 
<dd>means that cpus 0,2,3 and 5 will be member of the cpupool. A &quot;node:&quot; or &quot;nodes:&quot; modifier can be used. E.g., &quot;0,node:1,nodes:2-3,^10-13&quot; means that pcpus 0, plus all the cpus of NUMA nodes 1,2,3 with the exception of cpus 10,11,12,13 will be members of the cpupool.</dd>
</dl> <p>If neither <b>nodes</b> nor <b>cpus</b> are specified only the first free cpu found will be allocated in the new cpupool.</p> <h2>FILES</h2>
<p><i>/etc/xen/CPUPOOL.cfg</i></p> <h2>BUGS</h2>
<p>This document is a work in progress and contains items which require further documentation and which are generally incomplete (marked with XXX). However all options are included here whether or not they are fully documented.</p>
<p>Patches to improve incomplete items (or any other item) would be gratefully received on the xen-devel@lists.xenproject.org mailing list. Please see &lt;https://wiki.xenproject.org/wiki/Submitting_Xen_Project_Patches&gt; for information on how to submit a patch to Xen.</p>
