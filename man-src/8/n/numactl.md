---
title: "numactl(8)"
name: "numactl"
section: "8"
letter: "n"
url: "/docs/linux/man/8-numactl/"
description: "numactl – Control NUMA policy for processes or shared memory"
---

<p>numactl – Control NUMA policy for processes or shared memory</p> <h2>SYNOPSIS</h2>
<pre><code>numactl [ --all ] [ --balancing ] [
    --interleave nodes ] [ --weighted-interleave nodes ] [
    --preferred node ] [ --preferred-many nodes ] [ --membind
    nodes ] [ --cpunodebind nodes ] [ --physcpubind cpus ] [
    --localalloc ] [--] command {arguments ...}
  
  numactl --show
  
  numactl --hardware [--cpu-compress]
  
  numactl --version
  
  numactl [ --huge ] [ --offset offset ] [ --shmmode
    shmmode ] [ --length length ] [ --strict ]
  
  [ --shmid id ] --shm shmkeyfile | --file tmpfsfile
  
  [ --touch ] [ --dump ] [ --dump-nodes ] memory policy</code></pre><h2>DESCRIPTION</h2>
<p><b>numactl</b> runs processes with a specific NUMA scheduling or memory placement policy. The policy is set for command and inherited by all of its children. In addition it can set persistent policy for shared memory segments or files.</p>
<p>Use -- before command if using command options that could be confused with numactl options.</p>
<p><i>nodes</i> may be specified as N,N,N or N-N or N,N-N or N-N,N-N and so forth. Relative <i>nodes</i> may be specified as +N,N,N or +N-N or +N,N-N and so forth. The + indicates that the node numbers are relative to the process' set of allowed nodes in its current cpuset. A !N-N notation indicates the inverse of N-N, in other words all nodes except N-N. If used with + notation, specify !+N-N. When <i>same</i> is specified the previous nodemask specified on the command line is used. all means all nodes in the current cpuset.</p>
<p>Instead of a number a node can also be:</p>
<table> <tr> <td>netdev:DEV</td> <td>The node connected to network device DEV.</td> </tr> <tr> <td>file:PATH </td> <td>The node the block device of PATH.</td> </tr> <tr> <td>ip:HOST </td> <td>The node of the network device of HOST</td> </tr> <tr> <td>block:PATH</td> <td>The node of block device PATH</td> </tr> <tr> <td>pci:[seg:]bus:dev[:func]</td> <td>The node of a PCI device.</td> </tr>
</table>
<p>Note that block resolves the kernel block device names only for udev names in /dev use <i>file:</i></p>
<dl> 
<dt>Policy settings are:</dt> 
 
