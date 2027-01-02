---
title: "rte_pmd_ifpga_partial_reconfigure(3)"
name: "rte_pmd_ifpga_partial_reconfigure"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_ifpga_partial_reconfigure/"
description: "rte_pmd_ifpga.h"
---

<p>rte_pmd_ifpga.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_ifpga_uuid struct rte_pmd_ifpga_common_prop struct rte_pmd_ifpga_port_prop struct rte_pmd_ifpga_prop struct rte_pmd_ifpga_phy_info</p><h3>Functions</h3><pre><code>int rte_pmd_ifpga_get_dev_id (const char *pci_addr, uint16_t *dev_id)
int rte_pmd_ifpga_get_rsu_status (uint16_t dev_id, uint32_t *stat, uint32_t *prog)
int rte_pmd_ifpga_set_rsu_status (uint16_t dev_id, uint32_t stat, uint32_t prog)
int rte_pmd_ifpga_get_property (uint16_t dev_id, rte_pmd_ifpga_prop *prop)
int rte_pmd_ifpga_get_phy_info (uint16_t dev_id, rte_pmd_ifpga_phy_info *info)
int rte_pmd_ifpga_update_flash (uint16_t dev_id, const char *image, uint64_t *status)
int rte_pmd_ifpga_stop_update (uint16_t dev_id, int force)
int rte_pmd_ifpga_reboot_try (uint16_t dev_id)
int rte_pmd_ifpga_reload (uint16_t dev_id, int type, int page)
int rte_pmd_ifpga_partial_reconfigure (uint16_t dev_id, int port, const char *file)
void rte_pmd_ifpga_cleanup (void)</code></pre><h2>Detailed Description</h2>
<p>ifpga PMD specific functions.</p>

<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Definition in file <b>rte_pmd_ifpga.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pmd_ifpga_get_dev_id (const char * pci_addr, uint16_t * dev_id)</h3>
<p>Get raw device ID from PCI address string like 'Domain:Bus:Dev.Func'</p>

<p><b>Parameters</b></p>
<p><i>pci_addr</i> The PCI address of specified Intel FPGA device.
<br/>
<i>dev_id</i> The buffer to output device ID.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-ENODEV) if FPGA is not probed by ifpga driver.</li>
</ul> <h3>int rte_pmd_ifpga_get_rsu_status (uint16_t dev_id, uint32_t * stat, uint32_t * prog)</h3>
<p>Get current RSU status of the specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>stat</i> The buffer to output RSU status.
<br/>
<i>prog</i> The buffer to output RSU progress.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-ENOMEM) if share data is not initialized.</li>
</ul> <h3>int rte_pmd_ifpga_set_rsu_status (uint16_t dev_id, uint32_t stat, uint32_t prog)</h3>
<p>Set current RSU status of the specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>stat</i> The RSU status value to set.
<br/>
<i>prog</i> The RSU progress value to set.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-ENOMEM) if share data is not initialized.</li>
</ul> <h3>int rte_pmd_ifpga_get_property (uint16_t dev_id, <b>rte_pmd_ifpga_prop</b> * prop)</h3>
<p>Get FPGA property of specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>prop</i> The data pointer of FPGA property buffer.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-EBUSY) if FPGA is rebooting.</li> <li>(-EIO) if failed to access hardware.</li>
</ul> <h3>int rte_pmd_ifpga_get_phy_info (uint16_t dev_id, <b>rte_pmd_ifpga_phy_info</b> * info)</h3>
<p>Get PHY information of specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>info</i> The data pointer of PHY information buffer.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-EBUSY) if FPGA is rebooting.</li> <li>(-EIO) if failed to access hardware.</li>
</ul> <h3>int rte_pmd_ifpga_update_flash (uint16_t dev_id, const char * image, uint64_t * status)</h3>
<p>Update image flash of specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>image</i> The image file name string.
<br/>
<i>status</i> The detailed update status for debug.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-EINVAL) if bad parameter or staging area is not initialized.</li> <li>(-EBUSY) if FPGA is updating or rebooting.</li> <li>(-EIO) if failed to open image file.</li>
</ul> <h3>int rte_pmd_ifpga_stop_update (uint16_t dev_id, int force)</h3>
<p>Stop flash update of specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>force</i> Abort the update process by writing register if set non-zero.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EAGAIN) if failed with force.</li>
</ul> <h3>int rte_pmd_ifpga_reboot_try (uint16_t dev_id)</h3>
<p>Check current Intel FPGA status and change it to reboot status if it is idle</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.</p>
<p><b>Returns</b></p> <ul> <li>(0) if FPGA is ready to reboot.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-ENOMEM) if share data is not initialized.</li> <li>(-EBUSY) if FPGA is updating or rebooting.</li>
</ul> <h3>int rte_pmd_ifpga_reload (uint16_t dev_id, int type, int page)</h3>
<p>Trigger full reconfiguration of specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>type</i> Select reconfiguration type. 0 - reconfigure FPGA only. 1 - reboot the whole card including FPGA.
<br/>
<i>page</i> Select image from which flash partition. 0 - factory partition. 1 - user partition.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if dev_id is invalid.</li> <li>(-EINVAL) if bad parameter.</li> <li>(-EBUSY) if failed to access BMC register.</li>
</ul> <h3>int rte_pmd_ifpga_partial_reconfigure (uint16_t dev_id, int port, const char * file)</h3>
<p>Perform PR (partial reconfiguration) on specified Intel FPGA device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The raw device ID of specified Intel FPGA device.
<br/>
<i>port</i> The port index of the partial reconfiguration area.
<br/>
<i>file</i> The GBS (Green BitStream) image file name string.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-EINVAL) if bad parameter or operation failed.</li> <li>(-ENOMEM) if failed to allocate memory.</li>
</ul> <h3>void rte_pmd_ifpga_cleanup (void )</h3>
<p>Free software resources allocated by Intel FPGA PMD</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
