---
title: "oar_resources_add(8)"
name: "oar_resources_add"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oar_resources_add/"
description: "oar_resource_add – Yet another helper script to define OAR resources"
---

<p>oar_resource_add – Yet another helper script to define OAR resources</p> <h2>SYNOPSIS</h2>
<pre><code>oar_resource_add -H &lt;# of hosts&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>This tool generates the oarproperty and oarnodesetting commands to create OAR resources following the host / cpu / core (/ thread) hierarchy, possibly with GPU alongside.</p>
<p>REMINDER: Each physical element (each cpu, each core, each thread, each gpu) must have a unique identifier in the OAR resources database. If some resources already exists in the database (e.g. from a previously installed cluster), offsets can be given in the command line or guessed with the auto-offset option, so that identifiers for newly created resources are unique.</p>
<p>This tool is also a good example of how one can create OAR resources using script loops and the oarnodesetting command. If it does not exactly fit your needs, feel free to read the script code and adapt it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b>, <b>--use-threads</b></dt> 
<dd>Use (create) the thread property.</dd> 
<dt><b>-H</b>, <b>--hosts</b> &lt;#&gt;</dt> 
<dd># of hosts.</dd> 
<dt><b>-C</b>, <b>--cpus</b> &lt;#&gt;</dt> 
<dd># of cpu per host.</dd> 
<dt><b>-c</b>, <b>--cores</b> &lt;#&gt;</dt> 
<dd># of core per cpu.</dd> 
<dt><b>-t</b>, <b>--threads</b> &lt;#&gt;</dt> 
<dd># of threads per core.</dd> 
<dt><b>-g</b>, <b>--gpus</b> &lt;#&gt;</dt> 
<dd># of gpus per host. <p>WARNING, not all hardware configurations are supported: For multi-GPU configurations, the # of cores per cpu must be a multiple of the # of gpus per cpu.</p> <p>If not set, no gpu resources is handled.</p> </dd> 
<dt><b>--host-prefix</b> &lt;str&gt;</dt> 
<dd>Hostname prefix (default: &quot;node-&quot;).</dd> 
<dt><b>--host-suffix</b> &lt;str&gt;</dt> 
<dd>Hostname suffix (e.g. &quot;.domain&quot;).</dd> 
<dt><b>--host0</b> &lt;#&gt;</dt> 
<dd>First host id to use.</dd> 
<dt><b>--cpu0</b> &lt;#&gt;</dt> 
<dd>First cpu id to use.</dd> 
<dt><b>--core0</b> &lt;#&gt;</dt> 
<dd>First core id to use.</dd> 
<dt><b>--thread0</b> &lt;#&gt;</dt> 
<dd>First thread id to use.</dd> 
<dt><b>--gpu0</b> &lt;#&gt;</dt> 
<dd>First gpu id to use.</dd> 
<dt><b>--cpusets</b> &lt;#&gt;</dt> 
<dd># of cpusets on host (mainly useful for development purposes when one wants to emulate more cores than systems really have).</dd> 
<dt><b>--cputopo</b> &lt;list|RR&gt;</dt> 
<dd>Provide the topology for the CPUs/cores/threads affinity (see hwloc), given a ordered list of the Linux CPU ids (as used in cpuset.cpus). <p>Or, given the RR value, try to match a round-robin distribution of the core ids, with optionally HyperThreads as well.</p> </dd> 
<dt><b>--gpudevices</b> &lt;#&gt;</dt> 
<dd># of gpudevices on host (mainly useful for development purposes when one wants to emulate more GPUs than systems really have).</dd> 
<dt><b>--gpudevice-prefix</b> &lt;str&gt;</dt> 
<dd>Path prefix to use for the path of the device file of the GPU (e.g.: /dev/nvidia).</dd> 
<dt><b>--gputopo</b> &lt;list&gt;</dt> 
<dd>Provide the topology for the CPUs/GPUs affinity (see hwloc), given a ordered list of the Linux GPU device ids.</dd> 
<dt><b>-A</b>, <b>--append</b> &lt;str&gt;</dt> 
<dd>Append a text string (extra properties).</dd> 
<dt><b>-o</b>, <b>--write-to</b> &lt;file&gt;</dt> 
<dd>Write commands to file.</dd> 
<dt><b>-p</b>, <b>--no-create-properties</b></dt> 
<dd>Do not generate oarproperty commands.</dd> 
<dt><b>-a</b>, <b>--auto-offset</b></dt> 
<dd>Guess the next host/cpu/core/thread/gpu ids to use from the OAR database (unless host0/cpu0/core0/thread0/gpu0 is set). <p>WARNING: properties must already exist in your database or you will get errors.</p> </dd> 
<dt><b>-Y</b>, <b>--yaml</b></dt> 
<dd>Generate YAML output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage.</dd>
</dl> <h2>WARNING</h2>
<p>The oar_resource_add tool does not look at the actual hardware topology of the target machines. Core and GPU device affinity to CPU may not be correct. See the <b>hwloc</b> commands for instance to find out the correct topology and affinity, and use the --cputopo and --gputopo options accordingly.</p> <h2>SEE ALSO</h2>
<p><b>oarnodesetting</b>(8), <b>oarproperty</b>(8), <b>oar_resources_init</b>(8)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2018 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