<dt><b>--all, -a</b></dt> 
<dd>Unset default cpuset awareness, so user can use all possible CPUs/nodes for following policy settings.</dd> 
<dt><b>--interleave=nodes, -i nodes</b></dt> 
<dd>Set a memory interleave policy. Memory will be allocated using round robin on <i>nodes.</i> When memory cannot be allocated on the current interleave target fall back to other nodes. Multiple nodes may be specified on --interleave, --membind and --cpunodebind.</dd> 
<dt><b>--weighted-interleave=nodes, -w nodes</b></dt> 
<dd>Set a weighted memory interleave policy. Memory will be allocated using the weighted ratio for each node, which can be read from <i>/sys/kernel/mm/mempolicy/weighted_interleave/node*.</i> When memory cannot be allocated on the current interleave target fall back to other nodes.</dd> 
<dt><b>--membind=nodes, -m nodes</b></dt> 
<dd>Only allocate memory from nodes. Allocation will fail when there is not enough memory available on these nodes. <i>nodes</i> may be specified as noted above.</dd> 
<dt><b>--cpunodebind=nodes, -N nodes</b></dt> 
<dd>Only execute <i>command</i> on the CPUs of <i>nodes.</i> Note that nodes may consist of multiple CPUs. <i>nodes</i> may be specified as noted above.</dd> 
<dt><b>--physcpubind=cpus, -C cpus</b></dt> 
<dd>Only execute <i>process</i> on <i>cpus.</i> This accepts cpu numbers as shown in the <i>processor</i> fields of <i>/proc/cpuinfo,</i> or relative cpus as in relative to the current cpuset. You may specify &quot;all&quot;, which means all cpus in the current cpuset. Physical <i>cpus</i> may be specified as N,N,N or N-N or N,N-N or N-N,N-N and so forth. Relative <i>cpus</i> may be specified as +N,N,N or +N-N or +N,N-N and so forth. The + indicates that the cpu numbers are relative to the process' set of allowed cpus in its current cpuset. A !N-N notation indicates the inverse of N-N, in other words all cpus except N-N. If used with + notation, specify !+N-N.</dd> 
<dt><b>--localalloc, -l</b></dt> 
<dd>Try to allocate on the current node of the process, but if memory cannot be allocated there fall back to other nodes.</dd> 
<dt><b>--preferred=node, -p node</b></dt> 
<dd>Preferably allocate memory on <i>node,</i> but if memory cannot be allocated there fall back to other nodes. This option takes only a single node number. Relative notation may be used.</dd> 
<dt><b>--balancing, -b</b></dt> 
<dd>Enable Linux kernel NUMA balancing for the process if it is supported by kernel. This should only be used with <i>--membind, -m</i> only, otherwise ignored.</dd> 
<dt><b>--preferred-many=nodes, -P nodes</b></dt> 
<dd>Preferably allocate memory on <i>nodes,</i> but if memory cannot be allocated there fall back to other nodes. This option takes a mask of preferred nodes where the closest node to local is considered most preferred. Relative notation may be used.</dd> 
<dt><b>--show, -s</b></dt> 
<dd>Show NUMA policy settings of the current process.</dd> 
<dt><b>--hardware, -H</b></dt> 
<dd>Show inventory of available nodes on the system. When the <b>--cpu-compress</b> option is set show cpu ranges. This is not default not break any existing scripts.</dd> 
<dt>Numactl can set up policy for a SYSV shared memory segment or a file in shmfs/hugetlbfs.</dt> 
 
