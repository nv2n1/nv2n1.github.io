---

title: "qemu-system(1)"
name: "qemu-system"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qemu-system/"
description: "qemu – QEMU User Documentation"
---

<p>qemu – QEMU User Documentation</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-system-x86_64 [options] [disk_image]</code></pre><h2>DESCRIPTION</h2>
<p>The QEMU PC System emulator simulates the following peripherals:</p> <ul> <li>i440FX host PCI bridge and PIIX3 PCI to ISA bridge</li> <li>Cirrus CLGD 5446 PCI VGA card or dummy VGA card with Bochs VESA extensions (hardware level, including all non standard modes).</li> <li>PS/2 mouse and keyboard</li> <li>2 PCI IDE interfaces with hard disk and CD-ROM support</li> <li>Floppy disk</li> <li>PCI and ISA network adapters</li> <li>Serial ports</li> <li>IPMI BMC, either and internal or external one</li> <li>Creative SoundBlaster 16 sound card</li> <li>ENSONIQ AudioPCI ES1370 sound card</li> <li>Intel 82801AA AC97 Audio compatible sound card</li> <li>Intel HD Audio Controller and HDA codec</li> <li>Adlib (OPL2) - Yamaha YM3812 compatible chip</li> <li>Gravis Ultrasound GF1 sound card</li> <li>CS4231A compatible sound card</li> <li>PC speaker</li> <li>PCI UHCI, OHCI, EHCI or XHCI USB controller and a virtual USB-1.1 hub.</li>
</ul><p>SMP is supported with a large number of virtual CPUs (upper limit is configuration dependent).</p>
<p>QEMU uses the PC BIOS from the Seabios project and the Plex86/Bochs LGPL VGA BIOS.</p>
<p>QEMU uses YM3812 emulation by Tatsuyuki Satoh.</p>
<p>QEMU uses GUS emulation (GUSEMU32 &lt;http://www.deinmeister.de/gusemu/&gt;) by Tibor &quot;TS&quot; Schütz.</p>
<p>Note that, by default, GUS shares IRQ(7) with parallel ports and so QEMU must be told to not have parallel ports to have working GUS.</p> 
<pre>qemu-system-x86_64 dos.img -device gus -parallel none
</pre>
<p>Alternatively:</p> 
<pre>qemu-system-x86_64 dos.img -device gus,irq=5
</pre>
<p>Or some other unclaimed IRQ.</p>
<p>CS4231A is the chip used in Windows Sound System and GUSMAX products</p>
<p>The PC speaker audio device can be configured using the pcspk-audiodev machine property, i.e.</p> 
<pre>qemu-system-x86_64 some.img -audiodev &lt;backend&gt;,id=&lt;name&gt; -machine pcspk-audiodev=&lt;name&gt;
</pre>
<h3>Machine-specific options</h3>
<p>It supports the following machine-specific options:</p> <dl> 
<dt>•</dt> 
<dd><b>x-south-bridge=PIIX3|piix4-isa</b> (Experimental option to select a particular south bridge. Default: <b>PIIX3</b>)</dd>
</dl><h2>OPTIONS</h2>
<p>disk_image is a raw hard disk image for IDE hard disk 0. Some targets do not need a disk image.</p>
<p>When dealing with options parameters as arbitrary strings containing commas, such as in &quot;file=my,file&quot; and &quot;string=a,b&quot;, it's necessary to double the commas. For instance,&quot;-fw_cfg name=z,string=a,,b&quot; will be parsed as &quot;-fw_cfg name=z,string=a,b&quot;.</p> <h3>Standard options</h3> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display help and exit</dd> 
<dt><b><b>-version</b></b></dt> 
<dd>Display version information and exit</dd> 
<dt><b><b>-machine [type=]name[,prop=value[,...]]</b></b></dt> 
<dd>Select the emulated machine by name. Use <b>-machine help</b> to list available machines. <p>For architectures which aim to support live migration compatibility across releases, each release will introduce a new versioned machine type. For example, the 2.8.0 release introduced machine types &quot;pc-i440fx-2.8&quot; and &quot;pc-q35-2.8&quot; for the x86_64/i686 architectures.</p> <p>To allow live migration of guests from QEMU version 2.8.0, to QEMU version 2.9.0, the 2.9.0 version must support the &quot;pc-i440fx-2.8&quot; and &quot;pc-q35-2.8&quot; machines too. To allow users live migrating VMs to skip multiple intermediate releases when upgrading, new releases of QEMU will support machine types from many previous versions.</p> <p>Supported machine properties are:</p> </dd>
</dl> <dl> 
<dt><b><b>accel=accels1[:accels2[:...]]</b></b></dt> 
<dd>This is used to enable an accelerator. Depending on the target architecture, kvm, xen, hvf, nitro, nvmm, whpx, mshv or tcg can be available. By default, tcg is used. If there is more than one accelerator specified, the next one is used if the previous one fails to initialize.</dd> 
<dt><b><b>vmport=on|off|auto</b></b></dt> 
<dd>Enables emulation of VMWare IO port, for vmmouse etc. auto says to select the value based on accel and i8042. For accel=xen or i8042=off the default is off otherwise the default is on.</dd> 
<dt><b><b>dump-guest-core=on|off</b></b></dt> 
<dd>Include guest memory in a core dump. The default is on.</dd> 
<dt><b><b>mem-merge=on|off</b></b></dt> 
<dd>Enables or disables memory merge support. This feature, when supported by the host, de-duplicates identical memory pages among VMs instances (enabled by default).</dd> 
<dt><b><b>aes-key-wrap=on|off</b></b></dt> 
<dd>Enables or disables AES key wrapping support on s390-ccw hosts. This feature controls whether AES wrapping keys will be created to allow execution of AES cryptographic functions. The default is on.</dd> 
<dt><b><b>dea-key-wrap=on|off</b></b></dt> 
<dd>Enables or disables DEA key wrapping support on s390-ccw hosts. This feature controls whether DEA wrapping keys will be created to allow execution of DEA cryptographic functions. The default is on.</dd> 
<dt><b><b>nvdimm=on|off</b></b></dt> 
<dd>Enables or disables NVDIMM support. The default is off.</dd> 
<dt><b><b>memory-encryption=&lt;id&gt;</b></b></dt> 
<dd>Memory encryption object to use. The default is none.</dd> 
<dt><b><b>hmat=on|off</b></b></dt> 
<dd>Enables or disables ACPI Heterogeneous Memory Attribute Table (HMAT) support. The default is off.</dd> 
<dt><b><b>spcr=on|off</b></b></dt> 
<dd>Enables or disables ACPI Serial Port Console Redirection Table (SPCR) support. The default is on.</dd> 
<dt><b><b>aux-ram-share=on|off</b></b></dt> 
<dd>Allocate auxiliary guest RAM as an anonymous file that is shareable with an external process. This option applies to memory allocated as a side effect of creating various devices. It does not apply to memory-backend-objects, whether explicitly specified on the command line, or implicitly created by the -m command line option. The default is off. <p>To use the cpr-transfer migration mode, you must set aux-ram-share=on.</p> </dd> 
<dt><b><b>memory-backend='id'</b></b></dt> 
<dd>An alternative to legacy <b>-mem-path</b> and <b>mem-prealloc</b> options. Allows to use a memory backend as main RAM. <p>For example:</p> </dd>
</dl> 
<pre>-object memory-backend-file,id=pc.ram,size=512M,mem-path=/hugetlbfs,prealloc=on,share=on
-machine memory-backend=pc.ram
-m 512M
</pre>
<p>Migration compatibility note:</p> <ul> <li>as backend id one shall use value of 'default-ram-id', advertised by machine type (available via <b>query-machines</b> QMP command), if migration to/from old QEMU (&lt;5.0) is expected.</li> <li>for machine types 4.0 and older, user shall use <b>x-use-canonical-path-for-ramblock-id=off</b> backend option if migration to/from old QEMU (&lt;5.0) is expected.</li>
</ul>
<p>For example:</p> 
<pre>-object memory-backend-ram,id=pc.ram,size=512M,x-use-canonical-path-for-ramblock-id=off
-machine memory-backend=pc.ram
-m 512M
</pre>
<dl> 
<dt><b><b>cxl-fmw.0.targets.0=firsttarget,cxl-fmw.0.targets.1=secondtarget,cxl-fmw.0.size=size[,cxl-fmw.0.interleave-granularity=granularity]</b></b></dt> 
<dd>Define a CXL Fixed Memory Window (CFMW). <p>Described in the CXL 2.0 ECN: CEDT CFMWS &amp; QTG _DSM.</p> <p>They are regions of Host Physical Addresses (HPA) on a system which may be interleaved across one or more CXL host bridges. The system software will assign particular devices into these windows and configure the downstream Host-managed Device Memory (HDM) decoders in root ports, switch ports and devices appropriately to meet the interleave requirements before enabling the memory devices.</p> <p><b>targets.X=target</b> provides the mapping to CXL host bridges which may be identified by the id provided in the -device entry. Multiple entries are needed to specify all the targets when the fixed memory window represents interleaved memory. X is the target index from 0.</p> <p><b>size=size</b> sets the size of the CFMW. This must be a multiple of 256MiB. The region will be aligned to 256MiB but the location is platform and configuration dependent.</p> <p><b>interleave-granularity=granularity</b> sets the granularity of interleave. Default 256 (bytes). Only 256, 512, 1k, 2k, 4k, 8k and 16k granularities supported.</p> <p>Example:</p> </dd>
</dl> 
<pre>-machine cxl-fmw.0.targets.0=cxl.0,cxl-fmw.0.targets.1=cxl.1,cxl-fmw.0.size=128G,cxl-fmw.0.interleave-granularity=512
</pre>
<dl> 
<dt><b><b>sgx-epc.0.memdev=&lt;memid&gt;,sgx-epc.0.node=&lt;numaid&gt;</b></b></dt> 
<dd>Define an SGX EPC section.</dd> 
<dt><b><b>smp-cache.0.cache=cachename,smp-cache.0.topology=topologylevel</b></b></dt> 
<dd>Define cache properties for SMP system. <p><b>cache=cachename</b> specifies the cache that the properties will be applied on. This field is the combination of cache level and cache type. It supports <b>l1d</b> (L1 data cache), <b>l1i</b> (L1 instruction cache), <b>l2</b> (L2 unified cache) and <b>l3</b> (L3 unified cache).</p> <p><b>topology=topologylevel</b> sets the cache topology level. It accepts CPU topology levels including <b>core</b>, <b>module</b>, <b>cluster</b>, <b>die</b>, <b>socket</b>, <b>book</b>, <b>drawer</b> and a special value <b>default</b>. If <b>default</b> is set, then the cache topology will follow the architecture's default cache topology model. If another topology level is set, the cache will be shared at corresponding CPU topology level. For example, <b>topology=core</b> makes the cache shared by all threads within a core. The omitting cache will default to using the <b>default</b> level.</p> <p>The default cache topology model for an i386 PC machine is as follows: <b>l1d</b>, <b>l1i</b>, and <b>l2</b> caches are per <b>core</b>, while the <b>l3</b> cache is per <b>die</b>.</p> <p>Example:</p> </dd>
</dl> 
<pre>-machine smp-cache.0.cache=l1d,smp-cache.0.topology=core,smp-cache.1.cache=l1i,smp-cache.1.topology=core
</pre>
<dl> 
<dt><b><b>-M</b></b></dt> 
<dd>as -machine.</dd> 
<dt><b><b>-cpu model</b></b></dt> 
<dd>Select CPU model (<b>-cpu help</b> for list and additional feature selection)</dd> 
<dt><b><b>-accel name[,prop=value[,...]]</b></b></dt> 
<dd>This is used to enable an accelerator. Depending on the target architecture, kvm, xen, hvf, nitro, nvmm, whpx, mshv or tcg can be available. By default, tcg is used. If there is more than one accelerator specified, the next one is used if the previous one fails to initialize.</dd>
</dl> <dl> 
<dt><b><b>igd-passthru=on|off</b></b></dt> 
<dd>When Xen is in use, this option controls whether Intel integrated graphics devices can be passed through to the guest (default=off)</dd> 
<dt><b><b>kernel-irqchip=on|off|split</b></b></dt> 
<dd>Controls KVM in-kernel irqchip support. The default is full acceleration of the interrupt controllers. On x86, split irqchip reduces the kernel attack surface, at a performance cost for non-MSI interrupts. Disabling the in-kernel irqchip completely is not recommended except for debugging purposes.</dd> 
<dt><b><b>kvm-shadow-mem=size</b></b></dt> 
<dd>Defines the size of the KVM shadow MMU.</dd> 
<dt><b><b>one-insn-per-tb=on|off</b></b></dt> 
<dd>Makes the TCG accelerator put only one guest instruction into each translation block. This slows down emulation a lot, but can be useful in some situations, such as when trying to analyse the logs produced by the <b>-d</b> option.</dd> 
<dt><b><b>split-wx=on|off</b></b></dt> 
<dd>Controls the use of split w^x mapping for the TCG code generation buffer. Some operating systems require this to be enabled, and in such a case this will default on. On other operating systems, this will default off, but one may enable this for testing or debugging.</dd> 
<dt><b><b>tb-size=n</b></b></dt> 
<dd>Controls the size (in MiB) of the TCG translation block cache.</dd> 
<dt><b><b>thread=single|multi</b></b></dt> 
<dd>Controls number of TCG threads. When the TCG is multi-threaded there will be one thread per vCPU therefore taking advantage of additional host cores. The default is to enable multi-threading where both the back-end and front-ends support it and no incompatible TCG features have been enabled (e.g. icount/replay).</dd> 
<dt><b><b>dirty-ring-size=n</b></b></dt> 
<dd>When the KVM accelerator is used, it controls the size of the per-vCPU dirty page ring buffer (number of entries for each vCPU). It should be a value that is power of two, and it should be 1024 or bigger (but still less than the maximum value that the kernel supports). 4096 could be a good initial value if you have no idea which is the best. Set this value to 0 to disable the feature. By default, this feature is disabled (dirty-ring-size=0). When enabled, KVM will instead record dirty pages in a bitmap.</dd> 
<dt><b><b>eager-split-size=n</b></b></dt> 
<dd>KVM implements dirty page logging at the PAGE_SIZE granularity and enabling dirty-logging on a huge-page requires breaking it into PAGE_SIZE pages in the first place. KVM on ARM does this splitting lazily by default. There are performance benefits in doing huge-page split eagerly, especially in situations where TLBI costs associated with break-before-make sequences are considerable and also if guest workloads are read intensive. The size here specifies how many pages to break at a time and needs to be a valid block size which is 1GiB/2MiB/4KiB, 32MiB/16KiB and 512MiB/64KiB for 4KiB/16KiB/64KiB PAGE_SIZE respectively. Be wary of specifying a higher size as it will have an impact on the memory. By default, this feature is disabled (eager-split-size=0).</dd> 
<dt><b><b>notify-vmexit=run|internal-error|disable,notify-window=n</b></b></dt> 
<dd>Enables or disables notify VM exit support on x86 host and specify the corresponding notify window to trigger the VM exit if enabled. <b>run</b> option enables the feature. It does nothing and continue if the exit happens. <b>internal-error</b> option enables the feature. It raises a internal error. <b>disable</b> option doesn't enable the feature. This feature can mitigate the CPU stuck issue due to event windows don't open up for a specified of time (i.e. notify-window). Default: notify-vmexit=run,notify-window=0.</dd> 
<dt><b><b>device=path</b></b></dt> 
<dd>Sets the path to the KVM device node. Defaults to <b>/dev/kvm</b>. This option can be used to pass the KVM device to use via a file descriptor by setting the value to <b>/dev/fdset/NN</b>.</dd> 
<dt><b><b>hyperv=on|off|auto</b></b></dt> 
<dd>For the WHPX backend, determines whether to enable Hyper-V enlightenments. On x86_64, Hyper-V enlightenments are on by default. On AArch64, they're off by default.</dd>
</dl>
<dl> 
<dt><b><b>-smp [[cpus=]n][,maxcpus=maxcpus][,drawers=drawers][,books=books][,sockets=sockets][,dies=dies][,clusters=clusters][,modules=modules][,cores=cores][,threads=threads]</b></b></dt> 
<dd>Simulate a SMP system with '<b>n</b>' CPUs initially present on the machine type board. On boards supporting CPU hotplug, the optional '<b>maxcpus</b>' parameter can be set to enable further CPUs to be added at runtime. When both parameters are omitted, the maximum number of CPUs will be calculated from the provided topology members and the initial CPU count will match the maximum number. When only one of them is given then the omitted one will be set to its counterpart's value. Both parameters may be specified, but the maximum number of CPUs must be equal to or greater than the initial CPU count. Product of the CPU topology hierarchy must be equal to the maximum number of CPUs. Both parameters are subject to an upper limit that is determined by the specific machine type chosen. <p>To control reporting of CPU topology information, values of the topology parameters can be specified. Machines may only support a subset of the parameters and different machines may have different subsets supported which vary depending on capacity of the corresponding CPU targets. So for a particular machine type board, an expected topology hierarchy can be defined through the supported sub-option. Unsupported parameters can also be provided in addition to the sub-option, but their values must be set as 1 in the purpose of correct parsing.</p> <p>Either the initial CPU count, or at least one of the topology parameters must be specified. The specified parameters must be greater than zero, explicit configuration like &quot;cpus=0&quot; is not allowed. Values for any omitted parameters will be computed from those which are given.</p> <p>For example, the following sub-option defines a CPU topology hierarchy (2 sockets totally on the machine, 2 cores per socket, 2 threads per core) for a machine that only supports sockets/cores/threads. Some members of the option can be omitted but their values will be automatically computed:</p> </dd>
</dl> 
<pre>-smp 8,sockets=2,cores=2,threads=2,maxcpus=8
</pre>
<p>The following sub-option defines a CPU topology hierarchy (2 sockets totally on the machine, 2 dies per socket, 2 modules per die, 2 cores per module, 2 threads per core) for PC machines which support sockets/dies /modules/cores/threads. Some members of the option can be omitted but their values will be automatically computed:</p> 
<pre>-smp 32,sockets=2,dies=2,modules=2,cores=2,threads=2,maxcpus=32
</pre>
<p>The following sub-option defines a CPU topology hierarchy (2 sockets totally on the machine, 2 clusters per socket, 2 cores per cluster, 2 threads per core) for ARM virt machines which support sockets/clusters /cores/threads. Some members of the option can be omitted but their values will be automatically computed:</p> 
<pre>-smp 16,sockets=2,clusters=2,cores=2,threads=2,maxcpus=16
</pre>
<p>Historically preference was given to the coarsest topology parameters when computing missing values (ie sockets preferred over cores, which were preferred over threads), however, this behaviour is considered liable to change. Prior to 6.2 the preference was sockets over cores over threads. Since 6.2 the preference is cores over sockets over threads.</p>
<p>For example, the following option defines a machine board with 2 sockets of 1 core before 6.2 and 1 socket of 2 cores after 6.2:</p> 
<pre>-smp 2
</pre>
<p>Note: The cluster topology will only be generated in ACPI and exposed to guest if it's explicitly specified in -smp.</p>
<dl> 
<dt><b><b>-numa node[,mem=size][,cpus=firstcpu[-lastcpu]][,nodeid=node][,initiator=initiator]</b></b></dt> 
 
<dt><b><b>-numa node[,memdev=id][,cpus=firstcpu[-lastcpu]][,nodeid=node][,initiator=initiator]</b></b></dt> 
 
<dt><b><b>-numa dist,src=source,dst=destination,val=distance</b></b></dt> 
 
<dt><b><b>-numa cpu,node-id=node[,socket-id=x][,core-id=y][,thread-id=z]</b></b></dt> 
 
<dt><b><b>-numa hmat-lb,initiator=node,target=node,hierarchy=hierarchy,data-type=type[,latency=lat][,bandwidth=bw]</b></b></dt> 
 
<dt><b><b>-numa hmat-cache,node-id=node,size=size,level=level[,associativity=str][,policy=str][,line=size]</b></b></dt> 
<dd>Define a NUMA node and assign RAM and VCPUs to it. Set the NUMA distance from a source node to a destination node. Set the ACPI Heterogeneous Memory Attributes for the given nodes. <p>Legacy VCPU assignment uses '<b>cpus</b>' option where firstcpu and lastcpu are CPU indexes. Each '<b>cpus</b>' option represent a contiguous range of CPU indexes (or a single VCPU if lastcpu is omitted). A non-contiguous set of VCPUs can be represented by providing multiple '<b>cpus</b>' options. If '<b>cpus</b>' is omitted on all nodes, VCPUs are automatically split between them.</p> <p>For example, the following option assigns VCPUs 0, 1, 2 and 5 to a NUMA node:</p> </dd>
</dl> 
<pre>-numa node,cpus=0-2,cpus=5
</pre>
<p>'<b>cpu</b>' option is a new alternative to '<b>cpus</b>' option which uses '<b>socket-id|core-id|thread-id</b>' properties to assign CPU objects to a node using topology layout properties of CPU. The set of properties is machine specific, and depends on used machine type/'<b>smp</b>' options. It could be queried with '<b>hotpluggable-cpus</b>' monitor command. '<b>node-id</b>' property specifies node to which CPU object will be assigned, it's required for node to be declared with '<b>node</b>' option before it's used with '<b>cpu</b>' option.</p>
<p>For example:</p> 
<pre>-M pc \
-smp 1,sockets=2,maxcpus=2 \
-numa node,nodeid=0 -numa node,nodeid=1 \
-numa cpu,node-id=0,socket-id=0 -numa cpu,node-id=1,socket-id=1
</pre>
<p>'<b>memdev</b>' option assigns RAM from a given memory backend device to a node. It is recommended to use '<b>memdev</b>' option over legacy '<b>mem</b>' option. This is because '<b>memdev</b>' option provides better performance and more control over the backend's RAM (e.g. '<b>prealloc</b>' parameter of '<b>-memory-backend-ram</b>' allows memory preallocation).</p>
<p>For compatibility reasons, legacy '<b>mem</b>' option is supported in 5.0 and older machine types. Note that '<b>mem</b>' and '<b>memdev</b>' are mutually exclusive. If one node uses '<b>memdev</b>', the rest nodes have to use '<b>memdev</b>' option, and vice versa.</p>
<p>Users must specify memory for all NUMA nodes by '<b>memdev</b>' (or legacy '<b>mem</b>' if available). In QEMU 5.2, the support for '<b>-numa node</b>' without memory specified was removed.</p>
<p>'<b>initiator</b>' is an additional option that points to an initiator NUMA node that has best performance (the lowest latency or largest bandwidth) to this NUMA node. Note that this option can be set only when the machine property 'hmat' is set to 'on'.</p>
<p>Following example creates a machine with 2 NUMA nodes, node 0 has CPU. node 1 has only memory, and its initiator is node 0. Note that because node 0 has CPU, by default the initiator of node 0 is itself and must be itself.</p> 
<pre>-machine hmat=on \
-m 2G,slots=2,maxmem=4G \
-object memory-backend-ram,size=1G,id=m0 \
-object memory-backend-ram,size=1G,id=m1 \
-numa node,nodeid=0,memdev=m0 \
-numa node,nodeid=1,memdev=m1,initiator=0 \
-smp 2,sockets=2,maxcpus=2  \
-numa cpu,node-id=0,socket-id=0 \
-numa cpu,node-id=0,socket-id=1
</pre>
<p>source and destination are NUMA node IDs. distance is the NUMA distance from source to destination. The distance from a node to itself is always 10. If any pair of nodes is given a distance, then all pairs must be given distances. Although, when distances are only given in one direction for each pair of nodes, then the distances in the opposite directions are assumed to be the same. If, however, an asymmetrical pair of distances is given for even one node pair, then all node pairs must be provided distance values for both directions, even when they are symmetrical. When a node is unreachable from another node, set the pair's distance to 255.</p>
<p>Note that the -<b>numa</b> option doesn't allocate any of the specified resources, it just assigns existing resources to NUMA nodes. This means that one still has to use the <b>-m</b>, <b>-smp</b> options to allocate RAM and VCPUs respectively.</p>
<p>Use '<b>hmat-lb</b>' to set System Locality Latency and Bandwidth Information between initiator and target NUMA nodes in ACPI Heterogeneous Attribute Memory Table (HMAT). Initiator NUMA node can create memory requests, usually it has one or more processors. Target NUMA node contains addressable memory.</p>
<p>In '<b>hmat-lb</b>' option, node are NUMA node IDs. hierarchy is the memory hierarchy of the target NUMA node: if hierarchy is 'memory', the structure represents the memory performance; if hierarchy is 'first-level|second-level|third-level', this structure represents aggregated performance of memory side caches for each domain. type of 'data-type' is type of data represented by this structure instance: if 'hierarchy' is 'memory', 'data-type' is 'access|read|write' latency or 'access|read|write' bandwidth of the target memory; if 'hierarchy' is 'first-level|second-level|third-level', 'data-type' is 'access|read|write' hit latency or 'access|read|write' hit bandwidth of the target memory side cache.</p>
<p>lat is latency value in nanoseconds. bw is bandwidth value, the possible value and units are NUM[M|G|T], mean that the bandwidth value are NUM byte per second (or MiB/s, GiB/s or TiB/s depending on used suffix). Note that if latency or bandwidth value is 0, means the corresponding latency or bandwidth information is not provided.</p>
<p>In '<b>hmat-cache</b>' option, node-id is the NUMA-id of the memory belongs. size is the size of memory side cache in bytes. level is the cache level described in this structure, note that the cache level 0 should not be used with '<b>hmat-cache</b>' option. associativity is the cache associativity, the possible value is 'none/direct(direct-mapped)/complex(complex cache indexing)'. policy is the write policy. line is the cache Line size in bytes.</p>
<p>For example, the following options describe 2 NUMA nodes. Node 0 has 2 cpus and a ram, node 1 has only a ram. The processors in node 0 access memory in node 0 with access-latency 5 nanoseconds, access-bandwidth is 200 MiB/s; The processors in NUMA node 0 access memory in NUMA node 1 with access-latency 10 nanoseconds, access-bandwidth is 100 MiB/s. And for memory side cache information, NUMA node 0 and 1 both have 1 level memory cache, size is 10KiB, policy is write-back, the cache Line size is 8 bytes:</p> 
<pre>-machine hmat=on \
-m 2G \
-object memory-backend-ram,size=1G,id=m0 \
-object memory-backend-ram,size=1G,id=m1 \
-smp 2,sockets=2,maxcpus=2 \
-numa node,nodeid=0,memdev=m0 \
-numa node,nodeid=1,memdev=m1,initiator=0 \
-numa cpu,node-id=0,socket-id=0 \
-numa cpu,node-id=0,socket-id=1 \
-numa hmat-lb,initiator=0,target=0,hierarchy=memory,data-type=access-latency,latency=5 \
-numa hmat-lb,initiator=0,target=0,hierarchy=memory,data-type=access-bandwidth,bandwidth=200M \
-numa hmat-lb,initiator=0,target=1,hierarchy=memory,data-type=access-latency,latency=10 \
-numa hmat-lb,initiator=0,target=1,hierarchy=memory,data-type=access-bandwidth,bandwidth=100M \
-numa hmat-cache,node-id=0,size=10K,level=1,associativity=direct,policy=write-back,line=8 \
-numa hmat-cache,node-id=1,size=10K,level=1,associativity=direct,policy=write-back,line=8
</pre>
<dl> 
<dt><b><b>-add-fd fd=fd,set=set[,opaque=opaque]</b></b></dt> 
<dd>Add a file descriptor to an fd set. Valid options are:</dd>
</dl> <dl> 
<dt><b><b>fd=fd</b></b></dt> 
<dd>This option defines the file descriptor of which a duplicate is added to fd set. The file descriptor cannot be stdin, stdout, or stderr.</dd> 
<dt><b><b>set=set</b></b></dt> 
<dd>This option defines the ID of the fd set to add the file descriptor to.</dd> 
<dt><b><b>opaque=opaque</b></b></dt> 
<dd>This option defines a free-form string that can be used to describe fd.</dd>
</dl>
<p>You can open an image using pre-opened file descriptors from an fd set:</p> 
<pre>qemu-system-x86_64 \
 -add-fd fd=3,set=2,opaque=&quot;rdwr:/path/to/file&quot; \
 -add-fd fd=4,set=2,opaque=&quot;rdonly:/path/to/file&quot; \
 -drive file=/dev/fdset/2,index=0,media=disk
</pre>
<dl> 
<dt><b><b>-set group.id.arg=value</b></b></dt> 
<dd>Set parameter arg for item id of type group</dd> 
<dt><b><b>-global driver.prop=value</b></b></dt> 
 
<dt><b><b>-global driver=driver,property=property,value=value</b></b></dt> 
<dd>Set default value of driver's property prop to value, e.g.:</dd>
</dl> 
<pre>qemu-system-x86_64 -global ide-hd.physical_block_size=4096 disk-image.img
</pre>
<p>In particular, you can use this to set driver properties for devices which are created automatically by the machine model. To create a device which is not created automatically and set properties on it, use -<b>device</b>.</p>
<p>-global driver.prop=value is shorthand for -global driver=driver,property=prop,value=value. The longhand syntax works even when driver contains a dot.</p>
<dl> 
<dt><b><b>-boot [order=drives][,once=drives][,menu=on|off][,splash=sp_name][,splash-time=sp_time][,reboot-timeout=rb_timeout][,strict=on|off]</b></b></dt> 
<dd>Specify boot order drives as a string of drive letters. Valid drive letters depend on the target architecture. The x86 PC uses: a, b (floppy 1 and 2), c (first hard disk), d (first CD-ROM), n-p (Etherboot from network adapter 1-4), hard disk boot is the default. To apply a particular boot order only on the first startup, specify it via <b>once</b>. Note that the <b>order</b> or <b>once</b> parameter should not be used together with the <b>bootindex</b> property of devices, since the firmware implementations normally do not support both at the same time. <p>Interactive boot menus/prompts can be enabled via <b>menu=on</b> as far as firmware/BIOS supports them. The default is non-interactive boot.</p> <p>A splash picture could be passed to bios, enabling user to show it as logo, when option splash=sp_name is given and menu=on, If firmware/BIOS supports them. Currently Seabios for X86 system support it. limitation: The splash file could be a jpeg file or a BMP file in 24 BPP format(true color). The resolution should be supported by the SVGA mode, so the recommended is 320x240, 640x480, 800x640.</p> <p>A timeout could be passed to bios, guest will pause for rb_timeout ms when boot failed, then reboot. If rb_timeout is '-1', guest will not reboot, qemu passes '-1' to bios by default. Currently Seabios for X86 system support it.</p> <p>Do strict boot via <b>strict=on</b> as far as firmware/BIOS supports it. This only effects when boot priority is changed by bootindex options. The default is non-strict boot.</p> </dd>
</dl> 
<pre># try to boot from network first, then from hard disk
qemu-system-x86_64 -boot order=nc
# boot from CD-ROM first, switch back to default order after reboot
qemu-system-x86_64 -boot once=d
# boot with a splash picture for 5 seconds.
qemu-system-x86_64 -boot menu=on,splash=/root/boot.bmp,splash-time=5000
</pre>
<p>Note: The legacy format '-boot drives' is still supported but its use is discouraged as it may be removed from future versions.</p>
<dl> 
<dt><b><b>-m [size=]megs[,slots=n,maxmem=size]</b></b></dt> 
<dd>Sets guest startup RAM size to megs megabytes. Default is 128 MiB. Optionally, a suffix of &quot;M&quot; or &quot;G&quot; can be used to signify a value in megabytes or gigabytes respectively. Optional pair slots, maxmem could be used to set amount of hotpluggable memory slots and maximum amount of memory. Note that maxmem must be aligned to the page size. <p>For example, the following command-line sets the guest startup RAM size to 1GiB, creates 3 slots to hotplug additional memory and sets the maximum memory the guest can reach to 4GiB:</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -m 1G,slots=3,maxmem=4G
</pre>
<p>If slots and maxmem are not specified, memory hotplug won't be enabled and the guest startup RAM will never increase.</p>
<dl> 
<dt><b><b>-mem-path path</b></b></dt> 
<dd>Allocate guest RAM from a temporarily created file in path.</dd> 
<dt><b><b>-mem-prealloc</b></b></dt> 
<dd>Preallocate memory when using -mem-path.</dd> 
<dt><b><b>-k language</b></b></dt> 
<dd>Use keyboard layout language (for example <b>fr</b> for French). This option is only needed where it is not easy to get raw PC keycodes (e.g. on Macs, with some X11 servers or with a VNC or curses display). You don't normally need to use it on PC/Linux or PC/Windows hosts. <p>The available layouts are:</p> </dd>
</dl> 
<pre>ar  de-ch  es  fo     fr-ca  hu  ja  mk     no  pt-br  sv
da  en-gb  et  fr     fr-ch  is  lt  nl     pl  ru     th
de  en-us  fi  fr-be  hr     it  lv  nl-be  pt  sl     tr
</pre>
<p>The default is <b>en-us</b>.</p>
<dl> 
<dt><b><b>-audio [driver=]driver[,model=value][,prop=value[,...]]</b></b></dt> 
<dd>If the <b>model</b> option is specified, <b>-audio</b> is a shortcut for configuring both the guest audio hardware and the host audio backend in one go. The guest hardware model can be set with <b>model=modelname</b>. Use <b>model=help</b> to list the available device types. <p>The following two example do exactly the same, to show how <b>-audio</b> can be used to shorten the command line length:</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -audiodev pa,id=pa -device sb16,audiodev=pa
qemu-system-x86_64 -audio pa,model=sb16
</pre>
<p>If the <b>model</b> option is not specified, <b>-audio</b> is used to configure a default audio backend that will be used whenever the <b>audiodev</b> property is not set on a device or machine. In particular, <b>-audio none</b> ensures that no audio is produced even for machines that have embedded sound hardware.</p>
<p>In both cases, the driver option is the same as with the corresponding <b>-audiodev</b> option below. Use <b>driver=help</b> to list the available drivers.</p>
<dl> 
<dt><b><b>-audiodev [driver=]driver,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Adds a new audio backend driver identified by id. <p>If no audio backend is specified, QEMU will attempt to select a default one. The <b>-display</b> option may influence which backend is selected.</p> <p>There are global and driver specific properties. Some values can be set differently for input and output, they're marked with <b>in|out.</b>. You can set the input's property with <b>in.prop</b> and the output's property with <b>out.prop</b>. For example:</p> </dd>
</dl> 
<pre>-audiodev alsa,id=example,in.frequency=44110,out.frequency=8000
-audiodev alsa,id=example,out.channels=1 # leaves in.channels unspecified
</pre>
<p>NOTE: parameter validation is known to be incomplete, in many cases specifying an invalid option causes QEMU to print an error message and continue emulation without sound.</p>
<p>Valid global options are:</p> <dl> 
<dt><b><b>id=identifier</b></b></dt> 
<dd>Identifies the audio backend.</dd> 
<dt><b><b>timer-period=period</b></b></dt> 
<dd>Sets the timer period used by the audio subsystem in microseconds. Default is 10000 (10 ms).</dd> 
<dt><b><b>in|out.mixing-engine=on|off</b></b></dt> 
<dd>Use QEMU's mixing engine to mix all streams inside QEMU and convert audio formats when not supported by the backend. When off, fixed-settings must be off too. Note that disabling this option means that the selected backend must support multiple streams and the audio formats used by the virtual cards, otherwise you'll get no sound. It's not recommended to disable this option unless you want to use 5.1 or 7.1 audio, as mixing engine only supports mono and stereo audio. Default is on.</dd> 
<dt><b><b>in|out.fixed-settings=on|off</b></b></dt> 
<dd>Use fixed settings for host audio. When off, it will change based on how the guest opens the sound card. In this case you must not specify frequency, channels or format. Default is on.</dd> 
<dt><b><b>in|out.frequency=frequency</b></b></dt> 
<dd>Specify the frequency to use when using fixed-settings. Default is 44100Hz.</dd> 
<dt><b><b>in|out.channels=channels</b></b></dt> 
<dd>Specify the number of channels to use when using fixed-settings. Default is 2 (stereo).</dd> 
<dt><b><b>in|out.format=format</b></b></dt> 
<dd>Specify the sample format to use when using fixed-settings. Valid values are: <b>s8</b>, <b>s16</b>, <b>s32</b>, <b>u8</b>, <b>u16</b>, <b>u32</b>, <b>f32</b>. Default is <b>s16</b>.</dd> 
<dt><b><b>in|out.voices=voices</b></b></dt> 
<dd>Specify the number of voices to use. Default is 1.</dd> 
<dt><b><b>in|out.buffer-length=usecs</b></b></dt> 
<dd>Sets the size of the buffer in microseconds.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev none,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a dummy backend that discards all outputs. This backend has no backend specific properties.</dd> 
<dt><b><b>-audiodev alsa,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates backend using the ALSA. This backend is only available on Linux. <p>ALSA specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.dev=device</b></b></dt> 
<dd>Specify the ALSA device to use for input and/or output. Default is <b>default</b>.</dd> 
<dt><b><b>in|out.period-length=usecs</b></b></dt> 
<dd>Sets the period length in microseconds.</dd> 
<dt><b><b>in|out.try-poll=on|off</b></b></dt> 
<dd>Attempt to use poll mode with the device. Default is off.</dd> 
<dt><b><b>threshold=threshold</b></b></dt> 
<dd>Threshold (in microseconds) when playback starts. Default is 0.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev coreaudio,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using Apple's Core Audio. This backend is only available on Mac OS and only supports playback. <p>Core Audio specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.buffer-count=count</b></b></dt> 
<dd>Sets the count of the buffers.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev dbus,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a D-Bus backend. It must be associated with the display (as <b>-display dbus,audiodev=id</b>). (Since 7.0) <p>D-Bus specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>nsamples</b></b></dt> 
<dd>Number of samples per read/write (default to 480, 10ms at 48kHz) (Since 10.0)</dd>
</dl>
<dl> 
<dt><b><b>-audiodev dsound,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using Microsoft's DirectSound. This backend is only available on Windows and only supports playback. <p>DirectSound specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>latency=usecs</b></b></dt> 
<dd>Add extra usecs microseconds latency to playback. Default is 10000 (10 ms).</dd>
</dl>
<dl> 
<dt><b><b>-audiodev oss,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using OSS. This backend is available on most Unix-like systems. <p>OSS specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.dev=device</b></b></dt> 
<dd>Specify the file name of the OSS device to use. Default is <b>/dev/dsp</b>.</dd> 
<dt><b><b>in|out.buffer-count=count</b></b></dt> 
<dd>Sets the count of the buffers.</dd> 
<dt><b><b>in|out.try-poll=on|off</b></b></dt> 
<dd>Attempt to use poll mode with the device. Default is on.</dd> 
<dt><b><b>try-mmap=on|off</b></b></dt> 
<dd>Try using memory mapped device access. Default is off.</dd> 
<dt><b><b>exclusive=on|off</b></b></dt> 
<dd>Open the device in exclusive mode (vmix won't work in this case). Default is off.</dd> 
<dt><b><b>dsp-policy=policy</b></b></dt> 
<dd>Sets the timing policy (between 0 and 10, where smaller number means smaller latency but higher CPU usage). Use -1 to use buffer sizes specified by <b>buffer</b> and <b>buffer-count</b>. This option is ignored if you do not have OSS 4. Default is 5.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev pa,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using PulseAudio. This backend is available on most systems. <p>PulseAudio specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>server=server</b></b></dt> 
<dd>Sets the PulseAudio server to connect to.</dd> 
<dt><b><b>in|out.name=sink</b></b></dt> 
<dd>Use the specified source/sink for recording/playback.</dd> 
<dt><b><b>in|out.latency=usecs</b></b></dt> 
<dd>Desired latency in microseconds. The PulseAudio server will try to honor this value but actual latencies may be lower or higher.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev pipewire,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using PipeWire. This backend is available on most systems. <p>PipeWire specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.latency=usecs</b></b></dt> 
<dd>Desired latency in microseconds.</dd> 
<dt><b><b>in|out.name=sink</b></b></dt> 
<dd>Use the specified source/sink for recording/playback.</dd> 
<dt><b><b>in|out.stream-name</b></b></dt> 
<dd>Specify the name of pipewire stream.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev sdl,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using SDL. This backend is available on most systems, but you should use your platform's native backend if possible. <p>SDL specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.buffer-count=count</b></b></dt> 
<dd>Sets the count of the buffers.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev sndio,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend using SNDIO. This backend is available on OpenBSD and most other Unix-like systems. <p>Sndio specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>in|out.dev=device</b></b></dt> 
<dd>Specify the sndio device to use for input and/or output. Default is <b>default</b>.</dd> 
<dt><b><b>in|out.latency=usecs</b></b></dt> 
<dd>Sets the desired period length in microseconds.</dd>
</dl>
<dl> 
<dt><b><b>-audiodev spice,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend that sends audio through SPICE. This backend requires <b>-spice</b> and automatically selected in that case, so usually you can ignore this option. This backend has no backend specific properties.</dd> 
<dt><b><b>-audiodev wav,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Creates a backend that writes audio to a WAV file. <p>Backend specific options are:</p> </dd>
</dl> <dl> 
<dt><b><b>path=path</b></b></dt> 
<dd>Write recorded audio into the specified file. Default is <b>qemu.wav</b>.</dd>
</dl>
<dl> 
<dt><b><b>-device driver[,prop=value[,...]]</b></b></dt> 
<dd>Add device driver. prop=value sets driver properties. Valid properties depend on the driver. To get help on possible drivers and properties, use <b>-device help</b> and <b>-device driver,help</b>. <p>Some drivers are:</p> </dd> 
<dt><b><b>-device ipmi-bmc-sim,id=id[,prop=value[,...]]</b></b></dt> 
<dd>Add an IPMI BMC. This is a simulation of a hardware management interface processor that normally sits on a system. It provides a watchdog and the ability to reset and power control the system. You need to connect this to an IPMI interface to make it useful <p>The IPMI slave address to use for the BMC. The default is 0x20. This address is the BMC's address on the I2C network of management controllers. If you don't know what this means, it is safe to ignore it.</p> </dd>
</dl> <dl> 
<dt><b><b>id=id</b></b></dt> 
<dd>The BMC id for interfaces to use this device.</dd> 
<dt><b><b>slave_addr=val</b></b></dt> 
<dd>Define slave address to use for the BMC. The default is 0x20.</dd> 
<dt><b><b>sdrfile=file</b></b></dt> 
<dd>file containing raw Sensor Data Records (SDR) data. The default is none.</dd> 
<dt><b><b>fruareasize=val</b></b></dt> 
<dd>size of a Field Replaceable Unit (FRU) area. The default is 1024.</dd> 
<dt><b><b>frudatafile=file</b></b></dt> 
<dd>file containing raw Field Replaceable Unit (FRU) inventory data. The default is none.</dd> 
<dt><b><b>guid=uuid</b></b></dt> 
<dd>value for the GUID for the BMC, in standard UUID format. If this is set, get &quot;Get GUID&quot; command to the BMC will return it. Otherwise &quot;Get GUID&quot; will return an error.</dd> 
<dt><b><b>lan.channel=val</b></b></dt> 
<dd>channel number of the fake LAN channel. It can be 0 or any integer from 0x1 to 0xb inclusive. If set to 0, the LAN channel is disabled, otherwise the LAN channel is enabled at the specified channel number. The default is 0.</dd> 
<dt><b><b>lan.ipaddr=addr</b></b></dt> 
<dd>the ipv4 address of the BMC LAN channel.</dd> 
<dt><b><b>lan.ipsrc=val</b></b></dt> 
<dd>the ipv4 address source of the BMC LAN channel. It can be 0 (unspecified source), 1 (static address), 2 (DHCP), 3 (BIOS or system software), or 4 (other source). The default is 0.</dd> 
<dt><b><b>lan.macaddr=mac</b></b></dt> 
<dd>the mac address of the BMC LAN channel.</dd> 
<dt><b><b>lan.netmask=mask</b></b></dt> 
<dd>the ipv4 subnet mask for the BMC LAN channel.</dd> 
<dt><b><b>lan.defgw_ipaddr=addr</b></b></dt> 
<dd>the default gateway ipv4 address for the BMC LAN channel.</dd> 
<dt><b><b>lan.defgw_macaddr=mac</b></b></dt> 
<dd>the default gateway mac address for the BMC LAN channel.</dd>
</dl>
<dl> 
<dt><b><b>-device ipmi-bmc-extern,id=id,chardev=id[,slave_addr=val]</b></b></dt> 
<dd>Add a connection to an external IPMI BMC simulator. Instead of locally emulating the BMC like the above item, instead connect to an external entity that provides the IPMI services. <p>A connection is made to an external BMC simulator. If you do this, it is strongly recommended that you use the &quot;reconnect-ms=&quot; chardev option to reconnect to the simulator if the connection is lost. Note that if this is not used carefully, it can be a security issue, as the interface has the ability to send resets, NMIs, and power off the VM. It's best if QEMU makes a connection to an external simulator running on a secure port on localhost, so neither the simulator nor QEMU is exposed to any outside network.</p> <p>See the &quot;lanserv/README.vm&quot; file in the OpenIPMI library for more details on the external interface.</p> </dd> 
<dt><b><b>-device isa-ipmi-kcs,bmc=id[,ioport=val][,irq=val]</b></b></dt> 
<dd>Add a KCS IPMI interface on the ISA bus. This also adds a corresponding ACPI and SMBIOS entries, if appropriate.</dd>
</dl> <dl> 
<dt><b><b>bmc=id</b></b></dt> 
<dd>The BMC to connect to, one of ipmi-bmc-sim or ipmi-bmc-extern above.</dd> 
<dt><b><b>ioport=val</b></b></dt> 
<dd>Define the I/O address of the interface. The default is 0xca0 for KCS.</dd> 
<dt><b><b>irq=val</b></b></dt> 
<dd>Define the interrupt to use. The default is 5. To disable interrupts, set this to 0.</dd>
</dl>
<dl> 
<dt><b><b>-device isa-ipmi-bt,bmc=id[,ioport=val][,irq=val]</b></b></dt> 
<dd>Like the KCS interface, but defines a BT interface. The default port is 0xe4 and the default interrupt is 5.</dd> 
<dt><b><b>-device pci-ipmi-kcs,bmc=id</b></b></dt> 
<dd>Add a KCS IPMI interface on the PCI bus.</dd>
</dl> <dl> 
<dt><b><b>bmc=id</b></b></dt> 
<dd>The BMC to connect to, one of ipmi-bmc-sim or ipmi-bmc-extern above.</dd>
</dl>
<dl> 
<dt><b><b>-device pci-ipmi-bt,bmc=id</b></b></dt> 
<dd>Like the KCS interface, but defines a BT interface on the PCI bus.</dd> 
<dt><b><b>-device intel-iommu[,option=...]</b></b></dt> 
<dd>This is only supported by <b>-machine q35</b>, which will enable Intel VT-d emulation within the guest. It supports below options:</dd>
</dl> <dl> 
<dt><b><b>intremap=on|off</b> (default: auto)</b></dt> 
<dd>This enables interrupt remapping feature. It's required to enable complete x2apic. Currently it only supports kvm kernel-irqchip modes <b>off</b> or <b>split</b>, while full kernel-irqchip is not yet supported. The default value is &quot;auto&quot;, which will be decided by the mode of kernel-irqchip.</dd> 
<dt><b><b>caching-mode=on|off</b> (default: off)</b></dt> 
<dd>This enables caching mode for the VT-d emulated device. When caching-mode is enabled, each guest DMA buffer mapping will generate an IOTLB invalidation from the guest IOMMU driver to the vIOMMU device in a synchronous way. It is required for <b>-device vfio-pci</b> to work with the VT-d device, because host assigned devices requires to setup the DMA mapping on the host before guest DMA starts.</dd> 
<dt><b><b>device-iotlb=on|off</b> (default: off)</b></dt> 
<dd>This enables device-iotlb capability for the emulated VT-d device. So far virtio/vhost should be the only real user for this parameter, paired with ats=on configured for the device.</dd> 
<dt><b><b>aw-bits=39|48</b> (default: 39)</b></dt> 
<dd>This decides the address width of IOVA address space. The address space has 39 bits width for 3-level IOMMU page tables, and 48 bits for 4-level IOMMU page tables.</dd>
</dl>
<p>Please also refer to the wiki page for general scenarios of VT-d emulation in QEMU: &lt;https://wiki.qemu.org/Features/VT-d&gt;.</p>
<dl> 
<dt><b><b>-device virtio-iommu-pci[,option=...]</b></b></dt> 
<dd>This is only supported by <b>-machine q35</b> (x86_64) and <b>-machine virt</b> (ARM). It supports below options:</dd>
</dl> <dl> 
<dt><b><b>granule=val</b> (possible values are 4k, 8k, 16k, 64k and host; default: host)</b></dt> 
<dd>This decides the default granule to be be exposed by the virtio-iommu. If host, the granule matches the host page size.</dd> 
<dt><b><b>aw-bits=val</b> (val between 32 and 64, default depends on machine)</b></dt> 
<dd>This decides the address width of the IOVA address space.</dd>
</dl>
<dl> 
<dt><b><b>-device arm-smmuv3,primary-bus=id[,option=...]</b></b></dt> 
<dd>This is only supported by <b>-machine virt</b> (ARM).</dd>
</dl> <dl> 
<dt><b><b>primary-bus=id</b></b></dt> 
<dd>Accepts either the default root complex (pcie.0) or a pxb-pcie based root complex.</dd> 
<dt><b><b>accel=on|off</b> (default: off)</b></dt> 

</dl> <p>Enables guest to leverage host SMMUv3 features for acceleration. Enabling accel configures the host SMMUv3 in nested mode to support vfio-pci passthrough.</p><p>The following options are available when accel=on. Note: 'auto' mode is not currently supported.</p>
<dl> 
<dt><b><b>ril=on|off</b> (default: on)</b></dt> 
<dd>Support for Range Invalidation, which allows the SMMUv3 driver to invalidate TLB entries for a range of IOVAs at once instead of issuing separate commands to invalidate each page. Must match with host SMMUv3 Range Invalidation support.</dd> 
<dt><b><b>ats=on|off</b> (default: off)</b></dt> 
<dd>Support for Address Translation Services, which enables PCIe devices to cache address translations in their local TLB and reduce latency. Host SMMUv3 must support ATS in order to enable this feature for the vIOMMU.</dd> 
<dt><b><b>oas=val</b> (supported values are 44 and 48. default: 44)</b></dt> 
<dd>Sets the Output Address Size in bits. The value set here must be less than or equal to the host SMMUv3's supported OAS, so that the intermediate physical addresses (IPA) consumed by host SMMU for stage-2 translation do not exceed the host's max supported IPA size.</dd> 
<dt><b><b>ssidsize=val</b> (val between 0 and 20. default: 0)</b></dt> 
<dd>Sets the Substream ID size in bits. When set to a non-zero value, PASID capability is advertised to the vIOMMU and accelerated use cases such as Shared Virtual Addressing (SVA) are supported.</dd>
</dl>
<dl> 
<dt><b><b>-device amd-iommu[,option=...]</b></b></dt> 
<dd>Enables emulation of an AMD-Vi I/O Memory Management Unit (IOMMU). Only available with <b>-machine q35</b>, it supports the following options:</dd>
</dl> <dl> 
<dt><b><b>dma-remap=on|off</b> (default: off)</b></dt> 
<dd>Support for DMA address translation and access permission checking for guests attaching passthrough devices to paging domains, using the AMD v1 I/O Page Table format. This enables <b>-device vfio-pci,...</b> to work correctly with a guest using the DMA remapping feature of the vIOMMU.</dd> 
<dt><b><b>intremap=on|off</b> (default: auto)</b></dt> 
<dd>Generic x86 IOMMU functionality implemented by <b>amd-iommu</b> device. Enables interrupt remapping feature in guests, which is also required to enable x2apic support. Currently only available with <b>kernel-irqchip=off|split</b>, it is automatically enabled when either of those modes is in use, and disabled with <b>kernel-irqchip=on</b>.</dd> 
<dt><b><b>xtsup=on|off</b> (default: off)</b></dt> 
<dd>Interrupt remapping table supports x2apic mode, enabling the use of 128-bit IRTE format with 32-bit destination field by the guest. Required to support routing interrupts to vCPUs with APIC IDs larger than 0xff.</dd>
</dl>
<dl> 
<dt><b><b>-name name</b></b></dt> 
<dd>Sets the name of the guest. This name will be displayed in the SDL window caption. The name will also be used for the VNC server. Also optionally set the top visible process name in Linux. Naming of individual threads can also be enabled on Linux to aid debugging.</dd> 
<dt><b><b>-uuid uuid</b></b></dt> 
<dd>Set system UUID.</dd>
</dl><h3>Block device options</h3>
<p>The QEMU block device handling options have a long history and have gone through several iterations as the feature set and complexity of the block layer have grown. Many online guides to QEMU often reference older and deprecated options, which can lead to confusion.</p>
<p>The most explicit way to describe disks is to use a combination of <b>-device</b> to specify the hardware device and <b>-blockdev</b> to describe the backend. The device defines what the guest sees and the backend describes how QEMU handles the data. It is the only guaranteed stable interface for describing block devices and as such is recommended for management tools and scripting.</p>
<p>The <b>-drive</b> option combines the device and backend into a single command line option which is a more human friendly. There is however no interface stability guarantee although some older board models still need updating to work with the modern blockdev forms.</p>
<p>Older options like <b>-hda</b> are essentially macros which expand into <b>-drive</b> options for various drive interfaces. The original forms bake in a lot of assumptions from the days when QEMU was emulating a legacy PC, they are not recommended for modern configurations.</p> <dl> 
<dt><b><b>-fda file</b></b></dt> 
 
<dt><b><b>-fdb file</b></b></dt> 
<dd>Use file as floppy disk 0/1 image (see the Disk Images &lt;#disk-images&gt; chapter in the System Emulation Users Guide).</dd> 
<dt><b><b>-hda file</b></b></dt> 
 
<dt><b><b>-hdb file</b></b></dt> 
 
<dt><b><b>-hdc file</b></b></dt> 
 
<dt><b><b>-hdd file</b></b></dt> 
<dd>Use file as hard disk 0, 1, 2 or 3 image on the default bus of the emulated machine (this is for example the IDE bus on most x86 machines, but it can also be SCSI, virtio or something else on other target architectures). See also the Disk Images &lt;#disk-images&gt; chapter in the System Emulation Users Guide.</dd> 
<dt><b><b>-cdrom file</b></b></dt> 
<dd>Use file as CD-ROM image on the default bus of the emulated machine (which is IDE1 master on x86, so you cannot use <b>-hdc</b> and <b>-cdrom</b> at the same time there). On systems that support it, you can use the host CD-ROM by using <b>/dev/cdrom</b> as filename.</dd> 
<dt><b><b>-blockdev option[,option[,option[,...]]]</b></b></dt> 
<dd>Define a new block driver node. Some of the options apply to all block drivers, other options are only accepted for a specific block driver. See below for a list of generic options and options for the most common block drivers. <p>Options that expect a reference to another node (e.g. <b>file</b>) can be given in two ways. Either you specify the node name of an already existing node (file=node-name), or you define a new node inline, adding options for the referenced node after a dot (file.filename=path,file.aio=native).</p> <p>A block driver node created with <b>-blockdev</b> can be used for a guest device by specifying its node name for the <b>drive</b> property in a <b>-device</b> argument that defines a block device.</p> </dd>
</dl> <dl> 
<dt><b><b>Valid options for any block driver node:</b></b></dt> 

</dl> <dl> 
<dt><b><b>driver</b></b></dt> 
<dd>Specifies the block driver to use for the given node.</dd> 
<dt><b><b>node-name</b></b></dt> 
<dd>This defines the name of the block driver node by which it will be referenced later. The name must be unique, i.e. it must not match the name of a different block driver node, or (if you use <b>-drive</b> as well) the ID of a drive. <p>If no node name is specified, it is automatically generated. The generated node name is not intended to be predictable and changes between QEMU invocations. For the top level, an explicit node name must be specified.</p> </dd> 
<dt><b><b>read-only</b></b></dt> 
<dd>Open the node read-only. Guest write attempts will fail. <p>Note that some block drivers support only read-only access, either generally or in certain configurations. In this case, the default value <b>read-only=off</b> does not work and the option must be specified explicitly.</p> </dd> 
<dt><b><b>auto-read-only</b></b></dt> 
<dd>If <b>auto-read-only=on</b> is set, QEMU may fall back to read-only usage even when <b>read-only=off</b> is requested, or even switch between modes as needed, e.g. depending on whether the image file is writable or whether a writing user is attached to the node.</dd> 
<dt><b><b>force-share</b></b></dt> 
<dd>Override the image locking system of QEMU by forcing the node to utilize weaker shared access for permissions where it would normally request exclusive access. When there is the potential for multiple instances to have the same file open (whether this invocation of QEMU is the first or the second instance), both instances must permit shared access for the second instance to succeed at opening the file. <p>Enabling <b>force-share=on</b> requires <b>read-only=on</b>.</p> </dd> 
<dt><b><b>cache.direct</b></b></dt> 
<dd>The host page cache can be avoided with <b>cache.direct=on</b>. This will attempt to do disk IO directly to the guest's memory. QEMU may still perform an internal copy of the data.</dd> 
<dt><b><b>cache.no-flush</b></b></dt> 
<dd>In case you don't care about data integrity over host failures, you can use <b>cache.no-flush=on</b>. This option tells QEMU that it never needs to write any data to the disk but can instead keep things in cache. If anything goes wrong, like your host losing power, the disk storage getting disconnected accidentally, etc. your image will most probably be rendered unusable.</dd> 
<dt><b><b>discard=discard</b></b></dt> 
<dd>discard is one of &quot;ignore&quot; (or &quot;off&quot;) or &quot;unmap&quot; (or &quot;on&quot;) and controls whether <b>discard</b> (also known as <b>trim</b> or <b>unmap</b>) requests are ignored or passed to the filesystem. Some machine types may not support discard requests.</dd> 
<dt><b><b>detect-zeroes=detect-zeroes</b></b></dt> 
<dd>detect-zeroes is &quot;off&quot;, &quot;on&quot; or &quot;unmap&quot; and enables the automatic conversion of plain zero writes by the OS to driver specific optimized zero write commands. You may even choose &quot;unmap&quot; if discard is set to &quot;unmap&quot; to allow a zero write to be converted to an <b>unmap</b> operation.</dd>
</dl>
<dl> 
<dt><b><b>Driver-specific options for file</b></b></dt> 
<dd>This is the protocol-level block driver for accessing regular files.</dd>
</dl> <dl> 
<dt><b><b>filename</b></b></dt> 
<dd>The path to the image file in the local filesystem</dd> 
<dt><b><b>aio</b></b></dt> 
<dd>Specifies the AIO backend (threads/native/io_uring, default: threads)</dd> 
<dt><b><b>locking</b></b></dt> 
<dd>Specifies whether the image file is protected with Linux OFD / POSIX locks. The default is to use the Linux Open File Descriptor API if available, otherwise no lock is applied. (auto/on/off, default: auto)</dd>
</dl>
<p>Example:</p> 
<pre>-blockdev driver=file,node-name=disk,filename=disk.img
</pre>
<dl> 
<dt><b><b>Driver-specific options for raw</b></b></dt> 
<dd>This is the image format block driver for raw images. It is usually stacked on top of a protocol level block driver such as <b>file</b>.</dd>
</dl> <dl> 
<dt><b><b>file</b></b></dt> 
<dd>Reference to or definition of the data source block driver node (e.g. a <b>file</b> driver node)</dd>
</dl>
<p>Example 1:</p> 
<pre>-blockdev driver=file,node-name=disk_file,filename=disk.img
-blockdev driver=raw,node-name=disk,file=disk_file
</pre>
<p>Example 2:</p> 
<pre>-blockdev driver=raw,node-name=disk,file.driver=file,file.filename=disk.img
</pre>
<dl> 
<dt><b><b>Driver-specific options for qcow2</b></b></dt> 
<dd>This is the image format block driver for qcow2 images. It is usually stacked on top of a protocol level block driver such as <b>file</b>.</dd>
</dl> <dl> 
<dt><b><b>file</b></b></dt> 
<dd>Reference to or definition of the data source block driver node (e.g. a <b>file</b> driver node)</dd> 
<dt><b><b>backing</b></b></dt> 
<dd>Reference to or definition of the backing file block device (default is taken from the image file). It is allowed to pass <b>null</b> here in order to disable the default backing file.</dd> 
<dt><b><b>lazy-refcounts</b></b></dt> 
<dd>Whether to enable the lazy refcounts feature (on/off; default is taken from the image file)</dd> 
<dt><b><b>cache-size</b></b></dt> 
<dd>The maximum total size of the L2 table and refcount block caches in bytes (default: the sum of l2-cache-size and refcount-cache-size)</dd> 
<dt><b><b>l2-cache-size</b></b></dt> 
<dd>The maximum size of the L2 table cache in bytes (default: if cache-size is not specified - 32M on Linux platforms, and 8M on non-Linux platforms; otherwise, as large as possible within the cache-size, while permitting the requested or the minimal refcount cache size)</dd> 
<dt><b><b>refcount-cache-size</b></b></dt> 
<dd>The maximum size of the refcount block cache in bytes (default: 4 times the cluster size; or if cache-size is specified, the part of it which is not used for the L2 cache)</dd> 
<dt><b><b>cache-clean-interval</b></b></dt> 
<dd>Clean unused entries in the L2 and refcount caches. The interval is in seconds. The default value is 600 on supporting platforms, and 0 on other platforms. Setting it to 0 disables this feature.</dd> 
<dt><b><b>pass-discard-request</b></b></dt> 
<dd>Whether discard requests to the qcow2 device should be forwarded to the data source (on/off; default: on if discard=unmap is specified, off otherwise)</dd> 
<dt><b><b>pass-discard-snapshot</b></b></dt> 
<dd>Whether discard requests for the data source should be issued when a snapshot operation (e.g. deleting a snapshot) frees clusters in the qcow2 file (on/off; default: on)</dd> 
<dt><b><b>pass-discard-other</b></b></dt> 
<dd>Whether discard requests for the data source should be issued on other occasions where a cluster gets freed (on/off; default: off)</dd> 
<dt><b><b>discard-no-unref</b></b></dt> 
<dd>When enabled, data clusters will remain preallocated when they are no longer used, e.g. because they are discarded or converted to zero clusters. As usual, whether the old data is discarded or kept on the protocol level (i.e. in the image file) depends on the setting of the pass-discard-request option. Keeping the clusters preallocated prevents qcow2 fragmentation that would otherwise be caused by freeing and re-allocating them later. Besides potential performance degradation, such fragmentation can lead to increased allocation of clusters past the end of the image file, resulting in image files whose file length can grow much larger than their guest disk size would suggest. If image file length is of concern (e.g. when storing qcow2 images directly on block devices), you should consider enabling this option.</dd> 
<dt><b><b>overlap-check</b></b></dt> 
<dd>Which overlap checks to perform for writes to the image (none/constant/cached/all; default: cached). For details or finer granularity control refer to the QAPI documentation of <b>blockdev-add</b>.</dd>
</dl>
<p>Example 1:</p> 
<pre>-blockdev driver=file,node-name=my_file,filename=/tmp/disk.qcow2
-blockdev driver=qcow2,node-name=hda,file=my_file,overlap-check=none,cache-size=16777216
</pre>
<p>Example 2:</p> 
<pre>-blockdev driver=qcow2,node-name=disk,file.driver=http,file.filename=http://example.com/image.qcow2
</pre>
<dl> 
<dt><b><b>Driver-specific options for other drivers</b></b></dt> 
<dd>Please refer to the QAPI documentation of the <b>blockdev-add</b> QMP command.</dd>
</dl>
<dl> 
<dt><b><b>-drive option[,option[,option[,...]]]</b></b></dt> 
<dd>Define a new drive. This includes creating a block driver node (the backend) as well as a guest device, and is mostly a shortcut for defining the corresponding <b>-blockdev</b> and <b>-device</b> options. <p><b>-drive</b> accepts all options that are accepted by <b>-blockdev</b>. In addition, it knows the following options:</p> </dd>
</dl> <dl> 
<dt><b><b>file=file</b></b></dt> 
<dd>This option defines which disk image (see the Disk Images &lt;#disk-images&gt; chapter in the System Emulation Users Guide) to use with this drive. If the filename contains comma, you must double it (for instance, &quot;file=my,,file&quot; to use file &quot;my,file&quot;). <p>Special files such as iSCSI devices can be specified using protocol specific URLs. See the section for &quot;Device URL Syntax&quot; for more information.</p> </dd> 
<dt><b><b>if=interface</b></b></dt> 
<dd>This option defines on which type on interface the drive is connected. Available types are: ide, scsi, sd, mtd, floppy, pflash, virtio, none.</dd> 
<dt><b><b>bus=bus,unit=unit</b></b></dt> 
<dd>These options define where is connected the drive by defining the bus number and the unit id.</dd> 
<dt><b><b>index=index</b></b></dt> 
<dd>This option defines where the drive is connected by using an index in the list of available connectors of a given interface type.</dd> 
<dt><b><b>media=media</b></b></dt> 
<dd>This option defines the type of the media: disk or cdrom.</dd> 
<dt><b><b>snapshot=snapshot</b></b></dt> 
<dd>snapshot is &quot;on&quot; or &quot;off&quot; and controls snapshot mode for the given drive (see <b>-snapshot</b>).</dd> 
<dt><b><b>cache=cache</b></b></dt> 
<dd>cache is &quot;none&quot;, &quot;writeback&quot;, &quot;unsafe&quot;, &quot;directsync&quot; or &quot;writethrough&quot; and controls how the host cache is used to access block data. This is a shortcut that sets the <b>cache.direct</b> and <b>cache.no-flush</b> options (as in <b>-blockdev</b>), and additionally <b>cache.writeback</b>, which provides a default for the <b>write-cache</b> option of block guest devices (as in <b>-device</b>). The modes correspond to the following settings: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">cache.writeback</td> <td style="border-right-style: solid;">cache.direct</td> <td>cache.no-flush</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">writeback</td> <td style="border-right-style: solid;">on</td> <td style="border-right-style: solid;">off</td> <td>off</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">none</td> <td style="border-right-style: solid;">on</td> <td style="border-right-style: solid;">on</td> <td>off</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">writethrough</td> <td style="border-right-style: solid;">off</td> <td style="border-right-style: solid;">off</td> <td>off</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">directsync</td> <td style="border-right-style: solid;">off</td> <td style="border-right-style: solid;">on</td> <td>off</td> </tr> <tr> <td style="border-right-style: solid;">unsafe</td> <td style="border-right-style: solid;">on</td> <td style="border-right-style: solid;">off</td> <td>on</td> </tr> </table> <p>The default mode is <b>cache=writeback</b>.</p> </dd> 
<dt><b><b>aio=aio</b></b></dt> 
<dd>aio is &quot;threads&quot;, &quot;native&quot;, or &quot;io_uring&quot; and selects between pthread based disk I/O, native Linux AIO, or Linux io_uring API.</dd> 
<dt><b><b>format=format</b></b></dt> 
<dd>Specify which disk format will be used rather than detecting the format. Can be used to specify format=raw to avoid interpreting an untrusted format header.</dd> 
<dt><b><b>werror=action,rerror=action</b></b></dt> 
<dd>Specify which action to take on write and read errors. Valid actions are: &quot;ignore&quot; (ignore the error and try to continue), &quot;stop&quot; (pause QEMU), &quot;report&quot; (report the error to the guest), &quot;enospc&quot; (pause QEMU only if the host disk is full; report the error to the guest otherwise). The default setting is <b>werror=enospc</b> and <b>rerror=report</b>.</dd> 
<dt><b><b>copy-on-read=copy-on-read</b></b></dt> 
<dd>copy-on-read is &quot;on&quot; or &quot;off&quot; and enables whether to copy read backing file sectors into the image file.</dd> 
<dt><b><b>bps=b,bps_rd=r,bps_wr=w</b></b></dt> 
<dd>Specify bandwidth throttling limits in bytes per second, either for all request types or for reads or writes only. Small values can lead to timeouts or hangs inside the guest. A safe minimum for disks is 2 MiB/s.</dd> 
<dt><b><b>bps_max=bm,bps_rd_max=rm,bps_wr_max=wm</b></b></dt> 
<dd>Specify bursts in bytes per second, either for all request types or for reads or writes only. Bursts allow the guest I/O to spike above the limit temporarily.</dd> 
<dt><b><b>iops=i,iops_rd=r,iops_wr=w</b></b></dt> 
<dd>Specify request rate limits in requests per second, either for all request types or for reads or writes only.</dd> 
<dt><b><b>iops_max=bm,iops_rd_max=rm,iops_wr_max=wm</b></b></dt> 
<dd>Specify bursts in requests per second, either for all request types or for reads or writes only. Bursts allow the guest I/O to spike above the limit temporarily.</dd> 
<dt><b><b>iops_size=is</b></b></dt> 
<dd>Let every is bytes of a request count as a new request for iops throttling purposes. Use this option to prevent guests from circumventing iops limits by sending fewer but larger requests.</dd> 
<dt><b><b>group=g</b></b></dt> 
<dd>Join a throttling quota group with given name g. All drives that are members of the same group are accounted for together. Use this option to prevent guests from circumventing throttling limits by using many small disks instead of a single larger disk.</dd>
</dl>
<p>By default, the <b>cache.writeback=on</b> mode is used. It will report data writes as completed as soon as the data is present in the host page cache. This is safe as long as your guest OS makes sure to correctly flush disk caches where needed. If your guest OS does not handle volatile disk write caches correctly and your host crashes or loses power, then the guest may experience data corruption.</p>
<p>For such guests, you should consider using <b>cache.writeback=off</b>. This means that the host page cache will be used to read and write data, but write notification will be sent to the guest only after QEMU has made sure to flush each write to the disk. Be aware that this has a major impact on performance.</p>
<p>When using the <b>-snapshot</b> option, unsafe caching is always used.</p>
<p>Copy-on-read avoids accessing the same backing file sectors repeatedly and is useful when the backing file is over a slow network. By default copy-on-read is off.</p>
<p>Instead of <b>-cdrom</b> you can use:</p> 
<pre>qemu-system-x86_64 -drive file=file,index=2,media=cdrom
</pre>
<p>Instead of <b>-hda</b>, <b>-hdb</b>, <b>-hdc</b>, <b>-hdd</b>, you can use:</p> 
<pre>qemu-system-x86_64 -drive file=file,index=0,media=disk
qemu-system-x86_64 -drive file=file,index=1,media=disk
qemu-system-x86_64 -drive file=file,index=2,media=disk
qemu-system-x86_64 -drive file=file,index=3,media=disk
</pre>
<p>You can open an image using pre-opened file descriptors from an fd set:</p> 
<pre>qemu-system-x86_64 \
 -add-fd fd=3,set=2,opaque=&quot;rdwr:/path/to/file&quot; \
 -add-fd fd=4,set=2,opaque=&quot;rdonly:/path/to/file&quot; \
 -drive file=/dev/fdset/2,index=0,media=disk
</pre>
<p>You can connect a CDROM to the slave of ide0:</p> 
<pre>qemu-system-x86_64 -drive file=file,if=ide,index=1,media=cdrom
</pre>
<p>If you don't specify the &quot;file=&quot; argument, you define an empty drive:</p> 
<pre>qemu-system-x86_64 -drive if=ide,index=1,media=cdrom
</pre>
<p>Instead of <b>-fda</b>, <b>-fdb</b>, you can use:</p> 
<pre>qemu-system-x86_64 -drive file=file,index=0,if=floppy
qemu-system-x86_64 -drive file=file,index=1,if=floppy
</pre>
<p>By default, interface is &quot;ide&quot; and index is automatically incremented:</p> 
<pre>qemu-system-x86_64 -drive file=a -drive file=b
</pre>
<p>is interpreted like:</p> 
<pre>qemu-system-x86_64 -hda a -hdb b
</pre>
<dl> 
<dt><b><b>-mtdblock file</b></b></dt> 
<dd>Use file as on-board Flash memory image.</dd> 
<dt><b><b>-sd file</b></b></dt> 
<dd>Use file as SecureDigital card image.</dd> 
<dt><b><b>-snapshot</b></b></dt> 
<dd>Write to temporary files instead of disk image files. In this case, the raw disk image you use is not written back. You can however force the write back by pressing C-a s (see the Disk Images &lt;#disk-images&gt; chapter in the System Emulation Users Guide). <p><b>Warning:</b></p> </dd>
</dl> <p>snapshot is incompatible with <b>-blockdev</b> (instead use qemu-img to manually create snapshot images to attach to your blockdev). If you have mixed <b>-blockdev</b> and <b>-drive</b> declarations you can use the 'snapshot' property on your drive declarations instead of this global option.</p><dl> 
<dt><b><b>-fsdev local,id=id,path=path,security_model=security_model [,writeout=writeout][,readonly=on][,fmode=fmode][,dmode=dmode][,max_xattr=max] [,throttling.option=value[,throttling.option=value[,...]]]</b></b></dt> 
 
<dt><b><b>-fsdev synth,id=id[,readonly=on][,max_xattr=max]</b></b></dt> 
<dd>Define a new file system device. Valid options are:</dd>
</dl> <dl> 
<dt><b><b>local</b></b></dt> 
<dd>Accesses to the filesystem are done by QEMU.</dd> 
<dt><b><b>synth</b></b></dt> 
<dd>Synthetic filesystem, only used by QTests.</dd> 
<dt><b><b>id=id</b></b></dt> 
<dd>Specifies identifier for this device.</dd> 
<dt><b><b>path=path</b></b></dt> 
<dd>Specifies the export path for the file system device. Files under this path will be available to the 9p client on the guest.</dd> 
<dt><b><b>security_model=security_model</b></b></dt> 
<dd>Specifies the security model to be used for this export path. Supported security models are &quot;passthrough&quot;, &quot;mapped-xattr&quot;, &quot;mapped-file&quot; and &quot;none&quot;. In &quot;passthrough&quot; security model, files are stored using the same credentials as they are created on the guest. This requires QEMU to run as root. In &quot;mapped-xattr&quot; security model, some of the file attributes like uid, gid, mode bits and link target are stored as file attributes. For &quot;mapped-file&quot; these attributes are stored in the hidden .virtfs_metadata directory. Directories exported by this security model cannot interact with other unix tools. &quot;none&quot; security model is same as passthrough except the sever won't report failures if it fails to set file attributes like ownership. Security model is mandatory only for local fsdriver.</dd> 
<dt><b><b>writeout=writeout</b></b></dt> 
<dd>This is an optional argument. The only supported value is &quot;immediate&quot;. This means that host page cache will be used to read and write data but write notification will be sent to the guest only when the data has been reported as written by the storage subsystem.</dd> 
<dt><b><b>readonly=on</b></b></dt> 
<dd>Enables exporting 9p share as a readonly mount for guests. By default read-write access is given.</dd> 
<dt><b><b>fmode=fmode</b></b></dt> 
<dd>Specifies the default mode for newly created files on the host. Works only with security models &quot;mapped-xattr&quot; and &quot;mapped-file&quot;.</dd> 
<dt><b><b>dmode=dmode</b></b></dt> 
<dd>Specifies the default mode for newly created directories on the host. Works only with security models &quot;mapped-xattr&quot; and &quot;mapped-file&quot;.</dd> 
<dt><b><b>throttling.bps-total=b,throttling.bps-read=r,throttling.bps-write=w</b></b></dt> 
<dd>Specify bandwidth throttling limits in bytes per second, either for all request types or for reads or writes only.</dd> 
<dt><b><b>throttling.bps-total-max=bm,bps-read-max=rm,bps-write-max=wm</b></b></dt> 
<dd>Specify bursts in bytes per second, either for all request types or for reads or writes only. Bursts allow the guest I/O to spike above the limit temporarily.</dd> 
<dt><b><b>throttling.iops-total=i,throttling.iops-read=r, throttling.iops-write=w</b></b></dt> 
<dd>Specify request rate limits in requests per second, either for all request types or for reads or writes only.</dd> 
<dt><b><b>throttling.iops-total-max=im,throttling.iops-read-max=irm, throttling.iops-write-max=iwm</b></b></dt> 
<dd>Specify bursts in requests per second, either for all request types or for reads or writes only. Bursts allow the guest I/O to spike above the limit temporarily.</dd> 
<dt><b><b>throttling.iops-size=is</b></b></dt> 
<dd>Let every is bytes of a request count as a new request for iops throttling purposes.</dd> 
<dt><b><b>max_xattr=max</b></b></dt> 
<dd>Specifies the maximum number of concurrent xattr FIDs allowed for this export. The default is 1024. Set to 0 for allowing an infinite number of xattr FIDs. This limit prevents host memory exhaustion attacks by capping the number of simultaneous xattr FIDs.</dd>
</dl>
<p>-fsdev option is used along with -device driver &quot;virtio-9p-...&quot;.</p>
<dl> 
<dt><b><b>-device virtio-9p-type,fsdev=id,mount_tag=mount_tag</b></b></dt> 
<dd>Options for virtio-9p-... driver are:</dd>
</dl> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>Specifies the variant to be used. Supported values are &quot;pci&quot;, &quot;ccw&quot; or &quot;device&quot;, depending on the machine type.</dd> 
<dt><b><b>fsdev=id</b></b></dt> 
<dd>Specifies the id value specified along with -fsdev option.</dd> 
<dt><b><b>mount_tag=mount_tag</b></b></dt> 
<dd>Specifies the tag name to be used by the guest to mount this export point.</dd>
</dl>
<dl> 
<dt><b><b>-virtfs local,path=path,mount_tag=mount_tag ,security_model=security_model[,writeout=writeout][,readonly=on] [,fmode=fmode][,dmode=dmode][,multidevs=multidevs][,max_xattr=max]</b></b></dt> 
 
<dt><b><b>-virtfs synth,mount_tag=mount_tag[,max_xattr=max]</b></b></dt> 
<dd>Define a new virtual filesystem device and expose it to the guest using a virtio-9p-device (a.k.a. 9pfs), which essentially means that a certain directory on host is made directly accessible by guest as a pass-through file system by using the 9P network protocol for communication between host and guests, if desired even accessible, shared by several guests simultaneously. <p>Note that <b>-virtfs</b> is actually just a convenience shortcut for its generalized form <b>-fsdev -device virtio-9p-pci</b>.</p> <p>The general form of pass-through file system options are:</p> </dd>
</dl> <dl> 
<dt><b><b>local</b></b></dt> 
<dd>Accesses to the filesystem are done by QEMU.</dd> 
<dt><b><b>synth</b></b></dt> 
<dd>Synthetic filesystem, only used by QTests.</dd> 
<dt><b><b>id=id</b></b></dt> 
<dd>Specifies identifier for the filesystem device</dd> 
<dt><b><b>path=path</b></b></dt> 
<dd>Specifies the export path for the file system device. Files under this path will be available to the 9p client on the guest.</dd> 
<dt><b><b>security_model=security_model</b></b></dt> 
<dd>Specifies the security model to be used for this export path. Supported security models are &quot;passthrough&quot;, &quot;mapped-xattr&quot;, &quot;mapped-file&quot; and &quot;none&quot;. In &quot;passthrough&quot; security model, files are stored using the same credentials as they are created on the guest. This requires QEMU to run as root. In &quot;mapped-xattr&quot; security model, some of the file attributes like uid, gid, mode bits and link target are stored as file attributes. For &quot;mapped-file&quot; these attributes are stored in the hidden .virtfs_metadata directory. Directories exported by this security model cannot interact with other unix tools. &quot;none&quot; security model is same as passthrough except the sever won't report failures if it fails to set file attributes like ownership. Security model is mandatory only for local fsdriver.</dd> 
<dt><b><b>writeout=writeout</b></b></dt> 
<dd>This is an optional argument. The only supported value is &quot;immediate&quot;. This means that host page cache will be used to read and write data but write notification will be sent to the guest only when the data has been reported as written by the storage subsystem.</dd> 
<dt><b><b>readonly=on</b></b></dt> 
<dd>Enables exporting 9p share as a readonly mount for guests. By default read-write access is given.</dd> 
<dt><b><b>fmode=fmode</b></b></dt> 
<dd>Specifies the default mode for newly created files on the host. Works only with security models &quot;mapped-xattr&quot; and &quot;mapped-file&quot;.</dd> 
<dt><b><b>dmode=dmode</b></b></dt> 
<dd>Specifies the default mode for newly created directories on the host. Works only with security models &quot;mapped-xattr&quot; and &quot;mapped-file&quot;.</dd> 
<dt><b><b>mount_tag=mount_tag</b></b></dt> 
<dd>Specifies the tag name to be used by the guest to mount this export point.</dd> 
<dt><b><b>max_xattr=max</b></b></dt> 
<dd>Specifies the maximum number of concurrent xattr FIDs allowed for this export. The default is 1024. Set to 0 for allowing an infinite number of xattr FIDs. This limit prevents host memory exhaustion attacks by capping the number of simultaneous xattr FIDs.</dd> 
<dt><b><b>multidevs=remap|forbid|warn</b></b></dt> 
<dd>Specifies how to deal with multiple devices being shared with the same 9p export in order to avoid file ID collisions on guest. Supported behaviours are either &quot;remap&quot; (default), &quot;forbid&quot; or &quot;warn&quot;. <p><b>remap</b> : assumes the possibility that more than one device is shared with the same 9p export. Therefore inode numbers from host are remapped for guest in a way that would prevent file ID collisions on guest. Remapping inodes in such cases is required because the original device IDs from host are never passed and exposed on guest. Instead all files of an export shared with virtfs always share the same device ID on guest. So two files with identical inode numbers but from actually different devices on host would otherwise cause a file ID collision and hence potential severe misbehaviours on guest.</p> <p><b>warn</b> : virtfs 9p expects only one device to be shared with the same export. If however more than one device is shared and accessed via the same 9p export then only a warning message is logged (once) by qemu on host side. No further action is performed in this case that would prevent file ID collisions on guest. This could thus lead to severe misbehaviours in this case like wrong files being accessed and data corruption on the exported tree.</p> <p><b>forbid</b> : assumes like &quot;warn&quot; that only one device is shared by the same 9p export, however it will not only log a warning message but also deny access to additional devices on guest. Note though that &quot;forbid&quot; does currently not block all possible file access operations (e.g. readdir() would still return entries from other devices).</p> </dd>
</dl>
<dl> 
<dt><b><b>-iscsi</b></b></dt> 
<dd>Configure iSCSI session parameters.</dd>
</dl><h3>USB convenience options</h3> <dl> 
<dt><b><b>-usb</b></b></dt> 
<dd>Enable USB emulation on machine types with an on-board USB host controller (if not enabled by default). Note that on-board USB host controllers may not support USB 3.0. In this case <b>-device qemu-xhci</b> can be used instead on machines with PCI.</dd> 
<dt><b><b>-usbdevice devname</b></b></dt> 
<dd>Add the USB device devname, and enable an on-board USB controller if possible and necessary (just like it can be done via <b>-machine usb=on</b>). Note that this option is mainly intended for the user's convenience only. More fine-grained control can be achieved by selecting a USB host controller (if necessary) and the desired USB device via the <b>-device</b> option instead. For example, instead of using <b>-usbdevice mouse</b> it is possible to use <b>-device qemu-xhci -device usb-mouse</b> to connect the USB mouse to a USB 3.0 controller instead (at least on machines that support PCI and do not have an USB controller enabled by default yet). For more details, see the chapter about Connecting USB devices &lt;#connecting-usb-devices&gt; in the System Emulation Users Guide. Possible devices for devname are:</dd>
</dl> <dl> 
<dt><b><b>braille</b></b></dt> 
<dd>Braille device. This will use BrlAPI to display the braille output on a real or fake device (i.e. it also creates a corresponding <b>braille</b> chardev automatically beside the <b>usb-braille</b> USB device).</dd> 
<dt><b><b>keyboard</b></b></dt> 
<dd>Standard USB keyboard. Will override the PS/2 keyboard (if present).</dd> 
<dt><b><b>mouse</b></b></dt> 
<dd>Virtual Mouse. This will override the PS/2 mouse emulation when activated.</dd> 
<dt><b><b>tablet</b></b></dt> 
<dd>Pointer device that uses absolute coordinates (like a touchscreen). This means QEMU is able to report the mouse position without having to grab the mouse. Also overrides the PS/2 mouse emulation when activated.</dd> 
<dt><b><b>wacom-tablet</b></b></dt> 
<dd>Wacom PenPartner USB tablet.</dd>
</dl>
<h3>Display options</h3> <dl> 
<dt><b><b>-display type</b></b></dt> 
<dd>Select type of display to use. This may also influence the default audio backend selection. <p>Use <b>-display help</b> to list the available display types. Valid values for type are</p> </dd>
</dl> <dl> 
<dt><b><b>spice-app[,gl=on|off]</b></b></dt> 
<dd>Start QEMU as a Spice server and launch the default Spice client application. The Spice server will redirect the serial consoles and QEMU monitors. (Since 4.0)</dd> 
<dt><b><b>dbus</b></b></dt> 
<dd>Export the display over D-Bus interfaces. (Since 7.0) <p>If no audio backend is specified and the dbus display backend is specified, the dbus audio backend is used by default.</p> <p>The connection is registered with the &quot;org.qemu&quot; name (and queued when already owned).</p> <p><b>addr=&lt;dbusaddr&gt;</b> : D-Bus bus address to connect to.</p> <p><b>p2p=yes|no</b> : Use peer-to-peer connection, accepted via QMP <b>add_client</b>.</p> <p><b>gl=on|off|core|es</b> : Use OpenGL for rendering (the D-Bus interface will share framebuffers with DMABUF file descriptors).</p> </dd> 
<dt><b><b>sdl</b></b></dt> 
<dd>Display video output via SDL (usually in a separate graphics window; see the SDL documentation for other possibilities). Valid parameters are: <p><b>grab-mod=&lt;mods&gt;</b> : Used to select the modifier keys for toggling the mouse grabbing in conjunction with the &quot;g&quot; key. <b>&lt;mods&gt;</b> can be either <b>lshift-lctrl-lalt</b> or <b>rctrl</b>.</p> <p><b>gl=on|off|core|es</b> : Use OpenGL for displaying</p> <p><b>show-cursor=on|off</b> : Force showing the mouse cursor</p> <p><b>window-close=on|off</b> : Allow to quit qemu with window close button</p> </dd> 
<dt><b><b>gtk</b></b></dt> 
<dd>Display video output in a GTK window. This interface provides drop-down menus and other UI elements to configure and control the VM during runtime. Valid parameters are: <p><b>full-screen=on|off</b> : Start in fullscreen mode</p> <p><b>gl=on|off</b> : Use OpenGL for displaying</p> <p><b>grab-on-hover=on|off</b> : Grab keyboard input on mouse hover</p> </dd>
</dl> <dl> 
<dt><b><b>show-tabs=on|off</b> (Display the tab bar for switching between the)</b></dt> 
<dd>various graphical interfaces (e.g. VGA and virtual console character devices) by default.</dd>
</dl>
<p><b>show-cursor=on|off</b> : Force showing the mouse cursor</p>
<p><b>window-close=on|off</b> : Allow to quit qemu with window close button</p>
<p><b>show-menubar=on|off</b> : Display the main window menubar, defaults to &quot;on&quot;</p> <dl> 
<dt><b><b>zoom-to-fit=on|off</b> (Expand video output to the window size,)</b></dt> 
<dd>defaults to &quot;off&quot;</dd>
</dl>
<dl> 
<dt><b><b>curses[,charset=&lt;encoding&gt;]</b></b></dt> 
<dd>Display video output via curses. For graphics device models which support a text mode, QEMU can display this output using a curses/ncurses interface. Nothing is displayed when the graphics device is in graphical mode or if the graphics device does not support a text mode. Generally only the VGA device models support text mode. The font charset used by the guest can be specified with the <b>charset</b> option, for example <b>charset=CP850</b> for IBM CP850 encoding. The default is <b>CP437</b>.</dd> 
<dt><b><b>cocoa</b></b></dt> 
<dd>Display video output in a Cocoa window. Mac only. This interface provides drop-down menus and other UI elements to configure and control the VM during runtime. Valid parameters are:</dd>
</dl> <dl> 
<dt><b><b>full-grab=on|off</b> (Capture all key presses, including system combos.)</b></dt> 
<dd>This requires accessibility permissions, since it performs a global grab on key events. (default: off) See &lt;https://support.apple.com/en-in/guide/mac-help/mh32356/mac&gt;</dd> 
<dt><b><b>swap-opt-cmd=on|off</b> (Swap the Option and Command keys so that their)</b></dt> 
<dd>key codes match their position on non-Mac keyboards and you can use Meta/Super and Alt where you expect them. (default: off)</dd>
</dl>
<p><b>show-cursor=on|off</b> : Force showing the mouse cursor</p>
<p><b>left-command-key=on|off</b> : Disable forwarding left command key to host</p>
<p><b>full-screen=on|off</b> : Start in fullscreen mode</p> <dl> 
<dt><b><b>zoom-to-fit=on|off</b> (Expand video output to the window size,)</b></dt> 
<dd>defaults to &quot;off&quot;</dd>
</dl>
<dl> 
<dt><b><b>egl-headless[,rendernode=&lt;file&gt;]</b></b></dt> 
<dd>Offload all OpenGL operations to a local DRI device. For any graphical display, this display needs to be paired with either VNC or SPICE displays.</dd> 
<dt><b><b>vnc=&lt;display&gt;</b></b></dt> 
<dd>Start a VNC server on display &lt;display&gt;</dd> 
<dt><b><b>none</b></b></dt> 
<dd>Do not display video output. The guest will still see an emulated graphics card, but its output will not be displayed to the QEMU user. This option differs from the -nographic option in that it only affects what is done with video output; -nographic also changes the destination of the serial and parallel port data.</dd>
</dl>
<dl> 
<dt><b><b>-nographic</b></b></dt> 
<dd>Normally, if QEMU is compiled with graphical window support, it displays output such as guest graphics, guest console, and the QEMU monitor in a window. With this option, you can totally disable graphical output so that QEMU is a simple command line application. The emulated serial port is redirected on the console and muxed with the monitor (unless redirected elsewhere explicitly). Therefore, you can still use QEMU to debug a Linux kernel with a serial console. Use C-a h for help on switching between the console and monitor.</dd> 
<dt><b><b>-spice option[,option[,...]]</b></b></dt> 
<dd>Enable the spice remote desktop protocol. Valid options are</dd>
</dl> <dl> 
<dt><b><b>port=&lt;nr&gt;</b></b></dt> 
<dd>Set the TCP port spice is listening on for plaintext channels.</dd> 
<dt><b><b>addr=&lt;addr&gt;</b></b></dt> 
<dd>Set the IP address spice is listening on. Default is any address.</dd> 
<dt><b><b>ipv4=on|off</b>; <b>ipv6=on|off</b>; <b>unix=on|off</b></b></dt> 
<dd>Force using the specified IP version.</dd> 
<dt><b><b>password-secret=&lt;secret-id&gt;</b></b></dt> 
<dd>Set the ID of the <b>secret</b> object containing the password you need to authenticate.</dd> 
<dt><b><b>sasl=on|off</b></b></dt> 
<dd>Require that the client use SASL to authenticate with the spice. The exact choice of authentication method used is controlled from the system / user's SASL configuration file for the 'qemu' service. This is typically found in /etc/sasl2/qemu.conf. If running QEMU as an unprivileged user, an environment variable SASL_CONF_PATH can be used to make it search alternate locations for the service config. While some SASL auth methods can also provide data encryption (eg GSSAPI), it is recommended that SASL always be combined with the 'tls' and 'x509' settings to enable use of SSL and server certificates. This ensures a data encryption preventing compromise of authentication credentials.</dd> 
<dt><b><b>disable-ticketing=on|off</b></b></dt> 
<dd>Allow client connects without authentication.</dd> 
<dt><b><b>disable-copy-paste=on|off</b></b></dt> 
<dd>Disable copy paste between the client and the guest.</dd> 
<dt><b><b>disable-agent-file-xfer=on|off</b></b></dt> 
<dd>Disable spice-vdagent based file-xfer between the client and the guest.</dd> 
<dt><b><b>tls-port=&lt;nr&gt;</b></b></dt> 
<dd>Set the TCP port spice is listening on for encrypted channels.</dd> 
<dt><b><b>x509-dir=&lt;dir&gt;</b></b></dt> 
<dd>Set the x509 file directory. Expects same filenames as -vnc $display,x509=$dir</dd> 
<dt><b><b>x509-key-file=&lt;file&gt;</b>; <b>x509-key-password=&lt;file&gt;</b>; <b>x509-cert-file=&lt;file&gt;</b>; <b>x509-cacert-file=&lt;file&gt;</b>; <b>x509-dh-key-file=&lt;file&gt;</b></b></dt> 
<dd>The x509 file names can also be configured individually.</dd> 
<dt><b><b>tls-ciphers=&lt;list&gt;</b></b></dt> 
<dd>Specify which ciphers to use.</dd> 
<dt><b><b>tls-channel=main|display|cursor|inputs|record|playback</b>; <b>plaintext-channel=main|display|cursor|inputs|record|playback</b></b></dt> 
<dd>Force specific channel to be used with or without TLS encryption. The options can be specified multiple times to configure multiple channels. The special name &quot;default&quot; can be used to set the default mode. For channels which are not explicitly forced into one mode the spice client is allowed to pick tls/plaintext as he pleases.</dd> 
<dt><b><b>image-compression=auto_glz|auto_lz|quic|glz|lz|off</b></b></dt> 
<dd>Configure image compression (lossless). Default is auto_glz.</dd> 
<dt><b><b>jpeg-wan-compression=auto|never|always</b>; <b>zlib-glz-wan-compression=auto|never|always</b></b></dt> 
<dd>Configure wan image compression (lossy for slow links). Default is auto.</dd> 
<dt><b><b>streaming-video=off|all|filter</b></b></dt> 
<dd>Configure video stream detection. Default is off.</dd> 
<dt><b><b>agent-mouse=on|off</b></b></dt> 
<dd>Enable/disable passing mouse events via vdagent. Default is on.</dd> 
<dt><b><b>playback-compression=on|off</b></b></dt> 
<dd>Enable/disable audio stream compression (using celt 0.5.1). Default is on.</dd> 
<dt><b><b>seamless-migration=on|off</b></b></dt> 
<dd>Enable/disable spice seamless migration. Default is off.</dd> 
<dt><b><b>video-codec=&lt;codec&gt;</b></b></dt> 
<dd>Provide the preferred codec the Spice server should use with the Gstreamer encoder. This option is only relevant when gl=on is specified. If no codec is provided, then the codec gstreamer:h264 would be used as default. And, for the case where gl=off, the default codec to be used is determined by the Spice server.</dd> 
<dt><b><b>max-refresh-rate=rate</b></b></dt> 
<dd>Provide the maximum refresh rate (or FPS) at which the encoding requests should be sent to the Spice server. Default would be 30.</dd> 
<dt><b><b>gl=on|off</b></b></dt> 
<dd>Enable/disable OpenGL context. Default is off.</dd> 
<dt><b><b>rendernode=&lt;file&gt;</b></b></dt> 
<dd>DRM render node for OpenGL rendering. If not specified, it will pick the first available. (Since 2.9)</dd>
</dl>
<dl> 
<dt><b><b>-vga type</b></b></dt> 
<dd>Select type of VGA card to emulate. Valid values for type are</dd>
</dl> <dl> 
<dt><b><b>cirrus</b></b></dt> 
<dd>Cirrus Logic GD5446 Video card. All Windows versions starting from Windows 95 should recognize and use this graphic card. For optimal performances, use 16 bit color depth in the guest and the host OS. (This card was the default before QEMU 2.2)</dd> 
<dt><b><b>std</b></b></dt> 
<dd>Standard VGA card with Bochs VBE extensions. If your guest OS supports the VESA 2.0 VBE extensions (e.g. Windows XP) and if you want to use high resolution modes (&gt;= 1280x1024x16) then you should use this option. (This card is the default since QEMU 2.2)</dd> 
<dt><b><b>vmware</b></b></dt> 
<dd>VMWare SVGA-II compatible adapter. Use it if you have sufficiently recent XFree86/XOrg server or Windows guest with a driver for this card.</dd> 
<dt><b><b>qxl</b></b></dt> 
<dd>QXL paravirtual graphic card. It is VGA compatible (including VESA 2.0 VBE support). Works best with qxl guest drivers installed though. Recommended choice when using the spice protocol.</dd> 
<dt><b><b>tcx</b></b></dt> 
<dd>(sun4m only) Sun TCX framebuffer. This is the default framebuffer for sun4m machines and offers both 8-bit and 24-bit colour depths at a fixed resolution of 1024x768.</dd> 
<dt><b><b>cg3</b></b></dt> 
<dd>(sun4m only) Sun cgthree framebuffer. This is a simple 8-bit framebuffer for sun4m machines available in both 1024x768 (OpenBIOS) and 1152x900 (OBP) resolutions aimed at people wishing to run older Solaris versions.</dd> 
<dt><b><b>virtio</b></b></dt> 
<dd>Virtio VGA card.</dd> 
<dt><b><b>none</b></b></dt> 
<dd>Disable VGA card.</dd>
</dl>
<dl> 
<dt><b><b>-full-screen</b></b></dt> 
<dd>Start in full screen.</dd> 
<dt><b><b>-g</b> <i>width</i><b>x</b><i>height</i><b>[x</b><i>depth</i><b>]</b></b></dt> 
<dd>Set the initial graphical resolution and depth (PPC, SPARC only). <p>For PPC the default is 800x600x32.</p> <p>For SPARC with the TCX graphics device, the default is 1024x768x8 with the option of 1024x768x24. For cgthree, the default is 1024x768x8 with the option of 1152x900x8 for people who wish to use OBP.</p> </dd> 
<dt><b><b>-vnc display[,option[,option[,...]]]</b></b></dt> 
<dd>Normally, if QEMU is compiled with graphical window support, it displays output such as guest graphics, guest console, and the QEMU monitor in a window. With this option, you can have QEMU listen on VNC display display and redirect the VGA display over the VNC session. It is very useful to enable the usb tablet device when using this option (option <b>-device usb-tablet</b>). When using the VNC display, you must use the <b>-k</b> parameter to set the keyboard layout if you are not using en-us. Valid syntax for the display is</dd>
</dl> <dl> 
<dt><b><b>to=L</b></b></dt> 
<dd>With this option, QEMU will try next available VNC displays, until the number L, if the originally defined &quot;-vnc display&quot; is not available, e.g. port 5900+display is already used by another application. By default, to=0.</dd> 
<dt><b><b>host:d</b></b></dt> 
<dd>TCP connections will only be allowed from host on display d. By convention the TCP port is 5900+d. Optionally, host can be omitted in which case the server will accept connections from any host.</dd> 
<dt><b><b>unix:path</b></b></dt> 
<dd>Connections will be allowed over UNIX domain sockets where path is the location of a unix socket to listen for connections on.</dd> 
<dt><b><b>none</b></b></dt> 
<dd>VNC is initialized but not started. The monitor <b>change</b> command can be used to later start the VNC server.</dd>
</dl>
<p>Following the display value there may be one or more option flags separated by commas. Valid options are</p> <dl> 
<dt><b><b>reverse=on|off</b></b></dt> 
<dd>Connect to a listening VNC client via a &quot;reverse&quot; connection. The client is specified by the display. For reverse network connections (host:d,``reverse``), the d argument is a TCP port number, not a display number.</dd> 
<dt><b><b>websocket=on|off</b></b></dt> 
<dd>Opens an additional TCP listening port dedicated to VNC Websocket connections. If a bare websocket option is given, the Websocket port is 5700+display. An alternative port can be specified with the syntax <b>websocket</b>=port. <p>If host is specified connections will only be allowed from this host. It is possible to control the websocket listen address independently, using the syntax <b>websocket</b>=host:port.</p> <p>Websocket could be allowed over UNIX domain socket, using the syntax <b>websocket</b>=unix:path, where path is the location of a unix socket to listen for connections on.</p> <p>If no TLS credentials are provided, the websocket connection runs in unencrypted mode. If TLS credentials are provided, the websocket connection requires encrypted client connections.</p> </dd> 
<dt><b><b>password=on|off</b></b></dt> 
<dd>Require that password based authentication is used for client connections. <p>The password must be set separately using the <b>set_password</b> command in the QEMU Monitor &lt;#qemu-monitor&gt;. The syntax to change your password is: <b>set_password &lt;protocol&gt; &lt;password&gt;</b> where &lt;protocol&gt; could be either &quot;vnc&quot; or &quot;spice&quot;.</p> <p>If you would like to change &lt;protocol&gt; password expiration, you should use <b>expire_password &lt;protocol&gt; &lt;expiration-time&gt;</b> where expiration time could be one of the following options: now, never, +seconds or UNIX time of expiration, e.g. +60 to make password expire in 60 seconds, or 1335196800 to make password expire on &quot;Mon Apr 23 12:00:00 EDT 2012&quot; (UNIX time for this date and time).</p> <p>You can also use keywords &quot;now&quot; or &quot;never&quot; for the expiration time to allow &lt;protocol&gt; password to expire immediately or never expire.</p> </dd> 
<dt><b><b>password-secret=&lt;secret-id&gt;</b></b></dt> 
<dd>Require that password based authentication is used for client connections, using the password provided by the <b>secret</b> object identified by <b>secret-id</b>.</dd> 
<dt><b><b>tls-creds=ID</b></b></dt> 
<dd>Provides the ID of a set of TLS credentials to use to secure the VNC server. They will apply to both the normal VNC server socket and the websocket socket (if enabled). Setting TLS credentials will cause the VNC server socket to enable the VeNCrypt auth mechanism. The credentials should have been previously created using the <b>-object tls-creds</b> argument.</dd> 
<dt><b><b>tls-authz=ID</b></b></dt> 
<dd>Provides the ID of the QAuthZ authorization object against which the client's x509 distinguished name will validated. This object is only resolved at time of use, so can be deleted and recreated on the fly while the VNC server is active. If missing, it will default to denying access.</dd> 
<dt><b><b>sasl=on|off</b></b></dt> 
<dd>Require that the client use SASL to authenticate with the VNC server. The exact choice of authentication method used is controlled from the system / user's SASL configuration file for the 'qemu' service. This is typically found in /etc/sasl2/qemu.conf. If running QEMU as an unprivileged user, an environment variable SASL_CONF_PATH can be used to make it search alternate locations for the service config. While some SASL auth methods can also provide data encryption (eg GSSAPI), it is recommended that SASL always be combined with the 'tls' and 'x509' settings to enable use of SSL and server certificates. This ensures a data encryption preventing compromise of authentication credentials. See the VNC security &lt;#vnc-security&gt; section in the System Emulation Users Guide for details on using SASL authentication.</dd> 
<dt><b><b>sasl-authz=ID</b></b></dt> 
<dd>Provides the ID of the QAuthZ authorization object against which the client's SASL username will validated. This object is only resolved at time of use, so can be deleted and recreated on the fly while the VNC server is active. If missing, it will default to denying access.</dd> 
<dt><b><b>acl=on|off</b></b></dt> 
<dd>Legacy method for enabling authorization of clients against the x509 distinguished name and SASL username. It results in the creation of two <b>authz-list</b> objects with IDs of <b>vnc.username</b> and <b>vnc.x509dname</b>. The rules for these objects must be configured with the HMP ACL commands. <p>This option is deprecated and should no longer be used. The new <b>sasl-authz</b> and <b>tls-authz</b> options are a replacement.</p> </dd> 
<dt><b><b>lossy=on|off</b></b></dt> 
<dd>Enable lossy compression methods (gradient, JPEG, ...). If this option is set, VNC client may receive lossy framebuffer updates depending on its encoding settings. Enabling this option can save a lot of bandwidth at the expense of quality.</dd> 
<dt><b><b>non-adaptive=on|off</b></b></dt> 
<dd>Disable adaptive encodings. Adaptive encodings are enabled by default. An adaptive encoding will try to detect frequently updated screen regions, and send updates in these regions using a lossy encoding (like JPEG). This can be really helpful to save bandwidth when playing videos. Disabling adaptive encodings restores the original static behavior of encodings like Tight.</dd> 
<dt><b><b>share=allow-exclusive|force-shared|ignore</b></b></dt> 
<dd>Set display sharing policy. 'allow-exclusive' allows clients to ask for exclusive access. As suggested by the rfb spec this is implemented by dropping other connections. Connecting multiple clients in parallel requires all clients asking for a shared session (vncviewer: -shared switch). This is the default. 'force-shared' disables exclusive client access. Useful for shared desktop sessions, where you don't want someone forgetting specify -shared disconnect everybody else. 'ignore' completely ignores the shared flag and allows everybody connect unconditionally. Doesn't conform to the rfb spec but is traditional QEMU behavior.</dd> 
<dt><b><b>key-delay-ms</b></b></dt> 
<dd>Set keyboard delay, for key down and key up events, in milliseconds. Default is 10. Keyboards are low-bandwidth devices, so this slowdown can help the device and guest to keep up and not lose events in case events are arriving in bulk. Possible causes for the latter are flaky network connections, or scripts for automated testing.</dd> 
<dt><b><b>audiodev=audiodev</b></b></dt> 
<dd>Use the specified audiodev when the VNC client requests audio transmission. When not using an -audiodev argument, this option must be omitted, otherwise is must be present and specify a valid audiodev.</dd> 
<dt><b><b>power-control=on|off</b></b></dt> 
<dd>Permit the remote client to issue shutdown, reboot or reset power control requests.</dd>
</dl>
<h3>i386 target only</h3> <dl> 
<dt><b><b>-win2k-hack</b></b></dt> 
<dd>Use it when installing Windows 2000 to avoid a disk full bug. After Windows 2000 is installed, you no longer need this option (this option slows down the IDE transfers). Synonym of <b>-global</b> <b>ide-device.win2k-install-hack=on</b>.</dd> 
<dt><b><b>-no-fd-bootchk</b></b></dt> 
<dd>Disable boot signature checking for floppy disks in BIOS. May be needed to boot from old floppy disks. Synonym of <b>-m fd-bootchk=off</b>.</dd> 
<dt><b><b>-acpitable [sig=str][,rev=n][,oem_id=str][,oem_table_id=str][,oem_rev=n] [,asl_compiler_id=str][,asl_compiler_rev=n][,data=file1[:file2]...]</b></b></dt> 
<dd>Add ACPI table with specified header fields and context from specified files. For file=, take whole ACPI table from the specified files, including all ACPI headers (possible overridden by other options). For data=, only data portion of the table is used, all header information is specified in the command line. If a SLIC table is supplied to QEMU, then the SLIC's oem_id and oem_table_id fields will override the same in the RSDT and the FADT (a.k.a. FACP), in order to ensure the field matches required by the Microsoft SLIC spec and the ACPI spec.</dd> 
<dt><b><b>-smbios file=binary</b></b></dt> 
<dd>Load SMBIOS entry from binary file.</dd> 
<dt><b><b>-smbios type=0[,vendor=str][,version=str][,date=str][,release=%d.%d][,uefi=on|off]</b></b></dt> 
<dd>Specify SMBIOS type 0 fields</dd> 
<dt><b><b>-smbios type=1[,manufacturer=str][,product=str][,version=str][,serial=str][,uuid=uuid][,sku=str][,family=str]</b></b></dt> 
<dd>Specify SMBIOS type 1 fields</dd> 
<dt><b><b>-smbios type=2[,manufacturer=str][,product=str][,version=str][,serial=str][,asset=str][,location=str]</b></b></dt> 
<dd>Specify SMBIOS type 2 fields</dd> 
<dt><b><b>-smbios type=3[,manufacturer=str][,version=str][,serial=str][,asset=str][,sku=str]</b></b></dt> 
<dd>Specify SMBIOS type 3 fields</dd> 
<dt><b><b>-smbios type=4[,sock_pfx=str][,manufacturer=str][,version=str][,serial=str][,asset=str][,part=str][,processor-family=%d][,processor-id=%d]</b></b></dt> 
<dd>Specify SMBIOS type 4 fields</dd> 
<dt><b><b>-smbios type=9[,slot_designation=str][,slot_type=%d][,slot_data_bus_width=%d][,current_usage=%d][,slot_length=%d][,slot_id=%d][,slot_characteristics1=%d][,slot_characteristics12=%d][,pci_device=str]</b></b></dt> 
<dd>Specify SMBIOS type 9 fields</dd> 
<dt><b><b>-smbios type=11[,value=str][,path=filename]</b></b></dt> 
<dd>Specify SMBIOS type 11 fields <p>This argument can be repeated multiple times, and values are added in the order they are parsed. Applications intending to use OEM strings data are encouraged to use their application name as a prefix for the value string. This facilitates passing information for multiple applications concurrently.</p> <p>The <b>value=str</b> syntax provides the string data inline, while the <b>path=filename</b> syntax loads data from a file on disk. Note that the file is not permitted to contain any NUL bytes.</p> <p>Both the <b>value</b> and <b>path</b> options can be repeated multiple times and will be added to the SMBIOS table in the order in which they appear.</p> <p>Note that on the x86 architecture, the total size of all SMBIOS tables is limited to 65535 bytes. Thus the OEM strings data is not suitable for passing large amounts of data into the guest. Instead it should be used as a indicator to inform the guest where to locate the real data set, for example, by specifying the serial ID of a block device.</p> <p>An example passing three strings is</p> </dd>
</dl> 
<pre>-smbios type=11,value=cloud-init:ds=nocloud-net;s=http://10.10.0.1:8000/,\
                value=anaconda:method=http://dl.fedoraproject.org/pub/fedora/linux/releases/25/x86_64/os,\
                path=/some/file/with/oemstringsdata.txt
</pre>
<p>In the guest OS this is visible with the <b>dmidecode</b> command</p> 
<pre>$ dmidecode -t 11
Handle 0x0E00, DMI type 11, 5 bytes
OEM Strings
     String 1: cloud-init:ds=nocloud-net;s=http://10.10.0.1:8000/
     String 2: anaconda:method=http://dl.fedoraproject.org/pub/fedora/linux/releases/25/x86_64/os
     String 3: myapp:some extra data
</pre>
<dl> 
<dt><b><b>-smbios type=17[,loc_pfx=str][,bank=str][,manufacturer=str][,serial=str][,asset=str][,part=str][,speed=%d]</b></b></dt> 
<dd>Specify SMBIOS type 17 fields</dd> 
<dt><b><b>-smbios type=41[,designation=str][,kind=str][,instance=%d][,pcidev=str]</b></b></dt> 
<dd>Specify SMBIOS type 41 fields <p>This argument can be repeated multiple times. Its main use is to allow network interfaces be created as <b>enoX</b> on Linux, with X being the instance number, instead of the name depending on the interface position on the PCI bus.</p> <p>Here is an example of use:</p> </dd>
</dl> 
<pre>-netdev user,id=internet \
-device virtio-net-pci,mac=50:54:00:00:00:42,netdev=internet,id=internet-dev \
-smbios type=41,designation='Onboard LAN',instance=1,kind=ethernet,pcidev=internet-dev
</pre>
<p>In the guest OS, the device should then appear as <b>eno1</b>:</p>
<p>..parsed-literal:</p> 
<pre>$ ip -brief l
lo               UNKNOWN        00:00:00:00:00:00 &lt;LOOPBACK,UP,LOWER_UP&gt;
eno1             UP             50:54:00:00:00:42 &lt;BROADCAST,MULTICAST,UP,LOWER_UP&gt;
</pre>
<p>Currently, the PCI device has to be attached to the root bus.</p><h3>Network options</h3> <dl> 
<dt><b><b>-nic [tap|passt|bridge|user|l2tpv3|vde|netmap|af-xdp|vhost-user|socket][,...][,mac=macaddr][,model=mn]</b></b></dt> 
<dd>This option is a shortcut for configuring both the on-board (default) guest NIC hardware and the host network backend in one go. The host backend options are the same as with the corresponding <b>-netdev</b> options below. The guest NIC model can be set with <b>model=modelname</b>. Use <b>model=help</b> to list the available device types. The hardware MAC address can be set with <b>mac=macaddr</b>. <p>The following two example do exactly the same, to show how <b>-nic</b> can be used to shorten the command line length:</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -netdev user,id=n1,ipv6=off -device e1000,netdev=n1,mac=52:54:98:76:54:32
qemu-system-x86_64 -nic user,ipv6=off,model=e1000,mac=52:54:98:76:54:32
</pre>
<dl> 
<dt><b><b>-nic none</b></b></dt> 
<dd>Indicate that no network devices should be configured. It is used to override the default configuration (default NIC with &quot;user&quot; host network backend) which is activated if no other networking options are provided.</dd> 
<dt><b><b>-netdev passt,id=str[,option][,...]</b></b></dt> 
<dd>Configure a passt network backend which requires no administrator privilege to run. Valid options are:</dd>
</dl> <dl> 
<dt><b><b>id=id</b></b></dt> 
<dd>Assign symbolic name for use in monitor commands.</dd> 
<dt><b><b>path=file</b></b></dt> 
<dd>Filename of the passt program to run. If it is not provided, passt command will be started with the help of the PATH environment variable.</dd> 
<dt><b><b>quiet=on|off</b></b></dt> 
<dd>By default, <b>quiet=on</b> to disable informational message from passt. <b>quiet=on</b> is passed as <b>--quiet</b> to passt.</dd> 
<dt><b><b>vhost-user=on|off</b></b></dt> 
<dd>By default, <b>vhost-user=off</b> and QEMU uses the stream network backend to communicate with passt. If <b>vhost-user=on</b>, passt is started with <b>--vhost-user</b> and QEMU uses the vhost-user network backend to communicate with passt.</dd> 
<dt><b><b>@mtu</b></b></dt> 
<dd>Assign MTU via DHCP/NDP</dd> 
<dt><b><b>address</b></b></dt> 
<dd>IPv4 or IPv6 address</dd> 
<dt><b><b>netmask</b></b></dt> 
<dd>IPv4 mask</dd> 
<dt><b><b>mac</b></b></dt> 
<dd>source MAC address</dd> 
<dt><b><b>gateway</b></b></dt> 
<dd>IPv4 or IPv6 address as gateway</dd> 
<dt><b><b>interface</b></b></dt> 
<dd>Interface for addresses and routes</dd> 
<dt><b><b>outbound</b></b></dt> 
<dd>Bind to address as outbound source</dd> 
<dt><b><b>outbound-if4</b></b></dt> 
<dd>Bind to outbound interface for IPv4</dd> 
<dt><b><b>outbound-if6</b></b></dt> 
<dd>Bind to outbound interface for IPv6</dd> 
<dt><b><b>dns</b></b></dt> 
<dd>IPv4 or IPv6 address as DNS</dd> 
<dt><b><b>search</b></b></dt> 
<dd>Search domains</dd> 
<dt><b><b>fqdn</b></b></dt> 
<dd>FQDN to configure client with</dd> 
<dt><b><b>dhcp-dns</b></b></dt> 
<dd>Enable/disable DNS list in DHCP/DHCPv6/NDP</dd> 
<dt><b><b>dhcp-search</b></b></dt> 
<dd>Enable/disable list in DHCP/DHCPv6/NDP</dd> 
<dt><b><b>map-host-loopback</b></b></dt> 
<dd>Address to refer to host</dd> 
<dt><b><b>map-guest-addr</b></b></dt> 
<dd>Addr to translate to guest's address</dd> 
<dt><b><b>dns-forward</b></b></dt> 
<dd>Forward DNS queries sent to</dd> 
<dt><b><b>dns-host</b></b></dt> 
<dd>Host nameserver to direct queries to</dd> 
<dt><b><b>tcp</b></b></dt> 
<dd>Enable/disable TCP</dd> 
<dt><b><b>udp</b></b></dt> 
<dd>Enable/disable UDP</dd> 
<dt><b><b>icmp</b></b></dt> 
<dd>Enable/disable ICMP</dd> 
<dt><b><b>dhcp</b></b></dt> 
<dd>Enable/disable DHCP</dd> 
<dt><b><b>ndp</b></b></dt> 
<dd>Enable/disable NDP</dd> 
<dt><b><b>dhcpv6</b></b></dt> 
<dd>Enable/disable DHCPv6</dd> 
<dt><b><b>ra</b></b></dt> 
<dd>Enable/disable route advertisements</dd> 
<dt><b><b>freebind</b></b></dt> 
<dd>Bind to any address for forwarding</dd> 
<dt><b><b>ipv4</b></b></dt> 
<dd>Enable/disable IPv4</dd> 
<dt><b><b>ipv6</b></b></dt> 
<dd>Enable/disable IPv6</dd> 
<dt><b><b>tcp-ports</b></b></dt> 
<dd>TCP ports to forward</dd> 
<dt><b><b>udp-ports</b></b></dt> 
<dd>UDP ports to forward</dd> 
<dt><b><b>param=string</b></b></dt> 
<dd><b>string</b> will be passed to passt as a command line parameter, we can have multiple occurrences of the <b>param</b> parameter to pass multiple parameters to passt. <p>For instance, to pass <b>--trace --log=trace.log</b>:</p> </dd>
</dl>
 
<pre>qemu-system-x86_64 -nic passt,param=--trace,param=--log=trace.log
</pre>
<dl> 
<dt><b><b>-netdev user,id=id[,option][,option][,...]</b></b></dt> 
<dd>Configure user mode host network backend which requires no administrator privilege to run. Valid options are:</dd>
</dl> <dl> 
<dt><b><b>id=id</b></b></dt> 
<dd>Assign symbolic name for use in monitor commands.</dd> 
<dt><b><b>ipv4=on|off and ipv6=on|off</b></b></dt> 
<dd>Specify that either IPv4 or IPv6 must be enabled. If neither is specified both protocols are enabled.</dd> 
<dt><b><b>net=addr[/mask]</b></b></dt> 
<dd>Set IP network address the guest will see. Optionally specify the netmask, either in the form a.b.c.d or as number of valid top-most bits. Default is 10.0.2.0/24.</dd> 
<dt><b><b>host=addr</b></b></dt> 
<dd>Specify the guest-visible address of the host. Default is the 2nd IP in the guest network, i.e. x.x.x.2.</dd> 
<dt><b><b>ipv6-net=addr[/int]</b></b></dt> 
<dd>Set IPv6 network address the guest will see (default is fec0::/64). The network prefix is given in the usual hexadecimal IPv6 address notation. The prefix size is optional, and is given as the number of valid top-most bits (default is 64).</dd> 
<dt><b><b>ipv6-host=addr</b></b></dt> 
<dd>Specify the guest-visible IPv6 address of the host. Default is the 2nd IPv6 in the guest network, i.e. xxxx::2.</dd> 
<dt><b><b>restrict=on|off</b></b></dt> 
<dd>If this option is enabled, the guest will be isolated, i.e. it will not be able to contact the host and no guest IP packets will be routed over the host to the outside. This option does not affect any explicitly set forwarding rules.</dd> 
<dt><b><b>hostname=name</b></b></dt> 
<dd>Specifies the client hostname reported by the built-in DHCP server.</dd> 
<dt><b><b>dhcpstart=addr</b></b></dt> 
<dd>Specify the first of the 16 IPs the built-in DHCP server can assign. Default is the 15th to 31st IP in the guest network, i.e. x.x.x.15 to x.x.x.31.</dd> 
<dt><b><b>dns=addr</b></b></dt> 
<dd>Specify the guest-visible address of the virtual nameserver. The address must be different from the host address. Default is the 3rd IP in the guest network, i.e. x.x.x.3.</dd> 
<dt><b><b>ipv6-dns=addr</b></b></dt> 
<dd>Specify the guest-visible address of the IPv6 virtual nameserver. The address must be different from the host address. Default is the 3rd IP in the guest network, i.e. xxxx::3.</dd> 
<dt><b><b>dnssearch=domain</b></b></dt> 
<dd>Provides an entry for the domain-search list sent by the built-in DHCP server. More than one domain suffix can be transmitted by specifying this option multiple times. If supported, this will cause the guest to automatically try to append the given domain suffix(es) in case a domain name can not be resolved. <p>Example:</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -nic user,dnssearch=mgmt.example.org,dnssearch=example.org
</pre>
<dl> 
<dt><b><b>domainname=domain</b></b></dt> 
<dd>Specifies the client domain name reported by the built-in DHCP server.</dd> 
<dt><b><b>tftp=dir</b></b></dt> 
<dd>When using the user mode network stack, activate a built-in TFTP server. The files in dir will be exposed as the root of a TFTP server. The TFTP client on the guest must be configured in binary mode (use the command <b>bin</b> of the Unix TFTP client). The built-in TFTP server is read-only; it does not implement any command for writing files. QEMU will not write to this directory.</dd> 
<dt><b><b>tftp-server-name=name</b></b></dt> 
<dd>In BOOTP reply, broadcast name as the &quot;TFTP server name&quot; (RFC2132 option 66). This can be used to advise the guest to load boot files or configurations from a different server than the host address.</dd> 
<dt><b><b>bootfile=file</b></b></dt> 
<dd>When using the user mode network stack, broadcast file as the BOOTP filename. In conjunction with <b>tftp</b>, this can be used to network boot a guest from a local directory. <p>Example (using pxelinux):</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -hda linux.img -boot n -device e1000,netdev=n1 \
    -netdev user,id=n1,tftp=/path/to/tftp/files,bootfile=/pxelinux.0
</pre>
<dl> 
<dt><b><b>smb=dir[,smbserver=addr]</b></b></dt> 
<dd>When using the user mode network stack, activate a built-in SMB server so that Windows OSes can access to the host files in <b>dir</b> transparently. The IP address of the SMB server can be set to addr. By default the 4th IP in the guest network is used, i.e. x.x.x.4. <p>In the guest Windows OS, the line:</p> </dd>
</dl> 
<pre>10.0.2.4 smbserver
</pre>
<p>must be added in the file <b>C:\WINDOWS\LMHOSTS</b> (for windows 9x/Me) or <b>C:\WINNT\SYSTEM32\DRIVERS\ETC\LMHOSTS</b> (Windows NT/2000).</p>
<p>Then <b>dir</b> can be accessed in <b>\\smbserver\qemu</b>.</p>
<p>Note that a SAMBA server must be installed on the host OS.</p>
<dl> 
<dt><b><b>hostfwd=[tcp|udp|unix]:[[hostaddr]:hostport|hostpath]-[guestaddr]:guestport</b></b></dt> 
<dd>Redirect incoming TCP, UDP or UNIX connections to the host port hostport to the guest IP address guestaddr on guest port guestport. If guestaddr is not specified, its value is x.x.x.15 (default first address given by the built-in DHCP server). By specifying hostaddr, the rule can be bound to a specific host interface. If no connection type is set, TCP is used. This option can be given multiple times. <p>For example, to redirect host X11 connection from screen 1 to guest screen 0, use the following:</p> </dd>
</dl> 
<pre># on the host
qemu-system-x86_64 -nic user,hostfwd=tcp:127.0.0.1:6001-:6000
# this host xterm should open in the guest X11 server
xterm -display :1
</pre>
<p>To redirect telnet connections from host port 5555 to telnet port on the guest, use the following:</p> 
<pre># on the host
qemu-system-x86_64 -nic user,hostfwd=tcp::5555-:23
telnet localhost 5555
</pre>
<p>Then when you use on the host <b>telnet localhost 5555</b>, you connect to the guest telnet server.</p>
<p>To redirect host unix socket /tmp/vm to guest tcp socket 23 use following:</p> 
<pre># on the host
qemu-system-x86_64 -nic user,hostfwd=unix:/tmp/vm-:23
</pre>
<dl> 
<dt><b><b>guestfwd=[tcp]:server:port-dev</b>; <b>guestfwd=[tcp]:server:port-cmd:command</b></b></dt> 
<dd>Forward guest TCP connections to the IP address server on port port to the character device dev or to a program executed by cmd:command which gets spawned for each connection. This option can be given multiple times. <p>You can either use a chardev directly and have that one used throughout QEMU's lifetime, like in the following example:</p> </dd>
</dl> 
<pre># open 10.10.1.1:4321 on bootup, connect 10.0.2.100:1234 to it whenever
# the guest accesses it
qemu-system-x86_64 -nic user,guestfwd=tcp:10.0.2.100:1234-&lt;tcp:10.10.1.1:4321&gt;
</pre>
<p>Or you can execute a command on every TCP connection established by the guest, so that QEMU behaves similar to an inetd process for that virtual server:</p> 
<pre># call &quot;netcat 10.10.1.1 4321&quot; on every TCP connection to 10.0.2.100:1234
# and connect the TCP stream to its stdin/stdout
qemu-system-x86_64 -nic  'user,id=n1,guestfwd=tcp:10.0.2.100:1234-cmd:netcat 10.10.1.1 4321'
</pre>
<dl> 
<dt><b><b>-netdev tap,id=id[,fd=h][,ifname=name][,script=file][,downscript=dfile][,br=bridge][,helper=helper]</b></b></dt> 
<dd>Configure a host TAP network backend with ID id. <p>Use the network script file to configure it and the network script dfile to deconfigure it. If name is not provided, the OS automatically provides one. The default network configure script is <b>/etc/qemu-ifup</b> and the default network deconfigure script is <b>/etc/qemu-ifdown</b>. Use <b>script=no</b> or <b>downscript=no</b> to disable script execution.</p> <p>If running QEMU as an unprivileged user, use the network helper to configure the TAP interface and attach it to the bridge. The default network helper executable is <b>/usr/lib/qemu/qemu-bridge-helper</b> and the default bridge device is <b>br0</b>.</p> <p><b>fd</b>=h can be used to specify the handle of an already opened host TAP interface.</p> <p>Examples:</p> </dd>
</dl> 
<pre>#launch a QEMU instance with the default network script
qemu-system-x86_64 linux.img -nic tap
</pre>
 
<pre>#launch a QEMU instance with two NICs, each one connected
#to a TAP device
qemu-system-x86_64 linux.img \
        -netdev tap,id=nd0,ifname=tap0 -device e1000,netdev=nd0 \
        -netdev tap,id=nd1,ifname=tap1 -device rtl8139,netdev=nd1
</pre>
 
<pre>#launch a QEMU instance with the default network helper to
#connect a TAP device to bridge br0
qemu-system-x86_64 linux.img -device virtio-net-pci,netdev=n1 \
        -netdev tap,id=n1,&quot;helper=/usr/lib/qemu/qemu-bridge-helper&quot;
</pre>
<dl> 
<dt><b><b>-netdev bridge,id=id[,br=bridge][,helper=helper]</b></b></dt> 
<dd>Connect a host TAP network interface to a host bridge device. <p>Use the network helper helper to configure the TAP interface and attach it to the bridge. The default network helper executable is <b>/usr/lib/qemu/qemu-bridge-helper</b> and the default bridge device is <b>br0</b>.</p> <p>Examples:</p> </dd>
</dl> 
<pre>#launch a QEMU instance with the default network helper to
#connect a TAP device to bridge br0
qemu-system-x86_64 linux.img -netdev bridge,id=n1 -device virtio-net,netdev=n1
</pre>
 
<pre>#launch a QEMU instance with the default network helper to
#connect a TAP device to bridge qemubr0
qemu-system-x86_64 linux.img -netdev bridge,br=qemubr0,id=n1 -device virtio-net,netdev=n1
</pre>
<dl> 
<dt><b><b>-netdev socket,id=id[,fd=h][,listen=[host]:port][,connect=host:port]</b></b></dt> 
<dd>This host network backend can be used to connect the guest's network to another QEMU virtual machine using a TCP socket connection. If <b>listen</b> is specified, QEMU waits for incoming connections on port (host is optional). <b>connect</b> is used to connect to another QEMU instance using the <b>listen</b> option. <b>fd</b>=h specifies an already opened TCP socket. <p>Example:</p> </dd>
</dl> 
<pre># launch a first QEMU instance
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n1,mac=52:54:00:12:34:56 \
                 -netdev socket,id=n1,listen=:1234
# connect the network of this instance to the network of the first instance
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n2,mac=52:54:00:12:34:57 \
                 -netdev socket,id=n2,connect=127.0.0.1:1234
</pre>
<dl> 
<dt><b><b>-netdev socket,id=id[,fd=h][,mcast=maddr:port[,localaddr=addr]]</b></b></dt> 
<dd>Configure a socket host network backend to share the guest's network traffic with another QEMU virtual machines using a UDP multicast socket, effectively making a bus for every QEMU with same multicast address maddr and port. NOTES:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Several QEMU can be running on different hosts and share same bus (assuming correct multicast setup for these hosts).</dd> 
<dt>2.</dt> 
<dd>mcast support is compatible with User Mode Linux (argument <b>ethN=mcast</b>), see &lt;http://user-mode-linux.sf.net&gt;.</dd> 
<dt>3.</dt> 
<dd>Use <b>fd=h</b> to specify an already opened UDP multicast socket.</dd>
</dl>
<p>Example:</p> 
<pre># launch one QEMU instance
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n1,mac=52:54:00:12:34:56 \
                 -netdev socket,id=n1,mcast=230.0.0.1:1234
# launch another QEMU instance on same &quot;bus&quot;
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n2,mac=52:54:00:12:34:57 \
                 -netdev socket,id=n2,mcast=230.0.0.1:1234
# launch yet another QEMU instance on same &quot;bus&quot;
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n3,mac=52:54:00:12:34:58 \
                 -netdev socket,id=n3,mcast=230.0.0.1:1234
</pre>
<p>Example (User Mode Linux compat.):</p> 
<pre># launch QEMU instance (note mcast address selected is UML's default)
qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n1,mac=52:54:00:12:34:56 \
                 -netdev socket,id=n1,mcast=239.192.168.1:1102
# launch UML
/path/to/linux ubd0=/path/to/root_fs eth0=mcast
</pre>
<p>Example (send packets from host's 1.2.3.4):</p> 
<pre>qemu-system-x86_64 linux.img \
                 -device e1000,netdev=n1,mac=52:54:00:12:34:56 \
                 -netdev socket,id=n1,mcast=239.192.168.1:1102,localaddr=1.2.3.4
</pre>
<dl> 
<dt><b><b>-netdev stream,id=str[,server=on|off],addr.type=inet,addr.host=host,addr.port=port[,to=maxport][,numeric=on|off][,keep-alive=on|off][,mptcp=on|off][,addr.ipv4=on|off][,addr.ipv6=on|off][,reconnect-ms=milliseconds]</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a TCP/IP socket.</dd>
</dl> <dl> 
<dt><b><b>server=on|off</b></b></dt> 
<dd>if <b>on</b> create a server socket</dd> 
<dt><b><b>addr.host=host,addr.port=port</b></b></dt> 
<dd>socket address to listen on (server=on) or connect to (server=off)</dd> 
<dt><b><b>to=maxport</b></b></dt> 
<dd>if present, this is range of possible addresses, with port between <b>port</b> and <b>maxport</b>.</dd> 
<dt><b><b>numeric=on|off</b></b></dt> 
<dd>if <b>on</b> <b>host</b> and <b>port</b> are guaranteed to be numeric, otherwise a name resolution should be attempted (default: <b>off</b>)</dd> 
<dt><b><b>keep-alive=on|off</b></b></dt> 
<dd>enable keep-alive when connecting to this socket. Not supported for passive sockets.</dd> 
<dt><b><b>mptcp=on|off</b></b></dt> 
<dd>enable multipath TCP</dd> 
<dt><b><b>ipv4=on|off</b></b></dt> 
<dd>whether to accept IPv4 addresses, default to try both IPv4 and IPv6</dd> 
<dt><b><b>ipv6=on|off</b></b></dt> 
<dd>whether to accept IPv6 addresses, default to try both IPv4 and IPv6</dd> 
<dt><b><b>reconnect-ms=milliseconds</b></b></dt> 
<dd>for a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0)</dd>
</dl>
<p>Example (two guests connected using a TCP/IP socket):</p> 
<pre># first VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              -netdev stream,id=net0,server=on,addr.type=inet,addr.host=localhost,addr.port=1234
# second VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:57 \
              -netdev stream,id=net0,server=off,addr.type=inet,addr.host=localhost,addr.port=1234,reconnect-ms=5000
</pre>
<dl> 
<dt><b><b>-netdev stream,id=str[,server=on|off],addr.type=unix,addr.path=path[,abstract=on|off][,tight=on|off][,reconnect-ms=milliseconds]</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a stream oriented unix domain socket.</dd>
</dl> <dl> 
<dt><b><b>server=on|off</b></b></dt> 
<dd>if <b>on</b> create a server socket</dd> 
<dt><b><b>addr.path=path</b></b></dt> 
<dd>filesystem path to use</dd> 
<dt><b><b>abstract=on|off</b></b></dt> 
<dd>if <b>on</b>, this is a Linux abstract socket address.</dd> 
<dt><b><b>tight=on|off</b></b></dt> 
<dd>if false, pad an abstract socket address with enough null bytes to make it fill struct sockaddr_un member sun_path.</dd> 
<dt><b><b>reconnect-ms=milliseconds</b></b></dt> 
<dd>for a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0)</dd>
</dl>
<p>Example (using passt as a replacement of -netdev user):</p> 
<pre># start passt server as a non privileged user
passt
UNIX domain socket bound at /tmp/passt_1.socket
# start QEMU to connect to passt
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0 \
              -netdev stream,id=net0,server=off,addr.type=unix,addr.path=/tmp/passt_1.socket
</pre>
<p>Example (two guests connected using a stream oriented unix domain socket):</p> 
<pre># first VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              netdev stream,id=net0,server=on,addr.type=unix,addr.path=/tmp/qemu0
# second VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:57 \
              -netdev stream,id=net0,server=off,addr.type=unix,addr.path=/tmp/qemu0,reconnect-ms=5000
</pre>
<dl> 
<dt><b><b>-netdev stream,id=str[,server=on|off],addr.type=fd,addr.str=file-descriptor[,reconnect-ms=milliseconds]</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a stream oriented socket file descriptor.</dd>
</dl> <dl> 
<dt><b><b>server=on|off</b></b></dt> 
<dd>if <b>on</b> create a server socket</dd> 
<dt><b><b>addr.str=file-descriptor</b></b></dt> 
<dd>file descriptor number to use as a socket</dd> 
<dt><b><b>reconnect-ms=milliseconds</b></b></dt> 
<dd>for a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0)</dd>
</dl>
<dl> 
<dt><b><b>-netdev dgram,id=str,remote.type=inet,remote.host=maddr,remote.port=port[,local.type=inet,local.host=addr]</b></b></dt> 
<dd>Configure a network backend to connect to a multicast address.</dd>
</dl> <dl> 
<dt><b><b>remote.host=maddr,remote.port=port</b></b></dt> 
<dd>multicast address</dd> 
<dt><b><b>local.host=addr</b></b></dt> 
<dd>specify the host address to send packets from</dd>
</dl>
<p>Example:</p> 
<pre># launch one QEMU instance
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              -netdev dgram,id=net0,remote.type=inet,remote.host=224.0.0.1,remote.port=1234
# launch another QEMU instance on same &quot;bus&quot;
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:57 \
              -netdev dgram,id=net0,remote.type=inet,remote.host=224.0.0.1,remote.port=1234
# launch yet another QEMU instance on same &quot;bus&quot;
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:58 \
              -netdev dgram,id=net0,remote.type=inet,remote.host=224.0.0.1,remote.port=1234
</pre>
<dl> 
<dt><b><b>-netdev dgram,id=str,remote.type=inet,remote.host=maddr,remote.port=port[,local.type=fd,local.str=file-descriptor]</b></b></dt> 
<dd>Configure a network backend to connect to a multicast address using a UDP socket file descriptor.</dd>
</dl> <dl> 
<dt><b><b>remote.host=maddr,remote.port=port</b></b></dt> 
<dd>multicast address</dd> 
<dt><b><b>local.str=file-descriptor</b></b></dt> 
<dd>File descriptor to use to send packets</dd>
</dl>
<dl> 
<dt><b><b>-netdev dgram,id=str,local.type=inet,local.host=addr,local.port=port[,remote.type=inet,remote.host=addr,remote.port=port]</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a datagram oriented unix domain socket.</dd>
</dl> <dl> 
<dt><b><b>local.host=addr,local.port=port</b></b></dt> 
<dd>IP address to use to send the packets from</dd> 
<dt><b><b>remote.host=addr,remote.port=port</b></b></dt> 
<dd>Destination IP address</dd>
</dl>
<p>Example (two guests connected using an UDP/IP socket):</p> 
<pre># first VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              -netdev dgram,id=net0,local.type=inet,local.host=localhost,local.port=1234,remote.type=inet,remote.host=localhost,remote.port=1235
# second VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              -netdev dgram,id=net0,local.type=inet,local.host=localhost,local.port=1235,remote.type=inet,remote.host=localhost,remote.port=1234
</pre>
<dl> 
<dt><b><b>-netdev dgram,id=str,local.type=unix,local.path=path[,remote.type=unix,remote.path=path]</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a datagram oriented unix socket.</dd>
</dl> <dl> 
<dt><b><b>local.path=path</b></b></dt> 
<dd>filesystem path to use to bind the socket</dd> 
<dt><b><b>remote.path=path</b></b></dt> 
<dd>filesystem path to use as a destination (see <a href="/docs/linux/man/2-sendto/">sendto</a>(2))</dd>
</dl>
<p>Example (two guests connected using an UDP/UNIX socket):</p> 
<pre># first VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:56 \
              -netdev dgram,id=net0,local.type=unix,local.path=/tmp/qemu0,remote.type=unix,remote.path=/tmp/qemu1
# second VM
qemu-system-x86_64 linux.img \
              -device virtio-net,netdev=net0,mac=52:54:00:12:34:57 \
              -netdev dgram,id=net0,local.type=unix,local.path=/tmp/qemu1,remote.type=unix,remote.path=/tmp/qemu0
</pre>
<dl> 
<dt><b><b>-netdev dgram,id=str,local.type=fd,local.str=file-descriptor</b></b></dt> 
<dd>Configure a network backend to connect to another QEMU virtual machine or a proxy using a datagram oriented socket file descriptor.</dd>
</dl> <dl> 
<dt><b><b>local.str=file-descriptor</b></b></dt> 
<dd>File descriptor to use to send packets</dd>
</dl>
<dl> 
<dt><b><b>-netdev l2tpv3,id=id,src=srcaddr,dst=dstaddr[,srcport=srcport][,dstport=dstport],txsession=txsession[,rxsession=rxsession][,ipv6=on|off][,udp=on|off][,cookie64=on|off][,counter=on|off][,pincounter=on|off][,txcookie=txcookie][,rxcookie=rxcookie][,offset=offset]</b></b></dt> 
<dd>Configure a L2TPv3 pseudowire host network backend. L2TPv3 (RFC3931) is a popular protocol to transport Ethernet (and other Layer 2) data frames between two systems. It is present in routers, firewalls and the Linux kernel (from version 3.3 onwards). <p>This transport allows a VM to communicate to another VM, router or firewall directly.</p> </dd>
</dl> <dl> 
<dt><b><b>src=srcaddr</b></b></dt> 
<dd>source address (mandatory)</dd> 
<dt><b><b>dst=dstaddr</b></b></dt> 
<dd>destination address (mandatory)</dd> 
<dt><b><b>udp=on</b></b></dt> 
<dd>select udp encapsulation (default is ip).</dd> 
<dt><b><b>srcport=srcport</b></b></dt> 
<dd>source udp port.</dd> 
<dt><b><b>dstport=dstport</b></b></dt> 
<dd>destination udp port.</dd> 
<dt><b><b>ipv6=on</b></b></dt> 
<dd>force v6, otherwise defaults to v4.</dd> 
<dt><b><b>rxcookie=rxcookie</b>; <b>txcookie=txcookie</b></b></dt> 
<dd>Cookies are a weak form of security in the l2tpv3 specification. Their function is mostly to prevent misconfiguration. By default they are 32 bit.</dd> 
<dt><b><b>cookie64=on</b></b></dt> 
<dd>Set cookie size to 64 bit instead of the default 32</dd> 
<dt><b><b>counter=off</b></b></dt> 
<dd>Force a 'cut-down' L2TPv3 with no counter as in draft-mkonstan-l2tpext-keyed-ipv6-tunnel-00</dd> 
<dt><b><b>pincounter=on</b></b></dt> 
<dd>Work around broken counter handling in peer. This may also help on networks which have packet reorder.</dd> 
<dt><b><b>offset=offset</b></b></dt> 
<dd>Add an extra offset between header and data</dd>
</dl>
<p>For example, to attach a VM running on host 4.3.2.1 via L2TPv3 to the bridge br-lan on the remote Linux host 1.2.3.4:</p> 
<pre># Setup tunnel on linux host using raw ip as encapsulation
# on 1.2.3.4
ip l2tp add tunnel remote 4.3.2.1 local 1.2.3.4 tunnel_id 1 peer_tunnel_id 1 \
    encap udp udp_sport 16384 udp_dport 16384
ip l2tp add session tunnel_id 1 name vmtunnel0 session_id \
    0xFFFFFFFF peer_session_id 0xFFFFFFFF
ifconfig vmtunnel0 mtu 1500
ifconfig vmtunnel0 up
brctl addif br-lan vmtunnel0
# on 4.3.2.1
# launch QEMU instance - if your network has reorder or is very lossy add ,pincounter
qemu-system-x86_64 linux.img -device e1000,netdev=n1 \
    -netdev l2tpv3,id=n1,src=4.2.3.1,dst=1.2.3.4,udp=on,srcport=16384,dstport=16384,rxsession=0xffffffff,txsession=0xffffffff,counter=on
</pre>
<dl> 
<dt><b><b>-netdev vde,id=id[,sock=socketpath][,port=n][,group=groupname][,mode=octalmode]</b></b></dt> 
<dd>Configure VDE backend to connect to PORT n of a vde switch running on host and listening for incoming connections on socketpath. Use GROUP groupname and MODE octalmode to change default ownership and permissions for communication port. This option is only available if QEMU has been compiled with vde support enabled. <p>Example:</p> </dd>
</dl> 
<pre># launch vde switch
vde_switch -F -sock /tmp/myswitch
# launch QEMU instance
qemu-system-x86_64 linux.img -nic vde,sock=/tmp/myswitch
</pre>
<dl> 
<dt><b><b>-netdev af-xdp,id=str,ifname=name[,mode=native|skb][,force-copy=on|off][,queues=n][,start-queue=m][,inhibit=on|off][,sock-fds=x:y:...:z][,map-path=/path/to/socket/map][,map-start-index=i]</b></b></dt> 
<dd>Configure AF_XDP backend to connect to a network interface 'name' using AF_XDP socket. A specific program attach mode for a default XDP program can be forced with 'mode', defaults to best-effort, where the likely most performant mode will be in use. Number of queues 'n' should generally match the number or queues in the interface, defaults to 1. Traffic arriving on non-configured device queues will not be delivered to the network backend.</dd>
</dl> 
<pre># set number of queues to 4
ethtool -L eth0 combined 4
# launch QEMU instance
qemu-system-x86_64 linux.img -device virtio-net-pci,netdev=n1 \
    -netdev af-xdp,id=n1,ifname=eth0,queues=4
</pre>
<p>'start-queue' option can be specified if a particular range of queues [m, m + n] should be in use. For example, this is may be necessary in order to use certain NICs in native mode. Kernel allows the driver to create a separate set of XDP queues on top of regular ones, and only these queues can be used for AF_XDP sockets. NICs that work this way may also require an additional traffic redirection with ethtool to these special queues.</p> 
<pre># set number of queues to 1
ethtool -L eth0 combined 1
# redirect all the traffic to the second queue (id: 1)
# note: drivers may require non-empty key/mask pair.
ethtool -N eth0 flow-type ether \
    dst 00:00:00:00:00:00 m FF:FF:FF:FF:FF:FE action 1
ethtool -N eth0 flow-type ether \
    dst 00:00:00:00:00:01 m FF:FF:FF:FF:FF:FE action 1
# launch QEMU instance
qemu-system-x86_64 linux.img -device virtio-net-pci,netdev=n1 \
    -netdev af-xdp,id=n1,ifname=eth0,queues=1,start-queue=1
</pre>
<p>XDP program can also be loaded externally. In this case 'inhibit' option should be set to 'on'. Either 'sock-fds' or 'map-path' can be used with 'inhibit' enabled. 'sock-fds' can be provided with file descriptors for already open but not bound XDP sockets already added to a socket map for corresponding queues. One socket per queue.</p> 
<pre>qemu-system-x86_64 linux.img -device virtio-net-pci,netdev=n1 \
    -netdev af-xdp,id=n1,ifname=eth0,queues=3,inhibit=on,sock-fds=15:16:17
</pre>
<p>For the 'inhibit' option set to 'on' used together with 'map-path' it is expected that the XDP program with the socket map is already loaded on the networking device and the map pinned into BPF file system. The path to the pinned map is then passed to QEMU which then creates the file descriptors and inserts them into the existing socket map.</p> 
<pre>qemu-system-x86_64 linux.img -device virtio-net-pci,netdev=n1 \
    -netdev af-xdp,id=n1,ifname=eth0,queues=2,inhibit=on,map-path=/sys/fs/bpf/xsks_map
</pre>
<p>Additionally, 'map-start-index' can be used to specify the start offset for insertion into the socket map. The combination of 'map-path' and 'sock-fds' together is not supported.</p>
<dl> 
<dt><b><b>-netdev vhost-user,chardev=id[,vhostforce=on|off][,queues=n]</b></b></dt> 
<dd>Establish a vhost-user netdev, backed by a chardev id. The chardev should be a unix domain socket backed one. The vhost-user uses a specifically defined protocol to pass vhost ioctl replacement messages to an application on the other end of the socket. On non-MSIX guests, the feature can be forced with vhostforce. Use 'queues=n' to specify the number of queues to be created for multiqueue vhost-user. <p>Example:</p> </dd>
</dl> 
<pre>qemu -m 512 -object memory-backend-file,id=mem,size=512M,mem-path=/hugetlbfs,share=on \
     -numa node,memdev=mem \
     -chardev socket,id=chr0,path=/path/to/socket \
     -netdev type=vhost-user,id=net0,chardev=chr0 \
     -device virtio-net-pci,netdev=net0
</pre>
<dl> 
<dt><b><b>-netdev vhost-vdpa[,vhostdev=/path/to/dev][,vhostfd=h]</b></b></dt> 
<dd>Establish a vhost-vdpa netdev. <p>vDPA device is a device that uses a datapath which complies with the virtio specifications with a vendor specific control path. vDPA devices can be both physically located on the hardware or emulated by software.</p> </dd> 
<dt><b><b>-netdev hubport,id=id,hubid=hubid[,netdev=nd]</b></b></dt> 
<dd>Create a hub port on the emulated hub with ID hubid. <p>The hubport netdev lets you connect a NIC to a QEMU emulated hub instead of a single netdev. Alternatively, you can also connect the hubport to another netdev with ID nd by using the <b>netdev=nd</b> option.</p> </dd> 
<dt><b><b>-net nic[,netdev=nd][,macaddr=mac][,model=type] [,name=name][,addr=addr][,vectors=v]</b></b></dt> 
<dd>Legacy option to configure or create an on-board (or machine default) Network Interface Card(NIC) and connect it either to the emulated hub with ID 0 (i.e. the default hub), or to the netdev nd. If model is omitted, then the default NIC model associated with the machine type is used. Note that the default NIC model may change in future QEMU releases, so it is highly recommended to always specify a model. Optionally, the MAC address can be changed to mac, the device address set to addr (PCI cards only), and a name can be assigned for use in monitor commands. Optionally, for PCI cards, you can specify the number v of MSI-X vectors that the card should have; this option currently only affects virtio cards; set v = 0 to disable MSI-X. If no <b>-net</b> option is specified, a single NIC is created. QEMU can emulate several different models of network card. Use <b>-net nic,model=help</b> for a list of available devices for your target.</dd> 
<dt><b><b>-net user|passt|tap|bridge|socket|l2tpv3|vde[,...][,name=name]</b></b></dt> 
<dd>Configure a host network backend (with the options corresponding to the same <b>-netdev</b> option) and connect it to the emulated hub 0 (the default hub). Use name to specify the name of the hub port.</dd>
</dl><h3>Character device options</h3>
<p>The general form of a character device option is:</p> <dl> 
<dt><b><b>-chardev backend,id=id[,mux=on|off][,options]</b></b></dt> 
<dd>Backend is one of: <b>null</b>, <b>socket</b>, <b>udp</b>, <b>msmouse</b>, <b>hub</b>, <b>vc</b>, <b>ringbuf</b>, <b>file</b>, <b>pipe</b>, <b>console</b>, <b>serial</b>, <b>pty</b>, <b>stdio</b>, <b>braille</b>, <b>parallel</b>, <b>spicevmc</b>, <b>spiceport</b>. The specific backend will determine the applicable options. <p>Use <b>-chardev help</b> to print all available chardev backend types.</p> <p>All devices must have an id, which can be any string up to 127 characters long. It is used to uniquely identify this device in other command line directives.</p> <p>A character device may be used in multiplexing mode by multiple front-ends. Specify <b>mux=on</b> to enable this mode. A multiplexer is a &quot;1:N&quot; device, and here the &quot;1&quot; end is your specified chardev backend, and the &quot;N&quot; end is the various parts of QEMU that can talk to a chardev. If you create a chardev with <b>id=myid</b> and <b>mux=on</b>, QEMU will create a multiplexer with your specified ID, and you can then configure multiple front ends to use that chardev ID for their input/output. Up to four different front ends can be connected to a single multiplexed chardev. (Without multiplexing enabled, a chardev can only be used by a single front end.) For instance you could use this to allow a single stdio chardev to be used by two serial ports and the QEMU monitor:</p> </dd>
</dl> 
<pre>-chardev stdio,mux=on,id=char0 \
-mon chardev=char0,mode=readline \
-serial chardev:char0 \
-serial chardev:char0
</pre>
<p>You can have more than one multiplexer in a system configuration; for instance you could have a TCP port multiplexed between UART 0 and UART 1, and stdio multiplexed between the QEMU monitor and a parallel port:</p> 
<pre>-chardev stdio,mux=on,id=char0 \
-mon chardev=char0,mode=readline \
-parallel chardev:char0 \
-chardev tcp,...,mux=on,id=char1 \
-serial chardev:char1 \
-serial chardev:char1
</pre>
<p>When you're using a multiplexed character device, some escape sequences are interpreted in the input. See the chapter about Keys in the character backend multiplexer &lt;#keys-in-the-character-backend-multiplexer&gt; in the System Emulation Users Guide for more details.</p>
<p>Note that some other command line options may implicitly create multiplexed character backends; for instance <b>-serial mon:stdio</b> creates a multiplexed stdio backend connected to the serial port and the QEMU monitor, and <b>-nographic</b> also multiplexes the console and the monitor to stdio.</p>
<p>If you need to aggregate data in the opposite direction (where one QEMU frontend interface receives input and output from multiple backend chardev devices), please refer to the paragraph below regarding chardev <b>hub</b> aggregator device configuration.</p>
<p>Every backend supports the <b>logfile</b> option, which supplies the path to a file to record all data transmitted via the backend. The <b>logappend</b> option controls whether the log file will be truncated or appended to when opened.</p><p>The available backends are:</p> <dl> 
<dt><b><b>-chardev null,id=id</b></b></dt> 
<dd>A void device. This device will not emit any data, and will drop any data it receives. The null backend does not take any options.</dd> 
<dt><b><b>-chardev socket,id=id[,TCP options or unix options][,server=on|off][,wait=on|off][,telnet=on|off][,websocket=on|off][,reconnect-ms=milliseconds][,tls-creds=id][,tls-authz=id]</b></b></dt> 
<dd>Create a two-way stream socket, which can be either a TCP or a unix socket. A unix socket will be created if <b>path</b> is specified. Behaviour is undefined if TCP options are specified for a unix socket. <p><b>server=on|off</b> specifies that the socket shall be a listening socket.</p> <p><b>wait=on|off</b> specifies that QEMU should not block waiting for a client to connect to a listening socket.</p> <p><b>telnet=on|off</b> specifies that traffic on the socket should interpret telnet escape sequences.</p> <p><b>websocket=on|off</b> specifies that the socket uses WebSocket protocol for communication.</p> <p><b>reconnect-ms</b> sets the timeout for reconnecting on non-server sockets when the remote end goes away. qemu will delay this many milliseconds and then attempt to reconnect. Zero disables reconnecting, and is the default.</p> <p><b>tls-creds</b> requests enablement of the TLS protocol for encryption, and specifies the id of the TLS credentials to use for the handshake. The credentials must be previously created with the <b>-object tls-creds</b> argument.</p> <p><b>tls-auth</b> provides the ID of the QAuthZ authorization object against which the client's x509 distinguished name will be validated. This object is only resolved at time of use, so can be deleted and recreated on the fly while the chardev server is active. If missing, it will default to denying access.</p> <p>TCP and unix socket options are given below:</p> </dd>
</dl> <dl> 
<dt><b><b>TCP options: port=port[,host=host][,to=to][,ipv4=on|off][,ipv6=on|off][,nodelay=on|off]</b></b></dt> 
<dd><b>host</b> for a listening socket specifies the local address to be bound. For a connecting socket species the remote host to connect to. <b>host</b> is optional for listening sockets. If not specified it defaults to <b>0.0.0.0</b>. <p><b>port</b> for a listening socket specifies the local port to be bound. For a connecting socket specifies the port on the remote host to connect to. <b>port</b> can be given as either a port number or a service name. <b>port</b> is required.</p> <p><b>to</b> is only relevant to listening sockets. If it is specified, and <b>port</b> cannot be bound, QEMU will attempt to bind to subsequent ports up to and including <b>to</b> until it succeeds. <b>to</b> must be specified as a port number.</p> <p><b>ipv4=on|off</b> and <b>ipv6=on|off</b> specify that either IPv4 or IPv6 must be used. If neither is specified the socket may use either protocol.</p> <p><b>nodelay=on|off</b> disables the Nagle algorithm.</p> </dd> 
<dt><b><b>unix options: path=path[,abstract=on|off][,tight=on|off]</b></b></dt> 
<dd><b>path</b> specifies the local path of the unix socket. <b>path</b> is required. <b>abstract=on|off</b> specifies the use of the abstract socket namespace, rather than the filesystem. Optional, defaults to false. <b>tight=on|off</b> sets the socket length of abstract sockets to their minimum, rather than the full sun_path length. Optional, defaults to true.</dd>
</dl>
<dl> 
<dt><b><b>-chardev udp,id=id[,host=host],port=port[,localaddr=localaddr][,localport=localport][,ipv4=on|off][,ipv6=on|off]</b></b></dt> 
<dd>Sends all traffic from the guest to a remote host over UDP. <p><b>host</b> specifies the remote host to connect to. If not specified it defaults to <b>localhost</b>.</p> <p><b>port</b> specifies the port on the remote host to connect to. <b>port</b> is required.</p> <p><b>localaddr</b> specifies the local address to bind to. If not specified it defaults to <b>0.0.0.0</b>.</p> <p><b>localport</b> specifies the local port to bind to. If not specified any available local port will be used.</p> <p><b>ipv4=on|off</b> and <b>ipv6=on|off</b> specify that either IPv4 or IPv6 must be used. If neither is specified the device may use either protocol.</p> </dd> 
<dt><b><b>-chardev msmouse,id=id</b></b></dt> 
<dd>Forward QEMU's emulated msmouse events to the guest. <b>msmouse</b> does not take any options.</dd> 
<dt><b><b>-chardev hub,id=id,chardevs.0=id[,chardevs.N=id]</b></b></dt> 
<dd>Explicitly create chardev backend hub device with the possibility to aggregate input from multiple backend devices and forward it to a single frontend device. Additionally, <b>hub</b> device takes the output from the frontend device and sends it back to all the connected backend devices. This allows for seamless interaction between different backend devices and a single frontend interface. Aggregation supported for up to 4 chardev devices. (Since 10.0) <p>For example, the following is a use case of 2 backend devices: virtual console <b>vc0</b> and a pseudo TTY <b>pty0</b> connected to a single virtio hvc console frontend device with a hub <b>hub0</b> help. Virtual console renders text to an image, which can be shared over the VNC protocol. In turn, pty backend provides bidirectional communication to the virtio hvc console over the pseudo TTY file. The example configuration can be as follows:</p> </dd>
</dl> 
<pre>-chardev pty,path=/tmp/pty,id=pty0 \
-chardev vc,id=vc0 \
-chardev hub,id=hub0,chardevs.0=pty0,chardevs.1=vc0 \
-device virtconsole,chardev=hub0 \
-vnc 0.0.0.0:0
</pre>
<p>Once QEMU starts VNC client and any TTY emulator can be used to control a single hvc console:</p> 
<pre># Start TTY emulator
tio /tmp/pty
# Start VNC client and switch to virtual console Ctrl-Alt-2
vncviewer :0
</pre>
<p>Several frontend devices is not supported. Stacking of multiplexers and hub devices is not supported as well.</p>
<dl> 
<dt><b><b>-chardev vc,id=id[[,width=width][,height=height]][[,cols=cols][,rows=rows]]</b></b></dt> 
<dd>Connect to a QEMU text console. <b>vc</b> may optionally be given a specific size. <p><b>width</b> and <b>height</b> specify the width and height respectively of the console, in pixels.</p> <p><b>cols</b> and <b>rows</b> specify that the console be sized to fit a text console with the given dimensions.</p> </dd> 
<dt><b><b>-chardev ringbuf,id=id[,size=size]</b></b></dt> 
<dd>Create a ring buffer with fixed size <b>size</b>. size must be a power of two and defaults to <b>64K</b>.</dd> 
<dt><b><b>-chardev file,id=id,path=path[,input-path=input-path]</b></b></dt> 
<dd>Log all traffic received from the guest to a file. <p><b>path</b> specifies the path of the file to be opened. This file will be created if it does not already exist, and overwritten if it does. <b>path</b> is required.</p> <p>If <b>input-path</b> is specified, this is the path of a second file which will be used for input. If <b>input-path</b> is not specified, no input will be available from the chardev.</p> <p>Note that <b>input-path</b> is not supported on Windows hosts.</p> </dd> 
<dt><b><b>-chardev pipe,id=id,path=path</b></b></dt> 
<dd>Create a two-way connection to the guest. The behaviour differs slightly between Windows hosts and other hosts: <p>On Windows, a single duplex pipe will be created at <b>\\.pipe\path</b>.</p> <p>On other hosts, 2 pipes will be created called <b>path.in</b> and <b>path.out</b>. Data written to <b>path.in</b> will be received by the guest. Data written by the guest can be read from <b>path.out</b>. QEMU will not create these fifos, and requires them to be present.</p> <p><b>path</b> forms part of the pipe path as described above. <b>path</b> is required.</p> </dd> 
<dt><b><b>-chardev console,id=id</b></b></dt> 
<dd>Send traffic from the guest to QEMU's standard output. <b>console</b> does not take any options. <p><b>console</b> is only available on Windows hosts.</p> </dd> 
<dt><b><b>-chardev serial,id=id,path=path</b></b></dt> 
<dd>Send traffic from the guest to a serial device on the host. <p>On Unix hosts serial will actually accept any tty device, not only serial lines.</p> <p><b>path</b> specifies the name of the serial device to open.</p> </dd> 
<dt><b><b>-chardev pty,id=id[,path=path]</b></b></dt> 
<dd>Create a new pseudo-terminal on the host and connect to it. <p><b>pty</b> is not available on Windows hosts.</p> <p>If <b>path</b> is specified, QEMU will create a symbolic link at that location which points to the new PTY device.</p> <p>This avoids having to make QMP or HMP monitor queries to find out what the new PTY device path is.</p> <p>Note that while QEMU will remove the symlink when it exits gracefully, it will not do so in case of crashes or on certain startup errors. It is recommended that the user checks and removes the symlink after QEMU terminates to account for this.</p> </dd> 
<dt><b><b>-chardev stdio,id=id[,signal=on|off]</b></b></dt> 
<dd>Connect to standard input and standard output of the QEMU process. <p><b>signal</b> controls if signals are enabled on the terminal, that includes exiting QEMU with the key sequence Control-c. This option is enabled by default, use <b>signal=off</b> to disable it.</p> </dd> 
<dt><b><b>-chardev braille,id=id</b></b></dt> 
<dd>Connect to a local BrlAPI server. <b>braille</b> does not take any options.</dd> 
<dt><b><b>-chardev parallel,id=id,path=path</b></b></dt> 

</dl> <dl> 
<dt><b><b>parallel</b> is only available on Linux, FreeBSD and DragonFlyBSD</b></dt> 
<dd>hosts. <p>Connect to a local parallel port.</p> <p><b>path</b> specifies the path to the parallel port device. <b>path</b> is required.</p> </dd>
</dl>
<dl> 
<dt><b><b>-chardev spicevmc,id=id,debug=debug,name=name</b></b></dt> 
<dd><b>spicevmc</b> is only available when spice support is built in. <p><b>debug</b> debug level for spicevmc</p> <p><b>name</b> name of spice channel to connect to</p> <p>Connect to a spice virtual machine channel, such as vdiport.</p> </dd> 
<dt><b><b>-chardev spiceport,id=id,debug=debug,name=name</b></b></dt> 
<dd><b>spiceport</b> is only available when spice support is built in. <p><b>debug</b> debug level for spicevmc</p> <p><b>name</b> name of spice port to connect to</p> <p>Connect to a spice port, allowing a Spice client to handle the traffic identified by a name (preferably a fqdn).</p> </dd>
</dl><h3>TPM device options</h3>
<p>The general form of a TPM device option is:</p> <dl> 
<dt><b><b>-tpmdev backend,id=id[,options]</b></b></dt> 
<dd>The specific backend type will determine the applicable options. The <b>-tpmdev</b> option creates the TPM backend and requires a <b>-device</b> option that specifies the TPM frontend interface model. <p>Use <b>-tpmdev help</b> to print all available TPM backend types.</p> </dd>
</dl><p>The available backends are:</p> <dl> 
<dt><b><b>-tpmdev passthrough,id=id,path=path,cancel-path=cancel-path</b></b></dt> 
<dd>(Linux-host only) Enable access to the host's TPM using the passthrough driver. <p><b>path</b> specifies the path to the host's TPM device, i.e., on a Linux host this would be <b>/dev/tpm0</b>. <b>path</b> is optional and by default <b>/dev/tpm0</b> is used.</p> <p><b>cancel-path</b> specifies the path to the host TPM device's sysfs entry allowing for cancellation of an ongoing TPM command. <b>cancel-path</b> is optional and by default QEMU will search for the sysfs entry to use.</p> <p>Some notes about using the host's TPM with the passthrough driver:</p> <p>The TPM device accessed by the passthrough driver must not be used by any other application on the host.</p> <p>Since the host's firmware (BIOS/UEFI) has already initialized the TPM, the VM's firmware (BIOS/UEFI) will not be able to initialize the TPM again and may therefore not show a TPM-specific menu that would otherwise allow the user to configure the TPM, e.g., allow the user to enable/disable or activate/deactivate the TPM. Further, if TPM ownership is released from within a VM then the host's TPM will get disabled and deactivated. To enable and activate the TPM again afterwards, the host has to be rebooted and the user is required to enter the firmware's menu to enable and activate the TPM. If the TPM is left disabled and/or deactivated most TPM commands will fail.</p> <p>To create a passthrough TPM use the following two options:</p> </dd>
</dl> 
<pre>-tpmdev passthrough,id=tpm0 -device tpm-tis,tpmdev=tpm0
</pre>
<p>Note that the <b>-tpmdev</b> id is <b>tpm0</b> and is referenced by <b>tpmdev=tpm0</b> in the device option.</p>
<dl> 
<dt><b><b>-tpmdev emulator,id=id,chardev=dev</b></b></dt> 
<dd>(Linux-host only) Enable access to a TPM emulator using Unix domain socket based chardev backend. <p><b>chardev</b> specifies the unique ID of a character device backend that provides connection to the software TPM server.</p> <p>To create a TPM emulator backend device with chardev socket backend:</p> </dd>
</dl> 
<pre>-chardev socket,id=chrtpm,path=/tmp/swtpm-sock -tpmdev emulator,id=tpm0,chardev=chrtpm -device tpm-tis,tpmdev=tpm0
</pre>
<h3>Boot Image or Kernel specific</h3>
<p>There are broadly 4 ways you can boot a system with QEMU.</p> <ul> <li>specify a firmware and let it control finding a kernel</li> <li>specify a firmware and pass a hint to the kernel to boot</li> <li>direct kernel image boot</li> <li>manually load files into the guest's address space</li>
</ul>
<p>The third method is useful for quickly testing kernels but as there is no firmware to pass configuration information to the kernel the hardware must either be probeable, the kernel built for the exact configuration or passed some configuration data (e.g. a DTB blob) which tells the kernel what drivers it needs. This exact details are often hardware specific.</p>
<p>The final method is the most generic way of loading images into the guest address space and used mostly for <b>bare metal</b> type development where the reset vectors of the processor are taken into account.</p>
<p>For x86 machines and some other architectures <b>-bios</b> will generally do the right thing with whatever it is given. For other machines the more strict <b>-pflash</b> option needs an image that is sized for the flash device for the given machine type.</p>
<p>Please see the QEMU System Emulator Targets &lt;#system-targets-ref&gt; section of the manual for more detailed documentation.</p> <dl> 
<dt><b><b>-bios file</b></b></dt> 
<dd>Set the filename for the BIOS.</dd> 
<dt><b><b>-pflash file</b></b></dt> 
<dd>Use file as a parallel flash image.</dd>
</dl><p>The kernel options were designed to work with Linux kernels although other things (like hypervisors) can be packaged up as a kernel executable image. The exact format of a executable image is usually architecture specific.</p>
<p>The way in which the kernel is started (what address it is loaded at, what if any information is passed to it via CPU registers, the state of the hardware when it is started, and so on) is also architecture specific. Typically it follows the specification laid down by the Linux kernel for how kernels for that architecture must be started.</p> <dl> 
<dt><b><b>-kernel bzImage</b></b></dt> 
<dd>Use bzImage as kernel image. The kernel can be either a Linux kernel or in multiboot format.</dd> 
<dt><b><b>-shim shim.efi</b></b></dt> 
<dd>Use 'shim.efi' to boot the kernel</dd> 
<dt><b><b>-append cmdline</b></b></dt> 
<dd>Use cmdline as kernel command line</dd>
</dl><dl> 
<dt><b><b>-initrd file</b></b></dt> 
<dd>Use file as initial ram disk.</dd> 
<dt><b><b>-initrd &quot;file1 arg=foo,file2&quot;</b></b></dt> 
<dd>This syntax is only available with multiboot. <p>Use file1 and file2 as modules and pass <b>arg=foo</b> as parameter to the first module. Commas can be provided in module parameters by doubling them on the command line to escape them:</p> </dd> 
<dt><b><b>-initrd &quot;bzImage earlyprintk=xen,,keep root=/dev/xvda1,initrd.img&quot;</b></b></dt> 
<dd>Multiboot only. Use bzImage as the first module with &quot;<b>earlyprintk=xen,keep root=/dev/xvda1</b>&quot; as its command line, and initrd.img as the second module.</dd> 
<dt><b><b>-dtb file</b></b></dt> 
<dd>Use file as a device tree binary (dtb) image and pass it to the kernel on boot.</dd>
</dl><p>Finally you can also manually load images directly into the address space of the guest. This is most useful for developers who already know the layout of their guest and take care to ensure something sane will happen when the reset vector executes.</p>
<p>The generic loader can be invoked by using the loader device:</p>
<p><b>-device loader,addr=&lt;addr&gt;,data=&lt;data&gt;,data-len=&lt;data-len&gt;[,data-be=&lt;data-be&gt;][,cpu-num=&lt;cpu-num&gt;]</b></p>
<p>there is also the guest loader which operates in a similar way but tweaks the DTB so a hypervisor loaded via <b>-kernel</b> can find where the guest image is:</p>
<p><b>-device guest-loader,addr=&lt;addr&gt;[,kernel=&lt;path&gt;,[bootargs=&lt;arguments&gt;]][,initrd=&lt;path&gt;]</b></p> <h3>Debug/Expert options</h3> <dl> 
<dt><b><b>-compat [deprecated-input=&lt;input-policy&gt;][,deprecated-output=&lt;output-policy&gt;]</b></b></dt> 
<dd>Set policy for handling deprecated management interfaces (experimental):</dd>
</dl> <dl> 
<dt><b><b>deprecated-input=accept</b> (default)</b></dt> 
<dd>Accept deprecated commands and arguments</dd> 
<dt><b><b>deprecated-input=reject</b></b></dt> 
<dd>Reject deprecated commands and arguments</dd> 
<dt><b><b>deprecated-input=crash</b></b></dt> 
<dd>Crash on deprecated commands and arguments</dd> 
<dt><b><b>deprecated-output=accept</b> (default)</b></dt> 
<dd>Emit deprecated command results and events</dd> 
<dt><b><b>deprecated-output=hide</b></b></dt> 
<dd>Suppress deprecated command results and events</dd>
</dl>
<p>Limitation: covers only syntactic aspects of QMP.</p>
<dl> 
<dt><b><b>-compat [unstable-input=&lt;input-policy&gt;][,unstable-output=&lt;output-policy&gt;]</b></b></dt> 
<dd>Set policy for handling unstable management interfaces (experimental):</dd>
</dl> <dl> 
<dt><b><b>unstable-input=accept</b> (default)</b></dt> 
<dd>Accept unstable commands and arguments</dd> 
<dt><b><b>unstable-input=reject</b></b></dt> 
<dd>Reject unstable commands and arguments</dd> 
<dt><b><b>unstable-input=crash</b></b></dt> 
<dd>Crash on unstable commands and arguments</dd> 
<dt><b><b>unstable-output=accept</b> (default)</b></dt> 
<dd>Emit unstable command results and events</dd> 
<dt><b><b>unstable-output=hide</b></b></dt> 
<dd>Suppress unstable command results and events</dd>
</dl>
<p>Limitation: covers only syntactic aspects of QMP.</p>
<dl> 
<dt><b><b>-fw_cfg [name=]name,file=file</b></b></dt> 
<dd>Add named fw_cfg entry with contents from file file. If the filename contains comma, you must double it (for instance, &quot;file=my,,file&quot; to use file &quot;my,file&quot;).</dd> 
<dt><b><b>-fw_cfg [name=]name,string=str</b></b></dt> 
<dd>Add named fw_cfg entry with contents from string str. If the string contains comma, you must double it (for instance, &quot;string=my,,string&quot; to use file &quot;my,string&quot;). <p>The terminating NUL character of the contents of str will not be included as part of the fw_cfg item data. To insert contents with embedded NUL characters, you have to use the file parameter.</p> <p>The fw_cfg entries are passed by QEMU through to the guest.</p> <p>Example:</p> </dd>
</dl> 
<pre>-fw_cfg name=opt/com.mycompany/blob,file=./my_blob.bin
</pre>
<p>creates an fw_cfg entry named opt/com.mycompany/blob with contents from ./my_blob.bin.</p>
<dl> 
<dt><b><b>-serial dev</b></b></dt> 
<dd>Redirect the virtual serial port to host character device dev. The default device is <b>vc</b> in graphical mode and <b>stdio</b> in non graphical mode. <p>This option can be used several times to simulate multiple serial ports.</p> <p>You can use <b>-serial none</b> to suppress the creation of default serial devices.</p> <p>Available character devices are:</p> </dd>
</dl> <dl> 
<dt><b><b>vc[:WxH]</b></b></dt> 
<dd>Virtual console. Optionally, a width and height can be given in pixel with</dd>
</dl> 
<pre>vc:800x600
</pre>
<p>It is also possible to specify width or height in characters:</p> 
<pre>vc:80Cx24C
</pre>
<dl> 
<dt><b><b>pty[:path]</b></b></dt> 
<dd>[Linux only] Pseudo TTY (a new PTY is automatically allocated). <p>If <b>path</b> is specified, QEMU will create a symbolic link at that location which points to the new PTY device.</p> <p>This avoids having to make QMP or HMP monitor queries to find out what the new PTY device path is.</p> <p>Note that while QEMU will remove the symlink when it exits gracefully, it will not do so in case of crashes or on certain startup errors. It is recommended that the user checks and removes the symlink after QEMU terminates to account for this.</p> </dd> 
<dt><b><b>none</b></b></dt> 
<dd>No device is allocated. Note that for machine types which emulate systems where a serial device is always present in real hardware, this may be equivalent to the <b>null</b> option, in that the serial device is still present but all output is discarded. For boards where the number of serial ports is truly variable, this suppresses the creation of the device.</dd> 
<dt><b><b>null</b></b></dt> 
<dd>A guest will see the UART or serial device as present in the machine, but all output is discarded, and there is no input. Conceptually equivalent to redirecting the output to <b>/dev/null</b>.</dd> 
<dt><b><b>chardev:id</b></b></dt> 
<dd>Use a named character device defined with the <b>-chardev</b> option.</dd> 
<dt><b><b>/dev/XXX</b></b></dt> 
<dd>[Linux only] Use host tty, e.g. <b>/dev/ttyS0</b>. The host serial port parameters are set according to the emulated ones.</dd> 
<dt><b><b>/dev/parportN</b></b></dt> 
<dd>[Linux only, parallel port only] Use host parallel port N. Currently SPP and EPP parallel port features can be used.</dd> 
<dt><b><b>file:filename</b></b></dt> 
<dd>Write output to filename. No character can be read.</dd> 
<dt><b><b>stdio</b></b></dt> 
<dd>[Unix only] standard input/output</dd> 
<dt><b><b>pipe:filename</b></b></dt> 
<dd>name pipe filename</dd> 
<dt><b><b>COMn</b></b></dt> 
<dd>[Windows only] Use host serial port n</dd> 
<dt><b><b>udp:[remote_host]:remote_port[@[src_ip]:src_port]</b></b></dt> 
<dd>This implements UDP Net Console. When remote_host or src_ip are not specified they default to <b>0.0.0.0</b>. When not using a specified src_port a random port is automatically chosen. <p>If you just want a simple readonly console you can use <b>netcat</b> or <b>nc</b>, by starting QEMU with: <b>-serial udp::4555</b> and nc as: <b>nc -u -l -p 4555</b>. Any time QEMU writes something to that port it will appear in the netconsole session.</p> <p>If you plan to send characters back via netconsole or you want to stop and start QEMU a lot of times, you should have QEMU use the same source port each time by using something like <b>-serial</b> <b>udp::4555@:4556</b> to QEMU. Another approach is to use a patched version of netcat which can listen to a TCP port and send and receive characters via udp. If you have a patched version of netcat which activates telnet remote echo and single char transfer, then you can use the following options to set up a netcat redirector to allow telnet on port 5555 to access the QEMU port.</p> </dd>
</dl> <dl> 
<dt><b><b>QEMU Options:</b></b></dt> 
<dd>-serial udp::4555@:4556</dd> 
<dt><b><b>netcat options:</b></b></dt> 
<dd>-u -P 4555 -L 0.0.0.0:4556 -t -p 5555 -I -T</dd> 
<dt><b><b>telnet options:</b></b></dt> 
<dd>localhost 5555</dd>
</dl>
<dl> 
<dt><b><b>tcp:[host]:port[,server=on|off][,wait=on|off][,nodelay=on|off][,reconnect-ms=milliseconds]</b></b></dt> 
<dd>The TCP Net Console has two modes of operation. It can send the serial I/O to a location or wait for a connection from a location. By default the TCP Net Console is sent to host at the port. If you use the <b>server=on</b> option QEMU will wait for a client socket application to connect to the port before continuing, unless the <b>wait=on|off</b> option was specified. The <b>nodelay=on|off</b> option disables the Nagle buffering algorithm. The <b>reconnect-ms</b> option only applies if <b>server=no</b> is set, if the connection goes down it will attempt to reconnect at the given interval. If host is omitted, 0.0.0.0 is assumed. Only one TCP connection at a time is accepted. You can use <b>telnet=on</b> to connect to the corresponding character device.</dd>
</dl> <dl> 
<dt><b><b>Example to send tcp console to 192.168.0.2 port 4444</b></b></dt> 
<dd>-serial &lt;tcp:192.168.0.2:4444&gt;</dd> 
<dt><b><b>Example to listen and wait on port 4444 for connection</b></b></dt> 
<dd>-serial &lt;tcp::4444,server=on&gt;</dd> 
<dt><b><b>Example to not wait and listen on ip 192.168.0.100 port 4444</b></b></dt> 
<dd>-serial &lt;tcp:192.168.0.100:4444,server=on,wait=off&gt;</dd>
</dl>
<dl> 
<dt><b><b>telnet:host:port[,server=on|off][,wait=on|off][,nodelay=on|off]</b></b></dt> 
<dd>The telnet protocol is used instead of raw tcp sockets. The options work the same as if you had specified <b>-serial tcp</b>. The difference is that the port acts like a telnet server or client using telnet option negotiation. This will also allow you to send the MAGIC_SYSRQ sequence if you use a telnet that supports sending the break sequence. Typically in unix telnet you do it with Control-] and then type &quot;send break&quot; followed by pressing the enter key.</dd> 
<dt><b><b>websocket:host:port,server=on[,wait=on|off][,nodelay=on|off]</b></b></dt> 
<dd>The WebSocket protocol is used instead of raw tcp socket. The port acts as a WebSocket server. Client mode is not supported.</dd> 
<dt><b><b>unix:path[,server=on|off][,wait=on|off][,reconnect-ms=milliseconds]</b></b></dt> 
<dd>A unix domain socket is used instead of a tcp socket. The option works the same as if you had specified <b>-serial tcp</b> except the unix domain socket path is used for connections.</dd> 
<dt><b><b>mon:dev_string</b></b></dt> 
<dd>This is a special option to allow the monitor to be multiplexed onto another serial port. The monitor is accessed with key sequence of Control-a and then pressing c. dev_string should be any one of the serial devices specified above. An example to multiplex the monitor onto a telnet server listening on port 4444 would be: <p><b>-serial mon:telnet::4444,server=on,wait=off</b></p> <p>When the monitor is multiplexed to stdio in this way, Ctrl+C will not terminate QEMU any more but will be passed to the guest instead.</p> </dd> 
<dt><b><b>braille</b></b></dt> 
<dd>Braille device. This will use BrlAPI to display the braille output on a real or fake device.</dd> 
<dt><b><b>msmouse</b></b></dt> 
<dd>Three button serial mouse. Configure the guest to use Microsoft protocol.</dd>
</dl>
<dl> 
<dt><b><b>-parallel dev</b></b></dt> 
<dd>Redirect the virtual parallel port to host device dev (same devices as the serial port). On Linux hosts, <b>/dev/parportN</b> can be used to use hardware devices connected on the corresponding host parallel port. <p>This option can be used several times to simulate up to 3 parallel ports.</p> <p>Use <b>-parallel none</b> to disable all parallel ports.</p> </dd> 
<dt><b><b>-monitor dev</b></b></dt> 
<dd>Redirect the monitor to host device dev (same devices as the serial port). The default device is <b>vc</b> in graphical mode and <b>stdio</b> in non graphical mode. Use <b>-monitor none</b> to disable the default monitor.</dd> 
<dt><b><b>-qmp dev</b></b></dt> 
<dd>Like <b>-monitor</b> but opens in 'control' mode. For example, to make QMP available on localhost port 4444:</dd>
</dl> 
<pre>-qmp tcp:localhost:4444,server=on,wait=off
</pre>
<p>Not all options are configurable via this syntax; for maximum flexibility use the <b>-mon</b> option and an accompanying <b>-chardev</b>.</p>
<dl> 
<dt><b><b>-qmp-pretty dev</b></b></dt> 
<dd>Like <b>-qmp</b> but uses pretty JSON formatting.</dd> 
<dt><b><b>-mon [chardev=]name[,mode=readline|control][,pretty=on|off]</b></b></dt> 
<dd>Set up a monitor connected to the chardev <b>name</b>. QEMU supports two monitors: the Human Monitor Protocol (HMP; for human interaction), and the QEMU Monitor Protocol (QMP; a JSON RPC-style protocol). The default is HMP; <b>mode=control</b> selects QMP instead. <b>pretty</b> is only valid when <b>mode=control</b>, turning on JSON pretty printing to ease human reading and debugging. <p>For example:</p> </dd>
</dl> 
<pre>-chardev socket,id=mon1,host=localhost,port=4444,server=on,wait=off \
-mon chardev=mon1,mode=control,pretty=on
</pre>
<p>enables the QMP monitor on localhost port 4444 with pretty-printing.</p>
<dl> 
<dt><b><b>-debugcon dev</b></b></dt> 
<dd>Redirect the debug console to host device dev (same devices as the serial port). The debug console is an I/O port which is typically port 0xe9; writing to that I/O port sends output to this device. The default device is <b>vc</b> in graphical mode and <b>stdio</b> in non graphical mode.</dd> 
<dt><b><b>-pidfile file</b></b></dt> 
<dd>Store the QEMU process PID in file. It is useful if you launch QEMU from a script.</dd> 
<dt><b><b>--preconfig</b></b></dt> 
<dd>Pause QEMU for interactive configuration before the machine is created, which allows querying and configuring properties that will affect machine initialization. Use QMP command 'x-exit-preconfig' to exit the preconfig state and move to the next state (i.e. run guest if -S isn't used or pause the second time if -S is used). This option is experimental.</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Do not start CPU at startup (you must type 'c' in the monitor).</dd> 
<dt><b><b>-overcommit mem-lock=on|off|on-fault</b></b></dt> 
 
<dt><b><b>-overcommit cpu-pm=on|off</b></b></dt> 
<dd>Run qemu with hints about host resource overcommit. The default is to assume that host overcommits all resources. <p>Locking qemu and guest memory can be enabled via <b>mem-lock=on</b> or <b>mem-lock=on-fault</b> (disabled by default). This works when host memory is not overcommitted and reduces the worst-case latency for guest. The on-fault option is better for reducing the memory footprint since it makes allocations lazy, but the pages still get locked in place once faulted by the guest or QEMU. Note that the two options are mutually exclusive.</p> <p>Guest ability to manage power state of host cpus (increasing latency for other processes on the same host cpu, but decreasing latency for guest) can be enabled via <b>cpu-pm=on</b> (disabled by default). This works best when host CPU is not overcommitted. When used, host estimates of CPU cycle and power utilization will be incorrect, not taking into account guest idle time.</p> </dd> 
<dt><b><b>-gdb dev</b></b></dt> 
<dd>Accept a gdb connection on device dev (see the GDB usage &lt;#gdb-usage&gt; chapter in the System Emulation Users Guide). Note that this option does not pause QEMU execution -- if you want QEMU to not start the guest until you connect with gdb and issue a <b>continue</b> command, you will need to also pass the <b>-S</b> option to QEMU. <p>The most usual configuration is to listen on a local TCP socket:</p> </dd>
</dl> 
<pre>-gdb tcp::3117
</pre>
<p>but you can specify other backends; UDP, pseudo TTY, or even stdio are all reasonable use cases. For example, a stdio connection allows you to start QEMU from within gdb and establish the connection via a pipe:</p> 
<pre>(gdb) target remote | exec qemu-system-x86_64 -gdb stdio ...
</pre>
<dl> 
<dt><b><b>-s</b></b></dt> 
<dd>Shorthand for -gdb &lt;tcp::1234&gt;, i.e. open a gdbserver on TCP port 1234 (see the GDB usage &lt;#gdb-usage&gt; chapter in the System Emulation Users Guide).</dd> 
<dt><b><b>-d item1[,...]</b></b></dt> 
<dd>Enable logging of specified items. Use '-d help' for a list of log items.</dd> 
<dt><b><b>-D logfile</b></b></dt> 
<dd>Output log in logfile instead of to stderr</dd> 
<dt><b><b>-dfilter range1[,...]</b></b></dt> 
<dd>Filter debug output to that relevant to a range of target addresses. The filter spec can be either start+size, start-size or start..end where start end and size are the addresses and sizes required. For example:</dd>
</dl> 
<pre>-dfilter 0x8000..0x8fff,0xffffffc000080000+0x200,0xffffffc000060000-0x1000
</pre>
<p>Will dump output for any code in the 0x1000 sized block starting at 0x8000 and the 0x200 sized block starting at 0xffffffc000080000 and another 0x1000 sized block starting at 0xffffffc00005f000.</p>
<dl> 
<dt><b><b>-seed number</b></b></dt> 
<dd>Force the guest to use a deterministic pseudo-random number generator, seeded with number. This does not affect crypto routines within the host.</dd> 
<dt><b><b>-L path</b></b></dt> 
<dd>Set the directory for the BIOS, VGA BIOS and keymaps. <p>To list all the data directories, use <b>-L help</b>.</p> </dd> 
<dt><b><b>-enable-kvm</b></b></dt> 
<dd>Enable KVM full virtualization support. This option is only available if KVM support is enabled when compiling.</dd> 
<dt><b><b>-xen-domid id</b></b></dt> 
<dd>Specify xen guest domain id (XEN only).</dd> 
<dt><b><b>-xen-attach</b></b></dt> 
<dd>Attach to existing xen domain. libxl will use this when starting QEMU (XEN only). Restrict set of available xen operations to specified domain id (XEN only).</dd> 
<dt><b><b>-no-reboot</b></b></dt> 
<dd>Exit instead of rebooting.</dd> 
<dt><b><b>-no-shutdown</b></b></dt> 
<dd>Don't exit QEMU on guest shutdown, but instead only stop the emulation. This allows for instance switching to monitor to commit changes to the disk image.</dd> 
<dt><b><b>-action event=action</b></b></dt> 
<dd>The action parameter serves to modify QEMU's default behavior when certain guest events occur. It provides a generic method for specifying the same behaviors that are modified by the <b>-no-reboot</b> and <b>-no-shutdown</b> parameters. <p>Examples:</p> <p><b>-action panic=none</b> <b>-action reboot=shutdown,shutdown=pause</b> <b>-device i6300esb -action watchdog=pause</b></p> </dd> 
<dt><b><b>-loadvm file</b></b></dt> 
<dd>Start right away with a saved state (<b>loadvm</b> in monitor)</dd> 
<dt><b><b>-daemonize</b></b></dt> 
<dd>Daemonize the QEMU process after initialization. QEMU will not detach from standard IO until it is ready to receive connections on any of its devices. This option is a useful way for external programs to launch QEMU without having to cope with initialization race conditions.</dd> 
<dt><b><b>-option-rom file</b></b></dt> 
<dd>Load the contents of file as an option ROM. This option is useful to load things like EtherBoot.</dd> 
<dt><b><b>-rtc [base=utc|localtime|datetime][,clock=host|rt|vm][,driftfix=none|slew]</b></b></dt> 
<dd>Specify <b>base</b> as <b>utc</b> or <b>localtime</b> to let the RTC start at the current UTC or local time, respectively. <b>localtime</b> is required for correct date in MS-DOS or Windows. To start at a specific point in time, provide datetime in the format <b>2006-06-17T16:01:21</b> or <b>2006-06-17</b>. The default base is UTC. <p>By default the RTC is driven by the host system time. This allows using of the RTC as accurate reference clock inside the guest, specifically if the host time is smoothly following an accurate external reference clock, e.g. via NTP. If you want to isolate the guest time from the host, you can set <b>clock</b> to <b>rt</b> instead, which provides a host monotonic clock if host support it. To even prevent the RTC from progressing during suspension, you can set <b>clock</b> to <b>vm</b> (virtual clock). '<b>clock=vm</b>' is recommended especially in icount mode in order to preserve determinism; however, note that in icount mode the speed of the virtual clock is variable and can in general differ from the host clock.</p> <p>Enable <b>driftfix</b> (i386 targets only) if you experience time drift problems, specifically with Windows' ACPI HAL. This option will try to figure out how many timer interrupts were not processed by the Windows guest and will re-inject them.</p> </dd> 
<dt><b><b>-icount [shift=N|auto][,align=on|off][,sleep=on|off][,rr=record|replay,rrfile=filename[,rrsnapshot=snapshot]]</b></b></dt> 
<dd>Enable virtual instruction counter. The virtual cpu will execute one instruction every 2^N ns of virtual time. If <b>auto</b> is specified then the virtual cpu speed will be automatically adjusted to keep virtual time within a few seconds of real time. <p>Note that while this option can give deterministic behavior, it does not provide cycle accurate emulation. Modern CPUs contain superscalar out of order cores with complex cache hierarchies. The number of instructions executed often has little or no correlation with actual performance.</p> <p>When the virtual cpu is sleeping, the virtual time will advance at default speed unless <b>sleep=off</b> is specified. With <b>sleep=off</b>, the virtual time will jump to the next timer deadline instantly whenever the virtual cpu goes to sleep mode and will not advance if no timer is enabled. This behavior gives deterministic execution times from the guest point of view. The default if icount is enabled is <b>sleep=on</b>. <b>sleep=off</b> cannot be used together with either <b>shift=auto</b> or <b>align=on</b>.</p> <p><b>align=on</b> will activate the delay algorithm which will try to synchronise the host clock and the virtual clock. The goal is to have a guest running at the real frequency imposed by the shift option. Whenever the guest clock is behind the host clock and if <b>align=on</b> is specified then we print a message to the user to inform about the delay. Currently this option does not work when <b>shift</b> is <b>auto</b>. Note: The sync algorithm will work for those shift values for which the guest clock runs ahead of the host clock. Typically this happens when the shift value is high (how high depends on the host machine). The default if icount is enabled is <b>align=off</b>.</p> <p>When the <b>rr</b> option is specified deterministic record/replay is enabled. The <b>rrfile=</b> option must also be provided to specify the path to the replay log. In record mode data is written to this file, and in replay mode it is read back. If the <b>rrsnapshot</b> option is given then it specifies a VM snapshot name. In record mode, a new VM snapshot with the given name is created at the start of execution recording. In replay mode this option specifies the snapshot name used to load the initial VM state.</p> </dd> 
<dt><b><b>-watchdog-action action</b></b></dt> 
<dd>The action controls what QEMU will do when the watchdog timer expires. The default is <b>reset</b> (forcefully reset the guest). Other possible actions are: <b>shutdown</b> (attempt to gracefully shutdown the guest), <b>poweroff</b> (forcefully poweroff the guest), <b>inject-nmi</b> (inject a NMI into the guest), <b>pause</b> (pause the guest), <b>debug</b> (print a debug message and continue), or <b>none</b> (do nothing). <p>Note that the <b>shutdown</b> action requires that the guest responds to ACPI signals, which it may not be able to do in the sort of situations where the watchdog would have expired, and thus <b>-watchdog-action shutdown</b> is not recommended for production use.</p> <p>Examples:</p> <p><b>-device i6300esb -watchdog-action pause</b></p> </dd> 
<dt><b><b>-echr numeric_ascii_value</b></b></dt> 
<dd>Change the escape character used for switching to the monitor when using monitor and serial sharing. The default is <b>0x01</b> when using the <b>-nographic</b> option. <b>0x01</b> is equal to pressing <b>Control-a</b>. You can select a different character from the ascii control keys where 1 through 26 map to Control-a through Control-z. For instance you could use the either of the following to change the escape character to Control-t. <p><b>-echr 0x14</b>; <b>-echr 20</b></p> </dd>
</dl><p>The -incoming option specifies the migration channel for an incoming migration. It may be used multiple times to specify multiple migration channel types. The channel type is specified in &lt;channel&gt;, or is 'main' for all other forms of -incoming. If multiple -incoming options are specified for a channel type, the last one takes precedence.</p> <dl> 
<dt><b><b>-incoming tcp:[host]:port[,to=maxport][,ipv4=on|off][,ipv6=on|off]</b></b></dt> 
 
<dt><b><b>-incoming rdma:host:port[,ipv4=on|off][,ipv6=on|off]</b></b></dt> 
<dd>Prepare for incoming migration, listen on a given tcp port.</dd> 
<dt><b><b>-incoming unix:socketpath</b></b></dt> 
<dd>Prepare for incoming migration, listen on a given unix socket.</dd> 
<dt><b><b>-incoming fd:fd</b></b></dt> 
<dd>Accept incoming migration from a given file descriptor.</dd> 
<dt><b><b>-incoming file:filename[,offset=offset]</b></b></dt> 
<dd>Accept incoming migration from a given file starting at offset. offset allows the common size suffixes, or a 0x prefix, but not both.</dd> 
<dt><b><b>-incoming exec:cmdline</b></b></dt> 
<dd>Accept incoming migration as an output from specified external command.</dd> 
<dt><b><b>-incoming &lt;channel&gt;</b></b></dt> 
<dd>Accept incoming migration on the migration channel. For the syntax of &lt;channel&gt;, see the QAPI documentation of <b>MigrationChannel</b>. Examples:</dd>
</dl> 
<pre>-incoming '{&quot;channel-type&quot;: &quot;main&quot;,
            &quot;addr&quot;: { &quot;transport&quot;: &quot;socket&quot;,
                      &quot;type&quot;: &quot;unix&quot;,
                      &quot;path&quot;: &quot;my.sock&quot; }}'
-incoming main,addr.transport=socket,addr.type=unix,addr.path=my.sock
</pre>
<dl> 
<dt><b><b>-incoming defer</b></b></dt> 
<dd>Wait for the URI to be specified via migrate_incoming. The monitor can be used to change settings (such as migration parameters) prior to issuing the migrate_incoming to allow the migration to begin.</dd> 
<dt><b><b>-only-migratable</b></b></dt> 
<dd>Only allow migratable devices. Devices will not be allowed to enter an unmigratable state.</dd> 
<dt><b><b>-nodefaults</b></b></dt> 
<dd>Don't create default devices. Normally, QEMU sets the default devices like serial port, parallel port, virtual console, monitor device, VGA adapter, floppy and CD-ROM drive and others. The <b>-nodefaults</b> option will disable all those default devices.</dd> 
<dt><b><b>-prom-env variable=value</b></b></dt> 
<dd>Set OpenBIOS nvram variable to given value (PPC, SPARC only).</dd>
</dl> 
<pre>qemu-system-sparc -prom-env 'auto-boot?=false' \
 -prom-env 'boot-device=sd(0,2,0):d' -prom-env 'boot-args=linux single'
</pre>
 
<pre>qemu-system-ppc -prom-env 'auto-boot?=false' \
 -prom-env 'boot-device=hd:2,\yaboot' \
 -prom-env 'boot-args=conf=hd:2,\yaboot.conf'
</pre>
<dl> 
<dt><b><b>-semihosting</b></b></dt> 
<dd>Enable Semihosting &lt;#semihosting&gt; mode (ARM, M68K, Xtensa, MIPS, RISC-V only). <p><b>Warning:</b></p> </dd>
</dl> <p>Note that this allows guest direct access to the host filesystem, so should only be used with a trusted guest OS.</p><p>See the -semihosting-config option documentation for further information about the facilities this enables.</p>
<dl> 
<dt><b><b>-semihosting-config [enable=on|off][,target=native|gdb|auto][,chardev=id][,userspace=on|off][,arg=str[,...]]</b></b></dt> 
<dd>Enable and configure Semihosting &lt;#semihosting&gt; (ARM, M68K, Xtensa, MIPS, RISC-V only). <p><b>Warning:</b></p> </dd>
</dl> <p>Note that this allows guest direct access to the host filesystem, so should only be used with a trusted guest OS.</p>
<dl> 
<dt><b><b>target=native|gdb|auto</b></b></dt> 
<dd>Defines where the semihosting calls will be addressed, to QEMU (<b>native</b>) or to GDB (<b>gdb</b>). The default is <b>auto</b>, which means <b>gdb</b> during debug sessions and <b>native</b> otherwise.</dd> 
<dt><b><b>chardev=str1</b></b></dt> 
<dd>Send the output to a chardev backend output for native or auto output when not in gdb</dd> 
<dt><b><b>userspace=on|off</b></b></dt> 
<dd>Allows code running in guest userspace to access the semihosting interface. The default is that only privileged guest code can make semihosting calls. Note that setting <b>userspace=on</b> should only be used if all guest code is trusted (for example, in bare-metal test case code).</dd> 
<dt><b><b>arg=str1,arg=str2,...</b></b></dt> 
<dd>Allows the user to pass input arguments, and can be used multiple times to build up a list. The old-style <b>-kernel</b>/<b>-append</b> method of passing a command line is still supported for backward compatibility. If both the <b>--semihosting-config arg</b> and the <b>-kernel</b>/<b>-append</b> are specified, the former is passed to semihosting as it always takes precedence.</dd>
</dl>
<dl> 
<dt><b><b>-sandbox arg[,obsolete=string][,elevateprivileges=string][,spawn=string][,resourcecontrol=string]</b></b></dt> 
<dd>Enable Seccomp mode 2 system call filter. 'on' will enable syscall filtering and 'off' will disable it. The default is 'off'.</dd>
</dl> <dl> 
<dt><b><b>obsolete=string</b></b></dt> 
<dd>Enable Obsolete system calls</dd> 
<dt><b><b>elevateprivileges=string</b></b></dt> 
<dd>Disable set*uid|gid system calls</dd> 
<dt><b><b>spawn=string</b></b></dt> 
<dd>Disable *fork and execve</dd> 
<dt><b><b>resourcecontrol=string</b></b></dt> 
<dd>Disable process affinity and schedular priority</dd>
</dl>
<dl> 
<dt><b><b>-readconfig file</b></b></dt> 
<dd>Read device configuration from file. This approach is useful when you want to spawn QEMU process with many command line options but you don't want to exceed the command line character limit.</dd> 
<dt><b><b>-no-user-config</b></b></dt> 
<dd>The <b>-no-user-config</b> option makes QEMU not load any of the user-provided config files on sysconfdir.</dd> 
<dt><b><b>-trace [[enable=]pattern][,events=file][,file=file]</b></b></dt> 
<dd>Specify tracing options. <p><b>[enable=]PATTERN</b></p> </dd>
</dl> <p>Immediately enable events matching <i>PATTERN</i> (either event name or a globbing pattern). This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend. To specify multiple events or patterns, specify the <b>-trace</b> option multiple times.</p><p>Use <b>-trace help</b> to print a list of names of trace points.</p>
<p><b>events=FILE</b></p> <p>Immediately enable events listed in <i>FILE</i>. The file must contain one event name (as listed in the <b>trace-events-all</b> file) per line; globbing patterns are accepted too. This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend.</p><p><b>file=FILE</b></p> <p>Log output traces to <i>FILE</i>. This option is only available if QEMU has been compiled with the <b>simple</b> tracing backend.</p><dl> 
<dt><b><b>-plugin file=file[,argname=argvalue]</b></b></dt> 
<dd>Load a plugin.</dd>
</dl> <dl> 
<dt><b><b>file=file</b></b></dt> 
<dd>Load the given plugin from a shared library file.</dd> 
<dt><b><b>argname=argvalue</b></b></dt> 
<dd>Argument passed to the plugin. (Can be given multiple times.)</dd>
</dl>
<dl> 
<dt><b><b>-run-with [async-teardown=on|off][,chroot=dir][,exit-with-parent=on|off][,user=username|uid:gid]</b></b></dt> 
<dd>Set QEMU process lifecycle options. <p><b>async-teardown=on</b> enables asynchronous teardown. A new process called &quot;cleanup/&lt;QEMU_PID&gt;&quot; will be created at startup sharing the address space with the main QEMU process, using clone. It will wait for the main QEMU process to terminate completely, and then exit. This allows QEMU to terminate very quickly even if the guest was huge, leaving the teardown of the address space to the cleanup process. Since the cleanup process shares the same cgroups as the main QEMU process, accounting is performed correctly. This only works if the cleanup process is not forcefully killed with SIGKILL before the main QEMU process has terminated completely.</p> <p><b>chroot=dir</b> can be used for doing a chroot to the specified directory immediately before starting the guest execution. This is especially useful in combination with <b>user=...</b>.</p> <p><b>exit-with-parent=on</b> causes QEMU to exit if the parent process of QEMU exits. This can be used when QEMU runs a captive appliance, where the lifetime of the appliance is scoped to the parent process. In case the parent process crashes, QEMU is still cleaned up. This only works on Linux, FreeBSD and macOS platforms.</p> <p><b>user=username</b> or <b>user=uid:gid</b> can be used to drop root privileges before starting guest execution. QEMU will use the <b>setuid</b> and <b>setgid</b> system calls to switch to the specified identity. Note that the <b>user=username</b> syntax will also apply the full set of supplementary groups for the user, whereas the <b>user=uid:gid</b> will use only the <b>gid</b> group.</p> </dd> 
<dt><b><b>-msg [timestamp=on|off][,guest-name=on|off]</b></b></dt> 
<dd>Control error message format.</dd>
</dl> <dl> 
<dt><b><b>timestamp=on|off</b></b></dt> 
<dd>Prefix messages with a timestamp. Default is off.</dd> 
<dt><b><b>guest-name=on|off</b></b></dt> 
<dd>Prefix messages with guest name but only if -name guest option is set otherwise the option is ignored. Default is off.</dd>
</dl>
<dl> 
<dt><b><b>-dump-vmstate file</b></b></dt> 
<dd>Dump json-encoded vmstate information for current machine type to file in file</dd> 
<dt><b><b>-enable-sync-profile</b></b></dt> 
<dd>Enable synchronization profiling.</dd> 
<dt><b><b>-perfmap</b></b></dt> 
<dd>Generate a map file for Linux perf tools that will allow basic profiling information to be broken down into basic blocks.</dd> 
<dt><b><b>-jitdump</b></b></dt> 
<dd>Generate a dump file for Linux perf tools that maps basic blocks to symbol names, line numbers and JITted code.</dd>
</dl><h3>Generic object creation</h3> <dl> 
<dt><b><b>-object typename[,prop1=value1,...]</b></b></dt> 
<dd>Create a new object of type typename setting properties in the order they are specified. Note that the 'id' property must be set. These objects are placed in the '/objects' path.</dd>
</dl> <dl> 
<dt><b><b>-object memory-backend-file,id=id,size=size,mem-path=dir,share=on|off,discard-data=on|off,merge=on|off,dump=on|off,prealloc=on|off,host-nodes=host-nodes,policy=default|preferred|bind|interleave,align=align,offset=offset,readonly=on|off,rom=on|off|auto</b></b></dt> 
<dd>Creates a memory file backend object, which can be used to back the guest RAM with huge pages. <p>The <b>id</b> parameter is a unique ID that will be used to reference this memory region in other parameters, e.g. <b>-numa</b>, <b>-device nvdimm</b>, etc.</p> <p>The <b>size</b> option provides the size of the memory region, and accepts common suffixes, e.g. <b>500M</b>.</p> <p>The <b>mem-path</b> provides the path to either a shared memory or huge page filesystem mount.</p> <p>The <b>share</b> boolean option determines whether the memory region is marked as private to QEMU, or shared. The latter allows a co-operating external process to access the QEMU memory region.</p> <p>Setting share=on might affect the ability to configure NUMA bindings for the memory backend under some circumstances, see Documentation/vm/numa_memory_policy.txt on the Linux kernel source tree for additional details.</p> <p>Setting the <b>discard-data</b> boolean option to on indicates that file contents can be destroyed when QEMU exits, to avoid unnecessarily flushing data to the backing file. Note that <b>discard-data</b> is only an optimization, and QEMU might not discard file contents if it aborts unexpectedly or is terminated using SIGKILL.</p> <p>The <b>merge</b> boolean option enables memory merge, also known as MADV_MERGEABLE, so that Kernel Samepage Merging will consider the pages for memory deduplication.</p> <p>Setting the <b>dump</b> boolean option to off excludes the memory from core dumps. This feature is also known as MADV_DONTDUMP.</p> <p>The <b>prealloc</b> boolean option enables memory preallocation.</p> <p>The <b>host-nodes</b> option binds the memory range to a list of NUMA host nodes.</p> <p>The <b>policy</b> option sets the NUMA policy to one of the following values:</p> </dd>
</dl> <dl> 
<dt><b><b>default</b></b></dt> 
<dd>default host policy</dd> 
<dt><b><b>preferred</b></b></dt> 
<dd>prefer the given host node list for allocation</dd> 
<dt><b><b>bind</b></b></dt> 
<dd>restrict memory allocation to the given host node list</dd> 
<dt><b><b>interleave</b></b></dt> 
<dd>interleave memory allocations across the given host node list</dd>
</dl>
<p>The <b>align</b> option specifies the base address alignment when QEMU <a href="/docs/linux/man/2-mmap/">mmap</a>(2) <b>mem-path</b>, and accepts common suffixes, eg <b>2M</b>. Some backend store specified by <b>mem-path</b> requires an alignment different than the default one used by QEMU, eg the device DAX /dev/dax0.0 requires 2M alignment rather than 4K. In such cases, users can specify the required alignment via this option.</p>
<p>The <b>offset</b> option specifies the offset into the target file that the region starts at. You can use this parameter to back multiple regions with a single file.</p>
<p>The <b>pmem</b> option specifies whether the backing file specified by <b>mem-path</b> is in host persistent memory that can be accessed using the SNIA NVM programming model (e.g. Intel NVDIMM). If <b>pmem</b> is set to 'on', QEMU will take necessary operations to guarantee the persistence of its own writes to <b>mem-path</b> (e.g. in vNVDIMM label emulation and live migration). Also, we will map the backend-file with MAP_SYNC flag, which ensures the file metadata is in sync for <b>mem-path</b> in case of host crash or a power failure. MAP_SYNC requires support from both the host kernel (since Linux kernel 4.15) and the filesystem of <b>mem-path</b> mounted with DAX option.</p>
<p>The <b>readonly</b> option specifies whether the backing file is opened read-only or read-write (default).</p>
<p>The <b>rom</b> option specifies whether to create Read Only Memory (ROM) that cannot be modified by the VM. Any write attempts to such ROM will be denied. Most use cases want proper RAM instead of ROM. However, selected use cases, like R/O NVDIMMs, can benefit from ROM. If set to <b>on</b>, create ROM; if set to <b>off</b>, create writable RAM; if set to <b>auto</b> (default), the value of the <b>readonly</b> option is used. This option is primarily helpful when we want to have writable RAM in configurations that would traditionally create ROM before the <b>rom</b> option was introduced: VM templating, where we want to open a file readonly (<b>readonly=on</b>) and mark the memory to be private for QEMU (<b>share=off</b>). For this use case, we need writable RAM instead of ROM, and want to also set <b>rom=off</b>.</p>
<dl> 
<dt><b><b>-object memory-backend-ram,id=id,merge=on|off,dump=on|off,share=on|off,prealloc=on|off,size=size,host-nodes=host-nodes,policy=default|preferred|bind|interleave</b></b></dt> 
<dd>Creates a memory backend object, which can be used to back the guest RAM. Memory backend objects offer more control than the <b>-m</b> option that is traditionally used to define guest RAM. Please refer to <b>memory-backend-file</b> for a description of the options.</dd> 
<dt><b><b>-object memory-backend-memfd,id=id,merge=on|off,dump=on|off,share=on|off,prealloc=on|off,size=size,host-nodes=host-nodes,policy=default|preferred|bind|interleave,seal=on|off,hugetlb=on|off,hugetlbsize=size</b></b></dt> 
<dd>Creates an anonymous memory file backend object, which allows QEMU to share the memory with an external process (e.g. when using vhost-user). The memory is allocated with memfd and optional sealing. (Linux only) <p>The <b>seal</b> option creates a sealed-file, that will block further resizing the memory ('on' by default).</p> <p>The <b>hugetlb</b> option specify the file to be created resides in the hugetlbfs filesystem (since Linux 4.14). Used in conjunction with the <b>hugetlb</b> option, the <b>hugetlbsize</b> option specify the hugetlb page size on systems that support multiple hugetlb page sizes (it must be a power of 2 value supported by the system).</p> <p>In some versions of Linux, the <b>hugetlb</b> option is incompatible with the <b>seal</b> option (requires at least Linux 4.16).</p> <p>Please refer to <b>memory-backend-file</b> for a description of the other options.</p> <p>The <b>share</b> boolean option is on by default with memfd.</p> </dd> 
<dt><b><b>-object memory-backend-shm,id=id,merge=on|off,dump=on|off,share=on|off,prealloc=on|off,size=size,host-nodes=host-nodes,policy=default|preferred|bind|interleave</b></b></dt> 
<dd>Creates a POSIX shared memory backend object, which allows QEMU to share the memory with an external process (e.g. when using vhost-user). <p><b>memory-backend-shm</b> is a more portable and less featureful version of <b>memory-backend-memfd</b>. It can then be used in any POSIX system, especially when memfd is not supported.</p> <p>Please refer to <b>memory-backend-file</b> for a description of the options.</p> <p>The <b>share</b> boolean option is on by default with shm. Setting it to off will cause a failure during allocation because it is not supported by this backend.</p> </dd> 
<dt><b><b>-object iommufd,id=id[,fd=fd]</b></b></dt> 
<dd>Creates an iommufd backend which allows control of DMA mapping through the <b>/dev/iommu</b> device. <p>The <b>id</b> parameter is a unique ID which frontends (such as vfio-pci of vdpa) will use to connect with the iommufd backend.</p> <p>The <b>fd</b> parameter is an optional pre-opened file descriptor resulting from <b>/dev/iommu</b> opening. Usually the iommufd is shared across all subsystems, bringing the benefit of centralized reference counting.</p> </dd> 
<dt><b><b>-object rng-builtin,id=id</b></b></dt> 
<dd>Creates a random number generator backend which obtains entropy from QEMU builtin functions. The <b>id</b> parameter is a unique ID that will be used to reference this entropy backend from the <b>virtio-rng</b> device. By default, the <b>virtio-rng</b> device uses this RNG backend.</dd> 
<dt><b><b>-object rng-random,id=id,filename=/dev/random</b></b></dt> 
<dd>Creates a random number generator backend which obtains entropy from a device on the host. The <b>id</b> parameter is a unique ID that will be used to reference this entropy backend from the <b>virtio-rng</b> device. The <b>filename</b> parameter specifies which file to obtain entropy from and if omitted defaults to <b>/dev/urandom</b>.</dd> 
<dt><b><b>-object rng-egd,id=id,chardev=chardevid</b></b></dt> 
<dd>Creates a random number generator backend which obtains entropy from an external daemon running on the host. The <b>id</b> parameter is a unique ID that will be used to reference this entropy backend from the <b>virtio-rng</b> device. The <b>chardev</b> parameter is the unique ID of a character device backend that provides the connection to the RNG daemon.</dd> 
<dt><b><b>-object tls-creds-anon,id=id,endpoint=endpoint,dir=/path/to/cred/dir,verify-peer=on|off</b></b></dt> 
<dd>Creates a TLS anonymous credentials object, which can be used to provide TLS support on network backends. The <b>id</b> parameter is a unique ID which network backends will use to access the credentials. The <b>endpoint</b> is either <b>server</b> or <b>client</b> depending on whether the QEMU network backend that uses the credentials will be acting as a client or as a server. If <b>verify-peer</b> is enabled (the default) then once the handshake is completed, the peer credentials will be verified, though this is a no-op for anonymous credentials. <p>The dir parameter tells QEMU where to find the credential files. For server endpoints, this directory may contain a file dh-params.pem providing diffie-hellman parameters to use for the TLS server. If the file is missing, QEMU will generate a set of DH parameters at startup. This is a computationally expensive operation that consumes random pool entropy, so it is recommended that a persistent set of parameters be generated upfront and saved.</p> </dd> 
<dt><b><b>-object tls-creds-psk,id=id,endpoint=endpoint,dir=/path/to/keys/dir[,username=username]</b></b></dt> 
<dd>Creates a TLS Pre-Shared Keys (PSK) credentials object, which can be used to provide TLS support on network backends. The <b>id</b> parameter is a unique ID which network backends will use to access the credentials. The <b>endpoint</b> is either <b>server</b> or <b>client</b> depending on whether the QEMU network backend that uses the credentials will be acting as a client or as a server. For clients only, <b>username</b> is the username which will be sent to the server. If omitted it defaults to &quot;qemu&quot;. <p>The dir parameter tells QEMU where to find the keys file. It is called &quot;dir/keys.psk&quot; and contains &quot;username:key&quot; pairs. This file can most easily be created using the GnuTLS <b>psktool</b> program.</p> <p>For server endpoints, dir may also contain a file dh-params.pem providing diffie-hellman parameters to use for the TLS server. If the file is missing, QEMU will generate a set of DH parameters at startup. This is a computationally expensive operation that consumes random pool entropy, so it is recommended that a persistent set of parameters be generated up front and saved.</p> </dd> 
<dt><b><b>-object tls-creds-x509,id=id,endpoint=endpoint,dir=/path/to/cred/dir,priority=priority,verify-peer=on|off,passwordid=id</b></b></dt> 
<dd>Creates a TLS anonymous credentials object, which can be used to provide TLS support on network backends. The <b>id</b> parameter is a unique ID which network backends will use to access the credentials. The <b>endpoint</b> is either <b>server</b> or <b>client</b> depending on whether the QEMU network backend that uses the credentials will be acting as a client or as a server. If <b>verify-peer</b> is enabled (the default) then once the handshake is completed, the peer credentials will be verified. With x509 certificates, this implies that the clients must be provided with valid client certificates too. <p>The dir parameter tells QEMU where to find the credential files. For server endpoints, this directory may contain a file dh-params.pem providing diffie-hellman parameters to use for the TLS server. If the file is missing, QEMU will generate a set of DH parameters at startup. This is a computationally expensive operation that consumes random pool entropy, so it is recommended that a persistent set of parameters be generated upfront and saved.</p> <p>For x509 certificate credentials the directory will contain further files providing the x509 certificates. The certificates must be stored in PEM format, in filenames ca-cert.pem, ca-crl.pem (optional), server-cert.pem (only servers), server-key.pem (only servers), client-cert.pem (only clients), and client-key.pem (only clients).</p> <p>For the server-key.pem and client-key.pem files which contain sensitive private keys, it is possible to use an encrypted version by providing the passwordid parameter. This provides the ID of a previously created <b>secret</b> object containing the password for decryption.</p> <p>The priority parameter allows to override the global default priority used by gnutls. This can be useful if the system administrator needs to use a weaker set of crypto priorities for QEMU without potentially forcing the weakness onto all applications. Or conversely if one wants wants a stronger default for QEMU than for all other applications, they can do this through this parameter. Its format is a gnutls priority string as described at &lt;https://gnutls.org/manual/html_node/Priority-Strings.html&gt;.</p> </dd> 
<dt><b><b>-object tls-cipher-suites,id=id,priority=priority</b></b></dt> 
<dd>Creates a TLS cipher suites object, which can be used to control the TLS cipher/protocol algorithms that applications are permitted to use. <p>The <b>id</b> parameter is a unique ID which frontends will use to access the ordered list of permitted TLS cipher suites from the host.</p> <p>The <b>priority</b> parameter allows to override the global default priority used by gnutls. This can be useful if the system administrator needs to use a weaker set of crypto priorities for QEMU without potentially forcing the weakness onto all applications. Or conversely if one wants wants a stronger default for QEMU than for all other applications, they can do this through this parameter. Its format is a gnutls priority string as described at &lt;https://gnutls.org/manual/html_node/Priority-Strings.html&gt;.</p> <p>An example of use of this object is to control UEFI HTTPS Boot. The tls-cipher-suites object exposes the ordered list of permitted TLS cipher suites from the host side to the guest firmware, via fw_cfg. The list is represented as an array of IANA_TLS_CIPHER objects. The firmware uses the IANA_TLS_CIPHER array for configuring guest-side TLS.</p> <p>In the following example, the priority at which the host-side policy is retrieved is given by the <b>priority</b> property. Given that QEMU uses GNUTLS, <b>priority=@SYSTEM</b> may be used to refer to /etc/crypto-policies/back-ends/gnutls.config.</p> </dd>
</dl> 
<pre># qemu-system-x86_64 \
    -object tls-cipher-suites,id=mysuite0,priority=@SYSTEM \
    -fw_cfg name=etc/edk2/https/ciphers,gen_id=mysuite0
</pre>
<dl> 
<dt><b><b>-object filter-buffer,id=id,netdev=netdevid,interval=t[,queue=all|rx|tx][,status=on|off][,position=head|tail|id=&lt;id&gt;][,insert=behind|before]</b></b></dt> 
<dd>Interval t can't be 0, this filter batches the packet delivery: all packets arriving in a given interval on netdev netdevid are delayed until the end of the interval. Interval is in microseconds. <b>status</b> is optional that indicate whether the netfilter is on (enabled) or off (disabled), the default status for netfilter will be 'on'. <p>queue all|rx|tx is an option that can be applied to any netfilter.</p> <p><b>all</b>: the filter is attached both to the receive and the transmit queue of the netdev (default).</p> <p><b>rx</b>: the filter is attached to the receive queue of the netdev, where it will receive packets sent to the netdev.</p> <p><b>tx</b>: the filter is attached to the transmit queue of the netdev, where it will receive packets sent by the netdev.</p> <p>position head|tail|id=&lt;id&gt; is an option to specify where the filter should be inserted in the filter list. It can be applied to any netfilter.</p> <p><b>head</b>: the filter is inserted at the head of the filter list, before any existing filters.</p> <p><b>tail</b>: the filter is inserted at the tail of the filter list, behind any existing filters (default).</p> <p><b>id=&lt;id&gt;</b>: the filter is inserted before or behind the filter specified by &lt;id&gt;, see the insert option below.</p> <p>insert behind|before is an option to specify where to insert the new filter relative to the one specified with position=id=&lt;id&gt;. It can be applied to any netfilter.</p> <p><b>before</b>: insert before the specified filter.</p> <p><b>behind</b>: insert behind the specified filter (default).</p> </dd> 
<dt><b><b>-object filter-mirror,id=id,netdev=netdevid,outdev=chardevid,queue=all|rx|tx[,vnet_hdr_support][,position=head|tail|id=&lt;id&gt;][,insert=behind|before]</b></b></dt> 
<dd>filter-mirror on netdev netdevid,mirror net packet to chardevchardevid, if it has the vnet_hdr_support flag, filter-mirror will mirror packet with vnet_hdr_len.</dd> 
<dt><b><b>-object filter-redirector,id=id,netdev=netdevid,indev=chardevid,outdev=chardevid,queue=all|rx|tx[,vnet_hdr_support][,position=head|tail|id=&lt;id&gt;][,insert=behind|before]</b></b></dt> 
<dd>filter-redirector on netdev netdevid,redirect filter's net packet to chardev chardevid,and redirect indev's packet to filter.if it has the vnet_hdr_support flag, filter-redirector will redirect packet with vnet_hdr_len. Create a filter-redirector we need to differ outdev id from indev id, id can not be the same. we can just use indev or outdev, but at least one of indev or outdev need to be specified.</dd> 
<dt><b><b>-object filter-rewriter,id=id,netdev=netdevid,queue=all|rx|tx,[vnet_hdr_support][,position=head|tail|id=&lt;id&gt;][,insert=behind|before]</b></b></dt> 
<dd>Filter-rewriter is a part of COLO project.It will rewrite tcp packet to secondary from primary to keep secondary tcp connection,and rewrite tcp packet to primary from secondary make tcp packet can be handled by client.if it has the vnet_hdr_support flag, we can parse packet with vnet header. <p>usage: colo secondary: -object filter-redirector,id=f1,netdev=hn0,queue=tx,indev=red0 -object filter-redirector,id=f2,netdev=hn0,queue=rx,outdev=red1 -object filter-rewriter,id=rew0,netdev=hn0,queue=all</p> </dd> 
<dt><b><b>-object filter-dump,id=id,netdev=dev[,file=filename][,maxlen=len][,position=head|tail|id=&lt;id&gt;][,insert=behind|before]</b></b></dt> 
<dd>Dump the network traffic on netdev dev to the file specified by filename. At most len bytes (64k by default) per packet are stored. The file format is libpcap, so it can be analyzed with tools such as tcpdump or Wireshark.</dd> 
<dt><b><b>-object colo-compare,id=&lt;id&gt;,primary_in=&lt;chardevid&gt;,secondary_in=&lt;chardevid&gt;,outdev=&lt;chardevid&gt;,iothread=&lt;id&gt;[,vnet_hdr_support][,notify_dev=&lt;id&gt;][,compare_timeout=&lt;time_ms&gt;][,expired_scan_cycle=&lt;time_ms&gt;][,max_queue_size=&lt;maxsize&gt;]</b></b></dt> 
<dd>Colo-compare gets packets from the chardev backends specified by <b>primary_in</b> and <b>secondary_in</b>, and compares whether the payloads of the primary packet and the secondary packet are the same. If they match, it will output the primary packet to the chardev backend specified by <b>outdev</b>; otherwise it will notify COLO-framework to do a checkpoint and send the primary packet to <b>outdev</b>. <p>In order to improve efficiency, we need to put the task of comparison in another iothread; the <b>iothread</b> option specifies that iothread object (which your commandline should create).</p> <p>The <b>vnet_hdr_support</b> flag tells colo compare to pass the vnet header length when it sends and receives packets.</p> <p>The <b>compare_timeout</b> option sets the maximum time that colo-compare will hold the packet for, in ms.</p> <p>The <b>expired_scan_cycle</b> option sets the period of scanning expired primary node network packets, in ms.</p> <p>The <b>max_queue_size</b> option sets the max compare queue size.</p> <p>If you want to use Xen COLO, you need to specify <b>notify_dev</b> to tell colo-compare how to notify Xen colo-frame to do a checkpoint.</p> <p>COLO-compare must be used with the help of filter-mirror, filter-redirector and filter-rewriter.</p> </dd>
</dl> 
<pre>KVM COLO
primary:
-netdev tap,id=hn0,vhost=off
-device e1000,id=e0,netdev=hn0,mac=52:a4:00:12:78:66
-chardev socket,id=mirror0,host=3.3.3.3,port=9003,server=on,wait=off
-chardev socket,id=compare1,host=3.3.3.3,port=9004,server=on,wait=off
-chardev socket,id=compare0,host=3.3.3.3,port=9001,server=on,wait=off
-chardev socket,id=compare0-0,host=3.3.3.3,port=9001
-chardev socket,id=compare_out,host=3.3.3.3,port=9005,server=on,wait=off
-chardev socket,id=compare_out0,host=3.3.3.3,port=9005
-object iothread,id=iothread1
-object filter-mirror,id=m0,netdev=hn0,queue=tx,outdev=mirror0
-object filter-redirector,netdev=hn0,id=redire0,queue=rx,indev=compare_out
-object filter-redirector,netdev=hn0,id=redire1,queue=rx,outdev=compare0
-object colo-compare,id=comp0,primary_in=compare0-0,secondary_in=compare1,outdev=compare_out0,iothread=iothread1
secondary:
-netdev tap,id=hn0,vhost=off
-device e1000,netdev=hn0,mac=52:a4:00:12:78:66
-chardev socket,id=red0,host=3.3.3.3,port=9003
-chardev socket,id=red1,host=3.3.3.3,port=9004
-object filter-redirector,id=f1,netdev=hn0,queue=tx,indev=red0
-object filter-redirector,id=f2,netdev=hn0,queue=rx,outdev=red1
Xen COLO
primary:
-netdev tap,id=hn0,vhost=off
-device e1000,id=e0,netdev=hn0,mac=52:a4:00:12:78:66
-chardev socket,id=mirror0,host=3.3.3.3,port=9003,server=on,wait=off
-chardev socket,id=compare1,host=3.3.3.3,port=9004,server=on,wait=off
-chardev socket,id=compare0,host=3.3.3.3,port=9001,server=on,wait=off
-chardev socket,id=compare0-0,host=3.3.3.3,port=9001
-chardev socket,id=compare_out,host=3.3.3.3,port=9005,server=on,wait=off
-chardev socket,id=compare_out0,host=3.3.3.3,port=9005
-chardev socket,id=notify_way,host=3.3.3.3,port=9009,server=on,wait=off
-object filter-mirror,id=m0,netdev=hn0,queue=tx,outdev=mirror0
-object filter-redirector,netdev=hn0,id=redire0,queue=rx,indev=compare_out
-object filter-redirector,netdev=hn0,id=redire1,queue=rx,outdev=compare0
-object iothread,id=iothread1
-object colo-compare,id=comp0,primary_in=compare0-0,secondary_in=compare1,outdev=compare_out0,notify_dev=notify_way,iothread=iothread1
secondary:
-netdev tap,id=hn0,vhost=off
-device e1000,netdev=hn0,mac=52:a4:00:12:78:66
-chardev socket,id=red0,host=3.3.3.3,port=9003
-chardev socket,id=red1,host=3.3.3.3,port=9004
-object filter-redirector,id=f1,netdev=hn0,queue=tx,indev=red0
-object filter-redirector,id=f2,netdev=hn0,queue=rx,outdev=red1
</pre>
<p>If you want to know the detail of above command line, you can read the colo-compare git log.</p>
<dl> 
<dt><b><b>-object cryptodev-backend-builtin,id=id[,queues=queues]</b></b></dt> 
<dd>Creates a cryptodev backend which executes crypto operations from the QEMU cipher APIs. The id parameter is a unique ID that will be used to reference this cryptodev backend from the <b>virtio-crypto</b> device. The queues parameter is optional, which specify the queue number of cryptodev backend, the default of queues is 1.</dd>
</dl> 
<pre># qemu-system-x86_64 \
  [...] \
      -object cryptodev-backend-builtin,id=cryptodev0 \
      -device virtio-crypto-pci,id=crypto0,cryptodev=cryptodev0 \
  [...]
</pre>
<dl> 
<dt><b><b>-object cryptodev-vhost-user,id=id,chardev=chardevid[,queues=queues]</b></b></dt> 
<dd>Creates a vhost-user cryptodev backend, backed by a chardev chardevid. The id parameter is a unique ID that will be used to reference this cryptodev backend from the <b>virtio-crypto</b> device. The chardev should be a unix domain socket backed one. The vhost-user uses a specifically defined protocol to pass vhost ioctl replacement messages to an application on the other end of the socket. The queues parameter is optional, which specify the queue number of cryptodev backend for multiqueue vhost-user, the default of queues is 1.</dd>
</dl> 
<pre># qemu-system-x86_64 \
  [...] \
      -chardev socket,id=chardev0,path=/path/to/socket \
      -object cryptodev-vhost-user,id=cryptodev0,chardev=chardev0 \
      -device virtio-crypto-pci,id=crypto0,cryptodev=cryptodev0 \
  [...]
</pre>
<dl> 
<dt><b><b>-object secret,id=id,data=string,format=raw|base64[,keyid=secretid,iv=string]</b></b></dt> 
 
<dt><b><b>-object secret,id=id,file=filename,format=raw|base64[,keyid=secretid,iv=string]</b></b></dt> 
<dd>Defines a secret to store a password, encryption key, or some other sensitive data. The sensitive data can either be passed directly via the data parameter, or indirectly via the file parameter. Using the data parameter is insecure unless the sensitive data is encrypted. <p>The sensitive data can be provided in raw format (the default), or base64. When encoded as JSON, the raw format only supports valid UTF-8 characters, so base64 is recommended for sending binary data. QEMU will convert from which ever format is provided to the format it needs internally. eg, an RBD password can be provided in raw format, even though it will be base64 encoded when passed onto the RBD sever.</p> <p>For added protection, it is possible to encrypt the data associated with a secret using the AES-256-CBC cipher. Use of encryption is indicated by providing the keyid and iv parameters. The keyid parameter provides the ID of a previously defined secret that contains the AES-256 decryption key. This key should be 32-bytes long and be base64 encoded. The iv parameter provides the random initialization vector used for encryption of this particular secret and should be a base64 encrypted string of the 16-byte IV.</p> <p>The simplest (insecure) usage is to provide the secret inline</p> </dd>
</dl> 
<pre># qemu-system-x86_64 -object secret,id=sec0,data=letmein,format=raw
</pre>
<p>The simplest secure usage is to provide the secret via a file</p>
<p># printf &quot;letmein&quot; &gt; mypasswd.txt # QEMU_SYSTEM_MACRO -object secret,id=sec0,file=mypasswd.txt,format=raw</p>
<p>For greater security, AES-256-CBC should be used. To illustrate usage, consider the openssl command line tool which can encrypt the data. Note that when encrypting, the plaintext must be padded to the cipher block size (32 bytes) using the standard PKCS#5/6 compatible padding algorithm.</p>
<p>First a master key needs to be created in base64 encoding:</p> 
<pre># openssl rand -base64 32 &gt; key.b64
# KEY=$(base64 -d key.b64 | hexdump  -v -e '/1 &quot;%02X&quot;')
</pre>
<p>Each secret to be encrypted needs to have a random initialization vector generated. These do not need to be kept secret</p> 
<pre># openssl rand -base64 16 &gt; iv.b64
# IV=$(base64 -d iv.b64 | hexdump  -v -e '/1 &quot;%02X&quot;')
</pre>
<p>The secret to be defined can now be encrypted, in this case we're telling openssl to base64 encode the result, but it could be left as raw bytes if desired.</p> 
<pre># SECRET=$(printf &quot;letmein&quot; |
           openssl enc -aes-256-cbc -a -K $KEY -iv $IV)
</pre>
<p>When launching QEMU, create a master secret pointing to <b>key.b64</b> and specify that to be used to decrypt the user password. Pass the contents of <b>iv.b64</b> to the second secret</p> 
<pre># qemu-system-x86_64 \
    -object secret,id=secmaster0,format=base64,file=key.b64 \
    -object secret,id=sec0,keyid=secmaster0,format=base64,\
        data=$SECRET,iv=$(&lt;iv.b64)
</pre>
<dl> 
<dt><b><b>-object sev-guest,id=id,cbitpos=cbitpos,reduced-phys-bits=val,[sev-device=string,policy=policy,handle=handle,dh-cert-file=file,session-file=file,kernel-hashes=on|off]</b></b></dt> 
<dd>Create a Secure Encrypted Virtualization (SEV) guest object, which can be used to provide the guest memory encryption support on AMD processors. <p>When memory encryption is enabled, one of the physical address bit (aka the C-bit) is utilized to mark if a memory page is protected. The <b>cbitpos</b> is used to provide the C-bit position. The C-bit position is Host family dependent hence user must provide this value. On EPYC, the value should be 47.</p> <p>When memory encryption is enabled, we loose certain bits in physical address space. The <b>reduced-phys-bits</b> is used to provide the number of bits we loose in physical address space. Similar to C-bit, the value is Host family dependent. On EPYC, a guest will lose a maximum of 1 bit, so the value should be 1.</p> <p>The <b>sev-device</b> provides the device file to use for communicating with the SEV firmware running inside AMD Secure Processor. The default device is '/dev/sev'. If hardware supports memory encryption then /dev/sev devices are created by CCP driver.</p> <p>The <b>policy</b> provides the guest policy to be enforced by the SEV firmware and restrict what configuration and operational commands can be performed on this guest by the hypervisor. The policy should be provided by the guest owner and is bound to the guest and cannot be changed throughout the lifetime of the guest. The default is 0.</p> <p>If guest <b>policy</b> allows sharing the key with another SEV guest then <b>handle</b> can be use to provide handle of the guest from which to share the key.</p> <p>The <b>dh-cert-file</b> and <b>session-file</b> provides the guest owner's Public Diffie-Hillman key defined in SEV spec. The PDH and session parameters are used for establishing a cryptographic session with the guest owner to negotiate keys used for attestation. The file must be encoded in base64.</p> <p>The <b>kernel-hashes</b> adds the hashes of given kernel/initrd/ cmdline to a designated guest firmware page for measured Linux boot with -kernel. The default is off. (Since 6.2)</p> <p>e.g to launch a SEV guest</p> </dd>
</dl> 
<pre># qemu-system-x86_64 \
    ...... \
    -object sev-guest,id=sev0,cbitpos=47,reduced-phys-bits=1 \
    -machine ...,memory-encryption=sev0 \
    .....
</pre>
<dl> 
<dt><b><b>-object igvm-cfg,file=file</b></b></dt> 
<dd>Create an IGVM configuration object that defines the initial state of the guest using a file in that conforms to the Independent Guest Virtual Machine (IGVM) file format. <p>This is currently only supported by <b>-machine q35</b> and <b>-machine pc</b>.</p> <p>The <b>file</b> parameter is used to specify the IGVM file to load. When provided, the IGVM file is used to populate the initial memory of the virtual machine and, depending on the platform, can define the initial processor state, memory map and parameters.</p> <p>The IGVM file is expected to contain the firmware for the virtual machine, therefore an <b>igvm-cfg</b> object cannot be provided along with other ways of specifying firmware, such as the <b>-bios</b> parameter on x86 machines.</p> <p>e.g to launch a machine providing the firmware in an IGVM file</p> </dd>
</dl> 
<pre># qemu-system-x86_64 \
    ...... \
    -object igvm-cfg,id=igvm0,file=bios.igvm \
    -machine ...,igvm-cfg=igvm0 \
    .....
</pre>
<dl> 
<dt><b><b>-object authz-simple,id=id,identity=string</b></b></dt> 
<dd>Create an authorization object that will control access to network services. <p>The <b>identity</b> parameter is identifies the user and its format depends on the network service that authorization object is associated with. For authorizing based on TLS x509 certificates, the identity must be the x509 distinguished name. Note that care must be taken to escape any commas in the distinguished name.</p> <p>An example authorization object to validate a x509 distinguished name would look like:</p> </dd>
</dl> 
<pre># qemu-system-x86_64 \
    ... \
    -object 'authz-simple,id=auth0,identity=CN=laptop.example.com,,O=Example Org,,L=London,,ST=London,,C=GB' \
    ...
</pre>
<p>Note the use of quotes due to the x509 distinguished name containing whitespace, and escaping of ','.</p>
<dl> 
<dt><b><b>-object authz-listfile,id=id,filename=path,refresh=on|off</b></b></dt> 
<dd>Create an authorization object that will control access to network services. <p>The <b>filename</b> parameter is the fully qualified path to a file containing the access control list rules in JSON format.</p> <p>An example set of rules that match against SASL usernames might look like:</p> </dd>
</dl> 
<pre>{
  &quot;rules&quot;: [
     { &quot;match&quot;: &quot;fred&quot;, &quot;policy&quot;: &quot;allow&quot;, &quot;format&quot;: &quot;exact&quot; },
     { &quot;match&quot;: &quot;bob&quot;, &quot;policy&quot;: &quot;allow&quot;, &quot;format&quot;: &quot;exact&quot; },
     { &quot;match&quot;: &quot;danb&quot;, &quot;policy&quot;: &quot;deny&quot;, &quot;format&quot;: &quot;glob&quot; },
     { &quot;match&quot;: &quot;dan*&quot;, &quot;policy&quot;: &quot;allow&quot;, &quot;format&quot;: &quot;exact&quot; },
  ],
  &quot;policy&quot;: &quot;deny&quot;
}
</pre>
<p>When checking access the object will iterate over all the rules and the first rule to match will have its <b>policy</b> value returned as the result. If no rules match, then the default <b>policy</b> value is returned.</p>
<p>The rules can either be an exact string match, or they can use the simple UNIX glob pattern matching to allow wildcards to be used.</p>
<p>If <b>refresh</b> is set to true the file will be monitored and automatically reloaded whenever its content changes.</p>
<p>As with the <b>authz-simple</b> object, the format of the identity strings being matched depends on the network service, but is usually a TLS x509 distinguished name, or a SASL username.</p>
<p>An example authorization object to validate a SASL username would look like:</p> 
<pre># qemu-system-x86_64 \
    ... \
    -object authz-simple,id=auth0,filename=/etc/qemu/vnc-sasl.acl,refresh=on \
    ...
</pre>
<dl> 
<dt><b><b>-object authz-pam,id=id,service=string</b></b></dt> 
<dd>Create an authorization object that will control access to network services. <p>The <b>service</b> parameter provides the name of a PAM service to use for authorization. It requires that a file <b>/etc/pam.d/service</b> exist to provide the configuration for the <b>account</b> subsystem.</p> <p>An example authorization object to validate a TLS x509 distinguished name would look like:</p> </dd>
</dl> 
<pre># qemu-system-x86_64 \
    ... \
    -object authz-pam,id=auth0,service=qemu-vnc \
    ...
</pre>
<p>There would then be a corresponding config file for PAM at <b>/etc/pam.d/qemu-vnc</b> that contains:</p> 
<pre>account requisite  pam_listfile.so item=user sense=allow \
           file=/etc/qemu/vnc.allow
</pre>
<p>Finally the <b>/etc/qemu/vnc.allow</b> file would contain the list of x509 distinguished names that are permitted access</p> 
<pre>CN=laptop.example.com,O=Example Home,L=London,ST=London,C=GB
</pre>
<dl> 
<dt><b><b>-object iothread,id=id,poll-max-ns=poll-max-ns,poll-grow=poll-grow,poll-shrink=poll-shrink,aio-max-batch=aio-max-batch</b></b></dt> 
<dd>Creates a dedicated event loop thread that devices can be assigned to. This is known as an IOThread. By default device emulation happens in vCPU threads or the main event loop thread. This can become a scalability bottleneck. IOThreads allow device emulation and I/O to run on other host CPUs. <p>The <b>id</b> parameter is a unique ID that will be used to reference this IOThread from <b>-device ...,iothread=id</b>. Multiple devices can be assigned to an IOThread. Note that not all devices support an <b>iothread</b> parameter.</p> <p>The <b>query-iothreads</b> QMP command lists IOThreads and reports their thread IDs so that the user can configure host CPU pinning/affinity.</p> <p>IOThreads use an adaptive polling algorithm to reduce event loop latency. Instead of entering a blocking system call to monitor file descriptors and then pay the cost of being woken up when an event occurs, the polling algorithm spins waiting for events for a short time. The algorithm's default parameters are suitable for many cases but can be adjusted based on knowledge of the workload and/or host device latency.</p> <p>The <b>poll-max-ns</b> parameter is the maximum number of nanoseconds to busy wait for events. Polling can be disabled by setting this value to 0.</p> <p>The <b>poll-grow</b> parameter is the multiplier used to increase the polling time when the algorithm detects it is missing events due to not polling long enough.</p> <p>The <b>poll-shrink</b> parameter is the divisor used to decrease the polling time when the algorithm detects it is spending too long polling without encountering events.</p> <p>The <b>aio-max-batch</b> parameter is the maximum number of requests in a batch for the AIO engine, 0 means that the engine will use its default.</p> <p>The IOThread parameters can be modified at run-time using the <b>qom-set</b> command (where <b>iothread1</b> is the IOThread's <b>id</b>):</p> </dd>
</dl> 
<pre>(qemu) qom-set /objects/iothread1 poll-max-ns 100000
</pre>
<p>During the graphical emulation, you can use special key combinations from the following table to change modes. By default the modifier is <b>Ctrl</b>+<b>Alt</b> (used in the table below) which can be changed with <b>-display</b> suboption <b>mod=</b> where appropriate. For example, <b>-display sdl,</b> <b>grab-mod=lshift-lctrl-lalt</b> changes the modifier key to <b>Ctrl</b>+<b>Alt</b>+<b>Shift</b>, while <b>-display sdl,grab-mod=rctrl</b> changes it to the right <b>Ctrl</b> key.</p> <h2>Multiplexer Keys</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key Sequence</td> <td>Action</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>f</b></td> <td>Toggle full screen</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>+</b></td> <td>Enlarge the screen</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>-</b></td> <td>Shrink the screen</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>0</b></td> <td>Restore the screen's un-scaled dimensions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>n</b></td> <td>Switch to virtual console 'n'. Standard console mappings are: 0.0 • 2 <i>1</i>: Target system display • 2 <i>2</i>: Monitor • 2 <i>3</i>: Serial port 168u</td> </tr> <tr> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>Alt</b>+<b>g</b></td> <td>Toggle mouse and keyboard grab.</td> </tr>
</table>
<p>In the virtual consoles, you can use <b>Ctrl</b>+<b>Up</b>, <b>Ctrl</b>+<b>Down</b>, <b>Ctrl</b>+<b>PageUp</b> and <b>Ctrl</b>+<b>PageDown</b> to move in the back log.</p>
<p>During emulation, if you are using a character backend multiplexer (which is the default if you are using <b>-nographic</b>) then several commands are available via an escape sequence. These key sequences all start with an escape character, which is <b>Ctrl</b>+<b>a</b> by default, but can be changed with <b>-echr</b>. The list below assumes you're using the default.</p> <h2>Multiplexer Keys</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key Sequence</td> <td>Action</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>h</b></td> <td>Print this help</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>x</b></td> <td>Exit emulator</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>s</b></td> <td>Save disk data back to file (if -snapshot)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>t</b></td> <td>Toggle console timestamps</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>b</b></td> <td>Send break (magic sysrq in Linux)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>c</b></td> <td>Rotate between the frontends connected to the multiplexer (usually this switches between the monitor and the console)</td> </tr> <tr> <td style="border-right-style: solid;"><b>Ctrl</b>+<b>a</b> <b>Ctrl</b>+<b>a</b></td> <td>Send the escape character to the frontend</td> </tr>
</table> <h2>NOTES</h2>
<p>In addition to using normal file images for the emulated storage devices, QEMU can also use networked resources such as iSCSI devices. These are specified using a special URL syntax.</p> <dl> 
<dt><b><b>iSCSI</b></b></dt> 
<dd>iSCSI support allows QEMU to access iSCSI resources directly and use as images for the guest storage. Both disk and cdrom images are supported. <p>Syntax for specifying iSCSI LUNs is &quot;iscsi://&lt;target-ip&gt;[:&lt;port&gt;]/&lt;target-iqn&gt;/&lt;lun&gt;&quot;</p> <p>By default qemu will use the iSCSI initiator-name 'iqn.2008-11.org.linux-kvm[:&lt;name&gt;]' but this can also be set from the command line or a configuration file.</p> <p>Since version QEMU 2.4 it is possible to specify a iSCSI request timeout to detect stalled requests and force a reestablishment of the session. The timeout is specified in seconds. The default is 0 which means no timeout. Libiscsi 1.15.0 or greater is required for this feature.</p> <p>Example (without authentication):</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -iscsi initiator-name=iqn.2001-04.com.example:my-initiator \
                 -cdrom iscsi://192.0.2.1/iqn.2001-04.com.example/2 \
                 -drive file=iscsi://192.0.2.1/iqn.2001-04.com.example/1
</pre>
<p>Example (CHAP username/password via URL):</p> 
<pre>qemu-system-x86_64 -drive file=iscsi://user%password@192.0.2.1/iqn.2001-04.com.example/1
</pre>
<p>Example (CHAP username/password via environment variables):</p> 
<pre>LIBISCSI_CHAP_USERNAME=&quot;user&quot; \
LIBISCSI_CHAP_PASSWORD=&quot;password&quot; \
qemu-system-x86_64 -drive file=iscsi://192.0.2.1/iqn.2001-04.com.example/1
</pre>
<dl> 
<dt><b><b>NBD</b></b></dt> 
<dd>QEMU supports NBD (Network Block Devices) both using TCP protocol as well as Unix Domain Sockets. With TCP, the default port is 10809. <p>Syntax for specifying a NBD device using TCP, in preferred URI form: &quot;nbd://&lt;server-ip&gt;[:&lt;port&gt;]/[&lt;export&gt;]&quot;</p> <p>Syntax for specifying a NBD device using Unix Domain Sockets; remember that '?' is a shell glob character and may need quoting: &quot;nbd+unix:///[&lt;export&gt;]?socket=&lt;domain-socket&gt;&quot;</p> <p>Older syntax that is also recognized: &quot;nbd:&lt;server-ip&gt;:&lt;port&gt;[:exportname=&lt;export&gt;]&quot;</p> <p>Syntax for specifying a NBD device using Unix Domain Sockets &quot;nbd:unix:&lt;domain-socket&gt;[:exportname=&lt;export&gt;]&quot;</p> <p>Example for TCP</p> </dd>
</dl> 
<pre>qemu-system-x86_64 --drive file=nbd:192.0.2.1:30000
</pre>
<p>Example for Unix Domain Sockets</p> 
<pre>qemu-system-x86_64 --drive file=nbd:unix:/tmp/nbd-socket
</pre>
<dl> 
<dt><b><b>SSH</b></b></dt> 
<dd>QEMU supports SSH (Secure Shell) access to remote disks. <p>Examples:</p> </dd>
</dl> 
<pre>qemu-system-x86_64 -drive file=ssh://user@host/path/to/disk.img
qemu-system-x86_64 -drive file.driver=ssh,file.user=user,file.host=host,file.port=22,file.path=/path/to/disk.img
</pre>
<p>Currently authentication must be done using ssh-agent. Other authentication methods may be supported in future.</p>
<dl> 
<dt><b><b>GlusterFS</b></b></dt> 
<dd>GlusterFS is a user space distributed file system. QEMU supports the use of GlusterFS volumes for hosting VM disk images using TCP and Unix Domain Sockets transport protocols. <p>Syntax for specifying a VM disk image on GlusterFS volume is</p> </dd>
</dl> 
<pre>URI:
gluster[+type]://[host[:port]]/volume/path[?socket=...][,debug=N][,logfile=...]
JSON:
'json:{&quot;driver&quot;:&quot;qcow2&quot;,&quot;file&quot;:{&quot;driver&quot;:&quot;gluster&quot;,&quot;volume&quot;:&quot;testvol&quot;,&quot;path&quot;:&quot;a.img&quot;,&quot;debug&quot;:N,&quot;logfile&quot;:&quot;...&quot;,
                                 &quot;server&quot;:[{&quot;type&quot;:&quot;tcp&quot;,&quot;host&quot;:&quot;...&quot;,&quot;port&quot;:&quot;...&quot;},
                                           {&quot;type&quot;:&quot;unix&quot;,&quot;socket&quot;:&quot;...&quot;}]}}'
