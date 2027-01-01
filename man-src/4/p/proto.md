---
title: "proto(4)"
name: "proto"
section: "4"
letter: "p"
url: "/docs/linux/man/4-proto/"
description: "proto – Generic prototyping and diagnostics driver"
---

<p><code>proto</code> – Generic prototyping and diagnostics driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device proto</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>proto_load="YES"</code></pre><p>To have the driver attach to a device instead of its regular driver, mention it in the list of devices assigned to the following loader variable:</p><p>hw.proto.attach="desc[,desc]"</p><h2>DESCRIPTION</h2>
<p>The <code>proto</code> device driver attaches to PCI or ISA devices when no other device drivers are present for those devices and it creates device special files for all resources associated with the device. The driver itself has no knowledge of the device it attaches to. Programs can open these device special files and perform register-level reads and writes. As such, the <code>proto</code> device driver is nothing but a conduit or gateway between user space programs and the hardware device.</p>
<p>Examples for why this is useful include hardware diagnostics and prototyping. In both these use cases, it is far more convenient to develop and run the logic in user space. Especially hardware diagnostics requires a somewhat user-friendly interface and adequate reporting. Neither is done easily as kernel code.</p> <h3>I/O port resources</h3>
<p>Device special files created for I/O port resources allow <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2) and <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) operations to be performed on them. The <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) system calls are used to perform input and output (resp.) on the port. The amount of data that can be read or written at any single time is either 1, 2 or 4 bytes. While the <code>proto</code> driver does not prevent reading or writing 8 bytes at a time for some architectures, it should not be assumed that such actually produces correct results. The <a href="/docs/linux/man/2-lseek/">lseek</a>(2) system call is used to select the port number, relative to the I/O port region being represented by the device special file. If, for example, the device special file corresponds to an I/O port region from 0x3f8 to 0x3ff inclusive, then an offset of 4 given to lseek with a whence value of SEEK_SET will target port 0x3fc on the next read or write operation. The <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call can be used for the <code>PROTO_IOC_REGION</code> request. This ioctl request returns the extend of the resource covered by this device special file. The extend is returned in the following structure:</p> <pre>struct proto_ioc_region {
        unsigned long   address;
        unsigned long   size;
};</pre> <h3>Memory mapped I/O resources</h3>
<p>The device special files created for memory mapped I/O resources behave in the same way as those created for I/O port resources. Additionally, device special files for memory mapped I/O resources allow the memory to be mapped into the process' address space using <a href="/docs/linux/man/2-mmap/">mmap</a>(2). Reads and writes to the memory address returned by <a href="/docs/linux/man/2-mmap/">mmap</a>(2) go directly to the hardware. As such the use of <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) can be avoided, reducing the access overhead significantly. Alignment and access width constraints put forth by the underlying device apply. Also, make sure the compiler does not optimize memory accesses away or has them coalesced into bigger accesses.</p> <h3>DMA pseudo resource</h3>
<p>A device special file named busdma is created for the purpose of doing DMA. It only supports <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) and only for the <code>PROTO_IOC_BUSDMA</code> request. This device special file does not support <a href="/docs/linux/man/2-read/">read</a>(2) nor <a href="/docs/linux/man/2-write/">write</a>(2). The <code>PROTO_IOC_BUSDMA</code> request has an argument that is both in and out and is defined as follows:</p> <pre>struct proto_ioc_busdma {
        unsigned int    request;
        unsigned long   key;
        union {
                struct {
                        unsigned long   align;
                        unsigned long   bndry;
                        unsigned long   maxaddr;
                        unsigned long   maxsz;
                        unsigned long   maxsegsz;
                        unsigned int    nsegs;
                        unsigned int    datarate;
                        unsigned int    flags;
                } tag;
                struct {
                        unsigned long   tag;
                        unsigned int    flags;
                        unsigned long   virt_addr;
                        unsigned long   virt_size;
                        unsigned int    phys_nsegs;
                        unsigned long   phys_addr;
                        unsigned long   bus_addr;
                        unsigned int    bus_nsegs;
                } md;
                struct {
                        unsigned int    op;
                        unsigned long   base;
                        unsigned long   size;
                } sync;
        } u;
        unsigned long   result;
};</pre><p>The <var>request</var> field is used to specify which DMA operation is to be performed. The <var>key</var> field is used to specify which object the operation applies to. An object is either a tag or a memory descriptor (md). The following DMA operations are defined:</p><dl> 
<dt>PROTO_IOC_BUSDMA_TAG_CREATE</dt> 
<dd>Create a root tag. The <var>result</var> field is set on output with the key of the DMA tag. The tag is created with the constraints given by the <var>tag</var> sub-structure. These constraints correspond roughly to those that can be given to the bus_dma_tag_create(9) function.</dd> 
<dt>PROTO_IOC_BUSDMA_TAG_DERIVE</dt> 
<dd>Create a derived tag. The <var>key</var> field is used to identify the parent tag from which to derive the new tag. The key of the derived tag is returned in the <var>result</var> field. The derived tag combines the constraints of the parent tag with those given by the <var>tag</var> sub-structure. The combined constraints are written back to the <var>tag</var> sub-structure on return.</dd> 
<dt>PROTO_IOC_BUSDMA_TAG_DESTROY</dt> 
<dd>Destroy a root or derived tag previously created. The <var>key</var> field specifies the tag to destroy. A tag can only be destroyed when not referenced anymore. This means that derived tags that have this tag as a parent and memory descriptors created from this tag must be destroyed first.</dd> 
<dt>PROTO_IOC_BUSDMA_MEM_ALLOC</dt> 
<dd>Allocate memory that satisfies the constraints put forth by the tag given in the <var>tag</var> field of the <var>md</var> sub-structure. The key of the memory descriptor for this memory is returned in the <var>result</var> field. The <var>md</var> sub-structure is filled on return with details of the allocation. The kernel virtual address and the size of the allocated memory are returned in the <var>virt_addr</var> and <var>virt_size</var> fields. The number of contigous physical memory segments and the address of the first segment are returned in the <var>phys_nsegs</var> and <var>phys_addr</var> fields. Allocated memory is automatically loaded and thus mapped into bus space. The number of bus segments and the address of the first segment are returned in the <var>bus_nsegs</var> and <var>bus_addr</var> fields. The behaviour of this operation banks heavily on how bus_dmamem_alloc(9) is implemented, which means that memory is currently always allocated as a single contigous region of physical memory. In practice this also tends to give a single contigous region in bus space. This may change over time.</dd> 
<dt>PROTO_IOC_BUSDMA_MEM_FREE</dt> 
<dd>Free previously allocated memory and destroy the memory desciptor. The <code>proto</code> driver is not in a position to track whether the memory has been mapped in the process' address space, so the application is responsible for unmapping the memory before it is freed. The <code>proto</code> driver also cannot protect against the hardware writing to or reading from the memory, even after it has been freed. When the memory is reused for other purposes it can be corrupted or cause the hardware to behave in unpredictable ways when DMA has not stopped completely before freeing.</dd> 
<dt>PROTO_IOC_BUSDMA_MD_CREATE</dt> 
<dd>Create an empty memory descriptor with the tag specified in the <var>tag</var> field of the <var>md</var> sub-structure. The key of the memory descriptor is returned in the <var>result</var> field.</dd> 
<dt>PROTO_IOC_BUSDMA_MD_DESTROY</dt> 
<dd>Destroy the previously created memory descriptor specified by the <var>key</var> field. When the memory descriptor is still loaded, it is unloaded first.</dd> 
<dt>PROTO_IOC_BUSDMA_MD_LOAD</dt> 
<dd>Load a contigous region of memory in the memory descriptor specified by the <var>key</var> field. The size and address in the process' virtual address space are specified by the <var>virt_size</var> and <var>virt_addr</var> fields. On return, the <var>md</var> sub-structure contains the result of the operation. The number of physical segments and the address of the first segment is returned in the <var>phys_nsegs</var> and <var>phys_addr</var> fields. The number of bus space segments and the address of the first segment in bus space is returned in the <var>bus_nsegs</var> and <var>bus_addr</var> fields.</dd> 
<dt>PROTO_IOC_BUSDMA_MD_UNLOAD</dt> 
<dd>Unload the memory descriptor specified by the <var>key</var> field.</dd> 
<dt>PROTO_IOC_BUSDMA_SYNC</dt> 
<dd>Guarantee that all hardware components have a coherent view of the memory tracked by the memory descriptor, specified by the <var>key</var> field. A sub-section of the memory can be targeted by specifying the relative offset and size of the memory to make coherent. The offset and size are given by the <var>base</var> and <var>size</var> fields of the <var>sync</var> sub-structure. The <var>op</var> field holds the sync operation to be performed. This is similar to the bus_dmamap_sync(9) function.</dd>
</dl> <h3>PCI configuration space</h3>
<p>Access to PCI configuration space is possible through the pcicfg device special file. The device special file supports <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2). Usage is the asme as for I/O port resources.</p> <h2>FILES</h2>
<p>All device special files corresponding to a PCI device are located under /dev/proto/pci&lt;d&gt;:&lt;b&gt;:&lt;s&gt;:&lt;f&gt; with pci&lt;d&gt;:&lt;b&gt;:&lt;s&gt;:&lt;f&gt; representing the location of the PCI device in the PCI hierarchy. A PCI location includes:</p>
 <dl> 