<dt><b>--version</b></dt> 
<dd>print the version of the numactl package and exit.</dd> 
<dt>The following policy settings are persistent and will be used by</dt> 
<dd>all mappings from that shared memory. The order of options matters here. The specification must at least include either of <i>--shm,</i> <i>--shmid,</i> <i>--file</i> to specify the shared memory segment or file and a memory policy like described above ( <i>--interleave,</i> <i>--localalloc,</i> <i>--preferred,</i> <i>--preferred-many,</i> <i>--membind</i> ).</dd> 
<dt><b>--huge</b></dt> 
<dd>When creating a SYSV shared memory segment use huge pages. Only valid before --shmid or --shm</dd> 
<dt><b>--offset</b></dt> 
<dd>Specify offset into the shared memory segment. Default 0. Valid units are <i>m</i> (for MB), <i>g</i> (for GB), <i>k</i> (for KB), otherwise it specifies bytes.</dd> 
<dt><b>--strict</b></dt> 
<dd>Give an error when a page in the policied area in the shared memory segment already was faulted in with a conflicting policy. Default is to silently ignore this.</dd> 
<dt><b>--shmmode shmmode</b></dt> 
<dd>Only valid before --shmid or --shm When creating a shared memory segment set it to numeric mode <i>shmmode.</i></dd> 
<dt><b>--length length</b></dt> 
<dd>Apply policy to <i>length</i> range in the shared memory segment or make the segment length long Default is to use the remaining length Required when a shared memory segment is created and specifies the length of the new segment then. Valid units are <i>m</i> (for MB), <i>g</i> (for GB), <i>k</i> (for KB), otherwise it specifies bytes.</dd> 
<dt><b>--shmid id</b></dt> 
<dd>Create or use a shared memory segment with numeric ID <i>id</i></dd> 
<dt><b>--shm shmkeyfile</b></dt> 
<dd>Create or use a shared memory segment, with the ID generated using <i><a href="/docs/linux/man/3-ftok/">ftok</a>(3)</i> from shmkeyfile</dd> 
<dt><b>--file tmpfsfile</b></dt> 
<dd>Set policy for a file in tmpfs or hugetlbfs</dd> 
<dt><b>--touch</b></dt> 
<dd>Touch pages to enforce policy early. Default is to not touch them, the policy is applied when an applications maps and accesses a page.</dd> 
<dt><b>--dump</b></dt> 
<dd>Dump policy in the specified range.</dd> 
<dt><b>--dump-nodes</b></dt> 
<dd>Dump all nodes of the specific range (very verbose!)</dd> 
<dt>Valid node specifiers</dt> 
<dd> <table> <tr> <td>all</td> <td>All nodes</td> </tr> <tr> <td>number</td> <td>Node number</td> </tr> <tr> <td>number1{,number2}</td> <td>Node number1 and Node number2</td> </tr> <tr> <td>number1-number2</td> <td>Nodes from number1 to number2</td> </tr> <tr> <td>! nodes</td> <td>Invert selection of the following specification.</td> </tr> </table> </dd>
</dl> <h2>EXAMPLES</h2>
<p>numactl --physcpubind=+0-4,8-12 myapplic arguments Run myapplic on cpus 0-4 and 8-12 of the current cpuset.</p>
<p>numactl --interleave=all bigdatabase arguments Run big database with its memory interleaved on all CPUs.</p>
<p>numactl --weighted-interleave=all bigdatabase arguments Run big database with its memory interleaved with weighted ratio on all CPUs.</p>
<p>numactl --cpunodebind=0 --membind=0,1 process Run process on node 0 with memory allocated on node 0 and 1.</p>
<p>numactl --cpunodebind=0 --membind=0,1 -- process -l Run process as above, but with an option (-l) that would be confused with a numactl option.</p>
<p>numactl --cpunodebind=0 --balancing --membind=0,1 process Run process on node 0 with memory allocated on node 0 and 1. Optimize the page placement with Linux kernel NUMA balancing mechanism if possible.</p>
<p>numactl --cpunodebind=netdev:eth0 --membind=netdev:eth0 network-server Run network-server on the node of network device eth0 with its memory also in the same node.</p>
<p>numactl --preferred=1 numactl --show Set preferred node 1 and show the resulting state.</p>
<p>numactl --preferred-many=0x3 numactl --show Set preferred nodes 1 and 2, and show the resulting state.</p>
<p>numactl --length 1g --shm /tmp/shmkey --interleave=all Interleave all of the sysv shared memory region of size 1g specified by /tmp/shmkey over all nodes.</p>
<p>Place a tmpfs file on 2 nodes: <br/> numactl --membind=2 dd if=/dev/zero of=/dev/shm/A bs=1M count=1024 <br/> numactl --membind=3 dd if=/dev/zero of=/dev/shm/A seek=1024 bs=1M count=1024</p>

<p>numactl --localalloc /dev/shm/file Reset the policy for the shared memory file <i>file</i> to the default localalloc policy.</p> <h2>NOTES</h2>
<p>Requires a NUMA policy aware kernel.</p>
<p>Command is not executed using a shell. If you want to use shell metacharacters in the child use sh -c as wrapper.</p>
<p>Setting policy for a hugetlbfs file does currently not work because it cannot be extended by truncate.</p>
<p>Shared memory segments larger than numactl's address space cannot be completely policied. This could be a problem on 32bit architectures. Changing it piece by piece may work.</p>
<p>The old <i>--cpubind</i> which accepts node numbers, not cpu numbers, is deprecated and replaced with the new <i>--cpunodebind</i> and <i>--physcpubind</i> options.</p>
 <h2>FILES</h2>
<p><i>/proc/cpuinfo</i> for the listing of active CPUs. See <i><a href="/docs/linux/man/5-proc/">proc</a>(5)</i> for details.</p>
<p><i>/sys/devices/system/node/node*/numastat</i> for NUMA memory hit statistics.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2002,2004 Andi Kleen, SuSE Labs. numactl and the demo programs are under the GNU General Public License, v.2</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a>(2)</i> , <i><a href="/docs/linux/man/2-get_mempolicy/">get_mempolicy</a>(2)</i> , <i><a href="/docs/linux/man/2-mbind/">mbind</a>(2)</i> , <i><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a>(2)</i> , <i><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a>(2)</i> , <i><a href="/docs/linux/man/5-proc/">proc</a>(5)</i> , <i><a href="/docs/linux/man/3-ftok/">ftok</a>(3)</i> , <i><a href="/docs/linux/man/2-shmat/">shmat</a>(2)</i> , <i><a href="/docs/linux/man/8-migratepages/">migratepages</a>(8)</i></p>
