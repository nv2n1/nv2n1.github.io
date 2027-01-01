---
title: "GEOM(4)"
name: "geom"
section: "4"
letter: "g"
url: "/docs/linux/man/4-geom/"
description: "GEOM – modular disk I/O request transformation framework"
---

<p><code>GEOM</code> – modular disk I/O request transformation framework</p> <h2>SYNOPSIS</h2>
<pre><code>options GEOM_BDE
options GEOM_CACHE
options GEOM_CONCAT
options GEOM_ELI
options GEOM_GATE
options GEOM_JOURNAL
options GEOM_LABEL
options GEOM_LINUX_LVM
options GEOM_MAP
options GEOM_MIRROR
options GEOM_MOUNTVER
options GEOM_MULTIPATH
options GEOM_NOP
options GEOM_PART_APM
options GEOM_PART_BSD
options GEOM_PART_BSD64
options GEOM_PART_EBR
options GEOM_PART_EBR_COMPAT
options GEOM_PART_GPT
options GEOM_PART_LDM
options GEOM_PART_MBR
options GEOM_PART_VTOC8
options GEOM_RAID
options GEOM_RAID3
options GEOM_SHSEC
options GEOM_STRIPE
options GEOM_UZIP
options GEOM_VIRSTOR
options GEOM_ZERO</code></pre><h2>DESCRIPTION</h2>
<p>The <code>GEOM</code> framework provides an infrastructure in which “classes” can perform transformations on disk I/O requests on their path from the upper kernel to the device drivers and back.</p>
<p>Transformations in a <code>GEOM</code> context range from the simple geometric displacement performed in typical disk partitioning modules over RAID algorithms and device multipath resolution to full blown cryptographic protection of the stored data.</p>
<p>Compared to traditional “volume management”, <code>GEOM</code> differs from most and in some cases all previous implementations in the following ways:</p>
<ul> <li><code>GEOM</code> is extensible. It is trivially simple to write a new class of transformation and it will not be given stepchild treatment. If someone for some reason wanted to mount IBM MVS diskpacks, a class recognizing and configuring their VTOC information would be a trivial matter.</li> <li><code>GEOM</code> is topologically agnostic. Most volume management implementations have very strict notions of how classes can fit together, very often one fixed hierarchy is provided, for instance, subdisk - plex - volume.</li>
</ul>
<p>Being extensible means that new transformations are treated no differently than existing transformations.</p>
<p>Fixed hierarchies are bad because they make it impossible to express the intent efficiently. In the fixed hierarchy above, it is not possible to mirror two physical disks and then partition the mirror into subdisks, instead one is forced to make subdisks on the physical volumes and to mirror these two and two, resulting in a much more complex configuration. <code>GEOM</code> on the other hand does not care in which order things are done, the only restriction is that cycles in the graph will not be allowed.</p> <h2>TERMINOLOGY AND TOPOLOGY</h2>
<p><code>GEOM</code> is quite object oriented and consequently the terminology borrows a lot of context and semantics from the OO vocabulary:</p>
<p>A “class”, represented by the data structure <var>g_class</var> implements one particular kind of transformation. Typical examples are MBR disk partition, BSD disklabel, and RAID5 classes.</p>
<p>An instance of a class is called a “geom” and represented by the data structure <var>g_geom</var>. In a typical i386 FreeBSD system, there will be one geom of class MBR for each disk.</p>
<p>A “provider”, represented by the data structure <var>g_provider</var>, is the front gate at which a geom offers service. A provider is “a disk-like thing which appears in /dev” - a logical disk in other words. All providers have three main properties: “name”, “sectorsize” and “size”.</p>
<p>A “consumer” is the backdoor through which a geom connects to another geom provider and through which I/O requests are sent.</p>
<p>The topological relationship between these entities are as follows:</p>
<ul> <li>A class has zero or more geom instances.</li> <li>A geom has exactly one class it is derived from.</li> <li>A geom has zero or more consumers.</li> <li>A geom has zero or more providers.</li> <li>A consumer can be attached to zero or one providers.</li> <li>A provider can have zero or more consumers attached.</li>
</ul>
<p>All geoms have a rank-number assigned, which is used to detect and prevent loops in the acyclic directed graph. This rank number is assigned as follows:</p>
<ol> <li>A geom with no attached consumers has rank=1.</li> <li>A geom with attached consumers has a rank one higher than the highest rank of the geoms of the providers its consumers are attached to.</li>
</ol> <h2>SPECIAL TOPOLOGICAL MANEUVERS</h2>
<p>In addition to the straightforward attach, which attaches a consumer to a provider, and detach, which breaks the bond, a number of special topological maneuvers exists to facilitate configuration and to improve the overall flexibility.</p>
<dl> 
<dt><i>TASTING</i></dt> 
<dd>is a process that happens whenever a new class or new provider is created, and it provides the class a chance to automatically configure an instance on providers which it recognizes as its own. A typical example is the MBR disk-partition class which will look for the MBR table in the first sector and, if found and validated, will instantiate a geom to multiplex according to the contents of the MBR. <p>A new class will be offered to all existing providers in turn and a new provider will be offered to all classes in turn.</p> <p>Exactly what a class does to recognize if it should accept the offered provider is not defined by <code>GEOM</code>, but the sensible set of options are:</p> <ul> <li>Examine specific data structures on the disk.</li> <li>Examine properties like “sectorsize” or “mediasize” for the provider.</li> <li>Examine the rank number of the provider's geom.</li> <li>Examine the method name of the provider's geom.</li> </ul> </dd> 
<dt><i>ORPHANIZATION</i></dt> 
<dd>is the process by which a provider is removed while it potentially is still being used. <p>When a geom orphans a provider, all future I/O requests will “bounce” on the provider with an error code set by the geom. Any consumers attached to the provider will receive notification about the orphanization when the event loop gets around to it, and they can take appropriate action at that time.</p> <p>A geom which came into being as a result of a normal taste operation should self-destruct unless it has a way to keep functioning whilst lacking the orphaned provider. Geoms like disk slicers should therefore self-destruct whereas RAID5 or mirror geoms will be able to continue as long as they do not lose quorum.</p> <p>When a provider is orphaned, this does not necessarily result in any immediate change in the topology: any attached consumers are still attached, any opened paths are still open, any outstanding I/O requests are still outstanding.</p> <p>The typical scenario is:</p>  <ul> <li>A device driver detects a disk has departed and orphans the provider for it.</li> <li>The geoms on top of the disk receive the orphanization event and orphan all their providers in turn. Providers which are not attached to will typically self-destruct right away. This process continues in a quasi-recursive fashion until all relevant pieces of the tree have heard the bad news.</li> <li>Eventually the buck stops when it reaches geom_dev at the top of the stack.</li> <li>Geom_dev will call destroy_dev(9) to stop any more requests from coming in. It will sleep until any and all outstanding I/O requests have been returned. It will explicitly close (i.e.: zero the access counts), a change which will propagate all the way down through the mesh. It will then detach and destroy its geom.</li> <li>The geom whose provider is now detached will destroy the provider, detach and destroy its consumer and destroy its geom.</li> <li>This process percolates all the way down through the mesh, until the cleanup is complete.</li> </ul> <p>While this approach seems byzantine, it does provide the maximum flexibility and robustness in handling disappearing devices.</p> <p>The one absolutely crucial detail to be aware of is that if the device driver does not return all I/O requests, the tree will not unravel.</p> </dd> 
<dt><i>SPOILING</i></dt> 
<dd>is a special case of orphanization used to protect against stale metadata. It is probably easiest to understand spoiling by going through an example. <p>Imagine a disk, da0, on top of which an MBR geom provides da0s1 and da0s2, and on top of da0s1 a BSD geom provides da0s1a through da0s1e, and that both the MBR and BSD geoms have autoconfigured based on data structures on the disk media. Now imagine the case where da0 is opened for writing and those data structures are modified or overwritten: now the geoms would be operating on stale metadata unless some notification system can inform them otherwise.</p> <p>To avoid this situation, when the open of da0 for write happens, all attached consumers are told about this and geoms like MBR and BSD will self-destruct as a result. When da0 is closed, it will be offered for tasting again and, if the data structures for MBR and BSD are still there, new geoms will instantiate themselves anew.</p> <p>Now for the fine print:</p> <p>If any of the paths through the MBR or BSD module were open, they would have opened downwards with an exclusive bit thus rendering it impossible to open da0 for writing in that case. Conversely, the requested exclusive bit would render it impossible to open a path through the MBR geom while da0 is open for writing.</p> <p>From this it also follows that changing the size of open geoms can only be done with their cooperation.</p> <p>Finally: the spoiling only happens when the write count goes from zero to non-zero and the retasting happens only when the write count goes from non-zero to zero.</p> </dd> 
<dt><i>CONFIGURE</i></dt> 
<dd>is the process where the administrator issues instructions for a particular class to instantiate itself. There are multiple ways to express intent in this case - a particular provider may be specified with a level of override forcing, for instance, a BSD disklabel module to attach to a provider which was not found palatable during the TASTE operation. <p>Finally, I/O is the reason we even do this: it concerns itself with sending I/O requests through the graph.</p> </dd> 
<dt><i>I/O REQUESTS</i>,</dt> 
<dd>represented by <var>struct bio</var>, originate at a consumer, are scheduled on its attached provider and, when processed, are returned to the consumer. It is important to realize that the <var>struct bio</var> which enters through the provider of a particular geom does not “come out on the other side”. Even simple transformations like MBR and BSD will clone the <var>struct bio</var>, modify the clone, and schedule the clone on their own consumer. Note that cloning the <var>struct bio</var> does not involve cloning the actual data area specified in the I/O request. <p>In total, four different I/O requests exist in <code>GEOM</code>: read, write, delete, and “get attribute”.</p> <p>Read and write are self explanatory.</p> <p>Delete indicates that a certain range of data is no longer used and that it can be erased or freed as the underlying technology supports. Technologies like flash adaptation layers can arrange to erase the relevant blocks before they will become reassigned and cryptographic devices may want to fill random bits into the range to reduce the amount of data available for attack.</p> <p>It is important to recognize that a delete indication is not a request and consequently there is no guarantee that the data actually will be erased or made unavailable unless guaranteed by specific geoms in the graph. If “secure delete” semantics are required, a geom should be pushed which converts delete indications into (a sequence of) write requests.</p> <p>“Get attribute” supports inspection and manipulation of out-of-band attributes on a particular provider or path. Attributes are named by ASCII strings and they will be discussed in a separate section below.</p> </dd>
</dl>
<p>(Stay tuned while the author rests his brain and fingers: more to come.)</p> <h2>DIAGNOSTICS</h2>
<p>Several flags are provided for tracing <code>GEOM</code> operations and unlocking protection mechanisms via the <var>kern.geom.debugflags</var> sysctl. All of these flags are off by default, and great care should be taken in turning them on.</p>
<dl> 
<dt>0x01 (<code>G_T_TOPOLOGY</code>)</dt> 
<dd>Provide tracing of topology change events.</dd> 
<dt>0x02 (<code>G_T_BIO</code>)</dt> 
<dd>Provide tracing of buffer I/O requests.</dd> 
<dt>0x04 (<code>G_T_ACCESS</code>)</dt> 
<dd>Provide tracing of access check controls.</dd> 
<dt>0x08 (unused)</dt> <dd style="width: auto;"> </dd> 
<dt>0x10 (allow foot shooting)</dt> 
<dd>Allow writing to Rank 1 providers. This would, for example, allow the super-user to overwrite the MBR on the root disk or write random sectors elsewhere to a mounted disk. The implications are obvious.</dd> 
<dt>0x40 (<code>G_F_DISKIOCTL</code>)</dt> 
<dd>This is unused at this time.</dd> 
<dt>0x80 (<code>G_F_CTLDUMP</code>)</dt> 
<dd>Dump contents of gctl requests.</dd>
</dl> <h2>OBSOLETE OPTIONS</h2>
<p>The following options have been deprecated and will be removed in FreeBSD 12: <code>GEOM_BSD</code>, <code>GEOM_FOX</code>, <code>GEOM_MBR</code>, <code>GEOM_SUNLABEL</code>, and <code>GEOM_VOL</code>.</p>
<p>Use <code>GEOM_PART_BSD</code>, <code>GEOM_MULTIPATH</code>, <code>GEOM_PART_MBR</code>, <code>GEOM_PART_VTOC8</code>, <code>GEOM_LABEL</code> options, respectively, instead.</p> <h2>SEE ALSO</h2>
<p>libgeom(3), DECLARE_GEOM_CLASS(9), disk(9), g_access(9), g_attach(9), g_bio(9), g_consumer(9), g_data(9), g_event(9), g_geom(9), g_provider(9), g_provider_by_name(9)</p> <h2>HISTORY</h2>
<p>This software was developed for the FreeBSD Project by Poul-Henning Kamp and NAI Labs, the Security Research Division of Network Associates, Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p>
<p>The first precursor for <code>GEOM</code> was a gruesome hack to Minix 1.2 and was never distributed. An earlier attempt to implement a less general scheme in FreeBSD never succeeded.</p> <h2>AUTHORS</h2>
<p>Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;</p>