<dt>&lt;d&gt;</dt> 
<dd>The PCI domain number</dd> 
<dt>&lt;b&gt;</dt> 
<dd>The PCI bus number</dd> 
<dt>&lt;s&gt;</dt> 
<dd>The PCI slot or device number</dd> 
<dt>&lt;f&gt;</dt> 
<dd>The PCI function number</dd>
</dl> <p>Every PCI device has a device special file called pcicfg. This device special file gives access to the PCI configuration space. A device special file called busdma is also created. This device special file provides the interfaces needed for doing DMA. For each valid base address register (BAR), a device special file is created that contains the BAR offset and the resource type. A resource type can be either io or mem representing I/O port or memory mapped I/O space (resp.)</p>
<p>ISA devices do not have a location. Instead, they are identified by the first I/O port address or first memory mapped I/O address. Consequently, all device special files corresponding to an ISA device are located under /dev/proto/isa:&lt;addr&gt; with addr the address in hexadecimal notation. For each I/O port or memory mapped I/O address, a device special file is created that contains the resource identification used by the kernel and the resource type. The resource type can be either io or mem representing I/O port or memory mapped I/O space (resp.) When the device has a DMA channel assigned to it, a device special file with the name busdma is created as well. This device special file provides the interfaces needed for doing DMA.</p>
<p>If the ISA device is not a Plug-and-Play device nor present in the ACPI device tree, it must have the appropriate hints so that the kernel can reserve the resources for it.</p> <h2>EXAMPLES</h2>
<p>A single function PCI device in domain 0, on bus 1, in slot 2 and having a single memory mapped I/O region will have the following device special files:</p>
 <dl> 