</pre>
<p>Example</p> 
<pre>URI:
qemu-system-x86_64 --drive file=gluster://192.0.2.1/testvol/a.img,
                               file.debug=9,file.logfile=/var/log/qemu-gluster.log
JSON:
qemu-system-x86_64 'json:{&quot;driver&quot;:&quot;qcow2&quot;,
                          &quot;file&quot;:{&quot;driver&quot;:&quot;gluster&quot;,
                                   &quot;volume&quot;:&quot;testvol&quot;,&quot;path&quot;:&quot;a.img&quot;,
                                   &quot;debug&quot;:9,&quot;logfile&quot;:&quot;/var/log/qemu-gluster.log&quot;,
                                   &quot;server&quot;:[{&quot;type&quot;:&quot;tcp&quot;,&quot;host&quot;:&quot;1.2.3.4&quot;,&quot;port&quot;:24007},
                                             {&quot;type&quot;:&quot;unix&quot;,&quot;socket&quot;:&quot;/var/run/glusterd.socket&quot;}]}}'
qemu-system-x86_64 -drive driver=qcow2,file.driver=gluster,file.volume=testvol,file.path=/path/a.img,
                                      file.debug=9,file.logfile=/var/log/qemu-gluster.log,
                                      file.server.0.type=tcp,file.server.0.host=1.2.3.4,file.server.0.port=24007,
                                      file.server.1.type=unix,file.server.1.socket=/var/run/glusterd.socket
