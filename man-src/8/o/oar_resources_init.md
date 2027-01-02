---
title: "oar_resources_init(8)"
name: "oar_resources_init"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oar_resources_init/"
description: "oar_resources_init – Connect to a list of hosts to gather system information and create the corresponding OAR resources."
---

<p>oar_resources_init – Connect to a list of hosts to gather system information and create the corresponding OAR resources.</p> <h2>SYNOPSIS</h2>
<pre><code>oar_resource_init [options] &lt;hostfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Hosts are read one per line from <b>hostfile</b> (must be readable by the oar user) or STDIN if <b>hostfile</b> is -.</p>
<p>The &quot;oar-node&quot; service must be started on all hosts (<b>oar_resources_init</b> connects to hosts on OAR's dedicated SSH service).</p>
<p>The command can either just generate a script (allowing modification before execution), or directly run the OAR commands (oarnodesetting and oarproperty).</p>
<p>The following OAR resource hierarchy is assumed:</p>

<p>host &gt; cpu &gt; core</p>
<p>If the <b>-t</b> option is set, it adds the thread level:</p>

<p>host &gt; cpu &gt; core &gt; thread</p>
<p>The mem property is set along with the hierarchy.</p>
<p>If the <b>-m</b> option is set, it adds the numa level and numamem property. Beware that the numa hierarchy level may differ from machine to machine.</p>
<p>If the <b>-g</b> option is set, it adds the gpu level and gpudevice property. Information for the gpu hierarchy and gpudevice property is however not populated: It can be completed by editing manually the generated script.</p>
<p>Other properties can also be added in the generated script.</p>
<p>After the execution of the script, other <b>oarnodesetting</b> can still be used to change the resource properties.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Create the thread hierarchy level (HyperThreading/SMT).</dd> 
<dt><b>-n</b></dt> 
<dd>Create the numa hierarchy level and numamem properties.</dd> 
<dt><b>-g</b></dt> 
<dd>Create the gpu hierarchy level and gpudevice properties (but not populated).</dd> 
<dt><b>-o</b> [file]</dt> 
<dd>Script filename.</dd> 
<dt><b>-x</b></dt> 
<dd>Execute the script at the end and remove it.</dd> 
<dt><b>-y</b></dt> 
<dd>Assume &quot;yes&quot; as answer to all prompts and run non-interactively.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the generated script.</dd> 
<dt><b>-e</b> [path]</dt> 
<dd>Path to the ssh command.</dd> 
<dt><b>-s</b> [path]</dt> 
<dd>Path to the oarnodesetting command.</dd> 
<dt><b>-p</b> [path]</dt> 
<dd>Path to the oarproperty command.</dd> 
<dt><b>-c</b> [path]</dt> 
<dd>Path to the oar.conf file.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable the debug mode for the parsing of hwloc's output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command usage.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>oarnodesetting</b>(8), <b>oarproperty</b>(8), <b>oar_resources_add</b>(8), <b>oarremoveresource</b>(8), <b><a href="/docs/linux/man/1-lstopo/">lstopo</a></b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2025 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
