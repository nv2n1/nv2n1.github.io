---
title: "pmem2_map_new(3)"
name: "pmem2_map_new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_map_new/"
description: "pmem2_map_new() – creates a mapping"
---

<p><b>pmem2_map_new</b>() - creates a mapping</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
struct pmem2_source;
struct pmem2_map;
int pmem2_map_new(struct pmem2_map **map_ptr, const struct pmem2_config *config,
        const struct pmem2_source *source);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_map_new</b>() function creates a new mapping in the virtual address space of the calling process. This function requires a configuration <i>config</i> of the mapping and the data source <i>source</i>.</p>
<p>Optionally, the mapping can be created at the offset of the virtual memory reservation set in the configuration <i>config</i>. See <b>pmem2_config_set_vm_reservation</b>(3) for details.</p>
<p>For a mapping to succeed, the <i>config</i> structure must have the granularity parameter set to the appropriate level. See <b>pmem2_config_set_required_store_granularity</b>(3) and <b>libpmem2</b>(7) for more details.</p>
<p>If the <b>pmem2_map_new</b>() function succeeds in creating a new mapping it instantiates a new *struct pmem2_map** object describing the mapping. The pointer to this newly created object is stored in the user-provided variable passed via the <i>map_ptr</i> pointer. If the mapping fails the variable pointed by <i>map_ptr</i> will contain a NULL value and appropriate error value will be returned. For a list of possible return values please see RETURN VALUE.</p>
<p>All <i>struct pmem2_map</i> objects created via the <b>pmem2_map_new</b>() function have to be destroyed using the <b>pmem2_map_delete</b>() function. For details please see <b>pmem2_map_delete</b>(3) manual page.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_map_new</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_map_new</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_GRANULARITY_NOT_SET</b> - the store granularity for the mapping was not set in the provided <i>config</i> structure. Please see <b>pmem2_config_set_required_store_granularity</b>(3) and <b>libpmem2</b>(7).</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAP_RANGE</b> - <i>offset</i> + <i>length</i> is too big to represent it using <i>size_t</i> data type</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAP_RANGE</b> - end of the mapping (<i>offset</i> + <i>length</i>) is outside of the file. The file is too small.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_SOURCE_EMPTY</b> - mapped file has size equal to 0.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAPPING_EXISTS</b> - if the object exists before the function call. For details please see <b>CreateFileMapping</b>() manual pages. (Windows only)</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_OFFSET_UNALIGNED</b> - argument unaligned, offset is not a multiple of the alignment required for specific <i>*source</i>. Please see <b>pmem2_source_alignment</b>(3).</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_LENGTH_UNALIGNED</b> - argument unaligned, length is not a multiple of the alignment required for specific <i>*source</i>. Please see <b>pmem2_source_alignment</b>(3).</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_SRC_DEVDAX_PRIVATE</b> - device DAX mapped with MAP_PRIVATE. (Linux only)</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_ADDRESS_UNALIGNED</b> - when mapping device DAX to a virtual memory reservation and the base mapping address (reservation address + reservation offset) is not aligned to the device DAX granularity. Please see <b>pmem2_config_set_vm_reservation</b>(3). (Linux only)</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_ADDRESS_UNALIGNED</b> - when mapping to a virtual memory reservation and the region for the mapping exceeds reservation size. Please see <b>pmem2_config_set_vm_reservation</b>(3).</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - when config-provided protection flags combination is not supported.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NO_ACCESS</b> - there is a conflict between mapping protection and file opening mode.</dd>
</dl>
<p>It can also return <b>-EACCES</b>, <b>-EAGAIN</b>, <b>-EBADF</b>, <b>-ENFILE</b>, <b>-ENODEV</b>, <b>-ENOMEM</b>, <b>-EPERM</b>, <b>-ETXTBSY</b> from the underlying <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) function. It is used with and without <b>MAP_ANONYMOUS</b>.</p>
<p><b>-EACCES</b> may be returned only if the file descriptor points to an append-only file.</p>
<p>It can also return all errors from the underlying <b>pmem2_source_size</b>() and <b>pmem2_source_alignment</b>() functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-open/">open</a></b>(3), <b>pmem2_config_set_required_store_granularity</b>(3), <b>pmem2_source_alignment</b>(3), <b>pmem2_source_from_fd</b>(3), <b>pmem2_source_size</b>(3), <b>pmem2_map_delete</b>(3), <b>pmem2_config_set_vm_reservation</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
