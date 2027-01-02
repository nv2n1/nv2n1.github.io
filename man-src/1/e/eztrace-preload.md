---
title: "eztrace.preload(1)"
name: "eztrace-preload"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eztrace-preload/"
description: "eztrace.preload – performance analysis tool"
---

<p>eztrace.preload – performance analysis tool</p> <h2>SYNOPSIS</h2>
<pre><code>eztrace.preload [OPTION] COMMAND_LINE</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND_LINE and generate an execution trace.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Run eztrace.old with gdb</dd> 
<dt>-e</dt> 
<dd>Show environment</dd> 
<dt>-p</dt> 
<dd>PadicoTM mode</dd> 
<dt>-m</dt> 
<dd>MPI mode</dd> 
<dt>-t [plugin1 plugin2 ... pluginN]</dt> 
<dd>Select a list of plugins</dd> 
<dt>-o DIRECTORY</dt> 
<dd>Select the output DIRECTORY</dd> 
<dt>-l DIRECTORY</dt> 
<dd>Add DIRECTORY to the list of directories in which eztrace search for plugins</dd> 
<dt>-f</dt> 
<dd>Enable EZTRACE_FLUSH</dd> 
<dt>-?</dt> 
<dd>Display this help and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ eztrace.preload -t &quot;memory pthread&quot; ./my_program param1 param2</p>
<p>For MPI programs: <br/> $ mpirun -np 2 `eztrace.preload -m ./my_program` param1 param2</p> <h2>SEE ALSO</h2>
<p>eztrace(1), eztrace_cc(1), eztrace_avail(1)</p> <h2>BUGS</h2>
<p>eztrace.preload is a fallback launcher for eztrace. It relies on LD_PRELOAD for interception function calls. Thus, it only works for shared libraries.</p> <h2>REPORTING BUGS</h2>
<p>Report eztrace bugs to https://gitlab.com/eztrace/eztrace <br/> EZTrace home page: &lt;https://eztrace.gitlab.io/eztrace&gt;</p> <h2>AUTHOR</h2>
<p>Francois Trahay (francois.trahay@telecom-sudparis.eu)</p>
