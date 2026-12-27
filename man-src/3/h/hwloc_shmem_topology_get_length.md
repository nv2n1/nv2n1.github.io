---
title: "hwloc_shmem_topology_get_length(3)"
name: "hwloc_shmem_topology_get_length"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_shmem_topology_get_length/"
description: "hwlocality_shmem – Sharing topologies between processes"
---

<p>hwlocality_shmem – Sharing topologies between processes</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_shmem_topology_get_length (hwloc_topology_t topology, size_t *lengthp, unsigned long flags)
int hwloc_shmem_topology_write (hwloc_topology_t topology, int fd, hwloc_uint64_t fileoffset, void *mmap_address, size_t length, unsigned long flags)
int hwloc_shmem_topology_adopt (hwloc_topology_t *topologyp, int fd, hwloc_uint64_t fileoffset, void *mmap_address, size_t length, unsigned long flags)</code></pre><h2>Detailed Description</h2>
<p>These functions are used to share a topology between processes by duplicating it into a file-backed shared-memory buffer.</p>

<p>The master process must first get the required shared-memory size for storing this topology with <b>hwloc_shmem_topology_get_length()</b>.</p>

<p>Then it must find a virtual memory area of that size that is available in all processes (identical virtual addresses in all processes). On Linux, this can be done by comparing holes found in /proc/&lt;pid&gt;/maps for each process.</p>

<p>Once found, it must open a destination file for storing the buffer, and pass it to <b>hwloc_shmem_topology_write()</b> together with virtual memory address and length obtained above.</p>

<p>Other processes may then adopt this shared topology by opening the same file and passing it to <b>hwloc_shmem_topology_adopt()</b> with the exact same virtual memory address and length.</p> <h2>Function Documentation</h2> <h3>int hwloc_shmem_topology_adopt (<b>hwloc_topology_t</b> * topologyp, int fd, hwloc_uint64_t fileoffset, void * mmap_address, size_t length, unsigned long flags)</h3>
<p>Adopt a shared memory topology stored in a file. Map a file in virtual memory and adopt the topology that was previously stored there with <b>hwloc_shmem_topology_write()</b>.</p>

<p>The returned adopted topology in topologyp can be used just like any topology. And it must be destroyed with <b>hwloc_topology_destroy()</b> as usual.</p>

<p>However the topology is read-only. For instance, it cannot be modified with <b>hwloc_topology_restrict()</b> and object userdata pointers cannot be changed.</p>

<p>The segment of the file pointed by descriptor fd, starting at offset fileoffset, and of length length (in bytes), will be mapped at virtual address mmap_address.</p>

<p>The file pointed by descriptor fd, the offset fileoffset, the requested mapping virtual address mmap_address and the length length must be identical to what was given to <b>hwloc_shmem_topology_write()</b> earlier.</p>

<p><b>Note</b></p>
<p>Flags flags are currently unused, must be 0.</p>
<p>The object userdata pointer should not be used unless the process that created the shared topology also placed userdata-pointed buffers in shared memory.</p>

<p>This function takes care of calling <b>hwloc_topology_abi_check()</b>.</p> <p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EBUSY if the virtual memory mapping defined by mmap_address and length isn't available in the process.</p>

<p>-1 with errno set to EINVAL if fileoffset, mmap_address or length aren't page-aligned, or do not match what was given to <b>hwloc_shmem_topology_write()</b> earlier.</p>

<p>-1 with errno set to EINVAL if the layout of the topology structure is different between the writer process and the adopter process.</p> <h3>int hwloc_shmem_topology_get_length (<b>hwloc_topology_t</b> topology, size_t * lengthp, unsigned long flags)</h3>
<p>Get the required shared memory length for storing a topology. This length (in bytes) must be used in <b>hwloc_shmem_topology_write()</b> and <b>hwloc_shmem_topology_adopt()</b> later.</p>

<p><b>Returns</b></p>
<p>the length, or -1 on error, for instance if flags are invalid.</p>
<p><b>Note</b></p>
<p>Flags flags are currently unused, must be 0.</p> <h3>int hwloc_shmem_topology_write (<b>hwloc_topology_t</b> topology, int fd, hwloc_uint64_t fileoffset, void * mmap_address, size_t length, unsigned long flags)</h3>
<p>Duplicate a topology to a shared memory file. Temporarily map a file in virtual memory and duplicate the topology topology by allocating duplicates in there.</p>

<p>The segment of the file pointed by descriptor fd, starting at offset fileoffset, and of length length (in bytes), will be temporarily mapped at virtual address mmap_address during the duplication.</p>

<p>The mapping length length must have been previously obtained with <b>hwloc_shmem_topology_get_length()</b> and the topology must not have been modified in the meantime.</p>

<p><b>Note</b></p>
<p>Flags flags are currently unused, must be 0.</p>
<p>The object userdata pointer is duplicated but the pointed buffer is not. However the caller may also allocate it manually in shared memory to share it as well.</p> <p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EBUSY if the virtual memory mapping defined by mmap_address and length isn't available in the process.</p>

<p>-1 with errno set to EINVAL if fileoffset, mmap_address or length aren't page-aligned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