<dt>/dev/proto/pci0:1:2:0/10.mem</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/proto/pci0:1:2:0/pcicfg</dt> <dd style="width: auto;"> </dd>
</dl> <p>A legacy floppy controller will have the following device files:</p>
 <dl> 
<dt>/dev/proto/isa:0x3f0/00.io</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/proto/isa:0x3f0/01.io</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/proto/isa:0x3f0/busdma</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), bus_dma_tag_create(9), bus_dmamap_sync(9), bus_dmamem_alloc(9)</p> <h2>AUTHORS</h2>
<p>The <code>proto</code> device driver and this manual page were written by Marcel Moolenaar &lt;<a href="mailto:marcel@xcllnt.net">marcel@xcllnt.net</a>&gt;.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Because programs have direct access to the hardware, the <code>proto</code> driver is inherently insecure. It is not advisable to use this driver on a production machine.</p> <h2>MISSING FUNCTIONALITY</h2>
<p>The <code>proto</code> driver does not fully support memory descriptors that need multiple physical memory segments or multiple bus space segments. At the very least, an operation is needed on the DMA pseudo resource for the application to obtain all segments.</p>
<p>The <code>proto</code> driver does not yet support interrupts. Since interrupts cannot be handled by the driver itself, they must be converted into signals and delivered to the program that has registered for interrupts. A satisfactory mechanism for keeping the interrupt masked during the signal handling is still being worked out.</p>
<p>DMA support for devices other than busmaster devices is not present yet. The details of how a program is to interact with the DMA controller still need to be fleshed out.</p>