</pre>
<p>See also &lt;http://www.gluster.org&gt;.</p>
<dl> 
<dt><b><b>HTTP/HTTPS/FTP/FTPS</b></b></dt> 
<dd>QEMU supports read-only access to files accessed over http(s) and ftp(s). <p>Syntax using a single filename:</p> </dd>
</dl> 
<pre>&lt;protocol&gt;://[&lt;username&gt;[:&lt;password&gt;]@]&lt;host&gt;/&lt;path&gt;
</pre>
<p>where:</p> <dl> 
<dt><b><b>protocol</b></b></dt> 
<dd>'http', 'https', 'ftp', or 'ftps'.</dd> 
<dt><b><b>username</b></b></dt> 
<dd>Optional username for authentication to the remote server.</dd> 
<dt><b><b>password</b></b></dt> 
<dd>Optional password for authentication to the remote server.</dd> 
<dt><b><b>host</b></b></dt> 
<dd>Address of the remote server.</dd> 
<dt><b><b>path</b></b></dt> 
<dd>Path on the remote server, including any query string.</dd>
</dl>
<p>The following options are also supported:</p> <dl> 
<dt><b><b>url</b></b></dt> 
<dd>The full URL when passing options to the driver explicitly.</dd> 
<dt><b><b>readahead</b></b></dt> 
<dd>The amount of data to read ahead with each range request to the remote server. This value may optionally have the suffix 'T', 'G', 'M', 'K', 'k' or 'b'. If it does not have a suffix, it will be assumed to be in bytes. The value must be a multiple of 512 bytes. It defaults to 256k.</dd> 
<dt><b><b>sslverify</b></b></dt> 
<dd>Whether to verify the remote server's certificate when connecting over SSL. It can have the value 'on' or 'off'. It defaults to 'on'.</dd> 
<dt><b><b>cookie</b></b></dt> 
<dd>Send this cookie (it can also be a list of cookies separated by ';') with each outgoing request. Only supported when using protocols such as HTTP which support cookies, otherwise ignored.</dd> 
<dt><b><b>timeout</b></b></dt> 
<dd>Set the timeout in seconds of the CURL connection. This timeout is the time that CURL waits for a response from the remote server to get the size of the image to be downloaded. If not set, the default timeout of 5 seconds is used.</dd> 
<dt><b><b>force-range</b></b></dt> 
<dd>Don't issue a HEAD HTTP request to discover if the http server server supports range requests and rely only on GET requests. This is especially useful for S3 presigned URLs where HEAD requests are unauthorized. It defaults to 'false'.</dd>
</dl>
<p>Note that when passing options to qemu explicitly, <b>driver</b> is the value of &lt;protocol&gt;.</p>
<p>Example: boot from a remote Fedora 20 live ISO image</p> 
<pre>qemu-system-x86_64 --drive media=cdrom,file=https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/20/Live/x86_64/Fedora-Live-Desktop-x86_64-20-1.iso,readonly
qemu-system-x86_64 --drive media=cdrom,file.driver=http,file.url=http://archives.fedoraproject.org/pub/fedora/linux/releases/20/Live/x86_64/Fedora-Live-Desktop-x86_64-20-1.iso,readonly
</pre>
<p>Example: boot from a remote Fedora 20 cloud image using a local overlay for writes, copy-on-read, and a readahead of 64k</p> 
<pre>qemu-img create -f qcow2 -o backing_file='json:{&quot;file.driver&quot;:&quot;http&quot;,, &quot;file.url&quot;:&quot;&lt;http://archives.fedoraproject.org/pub/archive/fedora/linux/releases/20/Images/x86_64/Fedora-x86_64-20-20131211.1-sda.qcow2&gt;&quot;,, &quot;file.readahead&quot;:&quot;64k&quot;}' /tmp/Fedora-x86_64-20-20131211.1-sda.qcow2
qemu-system-x86_64 -drive file=/tmp/Fedora-x86_64-20-20131211.1-sda.qcow2,copy-on-read=on
</pre>
<p>Example: boot from an image stored on a VMware vSphere server with a self-signed certificate using a local overlay for writes, a readahead of 64k and a timeout of 10 seconds.</p> 
<pre>qemu-img create -f qcow2 -o backing_file='json:{&quot;file.driver&quot;:&quot;https&quot;,, &quot;file.url&quot;:&quot;&lt;https://user:password@vsphere.example.com/folder/test/test-flat.vmdk?dcPath=Datacenter&amp;dsName=datastore1&gt;&quot;,, &quot;file.sslverify&quot;:&quot;off&quot;,, &quot;file.readahead&quot;:&quot;64k&quot;,, &quot;file.timeout&quot;:10}' /tmp/test.qcow2
qemu-system-x86_64 -drive file=/tmp/test.qcow2
</pre>
<h2>SEE ALSO</h2>
<p>The HTML documentation of QEMU for more precise information and Linux user mode emulator invocation.</p> <h2>Author</h2>
<p>Fabrice Bellard</p> <h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
