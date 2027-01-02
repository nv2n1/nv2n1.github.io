---
title: "rte_vfio_container_group_unbind(3)"
name: "rte_vfio_container_group_unbind"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vfio_container_group_unbind/"
description: "rte_vfio.h"
---

<p>rte_vfio.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_vfio_setup_device (const char *sysfs_base, const char *dev_addr, int *vfio_dev_fd, struct vfio_device_info *device_info)
int rte_vfio_release_device (const char *sysfs_base, const char *dev_addr, int fd)
int rte_vfio_enable (const char *modname)
int rte_vfio_is_enabled (const char *modname)
int rte_vfio_noiommu_is_enabled (void)
int rte_vfio_clear_group (int vfio_group_fd)
int rte_vfio_get_group_num (const char *sysfs_base, const char *dev_addr, int *iommu_group_num)
__rte_experimental int rte_vfio_get_device_info (const char *sysfs_base, const char *dev_addr, int *vfio_dev_fd, struct vfio_device_info *device_info)
int rte_vfio_get_container_fd (void)
int rte_vfio_get_group_fd (int iommu_group_num)
int rte_vfio_container_create (void)
int rte_vfio_container_destroy (int container_fd)
int rte_vfio_container_group_bind (int container_fd, int iommu_group_num)
int rte_vfio_container_group_unbind (int container_fd, int iommu_group_num)
int rte_vfio_container_dma_map (int container_fd, uint64_t vaddr, uint64_t iova, uint64_t len)
int rte_vfio_container_dma_unmap (int container_fd, uint64_t vaddr, uint64_t iova, uint64_t len)</code></pre><h2>Detailed Description</h2>
<p>RTE VFIO. This library provides various VFIO related utility functions.</p>
<p>Definition in file <b>rte_vfio.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_vfio_setup_device (const char * sysfs_base, const char * dev_addr, int * vfio_dev_fd, struct vfio_device_info * device_info)</h3>
<p>Setup vfio_cfg for the device identified by its address. It discovers the configured I/O MMU groups or sets a new one for the device. If a new groups is assigned, the DMA mapping is performed.</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>sysfs_base</i> sysfs path prefix.
<br/>
<i>dev_addr</i> device location.
<br/>
<i>vfio_dev_fd</i> VFIO fd.
<br/>
<i>device_info</i> Device information.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on failure. &gt;1 if the device cannot be managed this way.</p> <h3>int rte_vfio_release_device (const char * sysfs_base, const char * dev_addr, int fd)</h3>
<p>Release a device mapped to a VFIO-managed I/O MMU group.</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>sysfs_base</i> sysfs path prefix.
<br/>
<i>dev_addr</i> device location.
<br/>
<i>fd</i> VFIO fd.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on failure.</p> <h3>int rte_vfio_enable (const char * modname)</h3>
<p>Enable a VFIO-related kmod.</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>modname</i> kernel module name.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on failure.</p> <h3>int rte_vfio_is_enabled (const char * modname)</h3>
<p>Check whether a VFIO-related kmod is enabled.</p>

<p>This function is only relevant to Linux.</p>

<p><b>Parameters</b></p>
<p><i>modname</i> kernel module name.</p>
<p><b>Returns</b></p>
<p>1 if true. 0 otherwise.</p> <h3>int rte_vfio_noiommu_is_enabled (void )</h3>
<p>Whether VFIO NOIOMMU mode is enabled.</p>

<p>This function is only relevant to Linux.</p>

<p><b>Returns</b></p>
<p>1 if true. 0 if false. &lt;0 for errors.</p> <h3>int rte_vfio_clear_group (int vfio_group_fd)</h3>
<p>Remove group fd from internal VFIO group fd array/</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>vfio_group_fd</i> VFIO Group FD.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on failure.</p> <h3>int rte_vfio_get_group_num (const char * sysfs_base, const char * dev_addr, int * iommu_group_num)</h3>
<p>Parse IOMMU group number for a device</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>sysfs_base</i> sysfs path prefix.
<br/>
<i>dev_addr</i> device location.
<br/>
<i>iommu_group_num</i> iommu group number</p>
<p><b>Returns</b></p>
<p>&gt;0 on success 0 for non-existent group or VFIO &lt;0 for errors</p> <h3>__rte_experimental int rte_vfio_get_device_info (const char * sysfs_base, const char * dev_addr, int * vfio_dev_fd, struct vfio_device_info * device_info)</h3>
<p>Get device information</p>

