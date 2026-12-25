---
title: "nvme-dim(1)"
name: "nvme-dim"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-dim/"
description: "nvme-dim – Send Discovery Information Management command to one or more Discovery Controllers."
---

<p>nvme-dim – Send Discovery Information Management command to one or more Discovery Controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme dim [--task=&lt;task&gt; | -t &lt;task&gt;] [--nqn=&lt;nqn&gt; | -n &lt;nqn&gt;]
                        [--device=&lt;device&gt; | -d &lt;device&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Send Discovery Information Management (DIM) command to one or more Discovery Controllers. The DIM command allows performing two types of tasks: register or deregister.</p>
<p>The DIM command is used to explicitly register with Discovery Controllers (DC), especially with Central Discovery Controllers (CDC). CDCs maintain a database (DB) of all the Hosts and Storage Subsystems in a network. The register task is used to add a host to the CDC’s DB. The deregister task is used to remove a host from the CDC’s DB.</p>
<p>During a register operation the host will send mandatory information such as the Host’s NQN and ID, as well as the Host’s hostname and the Operating System’s version that it is running on. There is also an optional Host Symbolic Name that can be registered with the CDC.</p>
<p>This command can only be applied to existing DC connections previously created with the nvme-discover(1) command using the --persistent option.</p> <h2>OPTIONS</h2>
<p>-t &lt;task&gt;, --task &lt;task&gt;</p>
<p>The task to perform: &quot;register&quot; or &quot;deregister&quot;.</p>
<p>-n &lt;subnqn&gt;, --nqn &lt;nqn&gt;</p>
<p>The DIM command will be sent to the Discovery Controller (DC) matching this NQN. A list of comma-separated NQNs can be supplied to apply the command to more than one DC.</p>
<p>-d &lt;device&gt;, --device &lt;device&gt;</p>
<p>The DIM command will be sent to the Discovery Controllers (DC) associated with this NVMe device handle. A list of comma-separated device handles can be supplied to apply the command to more than one DC.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Register with the Central Discovery Controller (CDC) named nqn.1988-11.com.dell:SFSS:1:20220118125153e8:</p> <pre># nvme dim --task=register --nqn=nqn.1988-11.com.dell:SFSS:1:20220118125153e8</pre> 
<p>•Deregister from Central Discovery Controller (CDC) associated with nvme4</p> <pre># nvme dim --task=deregister --device=nvme4</pre> <h2>SEE ALSO</h2>
<p>nvme-discover(1)</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
