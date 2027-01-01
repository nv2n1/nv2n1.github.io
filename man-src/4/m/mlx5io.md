---
title: "mlx5io(4)"
name: "mlx5io"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mlx5io/"
description: "mlx5io – IOCTL interface to manage Connect-X 4/5/6 Mellanox network adapters"
---

<p><code>mlx5io</code> – IOCTL interface to manage Connect-X 4/5/6 Mellanox network adapters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dev/mlx5/mlx5io.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mlx5io</code> interface is provided for management of the Connect-X4, 5 and 6 network adapters in the aspects not covered by the generic network configuration, mostly related to the PCIe attachment and internal card working. Interface consists of the commands, which are passed by means of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) on the file descriptor, opened from the /dev/mlx5ctl device node.</p>
<p>The following commands are implemented:</p>
<dl> 
<dt><code>MLX5_FWDUMP_FORCE</code></dt> 
<dd>Take the snapshot of the firmware registers state and store it in the kernel buffer. The buffer must be empty, in other words, no dumps should be written so far, or existing dump cleared with the <code>MLX5_FWDUMP_RESET</code> command for the specified device. The argument for the command should point to the <var>struct mlx5_tool_addr</var> structure, containing the PCIe bus address of the device. <pre>struct mlx5_tool_addr {
	uint32_t domain;
	uint8_t bus;
	uint8_t slot;
	uint8_t func;
};</pre> </dd> 
<dt><code>MLX5_FWDUMP_RESET</code></dt> 
<dd>Clear the stored firmware dump, preparing the kernel buffer for the next dump. The argument for the command should point to the <var>struct mlx5_tool_addr</var> structure, containing the PCIe bus address of the device.</dd> 
<dt><code>MLX5_FWDUMP_GET</code></dt> 
<dd>Fetch the stored firmware dump into the user memory. The argument to the command should point to the input/output <var>struct mlx5_fwdump_get</var> structure. Its <code>devaddr</code> field specifies the address of the device, the <code>buf</code> fields points to the array of <var>struct mlx5_fwdump_reg</var> of records of the registers values, the size of the array is specified in the <code>reg_cnt</code> field. <pre>struct mlx5_fwdump_get {
	struct mlx5_tool_addr devaddr;
	struct mlx5_fwdump_reg *buf;
	size_t reg_cnt;
	size_t reg_filled; /* out */
};</pre> <p>On successfull return, the <code>reg_filled</code> field reports the number of the <code>buf</code> array elements actually filled with the registers values. If <code>buf</code> contains the <code>NULL</code> pointer, no registers are filled, but <code>reg_filled</code> still contains the number of registers that should be passed for the complete dump.</p> <p>The <var>struct mlx5_fwdump_reg</var> element contains the address of the register in the field <code>addr</code>, and its value in the field <code>val</code>.</p> <pre>struct mlx5_fwdump_reg {
	uint32_t addr;
	uint32_t val;
};</pre> </dd> 
<dt><code>MLX5_FW_UPDATE</code></dt> 
<dd>Requests firmware update (flash) on the adapter specified by the <code>devaddr</code> using the firmware image in <code>MFA2</code> format. The argument for the ioctl command is the <var>struct mlx5_fw_update</var> with the following definition. <pre>struct mlx5_fw_update {
	struct mlx5_tool_addr devaddr;
	void *img_fw_data;
	size_t img_fw_data_len;
};</pre> Image address in memory is passed in <code>img_fw_data</code>, the length of the image is specified in <code>img_fw_data_len</code> field.</dd> 
<dt><code>MLX5_FW_RESET</code></dt> 
<dd>Requests PCIe link-level reset on the device. The address of the device is specified by the <var>struct mlx5_tool_addr</var> structure, which should be passed as an argument.</dd> 
<dt><code>MLX5_EEPROM_GET</code></dt> 
<dd>Fetch EEPROM information. The argument to the command should point to the input/output <var>struct mlx5_eeprom_get</var> structure where, the <code>devaddr</code> field specifies the address of the device. <pre>struct mlx5_eeprom_get {
        struct mlx5_tool_addr devaddr;
        size_t eeprom_info_page_valid;
        uint32_t *eeprom_info_buf;
        size_t eeprom_info_out_len;
};</pre> <p>On successfull return, the <code>eeprom_info_out_len</code> field reports the length of the EEPROM information. <code>eeprom_info_buf</code> field contains the actual EEPROM information. <code>eeprom_info_page_valid</code> field reports the third page validity.</p> </dd>
</dl> <h2>FILES</h2>
<p>The /dev/mlx5ctl devfs(5) node is used to pass commands to the driver.</p> <h2>RETURN VALUES</h2>
<p>If successful, the IOCTL returns zero. Otherwise, -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-errno/">errno</a>(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), mlx5en(4), mlx5ib(4), mlx5tool(8) and pci(9).</p>