<p>This function is only relevant to Linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>sysfs_base</i> sysfs path prefix.
<br/>
<i>dev_addr</i> device location.
<br/>
<i>vfio_dev_fd</i> VFIO fd.
<br/>
<i>device_info</i> Device information.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on failure.</p> <h3>int rte_vfio_get_container_fd (void )</h3>
<p>Get the default VFIO container fd</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Returns</b></p> <p>0 default container fd &lt; 0 if VFIO is not enabled or not supported</p> <h3>int rte_vfio_get_group_fd (int iommu_group_num)</h3>
<p>Open VFIO group fd or get an existing one</p>

<p>This function is only relevant to linux and will return an error on BSD.</p>

<p><b>Parameters</b></p>
<p><i>iommu_group_num</i> iommu group number</p>
<p><b>Returns</b></p> <p>0 group fd &lt; 0 for errors</p> <h3>int rte_vfio_container_create (void )</h3>
<p>Create a new container for device binding.</p>

<p><b>Note</b></p>
<p>Any newly allocated DPDK memory will not be mapped into these containers by default, user needs to manage DMA mappings for any container created by this API.</p>
<p>When creating containers using this API, the container will only be available in the process that has created it. Sharing containers and devices between multiple processes is not supported.</p> <p><b>Returns</b></p>
<p>the container fd if successful &lt;0 if failed</p> <h3>int rte_vfio_container_destroy (int container_fd)</h3>
<p>Destroy the container, unbind all vfio groups within it.</p>

<p><b>Parameters</b></p>
<p><i>container_fd</i> the container fd to destroy</p>
<p><b>Returns</b></p>
<p>0 if successful &lt;0 if failed</p> <h3>int rte_vfio_container_group_bind (int container_fd, int iommu_group_num)</h3>
<p>Bind a IOMMU group to a container.</p>

<p><b>Parameters</b></p>
<p><i>container_fd</i> the container's fd
<br/>
<i>iommu_group_num</i> the iommu group number to bind to container</p>
<p><b>Returns</b></p>
<p>group fd if successful &lt;0 if failed</p> <h3>int rte_vfio_container_group_unbind (int container_fd, int iommu_group_num)</h3>
<p>Unbind a IOMMU group from a container.</p>

<p><b>Parameters</b></p>
<p><i>container_fd</i> the container fd of container
<br/>
<i>iommu_group_num</i> the iommu group number to delete from container</p>
<p><b>Returns</b></p>
<p>0 if successful &lt;0 if failed</p> <h3>int rte_vfio_container_dma_map (int container_fd, uint64_t vaddr, uint64_t iova, uint64_t len)</h3>
<p>Perform DMA mapping for devices in a container.</p>

<p><b>Parameters</b></p>
<p><i>container_fd</i> the specified container fd. Use RTE_VFIO_DEFAULT_CONTAINER_FD to use the default container.
<br/>
<i>vaddr</i> Starting virtual address of memory to be mapped.
<br/>
<i>iova</i> Starting IOVA address of memory to be mapped.
<br/>
<i>len</i> Length of memory segment being mapped.</p>
<p><b>Returns</b></p>
<p>0 if successful &lt;0 if failed</p> <h3>int rte_vfio_container_dma_unmap (int container_fd, uint64_t vaddr, uint64_t iova, uint64_t len)</h3>
<p>Perform DMA unmapping for devices in a container.</p>

<p><b>Parameters</b></p>
<p><i>container_fd</i> the specified container fd. Use RTE_VFIO_DEFAULT_CONTAINER_FD to use the default container.
<br/>
<i>vaddr</i> Starting virtual address of memory to be unmapped.
<br/>
<i>iova</i> Starting IOVA address of memory to be unmapped.
<br/>
<i>len</i> Length of memory segment being unmapped.</p>
<p><b>Returns</b></p>
<p>0 if successful &lt;0 if failed</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
