---
title: "cset-set(1)"
name: "cset-set"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cset-set/"
description: "cset-set – manage sets of cpus"
---

<p>cset-set – manage sets of cpus</p> <h2>SYNOPSIS</h2>
<pre><code>cset [cset options] set [set options] [args]
cset set --help
cset set
cset set --recurse
cset set --list myset
cset set myset
cset set --recurse --list myset
cset set --cpu 2-5 --mem 0 --set newset
cset set --cpu 2-5 newset
cset set --cpu 1,2,5-7 another_set
cset set --destroy newset
cset set --destroy /mygroup_sets/my_set</code></pre><h2>OPTIONS</h2>
<p>-h, --help</p>
<p>prints the list of options for this command</p>
<p>-l, --list</p>
<p>list the named cpuset(s); if -r is used, will list recursively</p>
<p>-c CPUSPEC, --cpu=CPUSPEC</p>
<p>create or modify cpuset in the specified cpuset with CPUSPEC specification</p>
<p>-m MEMSPEC, --mem=MEMSPEC</p>
<p>specify which memory nodes to assign to the created or modified cpuset</p>
<p>-d, --destroy</p>
<p>destroy specified cpuset</p>
<p>-s CPUSET, --set=CPUSET</p>
<p>specify cpuset name to be acted on</p>
<p>-r, --recurse</p>
<p>do recursive listing, for use with --list</p>
<p>-v, --verbose</p>
<p>prints more detailed output, for the set command, using this flag will not chop listing to fit in 80 columns</p>
<p>--cpu_exclusive</p>
<p>mark this cpuset as owning its CPUs exclusively</p>
<p>--mem_exclusive</p>
<p>mark this cpuset as owning its MEMs exclusively</p> <h2>DESCRIPTION</h2>
<p>This command is used to create, modify, and destroy cpusets. Cpusets form a tree-like structure rooted at the root cpuset which always includes all system CPUs and all system memory nodes.</p>
<p>A cpuset is an organizational unit that defines a group of CPUs and a group of memory nodes where a process or thread (i.e. task) is allowed to run on. For non-NUMA machines, the memory node is always 0 (zero) and cannot be set to anything else. For NUMA machines, the memory node can be set to a similar specification as the CPU definition and will tie those memory nodes to that cpuset. You will usually want the memory nodes that belong to the CPUs defined to be in the same cpuset.</p>
<p>A cpuset can have exclusive right to the CPUs defined in it. This means that only this cpuset can own these CPUs. Similarly, a cpuset can have exclusive right to the memory nodes defined in it. This means that only this cpuset can own these memory nodes.</p>
<p>Cpusets can be specified by name or by path; however, care should be taken when specifying by name if the name is not unique. This tool will generally not let you do destructive things to non-unique cpuset names.</p>
<p>Cpusets are uniquely specified by path. The path starts at where the cpusets filesystem is mounted so you generally do not have to know where that is. For example, so specify a cpuset that is called &quot;two&quot; which is a subset of &quot;one&quot; which in turn is a subset of the root cpuset, use the path &quot;/one/two&quot; regardless of where the cpusets filesystem is mounted.</p>
<p>When specifying CPUs, a so-called CPUSPEC is used. The CPUSPEC will accept a comma-separated list of CPUs and inclusive range specifications. For example, --cpu=1,3,5-7 will assign CPU1, CPU3, CPU5, CPU6, and CPU7 to the specified cpuset.</p>
<p>Note that cpusets follow certain rules. For example, children can only include CPUs that the parents already have. If you do not follow those rules, the kernel cpuset subsystem will not let you create that cpuset. For example, if you create a cpuset that contains CPU3, and then attempt to create a child of that cpuset with a CPU other than 3, you will get an error, and the cpuset will not be active. The error is somewhat cryptic in that it is usually a &quot;Permission denied&quot; error.</p>
<p>Memory nodes are specified with a MEMSPEC in a similar way to the CPUSPEC. For example, --mem=1,3-6 will assign MEM1, MEM3, MEM4, MEM5, and MEM6 to the specified cpuset.</p>
<p>Note that if you attempt to create or modify a cpuset with a memory node specification that is not valid, you may get a cryptic error message, &quot;No space left on device&quot;, and the modification will not be allowed.</p>
<p>When you destroy a cpuset, then the tasks running in that set are moved to the parent of that cpuset. If this is not what you want, then manually move those tasks to the cpuset of your choice with the <i>cset proc</i> command (see <i>cset proc --help</i> for more information).</p> <h3>EXAMPLES</h3>
<p>Create a cpuset with the default memory specification</p>
<p><b># cset set --cpu=2,4,6-8 --set=new_set</b></p><p>This command creates a cpuset called &quot;new_set&quot; located off the root cpuset which holds CPUS 2,4,6,7,8 and node 0 (interleaved) memory. Note that --set is optional, and you can just specify the name for the new cpuset after all arguments.</p>
<p>Create a cpuset that specifies both CPUs and memory nodes</p>
<p><b># cset set --cpu=3 --mem=3 /rad/set_one</b></p><p>Note that this command uses the full path method to specify the name of the new cpuset &quot;/rad/set_one&quot;. It also names the new cpuset implicitly (i.e. no --set option, although you can use that if you want to). If the &quot;set_one&quot; name is unique, you can subsequently refer to is just by that. Memory node 3 is assigned to this cpuset as well as CPU 3.</p><p>The above commands will create the new cpusets, or if they already exist, they will modify them to the new specifications.</p> <h2>LICENSE</h2>
<p>Cpuset is licensed under the GNU GPL V2 only.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Novell Inc.</p> <h2>AUTHOR</h2>
<p>Written by Alex Tsariounov &lt;tsariounov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p>cset(1), cset-proc(1), cset-shield(1)</p>
<p>/usr/share/doc/packages/cpuset/html/tutorial.html</p>
<p><a href="/docs/linux/man/1-taskset/">taskset</a>(1), <a href="/docs/linux/man/1-chrt/">chrt</a>(1)</p>
<p>/usr/src/linux/Documentation/cpusets.txt</p> <h2>AUTHOR</h2>
<p><b>Alex Tsariounov</b> &lt;tsariounov@gmail.com&gt;</p>
<p>Author.</p>
