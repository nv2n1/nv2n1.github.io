---

title: "hwloc-gather-topology(1)"
name: "hwloc-gather-topology"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-gather-topology/"
description: "hwloc-gather-topology – Saves the relevant Linux and x86 topology files and the lstopo textual and XML outputs for later (possibly offline) usage"
---

<p>hwloc-gather-topology – Saves the relevant Linux and x86 topology files and the lstopo textual and XML outputs for later (possibly offline) usage</p> <h2>SYNOPSIS</h2>
<pre><code>hwloc-gather-topology [options]
  &lt;path&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--io</b></dt> 
<dd>Also gather I/O related files. The gathering may be much slower, and the generated archive may be much bigger.</dd> 
<dt><b>--dmi</b></dt> 
<dd>Also gather DMI/SMBIOS related files. The gathering requires root access, and the dmi-sysfs kernel module should be loaded.</dd> 
<dt><b>--dt</b></dt> 
<dd>Also gather Device-Tree CPU files. These files aren't needed for hwloc, but they may be used for debugging what Linux exposes in /sys.</dd> 
<dt><b>--no-cpuid</b></dt> 
<dd>Do not gather x86 CPUID dump using <i>hwloc-gather-cpuid</i>.</dd> 
<dt><b>--keep</b></dt> 
<dd>Keep the temporary copy of dumped files instead of destroying it.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hwloc-gather-topology</b> saves all the relevant topology files into an archive (<b>&lt;path&gt;.tar.bz2</b>), the lstopo output (<b>&lt;path&gt;.output</b>), and the lstopo XML (<b>&lt;path&gt;.xml</b>). The utility for example stores the <b>/proc/cpuinfo</b> file and the entire <b>/sys/devices/system/node/</b> directory tree.</p>
<p>These files can be used later to explore the machine topology offline. Once the tarball has been extracted, it may for instance be given to some hwloc command-line utilities through their <b>--input</b> option. It is also possible to override the default topology that the hwloc library will read by setting the extracted path in the <b>HWLOC_FSROOT</b> environment variable.</p>
<p>The archive and the lstopo textual and XML outputs may also be submitted to hwloc developers to debug issues remotely.</p>
<p><b>hwloc-gather-topology</b> is a Linux specific tool, it is not installed on other operating systems.</p>
<p><b>NOTE:</b> <b>hwloc-gather-topology</b> gathers many hardware details about the platform. The outputs and tarball should not be posted on public lists or websites unless it is clear that they contain no sensitive information.</p>
<p><b>NOTE:</b> The gathering may take several minutes, especially on large nodes.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page.</p> <h2>EXAMPLES</h2>
<p>To store topology information to be used later (possibly on a different host) please run:</p>
<p> <br/> $ hwloc-gather-topology /tmp/myhost</p>
<p>It will store all relevant topology files in the <b>/tmp/myhost.tar.bz2</b> archive, the lstopo output in the <b>/tmp/myhost.output</b> file, and the lstopo XML in the <b>/tmp/myhost.xml</b> file. These files can be transferred on another host for later/offline analysis and/or as the input to various hwloc utilities.</p>
<p>To use these data with hwloc utilities you have to unpack <b>myhost.tar.bz2</b> archive first:</p>
<p> <br/> $ tar jxvf /tmp/myhost.tar.bz2</p>
<p>A new directory named <b>myhost</b> now contains all topology files. Then you ask various hwloc utilities to use this topology instead of the one of the real machine by passing <b>--input myhost</b>. To display the topology just run:</p>
<p> <br/> $ lstopo --input ./myhost</p>
<p>It is not necessary that the topology is extracted in the current directory, absolute or relative paths are also supported:</p>
<p> <br/> $ lstopo --input /path/to/remote/host/extracted/topology/</p>
<p>To see how hwloc would distribute 8 parallel jobs on the original host:</p>
<p> <br/> $ hwloc-distrib --input myhost --single 8</p>
<p>To get the corresponding physical indexes in the previous command:</p>
<p> <br/> $ hwloc-calc --input myhost --po --li -I pu $(hwloc-distrib --input myhost --single 8)</p>
<p>Any program may actually override the default topology with a given archived one even if it does not have a <b>--input</b> option. The <b>HWLOC_FSROOT</b> environment variable should be used to do so:</p>
<p> <br/> $ HWLOC_FSROOT=myhost hwloc-calc --po --li -I pu $(hwloc-distrib --single 8)</p>
<p>All these commands will produce the same output as if executed directly on the host on which the topology information was originally gathered by the <b>hwloc-gather-topology</b> script.</p> <h2>RETURN VALUE</h2>
<p>Upon successful execution, <b>hwloc-gather-topology</b> will exit with the code 0.</p>
<p><b>hwloc-gather-topology</b> will return nonzero exit status if any kind of error occurs, such as (but not limited to) failure to create the archive or output files.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), hwloc-gather-cpuid(1), <a href="/docs/linux/man/1-hwloc-calc/">hwloc-calc</a>(1), <a href="/docs/linux/man/1-hwloc-distrib/">hwloc-distrib</a>(1)</p>
