---
title: "chmem(8)"
name: "chmem"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chmem/"
description: "chmem – configure memory"
---

<p>chmem – configure memory</p> <h2>SYNOPSIS</h2>
<pre><code>chmem [-h] [-V] [-v]
    [-c|-e|-d|-g]
    [SIZE|RANGE|-b BLOCKRANGE] [-z
    ZONE] [-m MEMMAP-ON-MEMORY]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chmem</b> command sets a particular size or range of memory online or offline.</p>

<p>•Specify <i>SIZE</i> as &lt;size&gt;[m|M|g|G]. With m or M, &lt;size&gt; specifies the memory size in MiB (1024 x 1024 bytes). With g or G, &lt;size&gt; specifies the memory size in GiB (1024 x 1024 x 1024 bytes). The default unit is MiB.</p>

<p>•Specify <i>RANGE</i> in the form 0x&lt;start&gt;-0x&lt;end&gt; as shown in the output of the <b><a href="/docs/linux/man/1-lsmem/">lsmem</a></b>(1) command. &lt;start&gt; is the hexadecimal address of the first byte and &lt;end&gt; is the hexadecimal address of the last byte in the memory range.</p>

<p>•Specify <i>BLOCKRANGE</i> in the form &lt;first&gt;-&lt;last&gt; or &lt;block&gt; as shown in the output of the <b><a href="/docs/linux/man/1-lsmem/">lsmem</a></b>(1) command. &lt;first&gt; is the number of the first memory block and &lt;last&gt; is the number of the last memory block in the memory range. Alternatively a single block can be specified. <i>BLOCKRANGE</i> requires the <b>--blocks</b> option.</p>

<p>•Specify <i>ZONE</i> as the name of a memory zone, as shown in the output of the <b>lsmem -o +ZONES</b> command. The output shows one or more valid memory zones for each memory range. If multiple zones are shown, then the memory range currently belongs to the first zone. By default, <b>chmem</b> will set memory online to the zone Movable, if this is among the valid zones. This default can be changed by specifying the <b>--zone</b> option with another valid zone. For memory ballooning, it is recommended to select the zone Movable for memory online and offline, if possible. Memory in this zone is much more likely to be able to be offlined again, but it cannot be used for arbitrary kernel allocations, only for migratable pages (e.g., anonymous and page cache pages). Use the <b>--help</b> option to see all available zones.</p>

<p>•Specify <i>MEMMAP-ON-MEMORY</i> as 1 or 0. A value of 1 allocates hotplug metadata (such as the struct pages array) from the hotplug memory itself, enabling hot-add operations even under memory pressure and without requiring additional system memory to do so. A value of 0 stores hotplugged memory metadata in regular system memory, which helps avoid issues related to fragmentation of continuous physical memory across memory blocks. The value can only be set when the memory block is in a deconfigured state, and <b>--memmap-on-memory</b> is valid only with <b>--configure</b>. If not specified, and if supported, <b>chmem</b> uses the default value shown in <b>lsmem</b> output.</p>
<p>The <b>--enable</b> option configures the memory, if this is supported by the architecture. If configuring memory is not supported by the architecture, <b>--enable</b> still brings the memory online.</p>
<p>The <b>--disable</b> option brings the memory offline and performs an optional deconfigure step if this is supported by the architecture.</p>
<p>The <b>--configure</b> option requests memory from the hypervisor without bringing it online, when supported by the architecture, allowing explicit control and use of <b>--memmap-on-memory</b>.</p>
<p>The <b>--deconfigure</b> option returns memory resources to the hypervisor if supported by the architecture.</p>
<p><i>SIZE</i> and <i>RANGE</i> must be aligned to the Linux memory block size, as shown in the output of the <b><a href="/docs/linux/man/1-lsmem/">lsmem</a></b>(1) command.</p>
<p>Setting memory online can fail for various reasons. On virtualized systems it can fail if the hypervisor does not have enough memory left, for example because memory was overcommitted. Setting memory offline can fail if Linux cannot free the memory. If only part of the requested memory can be set online or offline, a message tells you how much memory was set online or offline instead of the requested amount.</p>
<p>When setting memory online or when configuring memory, <b>chmem</b> starts with the lowest memory block numbers. When setting memory offline or deconfiguring memory, <b>chmem</b> starts with the highest memory block numbers.</p> <h2>ARCHITECTURE</h2>
<p>•s390 architecture:</p>
<p><i>MEMMAP-ON-MEMORY</i>: For memory blocks configured online at boot, the default value is 0 because they are added without memmap-on-memory support. Memory added dynamically at runtime uses the default value displayed in <b>lsmem</b> output.</p> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--blocks</b></p>
<p>Use a <i>BLOCKRANGE</i> parameter instead of <i>RANGE</i> or <i>SIZE</i> for the <b>--enable</b> and <b>--disable</b> options.</p>
<p><b>-c</b>, <b>--configure</b></p>
<p>Set the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory to be configured.</p>
<p><b>-d</b>, <b>--disable</b></p>
<p>Set the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory offline.</p>
<p><b>-e</b>, <b>--enable</b></p>
<p>Set the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory online.</p>
<p><b>-g</b>, <b>--deconfigure</b></p>
<p>Set the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory to be deconfigured.</p>
<p><b>-m</b>, <b>--memmap-on-memory</b></p>
<p>Select memmap-on-memory for the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory. This option is valid only with <b>--configure</b>.</p>
<p><b>-z</b>, <b>--zone</b></p>
<p>Select the memory <i>ZONE</i> where to set the specified <i>RANGE</i>, <i>SIZE</i>, or <i>BLOCKRANGE</i> of memory online or offline. By default, memory will be set online to the zone Movable, if possible.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose mode. Causes <b>chmem</b> to print debugging messages about its progress.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>chmem</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>failure</p>
<p><b>64</b></p>
<p>partial success</p> <h2>EXAMPLES</h2>
<p><b>chmem --enable 1024</b></p>
<p>This command requests 1024 MiB of memory to be set online.</p>
<p><b>chmem -e 2g</b></p>
<p>This command requests 2 GB of memory to be brought online and, if supported by the architecture, configures the memory beforehand.</p>
<p><b>chmem --disable 0x00000000e4000000-0x00000000f3ffffff</b></p>
<p>This command takes the memory range from 0x00000000e4000000 to 0x00000000f3ffffff offline and deconfigures it if supported by the architecture.</p>
<p><b>chmem -b -d 10</b></p>
<p>This command takes memory block number 10 offline.</p>
<p><b>chmem -b -c 10 -m 1</b></p>
<p>This command configures memory block 10 with  <i>MEMMAP-ON-MEMORY</i> set. The block must be in a deconfigured state.</p>
<p><b>chmem -b -c 10</b></p>
<p>This command configures memory block 10 with the default <i>MEMMAP-ON-MEMORY</i> setting. The default value is displayed in <b>lsmem --output-all</b>. The block must be in a deconfigured state.</p>
<p><b>chmem -b -g 10</b></p>
<p>This command deconfigures memory block 10. The block must be offline.</p>
<p><b>chmem -d 5g</b></p>
<p>This command takes 5 GB of memory offline and deconfigures it if supported by the architecture. Blocks that are already offline but still configured are skipped and must be explicitly deconfigured with <b>--deconfigure</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsmem/">lsmem</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>chmem</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
