---

title: "nvidia-smi(1)"
name: "nvidia-smi"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvidia-smi/"
description: "nvidia-smi – NVIDIA System Management Interface program"
---

<p>nvidia-smi – NVIDIA System Management Interface program</p> <h2>SYNOPSIS</h2>
<pre><code>nvidia-smi [OPTION1 [ARG1]] [OPTION2 [ARG2]] ...</code></pre><h2>DESCRIPTION</h2>
<p>nvidia-smi (also NVSMI) provides monitoring and management capabilities for each of NVIDIA's Tesla, Quadro, GRID and GeForce devices from Fermi and higher architecture families. GeForce Titan series devices are supported for most functions with very limited information provided for the remainder of the Geforce brand. NVSMI is a cross platform tool that supports all standard NVIDIA driver-supported Linux distros, as well as 64bit versions of Windows starting with Windows Server 2008 R2. Metrics can be consumed directly by users via stdout, or provided by file via CSV and XML formats for scripting purposes.</p>
<p>Note that much of the functionality of NVSMI is provided by the underlying NVML C-based library. See the NVIDIA developer website link below for more information about NVML. NVML-based python bindings are also available.</p>
<p>The output of NVSMI is not guaranteed to be backwards compatible. However, both NVML and the Python bindings are backwards compatible, and should be the first choice when writing any tools that must be maintained across NVIDIA driver releases.</p>
<p><b>NVML SDK:</b> <i>https://docs.nvidia.com/deploy/nvml-api/index.html</i></p>
<p><b>Python bindings:</b> <i>http://pypi.python.org/pypi/nvidia-ml-py/</i></p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3> <h3>-h, --help</h3>
<p>Print usage information and exit.</p> <h3>--version</h3>
<p>Print version information and exit.</p> <h3>LIST OPTIONS</h3> <h3>-L, --list-gpus</h3>
<p>List each of the NVIDIA GPUs in the system, along with their UUIDs.</p> <h3>-B, --list-excluded-gpus</h3>
<p>List each of the excluded NVIDIA GPUs in the system, along with their UUIDs.</p> <h3>SUMMARY OPTIONS</h3> <h3>Show a summary of GPUs connected to the system.</h3> <h3>-col, --columns</h3>
<p>Show a summary of GPUs connected to the system in a multi-column format.</p> <h3>[any one of]</h3> <h3>-i, --id=ID</h3>
<p>Target a specific GPU.</p> <h3>-f FILE, --filename=FILE</h3>
<p>Log to the specified file, rather than to stdout.</p> <h3>-l SEC, --loop=SEC</h3>
<p>Probe until Ctrl+C at specified second interval.</p> <h3>QUERY OPTIONS</h3> <h3>-q, --query</h3>
<p>Display GPU or Unit info. Displayed info includes all data listed in the (<i>GPU ATTRIBUTES</i>) or (<i>UNIT ATTRIBUTES</i>) sections of this document. Some devices and/or environments don't support all possible information. Any unsupported data is indicated by a &quot;N/A&quot; in the output. By default information for all available GPUs or Units is displayed. Use the <b>-i</b> option to restrict the output to a single GPU or Unit.</p> <h3>[plus optionally]</h3> <h3>-u, --unit</h3>
<p>Display Unit data instead of GPU data. Unit data is only available for NVIDIA S-class Tesla enclosures.</p> <h3>-i, --id=ID</h3>
<p>Display data for a single specified GPU or Unit. The specified id may be the GPU/Unit's 0-based index in the natural enumeration returned by the driver, the GPU's board serial number, the GPU's UUID, or the GPU's PCI bus ID (as domain:bus:device.function in hex). It is recommended that users desiring consistency use either UUID or PCI bus ID, since device enumeration ordering is not guaranteed to be consistent between reboots and board serial number might be shared between multiple GPUs on the same board.</p> <h3>-f FILE, --filename=FILE</h3>
<p>Redirect query output to the specified file in place of the default stdout. The specified file will be overwritten.</p> <h3>-x, --xml-format</h3>
<p>Produce XML output in place of the default human-readable format. Both GPU and Unit query outputs conform to corresponding DTDs. These are available via the <b>--dtd</b> flag.</p> <h3>--dtd</h3>
<p>Use with <b>-x</b>. Embed the DTD in the XML output.</p> <h3>--debug=FILE</h3>
<p>Produces an encrypted debug log for use in submission of bugs back to NVIDIA.</p> <h3>-d TYPE, --display=TYPE</h3>
<p>Display only selected information: MEMORY, UTILIZATION, ECC, TEMPERATURE, POWER, CLOCK, COMPUTE, PIDS, PERFORMANCE, SUPPORTED_CLOCKS, PAGE_RETIREMENT, ACCOUNTING, ENCODER_STATS, SUPPORTED_GPU_TARGET_TEMP, VOLTAGE, FBC_STATS, ROW_REMAPPER, GSP_FIRMWARE_VERSION, POWER_SMOOTHING, POWER_PROFILES. Flags can be combined with comma e.g. &quot;MEMORY,ECC&quot;. Sampling data with max, min and avg is also returned for POWER, UTILIZATION and CLOCK display types. Doesn't work with -u/--unit or -x/--xml-format flags.</p> <h3>-l SEC, --loop=SEC</h3>
<p>Continuously report query data at the specified interval, rather than the default of just once. The application will sleep in-between queries. Note that on Linux ECC error or Xid error events will print out during the sleep period if the -x flag was not specified. Pressing Ctrl+C at any time will abort the loop, which will otherwise run indefinitely. If no argument is specified for the <b>-l</b> form a default interval of 5 seconds is used.</p> <h3>-lms ms, --loop-ms=ms</h3>
<p>Same as -l,--loop but in milliseconds.</p> <h3>SELECTIVE QUERY OPTIONS</h3>
<p>Allows the caller to pass an explicit list of properties to query.</p> <h3>[one of]</h3> <h3>--query-gpu=</h3>
<p>Information about GPU. Pass comma separated list of properties you want to query. e.g. --query-gpu=pci.bus_id,persistence_mode. Call --help-query-gpu for more info.</p> <h3>--query-supported-clocks=</h3>
<p>List of supported clocks. Call --help-query-supported-clocks for more info.</p> <h3>--query-compute-apps=</h3>
<p>List of currently active compute processes. Call --help-query-compute-apps for more info.</p> <h3>--query-accounted-apps=</h3>
<p>List of accounted compute processes. Call --help-query-accounted-apps for more info. This query is not supported on vGPU host.</p> <h3>--query-retired-pages=</h3>
<p>List of GPU device memory pages that have been retired. Call --help-query-retired-pages for more info.</p> <h3>--query-remapped-rows=</h3>
<p>Information about remapped rows. Call --help-query-remapped-rows for more info.</p> <h3>[mandatory]</h3> <h3>--format=</h3>
<p>Comma separated list of format options:</p>
<ul> <li>csv - comma separated values (MANDATORY)</li> <li>noheader - skip first line with column headers</li> <li>nounits - don't print units for numerical values</li>
</ul> <h3>[plus any of]</h3> <h3>-i, --id=ID</h3>
<p>Display data for a single specified GPU. The specified id may be the GPU's 0-based index in the natural enumeration returned by the driver, the GPU's board serial number, the GPU's UUID, or the GPU's PCI bus ID (as domain:bus:device.function in hex). It is recommended that users desiring consistency use either UUID or PCI bus ID, since device enumeration ordering is not guaranteed to be consistent between reboots and board serial number might be shared between multiple GPUs on the same board.</p> <h3>-f FILE, --filename=FILE</h3>
<p>Redirect query output to the specified file in place of the default stdout. The specified file will be overwritten.</p> <h3>-l SEC, --loop=SEC</h3>
<p>Continuously report query data at the specified interval, rather than the default of just once. The application will sleep in-between queries. Note that on Linux ECC error or Xid error events will print out during the sleep period if the -x flag was not specified. Pressing Ctrl+C at any time will abort the loop, which will otherwise run indefinitely. If no argument is specified for the <b>-l</b> form a default interval of 5 seconds is used.</p> <h3>-lms ms, --loop-ms=ms</h3>
<p>Same as -l,--loop but in milliseconds.</p> <h3>DEVICE MODIFICATION OPTIONS</h3> <h3>[any one of]</h3> <h3>-pm, --persistence-mode=MODE</h3>
<p>Set the persistence mode for the target GPUs. See the (<i>GPU ATTRIBUTES</i>) section for a description of persistence mode. Requires root. Will impact all GPUs unless a single GPU is specified using the -i argument. The effect of this operation is immediate. However, it does not persist across reboots. After each reboot persistence mode will default to &quot;Disabled&quot;. Available on Linux only.</p> <h3>-e, --ecc-config=CONFIG</h3>
<p>Set the ECC mode for the target GPUs. See the (<i>GPU ATTRIBUTES</i>) section for a description of ECC mode. Requires root. Will impact all GPUs unless a single GPU is specified using the -i argument. This setting takes effect after the next reboot and is persistent.</p> <h3>-p, --reset-ecc-errors=TYPE</h3>
<p>Reset the ECC error counters for the target GPUs. See the (<i>GPU ATTRIBUTES</i>) section for a description of ECC error counter types. Available arguments are 0\|VOLATILE or 1\|AGGREGATE. Requires root. Will impact all GPUs unless a single GPU is specified using the -i argument. The effect of this operation is immediate. Clearing aggregate counts is not supported on Ampere+</p> <h3>-c, --compute-mode=MODE</h3>
<p>Set the compute mode for the target GPUs. See the (<i>GPU ATTRIBUTES</i>) section for a description of compute mode. Requires root. Will impact all GPUs unless a single GPU is specified using the -i argument. The effect of this operation is immediate. However, it does not persist across reboots. After each reboot compute mode will reset to &quot;DEFAULT&quot;.</p> <h3>-dm TYPE, --driver-model=TYPE</h3> <h3>-fdm TYPE, --force-driver-model=TYPE</h3>
<p>Enable or disable TCC driver model. For Windows only. Requires administrator privileges. -dm will fail if a display is attached, but -fdm will force the driver model to change. Will impact all GPUs unless a single GPU is specified using the -i argument. A reboot is required for the change to take place. See <b>Driver Model</b> for more information on Windows driver models. An error message indicates that retrieving the field failed.</p> <h3>--gom=MODE</h3>
<p>Set GPU Operation Mode: 0/ALL_ON, 1/COMPUTE, 2/LOW_DP Supported on GK110 M-class and X-class Tesla products from the Kepler family. Not supported on Quadro and Tesla C-class products. LOW_DP and ALL_ON are the only modes supported on GeForce Titan devices. Requires administrator privileges. See <i>GPU Operation Mode</i> for more information about GOM. GOM changes take effect after reboot. The reboot requirement might be removed in the future. Compute only GOMs don't support WDDM (Windows Display Driver Model)</p> <h3>-r, --gpu-reset</h3>
<p>Trigger a reset of one or more GPUs. Can be used to clear GPU HW and SW state in situations that would otherwise require a machine reboot. Typically useful if a double bit ECC error has occurred. Optional -i switch can be used to target one or more specific devices. Without this option, all GPUs are reset. Requires root. There can't be any applications using these devices (e.g. CUDA application, graphics application like X server, monitoring application like other instance of nvidia-smi). There also can't be any compute applications running on any other GPU in the system if individual GPU reset is not feasible.</p>
<p>Starting with the NVIDIA Ampere architecture, GPUs with NVLink connections can be individually reset. On Ampere NVSwitch systems, Fabric Manager is required to facilitate reset. On Hopper and later NVSwitch systems, the dependency on Fabric Manager to facilitate reset is removed.</p>
<p>If Fabric Manager is not running, or if any of the GPUs being reset are based on an architecture preceding the NVIDIA Ampere architecture, any GPUs with NVLink connections to a GPU being reset must also be reset in the same command. This can be done either by omitting the -i switch, or using the -i switch to specify the GPUs to be reset. If the -i option does not specify a complete set of NVLink GPUs to reset, this command will issue an error identifying the additional GPUs that must be included in the reset command.</p>
<p>Specific details are outlined in the tables below:</p>
<p>NVSwitch systems:</p>

<pre> GPU Family | Fabric Manager running       | Fabric Manager not running   
------------|------------------------------|------------------------------
 Pre-Ampere | All PEER connected GPUs must | All PEER connected GPUs must 
            | be reset in same command.    | be reset in same command     
 Ampere+    | Each GPU can be reset        | All PEER connected GPUs must 
            | individually                 | be reset in same command     
</pre>
<p>Direct connected NVLink systems: (FM is not supported, as no NVSwitch HW is present)</p>

<pre> GPU Family | Capabilities                                          
------------|-------------------------------------------------------
 Pre-Ampere | All PEER connected GPUs must be reset in same command 
 Ampere+    | Each GPU can be reset individually                    
</pre>
<p>GPU reset is not guaranteed to work in all cases. It is not recommended for production environments at this time. In some situations there may be HW components on the board that fail to revert back to an initial state following the reset request. This is more likely to be seen on Fermi-generation products vs. Kepler, and more likely to be seen if the reset is being performed on a hung GPU.</p>
<p>Following a reset, it is recommended that the health of each reset GPU be verified before further use. If any GPU is not healthy a complete reset should be instigated by power cycling the node.</p>
<p>Reset triggered without extra arguments, will be a default Function Level Reset (FLR). To issue a Bus Reset, use -r bus. For certain platforms only Function Level Reset is possible.</p>
<p>GPU reset operation will not be supported on MIG enabled vGPU guests.</p>
<p>Visit <i>http://developer.nvidia.com/gpu-deployment-kit</i> to download the GDK.</p> <h3>-vm, --virt-mode=MODE</h3>
<p>Switch GPU Virtualization Mode. Sets GPU virtualization mode to 3/VGPU or 4/VSGA. Virtualization mode of a GPU can only be set when it is running on a hypervisor.</p> <h3>-lgc, --lock-gpu-clocks=MIN_GPU_CLOCK,MAX_GPU_CLOCK</h3>
<p>Specifies &lt;minGpuClock,maxGpuClock&gt; clocks as a pair (e.g. 1500,1500) that defines closest desired locked GPU clock speed in MHz. Input can also use be a singular desired clock value (e.g. &lt;GpuClockValue&gt;). Optionally, --mode can be supplied to specify the clock locking modes. Supported on Volta+. Requires root.</p>
<dl> 
<dt><b>--mode=0 (Default)</b></dt> 
<dd>This mode is the default clock locking mode and provides the highest possible frequency accuracies supported by the hardware.</dd>
</dl><dl> 
<dt><b>--mode=1</b></dt> 
<dd>The clock locking algorithm leverages close loop controllers to achieve frequency accuracies with improved perf per watt for certain class of applications. Due to convergence latency of close loop controllers, the frequency accuracies may be slightly lower than default mode 0.</dd>
</dl> <h3>-lmc, --lock-memory-clocks=MIN_MEMORY_CLOCK,MAX_MEMORY_CLOCK</h3>
<p>Specifies &lt;minMemClock,maxMemClock&gt; clocks as a pair (e.g. 5100,5100) that defines the range of desired locked Memory clock speed in MHz. Input can also be a singular desired clock value (e.g. &lt;MemClockValue&gt;). Requires root. <b>Note: this option does not work on GPUs based on NVIDIA Hopper architectures; to lock memory clocks on those systems use --lock-memory-clocks-deferred instead.</b></p> <h3>-rgc, --reset-gpu-clocks</h3>
<p>Resets the GPU clocks to the default value. Supported on Volta+. Requires root.</p> <h3>-rmc, --reset-memory-clocks</h3>
<p>Resets the memory clocks to the default value. Supported on Volta+. Requires root.</p> <h3>-ac, --applications-clocks=MEM_CLOCK,GRAPHICS_CLOCK</h3>
<p>This option is deprecated and will be removed in in a future CUDA release. Please use -lmc for locking memory clocks and -lgc for locking graphics clocks. Specifies maximum &lt;memory,graphics&gt; clocks as a pair (e.g. 2000,800) that defines GPU's speed while running applications on a GPU. Supported on Maxwell-based GeForce and from the Kepler+ family in Tesla/Quadro/Titan devices. Requires root.</p> <h3>-rac, --reset-applications-clocks</h3>
<p>This option is deprecated and will be removed in in a CUDA future release. Resets the applications clocks to the default value. Supported on Maxwell-based GeForce and from the Kepler+ family in Tesla/Quadro/Titan devices. Requires root.</p> <h3>-lmcd, --lock-memory-clocks-deferred</h3>
<p>Specifies the memory clock that defines the closest desired Memory Clock in MHz. The memory clock takes effect the next time the GPU is initialized. This can be guaranteed by unloading and reloading the kernel module. Requires root.</p> <h3>-rmcd, --reset-memory-clocks-deferred</h3>
<p>Resets the memory clock to default value. Driver unload and reload is required for this to take effect. This can be done by unloading and reloading the kernel module. Requires root.</p> <h3>-pl, --power-limit=POWER_LIMIT</h3>
<p>Specifies maximum power limit in watts. Accepts integer and floating point numbers. it takes an optional argument --scope. Only on supported devices from Kepler family. Value needs to be between Min and Max Power Limit as reported by nvidia-smi. Requires root.</p> <h3>-sc, --scope=0/GPU, 1/TOTAL_MODULE</h3>
<p>Specifies the scope of the power limit. Following are the options: 0/GPU: This only changes power limits for the GPU. 1/Module: This changes the power limits for the module containing multiple components. E.g. GPU and CPU.</p> <h3>-cc, --cuda-clocks=MODE</h3>
<p>Overrides or restores default CUDA clocks. Available arguments are: 0\|RESTORE_DEFAULT or 1\|OVERRIDE. Requires root.</p> <h3>-am, --accounting-mode=MODE</h3>
<p>Enables or disables GPU Accounting. With GPU Accounting one can keep track of usage of resources throughout lifespan of a single process. Only on supported devices from Kepler family. Requires administrator privileges. Available arguments are 0\|DISABLED or 1\|ENABLED.</p> <h3>-caa, --clear-accounted-apps</h3>
<p>Clears all processes accounted so far. Only on supported devices from Kepler family. Requires administrator privileges.</p> <h3>--auto-boost-default=MODE</h3>
<p>This option is deprecated and will be removed in a future CUDA release. Set the default auto boost policy to 0/DISABLED or 1/ENABLED, enforcing the change only after the last boost client has exited. Only on certain Tesla devices from the Kepler+ family and Maxwell-based GeForce devices. Requires root.</p> <h3>--auto-boost-permission=MODE</h3>
<p>This option is deprecated and will be removed in a future CUDA release. Allow non-admin/root control over auto boost mode. Available arguments are 0\|UNRESTRICTED, 1\|RESTRICTED. Only on certain Tesla devices from the Kepler+ family and Maxwell-based GeForce devices. Requires root.</p> <h3>-mig, --multi-instance-gpu=MODE</h3>
<p>Enables or disables Multi Instance GPU mode. Only supported on devices based on the NVIDIA Ampere architecture. Requires root. Available arguments are 0\|DISABLED or 1\|ENABLED.</p> <h3>-gtt, --gpu-target-temp=MODE</h3>
<p>Set GPU Target Temperature for a GPU in degrees celsius. Target temperature should be within limits supported by GPU. These limits can be retrieved by using query option with SUPPORTED_GPU_TARGET_TEMP. Requires Root.</p> <h3>--set-hostname=hostname</h3>
<p>Set the hostname associated with device. Should be a maximum length of 64 characters (including the terminating NULL character). Requires root.</p> <h3>--get-hostname</h3>
<p>Retrieves the hostname associated with the device.</p> <h3>[plus optionally]</h3> <h3>-i, --id=ID</h3>
<p>Modify a single specified GPU. The specified id may be the GPU/Unit's 0-based index in the natural enumeration returned by the driver, the GPU's board serial number, the GPU's UUID, or the GPU's PCI bus ID (as domain:bus:device.function in hex). It is recommended that users desiring consistency use either UUID or PCI bus ID, since device enumeration ordering is not guaranteed to be consistent between reboots and board serial number might be shared between multiple GPUs on the same board.</p> <h3>-eom, --error-on-warning</h3>
<p>Return a non-zero error for warnings.</p> <h3>UNIT MODIFICATION OPTIONS</h3> <h3>-t, --toggle-led=STATE</h3>
<p>Set the LED indicator state on the front and back of the unit to the specified color. See the (<i>UNIT ATTRIBUTES</i>) section for a description of the LED states. Allowed colors are 0\|GREEN and 1\|AMBER. Requires root.</p> <h3>[plus optionally]</h3> <h3>-i, --id=ID</h3>
<p>Modify a single specified Unit. The specified id is the Unit's 0-based index in the natural enumeration returned by the driver.</p> <h3>SHOW DTD OPTIONS</h3> <h3>--dtd</h3>
<p>Display Device or Unit DTD.</p> <h3>[plus optionally]</h3> <h3>-f FILE, --filename=FILE</h3>
<p>Redirect query output to the specified file in place of the default stdout. The specified file will be overwritten.</p> <h3>-u, --unit</h3>
<p>Display Unit DTD instead of device DTD.</p> <h3>topo</h3>
<p>Display topology information about the system. Use &quot;nvidia-smi topo -h&quot; for more information. Linux only. Shows all GPUs NVML is able to detect but CPU and NUMA node affinity information will only be shown for GPUs with Kepler or newer architectures. Note: GPU enumeration is the same as NVML.</p> <h3>drain</h3>
<p>Display and modify the GPU drain states. A drain state is one in which the GPU is no longer accepting new clients, and is used while preparing to power down the GPU. Use &quot;nvidia-smi drain -h&quot; for more information. Linux only.</p> <h3>nvlink</h3>
<p>Display nvlink information. Use &quot;nvidia-smi nvlink -h&quot; for more information.</p> <h3>clocks</h3>
<p>Query and control clocking behavior. Use &quot;nvidia-smi clocks --help&quot; for more information.</p> <h3>vgpu</h3>
<p>Display information on GRID virtual GPUs. Use &quot;nvidia-smi vgpu -h&quot; for more information.</p> <h3>mig</h3>
<p>Provides controls for MIG management. &quot;nvidia-smi mig -h&quot; for more information.</p> <h3>boost-slider</h3>
<p>Provides controls for boost sliders management. &quot;nvidia-smi boost-slider -h&quot; for more information.</p> <h3>power-hint</h3>
<p>Provides queries for power hint. &quot;nvidia-smi power-hint -h&quot; for more information.</p> <h3>conf-compute</h3>
<p>Provides control and queries for confidential compute. &quot;nvidia-smi conf-compute -h&quot; for more information.</p> <h3>power-smoothing</h3>
<p>Provides controls and information for power smoothing. &quot;nvidia-smi power-smoothing -h&quot; for more information.</p> <h3>power-profiles</h3>
<p>Profiles controls and information for workload power profiles. &quot;nvidia-smi power-profiles -h&quot; for more information.</p> <h3>encodersessions</h3>
<p>Display Encoder Sessions information. &quot;nvidia-smi encodersessions -h&quot; for more information.</p> <h2>RETURN VALUE</h2>
<p>Return code reflects whether the operation succeeded or failed and what was the reason of failure.</p>
<ul> <li>Return code 0 - Success</li> <li>Return code 2 - A supplied argument or flag is invalid</li> <li>Return code 3 - The requested operation is not available on target device</li> <li>Return code 4 - The current user does not have permission to access this device or perform this operation</li> <li>Return code 6 - A query to find an object was unsuccessful</li> <li>Return code 8 - A device's external power cables are not properly attached</li> <li>Return code 9 - NVIDIA driver is not loaded</li> <li>Return code 10 - NVIDIA Kernel detected an interrupt issue with a GPU</li> <li>Return code 12 - NVML Shared Library couldn't be found or loaded</li> <li>Return code 13 - Local version of NVML doesn't implement this function</li> <li>Return code 14 - infoROM is corrupted</li> <li>Return code 15 - The GPU has fallen off the bus or has otherwise become inaccessible</li> <li>Return code 255 - Other error or internal driver error occurred</li>
</ul> <h2>GPU ATTRIBUTES</h2>
<p>The following list describes all possible data returned by the <b>-q</b> device query option. Unless otherwise noted all numerical results are base 10 and unitless.</p> <h3>Timestamp</h3>
<p>The current system timestamp at the time nvidia-smi was invoked. Format is &quot;Day-of-week Month Day HH:MM:SS Year&quot;.</p> <h3>Driver Version</h3>
<p>The version of the installed NVIDIA display driver. This is an alphanumeric string.</p> <h3>CUDA Version</h3>
<p>The version of the CUDA toolkit installed on the system. This is an alphanumeric string.</p> <h3>Attached GPUs</h3>
<p>The number of NVIDIA GPUs in the system.</p> <h3>Product Name</h3>
<p>The official product name of the GPU. This is an alphanumeric string. For all products.</p> <h3>Product Brand</h3>
<p>The official brand of the GPU. This is an alphanumeric string. For all products.</p> <h3>Product Architecture</h3>
<p>The official architecture name of the GPU. This is an alphanumeric string. For all products.</p> <h3>Display Mode</h3>
<p>This field is deprecated, and will be removed in a future release.</p> <h3>Display Attached</h3>
<p>A flag that indicates whether a physical display (e.g. monitor) is currently connected to any of the GPU's connectors. &quot;Yes&quot; indicates an attached display. &quot;No&quot; indicates otherwise.</p> <h3>Display Active</h3>
<p>A flag that indicates whether a display is initialized on the GPU's (e.g. memory is allocated on the device for display). Display can be active even when no monitor is physically attached. &quot;Enabled&quot; indicates an active display. &quot;Disabled&quot; indicates otherwise.</p> <h3>Persistence Mode</h3>
<p>A flag that indicates whether persistence mode is enabled for the GPU. Value is either &quot;Enabled&quot; or &quot;Disabled&quot;. When persistence mode is enabled the NVIDIA driver remains loaded even when no active clients, such as X11 or nvidia-smi, exist. This minimizes the driver load latency associated with running dependent apps, such as CUDA programs. For all CUDA-capable products. Linux only.</p> <h3>Addressing Mode</h3>
<p>A field that indicates which addressing mode is currently active. The value is &quot;ATS&quot; or &quot;HMM&quot; or &quot;None&quot;. When the mode is &quot;ATS&quot;, system allocated memory like malloc is addressable from the GPU via Address Translation Services. This means there is effectively a single set of page tables used by both the CPU and the GPU. When the mode is &quot;HMM&quot;, system allocated memory like malloc is addressable from the GPU via software-based mirroring of the CPU's page tables, on the GPU. When the mode is &quot;None&quot;, neither ATS nor HMM is active. Linux only.</p> <h3>MIG Mode</h3>
<p>MIG Mode configuration status</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>MIG mode currently in use - NA/Enabled/Disabled</dd>
</dl><dl> 
<dt><b>Pending</b></dt> 
<dd>Pending configuration of MIG Mode - Enabled/Disabled</dd>
</dl> <h3>Accounting Mode</h3>
<p>A flag that indicates whether accounting mode is enabled for the GPU. Value is either &quot;Enabled&quot; or &quot;Disabled&quot;. When accounting is enabled statistics are calculated for each compute process running on the GPU. Statistics can be queried during the lifetime or after termination of the process. The execution time of process is reported as 0 while the process is in running state and updated to actual execution time after the process has terminated. See --help-query-accounted-apps for more info.</p> <h3>Accounting Mode Buffer Size</h3>
<p>Returns the size of the circular buffer that holds list of processes that can be queried for accounting stats. This is the maximum number of processes that accounting information will be stored for before information about oldest processes will get overwritten by information about new processes.</p> <h3>Driver Model</h3>
<p>On Windows, the TCC and WDDM driver models are supported. The driver model can be changed with the (-dm) or (-fdm) flags. The TCC driver model is optimized for compute applications. I.E. kernel launch times will be quicker with TCC. The WDDM driver model is designed for graphics applications and is not recommended for compute applications. Linux does not support multiple driver models, and will always have the value of &quot;N/A&quot;.</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>The driver model currently in use. Always &quot;N/A&quot; on Linux.</dd>
</dl><dl> 
<dt><b>Pending</b></dt> 
<dd>The driver model that will be used on the next reboot. Always &quot;N/A&quot; on Linux.</dd>
</dl> <h3>Serial Number</h3>
<p>This number matches the serial number physically printed on each board. It is a globally unique immutable alphanumeric value.</p> <h3>GPU UUID</h3>
<p>This value is the globally unique immutable alphanumeric identifier of the GPU. It does not correspond to any physical label on the board.</p> <h3>GPU PDI</h3>
<p>This value is the Per Device Identifier of the GPU. It is a 64-bit value that provides uniqueness guarantee for the GPU.</p> <h3>Minor Number</h3>
<p>The minor number for the device is such that the Nvidia device node file for each GPU will have the form /dev/nvidia[minor number]. Available only on Linux platform.</p> <h3>VBIOS Version</h3>
<p>The BIOS of the GPU board.</p> <h3>MultiGPU Board</h3>
<p>Whether or not this GPU is part of a multiGPU board.</p> <h3>Board ID</h3>
<p>The unique board ID assigned by the driver. If two or more GPUs have the same board ID and the above &quot;MultiGPU&quot; field is true then the GPUs are on the same board.</p> <h3>Board Part Number</h3>
<p>The unique part number of the GPU's board</p> <h3>GPU Part Number</h3>
<p>The unique part number of the GPU</p> <h3>FRU Part Number</h3>
<p>Unique FRU part number of the GPU</p> <h3>Platform Info</h3>
<p>Platform Information are compute tray platform specific information. They are GPU's positional index and platform identifying information.</p>
<p><b>Chassis Serial Number</b></p>
<p>Serial Number of the chassis containing this GPU.</p>
<p><b>Slot Number</b></p>
<p>The slot number in the chassis containing this GPU (includes switches).</p>
<p><b>Tray Index</b></p>
<p>The tray index within the compute slots in the chassis containing this GPU (does not include switches).</p>
<p><b>Host ID</b></p>
<p>Index of the node within the slot containing this GPU.</p>
<p><b>Peer Type</b></p>
<p>Platform indicated NVLink-peer type (e.g. switch present or not).</p>
<p><b>Module Id</b></p>
<p>ID of this GPU within the node.</p>
<p><b>GPU Fabric GUID</b></p>
<p>Fabric ID for this GPU.</p> <h3>Inforom Version</h3>
<p>Version numbers for each object in the GPU board's inforom storage. The inforom is a small, persistent store of configuration and state data for the GPU. All inforom version fields are numerical. It can be useful to know these version numbers because some GPU features are only available with inforoms of a certain version or higher.</p>
<p>If any of the fields below return Unknown Error additional Inforom verification check is performed and appropriate warning message is displayed.</p>
<dl> 
<dt><b>Image Version</b></dt> 
<dd>Global version of the infoROM image. Image version just like VBIOS version uniquely describes the exact version of the infoROM flashed on the board in contrast to infoROM object version which is only an indicator of supported features.</dd>
</dl><dl> 
<dt><b>OEM Object</b></dt> 
<dd>Version for the OEM configuration data.</dd>
</dl><dl> 
<dt><b>ECC Object</b></dt> 
<dd>Version for the ECC recording data.</dd>
</dl><dl> 
<dt><b>Power Management Object</b></dt> 
<dd>Version for the power management data.</dd>
</dl><dl> 
<dt><b>Inforom checksum validation</b></dt> 
<dd>Inforom checksum validation (&quot;valid&quot;, &quot;invalid&quot;, &quot;N/A&quot;) Only available via --query-gpu inforom.checksum_validation</dd>
</dl> <h3>Inforom BBX Object Flush</h3>
<p>Information about flushing of the blackbox data to the inforom storage.</p>
<dl> 
<dt><b>Latest Timestamp</b></dt> 
<dd>The timestamp of the latest flush of the BBX Object during the current run.</dd>
</dl><dl> 
<dt><b>Latest Duration</b></dt> 
<dd>The duration of the latest flush of the BBX Object during the current run.</dd>
</dl> <h3>GPU Operation Mode</h3>
<p>GOM allows one to reduce power usage and optimize GPU throughput by disabling GPU features.</p>
<p>Each GOM is designed to meet specific user needs.</p>
<p>In &quot;All On&quot; mode everything is enabled and running at full speed.</p>
<p>The &quot;Compute&quot; mode is designed for running only compute tasks. Graphics operations are not allowed.</p>
<p>The &quot;Low Double Precision&quot; mode is designed for running graphics applications that don't require high bandwidth double precision.</p>
<p>GOM can be changed with the (--gom) flag.</p>
<p>Supported on GK110 M-class and X-class Tesla products from the Kepler family. Not supported on Quadro and Tesla C-class products. Low Double Precision and All On modes are the only modes available for supported GeForce Titan products.</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>The GOM currently in use.</dd>
</dl><dl> 
<dt><b>Pending</b></dt> 
<dd>The GOM that will be used on the next reboot.</dd>
</dl> <h3>GPU C2C Mode</h3>
<p>The C2C mode of the GPU.</p> <h3>GPU Reset Status</h3>
<p>Reset status of the GPU. This functionality is deprecated.</p>
<dl> 
<dt><b>Reset Required</b></dt> 
<dd>Requested functionality has been deprecated</dd>
</dl><dl> 
<dt><b>Drain and Reset Recommended</b></dt> 
<dd>Requested functionality has been deprecated</dd>
</dl> <h3>GPU Recovery Action</h3>
<p>Action to take to clear fault that previously happened. It is not intended for determining which fault triggered recovery action. <br/> Possible values: None, Reset, Reboot, Drain P2P, Drain and Reset</p>
<p><b>None</b></p>
<p>No recovery action needed</p>
<p><b>Reset</b></p>
<p>Example scenario - Uncontained HBM/SRAM UCE <br/> The GPU has encountered a fault that requires a reset to recover. <br/> Terminate all GPU processes, reset the GPU using 'nvidia-smi -r', and the GPU can be used again by starting new GPU processes.</p>
<p><b>Reboot</b></p>
<p>Example scenario - UVM fatal error <br/> The GPU has encountered a fault may have left the OS in an inconsistent state. <br/> Reboot the operating system to restore the OS back to a consistent state. <br/> Node reboot required. <br/> Application cannot restart without node reboot <br/> OS warm reboot is sufficient (no need for AC/DC cycle)</p>
<p><b>Drain P2P</b></p>
<p>Example scenario - N/A <br/> The GPU has encountered a fault that requires all peer-to-peer traffic to be quiesced. <br/> Terminate all GPU processes that conduct peer-to-peer traffic and disable UVM persistence mode. <br/> Disable job scheduling (no new jobs), stop all applications when convenient, if persistence mode is enabled, disable it <br/> Once all peer-to-peer traffic are drained, query NVML_FI_DEV_GET_GPU_RECOVERY_ACTION again, which will return one of the other actions. <br/> If still DRAIN_P2P, then GPU reset.</p>
<p><b>Drain and Reset</b></p>
<p>Example scenario - Contained HBM UCE <br/> Reset Recommended. <br/> The GPU has encountered a fault that results the GPU to temporarily operate at a reduced capacity, such as part of its frame buffer memory being offlined, or some of its MIG partitions down. <br/> No new work should be scheduled on the GPU, but existing work that didn't get affected are safe to continue until they finish or reach a good checkpoint. <br/> Safe to restart application (memory capacity will be reduced due to dynamic page offlining), but need to eventually reset (to get row remap). <br/> Asserted only for UCE row remaps. <br/> After all existing work have drained, reset the GPU to regain its full capacity.</p> <h3>GSP Firmware Version</h3>
<p>Firmware version of GSP. This is an alphanumeric string.</p> <h3>PCI</h3>
<p>Basic PCI info for the device. Some of this information may change whenever cards are added/removed/moved in a system. For all products.</p>
<dl> 
<dt><b>Bus</b></dt> 
<dd>PCI bus number, in hex</dd>
</dl><dl> 
<dt><b>Device</b></dt> 
<dd>PCI device number, in hex</dd>
</dl><dl> 
<dt><b>Domain</b></dt> 
<dd>PCI domain number, in hex</dd>
</dl><dl> 
<dt><b>Base Classcode</b></dt> 
<dd>PCI Base classcode, in hex</dd>
</dl><dl> 
<dt><b>Sub Classcode</b></dt> 
<dd>PCI Sub classcode, in hex</dd>
</dl><dl> 
<dt><b>Device Id</b></dt> 
<dd>PCI vendor device id, in hex</dd>
</dl><dl> 
<dt><b>Sub System Id</b></dt> 
<dd>PCI Sub System id, in hex</dd>
</dl><dl> 
<dt><b>Bus Id</b></dt> 
<dd>PCI bus id as &quot;domain:bus:device.function&quot;, in hex</dd>
</dl> <h3>GPU Link information</h3>
<p>The PCIe link generation and bus width</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>The current link generation and width. These may be reduced when the GPU is not in use.</dd>
</dl><dl> 
<dt><b>Max</b></dt> 
<dd>The maximum link generation and width possible with this GPU and system configuration. For example, if the GPU supports a higher PCIe generation than the system supports then this reports the system PCIe generation.</dd>
</dl> <h3>Bridge Chip</h3>
<p>Information related to Bridge Chip on the device. The bridge chip firmware is only present on certain boards and may display &quot;N/A&quot; for some newer multiGPUs boards.</p>
<dl> 
<dt><b>Type</b></dt> 
<dd>The type of bridge chip. Reported as N/A if doesn't exist.</dd>
</dl><dl> 
<dt><b>Firmware Version</b></dt> 
<dd>The firmware version of the bridge chip. Reported as N/A if doesn't exist.</dd>
</dl> <h3>Replays Since Reset</h3>
<p>The number of PCIe replays since reset.</p> <h3>Replay Number Rollovers</h3>
<p>The number of PCIe replay number rollovers since reset. A replay number rollover occurs after 4 consecutive replays and results in retraining the link.</p> <h3>Tx Throughput</h3>
<p>The GPU-centric transmission throughput across the PCIe bus in MB/s over the past 20ms. Only supported on Maxwell architectures and newer.</p> <h3>Rx Throughput</h3>
<p>The GPU-centric receive throughput across the PCIe bus in MB/s over the past 20ms. Only supported on Maxwell architectures and newer.</p> <h3>Atomic Caps</h3>
<p>The PCIe atomic capabilities of outbound/inbound operations of the GPU.</p> <h3>Fan Speed</h3>
<p>The fan speed value is the percent of the product's maximum noise tolerance fan speed that the device's fan is currently intended to run at. This value may exceed 100% in certain cases. Note: The reported speed is the intended fan speed. If the fan is physically blocked and unable to spin, this output will not match the actual fan speed. Many parts do not report fan speeds because they rely on cooling via fans in the surrounding enclosure. For all discrete products with dedicated fans.</p> <h3>Performance State</h3>
<p>The current performance state for the GPU. States range from P0 (maximum performance) to P12 (minimum performance).</p> <h3>Clocks Event Reasons</h3>
<p>Retrieves information about factors that are reducing the frequency of clocks.</p>
<p>If all event reasons are returned as &quot;Not Active&quot; it means that clocks are running as high as possible.</p>
<dl> 
<dt><b>Idle</b></dt> 
<dd>This option is deprecated and will be removed in a future CUDA release. Nothing is running on the GPU and the clocks are dropping to Idle state.</dd>
</dl><dl> 
<dt><b>Application Clocks Setting</b></dt> 
<dd>This option is deprecated and will be removed in a future CUDA release. GPU clocks are limited by applications clocks setting. E.g. can be changed using nvidia-smi --applications-clocks=&lt;Desired Clock Freq in MHz&gt;</dd>
</dl><dl> 
<dt><b>SW Power Cap</b></dt> 
<dd>SW Power Scaling algorithm is reducing the clocks below requested clocks because the GPU is consuming too much power. E.g. SW power cap limit can be changed with nvidia-smi --power-limit=&lt;Power Limit Value in W&gt;</dd>
</dl><dl> 
<dt><b>HW Slowdown</b></dt> 
<dd>This option will be removed a future CUDA release. HW Slowdown is engaged, reducing the core clocks by a factor of 2 or more. It is active if either HW Thermal Slowdown or HW Power Brake are active.</dd>
</dl><dl> 
<dt><b>HW Thermal Slowdown</b></dt> 
<dd>HW Thermal Slowdowns are reducing the core clocks by a factor of 2 or more due to temperature being too high.</dd>
</dl><dl> 
<dt><b>HW Power Brake</b></dt> 
<dd>External Power Brake Assertion is triggered (e.g. by the system power supply).</dd>
</dl><dl> 
<dt><b>Sync Boost</b></dt> 
<dd>This GPU has been added to a Sync boost group with nvidia-smi or DCGM in order to maximize performance per watt. All GPUs will be limited by the frequency which can be achieved by the slowest GPU. Look at the throttle reasons for other GPUs in the system to see why those GPUs are holding this one at lower clocks.</dd>
</dl><dl> 
<dt><b>SW Thermal Slowdown</b></dt> 
<dd>SW Thermal capping algorithm is reducing clocks below requested clocks because GPU temperature is higher than Max Operating Temp</dd>
</dl><dl> 
<dt><b>Display Clock Setting</b></dt> 
<dd>This field will be removed in a future CUDA release. GPU clocks are limited by current setting of Display clocks. Only supported on Volta devices.</dd>
</dl> <h3>Clock Event Reasons Counters</h3>
<p>Counters, in microseconds, for the amount of time factors have been reducing the frequency of clocks.</p>
<dl> 
<dt><b>SW Power Capping</b></dt> 
<dd>Amount of time SW Power Scaling algorithm has reduced the clocks below requested clocks because the GPU was consuming too much power.</dd>
</dl><dl> 
<dt><b>Sync Boost Group</b></dt> 
<dd>Amount of time the clock frequency of this GPU was reduced to match the minimum possible clock across the sync boost group.</dd>
</dl><dl> 
<dt><b>SW Thermal Slowdown</b></dt> 
<dd>Amount of time SW Thermal capping algorithm has reduced clocks below requested clocks because GPU temperature was higher than Max Operating Temp.</dd>
</dl><dl> 
<dt><b>HW Thermal Slowdown</b></dt> 
<dd>Amount of time HW Thermal Slowdown was engaged, reducing the core clocks by a factor of 2 or more, due to temperature being too high.</dd>
</dl><dl> 
<dt><b>HW Power Braking</b></dt> 
<dd>Amount of time External Power Brake Assertion was triggered (e.g. by the system power supply).</dd>
</dl> <h3>Sparse Operation Mode</h3>
<p>A flag that indicates whether sparse operation mode is enabled for the GPU. Value is either &quot;Enabled&quot; or &quot;Disabled&quot;. Reported as &quot;N/A&quot; if not supported.</p> <h3>FB Memory Usage</h3>
<p>On-board frame buffer memory information. Reported total memory can be affected by ECC state. If ECC does affect the total available memory, memory is decreased by several percent, due to the requisite parity bits. The driver may also reserve a small amount of memory for internal use, even without active work on the GPU. On systems where GPUs are NUMA nodes, the accuracy of FB memory utilization provided by nvidia-smi depends on the memory accounting of the operating system. This is because FB memory is managed by the operating system instead of the NVIDIA GPU driver. Typically, pages allocated from FB memory are not released even after the process terminates to enhance performance. In scenarios where the operating system is under memory pressure, it may resort to utilizing FB memory. Such actions can result in discrepancies in the accuracy of memory reporting. For all products.</p>
<dl> 
<dt><b>Total</b></dt> 
<dd>Total size of FB memory.</dd>
</dl><dl> 
<dt><b>Reserved</b></dt> 
<dd>Reserved size of FB memory.</dd>
</dl><dl> 
<dt><b>Used</b></dt> 
<dd>Used size of FB memory.</dd>
</dl><dl> 
<dt><b>Free</b></dt> 
<dd>Available size of FB memory.</dd>
</dl> <h3>BAR1 Memory Usage</h3>
<p>BAR1 is used to map the FB (device memory) so that it can be directly accessed by the CPU or by 3rd party devices (peer-to-peer on the PCIe bus).</p>
<dl> 
<dt><b>Total</b></dt> 
<dd>Total size of BAR1 memory.</dd>
</dl><dl> 
<dt><b>Used</b></dt> 
<dd>Used size of BAR1 memory.</dd>
</dl><dl> 
<dt><b>Free</b></dt> 
<dd>Available size of BAR1 memory.</dd>
</dl> <h3>Compute Mode</h3>
<p>The compute mode flag indicates whether individual or multiple compute applications may run on the GPU.</p>
<p>&quot;Default&quot; means multiple contexts are allowed per device.</p>
<p>&quot;Exclusive Process&quot; means only one context is allowed per device, usable from multiple threads at a time.</p>
<p>&quot;Prohibited&quot; means no contexts are allowed per device (no compute apps).</p>
<p>&quot;EXCLUSIVE_PROCESS&quot; was added in CUDA 4.0. Prior CUDA releases supported only one exclusive mode, which is equivalent to &quot;EXCLUSIVE_THREAD&quot; in CUDA 4.0 and beyond.</p>
<p>For all CUDA-capable products.</p> <h3>Utilization</h3>
<p>Utilization rates report how busy each GPU is over time, and can be used to determine how much an application is using the GPUs in the system. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported.</p>
<p>Note: During driver initialization when ECC is enabled one can see high GPU and Memory Utilization readings. This is caused by ECC Memory Scrubbing mechanism that is performed during driver initialization.</p>
<dl> 
<dt><b>GPU</b></dt> 
<dd>Percent of time over the past sample period during which one or more kernels was executing on the GPU. The sample period may be between 1 second and 1/6 second depending on the product.</dd>
</dl><dl> 
<dt><b>Memory</b></dt> 
<dd>Percent of time over the past sample period during which global (device) memory was being read or written. The sample period may be between 1 second and 1/6 second depending on the product.</dd>
</dl><dl> 
<dt><b>Encoder</b></dt> 
<dd>Percent of time over the past sample period during which the GPU's video encoder was being used. The sampling rate is variable and can be obtained directly via the nvmlDeviceGetEncoderUtilization() API</dd>
</dl><dl> 
<dt><b>Decoder</b></dt> 
<dd>Percent of time over the past sample period during which the GPU's video decoder was being used. The sampling rate is variable and can be obtained directly via the nvmlDeviceGetDecoderUtilization() API</dd>
</dl><dl> 
<dt><b>JPEG</b></dt> 
<dd>Percent of time over the past sample period during which the GPU's JPEG decoder was being used. The sampling rate is variable and can be obtained directly via the nvmlDeviceGetJpgUtilization() API</dd>
</dl><dl> 
<dt><b>OFA</b></dt> 
<dd>Percent of time over the past sample period during which the GPU's OFA (Optical Flow Accelerator) was being used. The sampling rate is variable and can be obtained directly via the nvmlDeviceGetOfaUtilization() API</dd>
</dl> <h3>Encoder Stats</h3>
<p>Encoder Stats report the count of active encoder sessions, along with the average Frames Per Second (FPS) and average latency (in microseconds) for all these active sessions on this device.</p>
<dl> 
<dt><b>Active Sessions</b></dt> 
<dd>The total number of active encoder sessions on this device.</dd>
</dl><dl> 
<dt><b>Average FPS</b></dt> 
<dd>The average Frame Per Sencond (FSP) of all active encoder sessions on this device.</dd>
</dl><dl> 
<dt><b>Average Latency</b></dt> 
<dd>The average latency in microseconds of all active encoder sessions on this device.</dd>
</dl> <h3>DRAM Encryption Mode</h3>
<p>A flag that indicates whether DRAM Encryption support is enabled. May be either &quot;Enabled&quot; or &quot;Disabled&quot;. Changes to DRAM Encryption mode require a reboot. Requires Inforom ECC object.</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>The DRAM Encryption mode that the GPU is currently operating under.</dd>
</dl><dl> 
<dt><b>Pending</b></dt> 
<dd>The DRAM Encryption mode that the GPU will operate under after the next reboot.</dd>
</dl> <h3>ECC Mode</h3>
<p>A flag that indicates whether ECC support is enabled. May be either &quot;Enabled&quot; or &quot;Disabled&quot;. Changes to ECC mode require a reboot. Requires Inforom ECC object version 1.0 or higher.</p>
<dl> 
<dt><b>Current</b></dt> 
<dd>The ECC mode that the GPU is currently operating under.</dd>
</dl><dl> 
<dt><b>Pending</b></dt> 
<dd>The ECC mode that the GPU will operate under after the next reboot.</dd>
</dl> <h3>ECC Errors</h3>
<p>NVIDIA GPUs can provide error counts for various types of ECC errors. Some ECC errors are either single or double bit, where single bit errors are corrected and double bit errors are uncorrectable. Texture memory errors may be correctable via resend or uncorrectable if the resend fails. These errors are available across two timescales (volatile and aggregate). Single bit ECC errors are automatically corrected by the HW and do not result in data corruption. Double bit errors are detected but not corrected. Please see the ECC documents on the web for information on compute application behavior when double bit errors occur. Volatile error counters track the number of errors detected since the last driver load. Aggregate error counts persist indefinitely and thus act as a lifetime counter.</p>
<p>A note about volatile counts: On Windows this is once per boot. On Linux this can be more frequent. On Linux the driver unloads when no active clients exist. Hence, if persistence mode is enabled or there is always a driver client active (e.g. X11), then Linux also sees per-boot behavior. If not, volatile counts are reset each time a compute app is run.</p>
<p>Tesla and Quadro products pre-volta can display total ECC error counts, as well as a breakdown of errors based on location on the chip. The locations are described below. Location-based data for aggregate error counts requires Inforom ECC object version 2.0. All other ECC counts require ECC object version 1.0.</p>
<dl> 
<dt><b>Device Memory</b></dt> 
<dd>Errors detected in global device memory.</dd>
</dl><dl> 
<dt><b>Register File</b></dt> 
<dd>Errors detected in register file memory.</dd>
</dl><dl> 
<dt><b>L1 Cache</b></dt> 
<dd>Errors detected in the L1 cache.</dd>
</dl><dl> 
<dt><b>L2 Cache</b></dt> 
<dd>Errors detected in the L2 cache.</dd>
</dl><dl> 
<dt><b>Texture Memory</b></dt> 
<dd>Parity errors detected in texture memory.</dd>
</dl><dl> 
<dt><b>Total</b></dt> 
<dd>Total errors detected across entire chip. Sum of <b>Device Memory</b>, <b>Register File</b>, <b>L1 Cache</b>, <b>L2 Cache</b> and <b>Texture Memory</b>.</dd>
</dl><p>On Turing the output is such:</p>
<dl> 
<dt><b>SRAM Correctable</b></dt> 
<dd>Number of correctable errors detected in any of the SRAMs</dd>
</dl><dl> 
<dt><b>SRAM Uncorrectable</b></dt> 
<dd>Number of uncorrectable errors detected in any of the SRAMs</dd>
</dl><dl> 
<dt><b>DRAM Correctable</b></dt> 
<dd>Number of correctable errors detected in the DRAM</dd>
</dl><dl> 
<dt><b>DRAM Uncorrectable</b></dt> 
<dd>Number of uncorrectable errors detected in the DRAM</dd>
</dl><p>On Ampere+ The categorization of SRAM errors has been expanded upon. SRAM errors are now categorized as either parity or SEC-DED (single error correctable/double error detectable) depending on which unit hit the error. A histogram has been added that categorizes what unit hit the SRAM error. Additionally a flag has been added that indicates if the threshold for the specific SRAM has been exceeded.</p>
<dl> 
<dt><b>SRAM Uncorrectable Parity</b></dt> 
<dd>Number of uncorrectable errors detected in SRAMs that are parity protected</dd>
</dl><dl> 
<dt><b>SRAM Uncorrectable SEC-DED</b></dt> 
<dd>Number of uncorrectable errors detected in SRAMs that are SEC-DED protected</dd>
</dl><dl> 
<dt><b>Aggregate Uncorrectable SRAM Sources</b></dt> 
<dd>Details about the sources of Aggregate uncorrectable SRAM errors</dd>
</dl><dl> 
<dt><b>SRAM L2</b></dt> 
<dd>Errors that occurred in the L2 cache</dd>
</dl><dl> 
<dt><b>SRAM SM</b></dt> 
<dd>Errors that occurred in the SM</dd>
</dl><dl> 
<dt><b>SRAM Microcontroller</b></dt> 
<dd>Errors that occurred in a microcontroller (PMU/GSP etc...)</dd>
</dl><dl> 
<dt><b>SRAM PCIE</b></dt> 
<dd>Errors that occrred in any PCIE related unit</dd>
</dl><dl> 
<dt><b>SRAM Other</b></dt> 
<dd>Errors occuring in anything else not covered above</dd>
</dl><p>If one of the repair flags is pending, check the GPU Recovery action and take the appropriate steps.</p>
<dl> 
<dt><b>Channel Repair Pending</b></dt> 
<dd>Indicates if a Channel repair is pending</dd>
</dl><dl> 
<dt><b>TPC Repair Pending</b></dt> 
<dd>Indicates if a TPC repair is pending</dd>
</dl><dl> 
<dt><b>Unrepairable Memory</b></dt> 
<dd>Indicates if there is unrepairable memory</dd>
</dl> <h3>Page Retirement</h3>
<p>NVIDIA GPUs can retire pages of GPU device memory when they become unreliable. This can happen when multiple single bit ECC errors occur for the same page, or on a double bit ECC error. When a page is retired, the NVIDIA driver will hide it such that no driver, or application memory allocations can access it.</p>
<p><b>Double Bit ECC</b> The number of GPU device memory pages that have been retired due to a double bit ECC error.</p>
<p><b>Single Bit ECC</b> The number of GPU device memory pages that have been retired due to multiple single bit ECC errors.</p>
<p><b>Pending</b> Checks if any GPU device memory pages are pending blacklist on the next reboot. Pages that are retired but not yet blacklisted can still be allocated, and may cause further reliability issues.</p> <h3>Row Remapper</h3>
<p>NVIDIA GPUs can remap rows of GPU device memory when they become unreliable. This can happen when a single uncorrectable ECC error or multiple correctable ECC errors occur on the same row. When a row is remapped, the NVIDIA driver will remap the faulty row to a reserved row. All future accesses to the row will access the reserved row instead of the faulty row. This feature is available on Ampere+</p>
<p><b>Correctable Error</b> The number of active row remappings due to correctable ECC errors.</p>
<p><b>Inactive Correctable Error</b> The number of inactive correctable row remappings due to bank remappings or channel repairs.</p>
<p><b>Uncorrectable Error</b> The number of active row remappings due to uncorrectable ECC errors.</p>
<p><b>Inactive Uncorrectable Error</b> The number of inactive uncorrectable row remappings due to bank remappings or channel repairs.</p>
<p><b>Pending</b> Indicates whether or not a row is pending remapped. The GPU must be reset for the remapping to go into effect.</p>
<p><b>Remapping Failure Occurred</b> Indicates whether or not a row remapping has failed in the past.</p>
<p><b>Bank Remap Availability Histogram</b> Each memory bank has a fixed number of reserved rows that can be used for row remapping. The histogram will classify the remap availability of each bank into Maximum, High, Partial, Low and None. Maximum availability means that all reserved rows are available for remapping while None means that no reserved rows are available. Correctable row remappings don't count towards the availability histogram since they can be evicted by uncorrectable row remappings. Inactive row remappings also don't count since remap availability is restored by bank remapping or channel repair.</p> <h3>Temperature</h3>
<p>Readings from temperature sensors on the board. All readings are in degrees C. Not all products support all reading types. In particular, products in module form factors that rely on case fans or passive cooling do not usually provide temperature readings. See below for restrictions.</p>
<p>T.Limit: The T.Limit sensor measures the current margin in degree Celsius to the maximum operating temperature. As such it is not an absolute temperature reading rather a relative measurement.</p>
<p>Not all products support T.Limit sensor readings.</p>
<p>When supported, nvidia-smi reports the current T.Limit temperature as a signed value that counts down. A T.Limit temperature of 0 C or lower indicates that the GPU may optimize its clock based on thermal conditions. Further, when the T.Limit sensor is supported, available temperature thresholds are also reported relative to T.Limit (see below) instead of absolute measurements.</p>
<dl> 
<dt><b>GPU Current Temp</b></dt> 
<dd>Core GPU temperature. For all discrete and S-class products.</dd>
</dl><dl> 
<dt><b>GPU T.Limit Temp</b></dt> 
<dd>Current margin in degrees Celsius from the maximum GPU operating temperature.</dd>
</dl><dl> 
<dt><b>GPU Shutdown Temp</b></dt> 
<dd>The temperature at which a GPU will shutdown.</dd>
</dl><dl> 
<dt><b>GPU Shutdown T.Limit Temp</b></dt> 
<dd>The T.Limit temperature below which a GPU may shutdown. Since shutdown can only triggered by the maximum GPU temperature it is possible for the current T.Limit to be more negative than this threshold.</dd>
</dl><dl> 
<dt><b>GPU Slowdown Temp</b></dt> 
<dd>The temperature at which a GPU HW will begin optimizing clocks due to thermal conditions, in order to cool.</dd>
</dl><dl> 
<dt><b>GPU Slowdown T.Limit Temp</b></dt> 
<dd>The T.Limit temperature at or below which GPU HW may optimize its clocks for thermal conditions. Since this clock adjustment can only triggered by the maximum GPU temperature it is possible for the current T.Limit to be more negative than this threshold.</dd>
</dl><dl> 
<dt><b>GPU Max Operating Temp</b></dt> 
<dd>The temperature at which GPU SW will optimize its clock for thermal conditions.</dd>
</dl><dl> 
<dt><b>GPU Max Operating T.Limit Temp</b></dt> 
<dd>The T.Limit temperature below which GPU SW will optimize its clock for thermal conditions.</dd>
</dl><dl> 
<dt><b>Memory Current Temp</b></dt> 
<dd>Current temperature of GPU memory. Only available on supported devices.</dd>
</dl><dl> 
<dt><b>Memory Max Operating Temp</b></dt> 
<dd>The temperature at which GPU SW will optimize its memory clocks for thermal conditions. Only available on supported devices.</dd>
</dl> <h3>GPU Power Readings</h3>
<p>Power readings help to shed light on the current power usage of the GPU, and the factors that affect that usage. When power management is enabled the GPU limits power draw under load to fit within a predefined power envelope by manipulating the current performance state. See below for limits of availability.</p>
<dl> 
<dt><b>Average Power Draw</b></dt> 
<dd>The average power draw for the entire board for the last second, in watts. Only supported on Ampere (except GA100) or newer devices.</dd>
</dl><dl> 
<dt><b>Instantaneous Power Draw</b></dt> 
<dd>The last measured power draw for the entire board, in watts.</dd>
</dl><dl> 
<dt><b>Requested Power Limit</b></dt> 
<dd>The power limit requested by software, in watts. Set by software such as nvidia-smi. Power Limit can be adjusted using -pl,--power-limit= switches.</dd>
</dl><dl> 
<dt><b>Enforced Power Limit</b></dt> 
<dd>The power management algorithm's power ceiling, in watts. Total board power draw is manipulated by the power management algorithm such that it stays under this value. This limit is the minimum of various limits such as the software limit listed above.</dd>
</dl><dl> 
<dt><b>Default Power Limit</b></dt> 
<dd>The default power management algorithm's power ceiling, in watts. Power Limit will be set back to Default Power Limit after driver unload.</dd>
</dl><dl> 
<dt><b>Min Power Limit</b></dt> 
<dd>The minimum value in watts that power limit can be set to.</dd>
</dl><dl> 
<dt><b>Max Power Limit</b></dt> 
<dd>The maximum value in watts that power limit can be set to.</dd>
</dl> <h3>Module Power Readings</h3>
<p>Power readings help to shed light on the current power usage of the Module, and the factors that affect that usage. A module is GPU + supported NVIDIA CPU + other components which consume power. When power management is enabled, the Module limits power draw under load to fit within a predefined power envelope by manipulating the current performance state. Supported on Hopper and newer datacenter products.</p>
<dl> 
<dt><b>Average Power Draw</b></dt> 
<dd>The average power draw for the entire module for the last second, in watts.</dd>
</dl><dl> 
<dt><b>Instantaneous Power Draw</b></dt> 
<dd>The last measured power draw for the entire module, in watts.</dd>
</dl><dl> 
<dt><b>Requested Power Limit</b></dt> 
<dd>The power limit requested by software, in watts, for the whole module. Set by software such as nvidia-smi. Power Limit can be adjusted using -pl,--power-limit= switches with -s/--scope=1.</dd>
</dl><dl> 
<dt><b>Enforced Power Limit</b></dt> 
<dd>The power management algorithm's power ceiling, in watts. Total module power draw is manipulated by the power management algorithm such that it stays under this value. This limit is the minimum of various limits such as the software limit listed above.</dd>
</dl><dl> 
<dt><b>Default Power Limit</b></dt> 
<dd>The default power management algorithm's power ceiling, in watts. Module Power Limit will be set back to Default Power Limit after driver unload.</dd>
</dl><dl> 
<dt><b>Min Power Limit</b></dt> 
<dd>The minimum value in watts that module power limit can be set to.</dd>
</dl><dl> 
<dt><b>Max Power Limit</b></dt> 
<dd>The maximum value in watts that module power limit can be set to.</dd>
</dl> <h3>GPU Memory Power Readings</h3>
<p>Information about GPU memory power consumption.</p>
<dl> 
<dt><b>Average Power Draw</b></dt> 
<dd>The average power draw for the GPU memory subsystem over the last second, in watts.</dd>
</dl><dl> 
<dt><b>Instantaneous Power Draw</b></dt> 
<dd>The last measured power draw for the GPU memory subsystem, in watts.</dd>
</dl> <h3>Power Smoothing</h3>
<p>Power Smoothing related definitions and currently set values. This feature allows users to tune power parameters to minimize power fluctuations in large datacenter environments.</p>
<dl> 
<dt><b>Enabled</b></dt> 
<dd>Value is &quot;Yes&quot; if the feature is enabled and &quot;No&quot; if the feature is not enabled.</dd>
</dl><dl> 
<dt><b>Delayed Power Smoothing Supported</b></dt> 
<dd>Value is &quot;Yes&quot; if the Delayed Power Smoothing feature is supported and &quot;No&quot; if the feature is not supported.</dd>
</dl><dl> 
<dt><b>Privilege Level</b></dt> 
<dd>The current privilege for the user. Value is 0, 1 or 2. Note that the higher the privilege level, the more information the user will have access to.</dd>
</dl><dl> 
<dt><b>Immediate Ramp Down</b></dt> 
<dd>Values are &quot;Enabled&quot; or &quot;Disabled&quot;. Indicates if ramp down hysteresis value will be honored (when enabled) or ignored (when disabled).</dd>
</dl><dl> 
<dt><b>Current TMP</b></dt> 
<dd>The last read value of the Total Module Power, in watts.</dd>
</dl><dl> 
<dt><b>Current TMP FLoor</b></dt> 
<dd>The last read value of the Total Module Power floor, in watts.</dd>
</dl><dl> 
<dt><b>Max % TMP Floor</b></dt> 
<dd>The highest percentage value for which the Percent TMP Floor can be set.</dd>
</dl><dl> 
<dt><b>Min % TMP Floor</b></dt> 
<dd>The lowest percentage value for which the Percent TMP Floor can be set.</dd>
</dl><dl> 
<dt><b>HW Lifetime % Remaining</b></dt> 
<dd>As this feature is used, the circuitry which drives the feature wears down. This value gives the percentage of the remaining lifetime of this hardware.</dd>
</dl><dl> 
<dt><b>Current Primary Power Floor</b></dt> 
<dd>The current value of the primary power floor, in watts. This value is calculated by doing TMP Ceiling * (% TMP FLoor value).</dd>
</dl><dl> 
<dt><b>Current Secondary Power Floor</b></dt> 
<dd>The current value of the secondary power floor, in watts. This is the power floor that is applied during active workload periods on the GPU when primary floor activation window multiplier is set to a non-zero value.</dd>
</dl><dl> 
<dt><b>Min Primary Floor Activation Offset</b></dt> 
<dd>This is the minimum primary floor activation offset accepted by the driver specified in watts. This is a static field.</dd>
</dl><dl> 
<dt><b>Min Primary Floor Activation Point</b></dt> 
<dd>This is the minimum absolute raw value specified in watts that the driver will use for switching between primary and secondary floor. This point is calculated as 'secondary power floor + primary floor activation offset', and then computed value is floored to 'min primary floor activation point' by the driver at run time. This value is used to avoid setting of switch point too low accidentally.</dd>
</dl><dl> 
<dt><b>Window Multiplier</b></dt> 
<dd>This is the multiplier unit specified in ms for other multipliers in the profile (primary floor activation window multiplier and primary floor target window multiplier). This is a static field.</dd>
</dl><dl> 
<dt><b>Number of Preset Profiles</b></dt> 
<dd>This value is the total number of Preset Profiles supported.</dd>
</dl> <h3>Current Profile</h3>
<p>Values for the currently acvive power smoothing preset profile.</p>
<dl> 
<dt>**% TMP Floor**</dt> 
<dd>The percentage of the TMP Ceiling, which is used to set the TMP floor, for the currently active preset profile. For example, if max TMP is 1000 W, and the % TMP floor is 50%, then the min TMP value will be 500 W. This value is in the range [Min % TMP Floor, Max % TMP Floor].</dd>
</dl><dl> 
<dt><b>Ramp Up Rate</b></dt> 
<dd>The ramp up rate, measured in mW/s, for the currently active preset profile.</dd>
</dl><dl> 
<dt><b>Ramp Down Rate</b></dt> 
<dd>The ramp down rate, measured in mW/s, for the currently active preset profile.</dd>
</dl><dl> 
<dt><b>Ramp Down Hysteresis</b></dt> 
<dd>The ramp down hysteresis value, in ms, for the currently active preset profile.</dd>
</dl><dl> 
<dt><b>Secondary Power Floor</b></dt> 
<dd>The secondary power floor, measured in watts, for the currently active preset profile. This is the power floor that will be applied during active workload periods on the GPU when primary floor activation window multiplier is set to a non-zero value.</dd>
</dl><dl> 
<dt><b>Primary Floor Activation Window Multiplier</b></dt> 
<dd>The time multiplier for the activation moving average window size for the currently active preset profile. This is the 'X' ms time multiplier for the activation moving average window size. The activation moving average is compared against the (secondary floor + primary floor activation offset value) to determine if the controller should switch from the secondary floor to the primary floor. Setting this to 0 will disable switching to the secondary floor.</dd>
</dl><dl> 
<dt><b>Primary Floor Target Window Multiplier</b></dt> 
<dd>The time multiplier for the target moving average window size for the currently active preset profile. This is the 'X' ms time multiplier for the target moving average window size. When set to non-zero value, the target moving average power determines the primary floor. When set to 0, driver will use the Floor percentage instead to derive the primary floor.</dd>
</dl><dl> 
<dt><b>Primary Floor Activation Offset</b></dt> 
<dd>The primary Floor Activation Offset, measured in watts, for the currently active preset profile. If the target moving average falls below the secondary floor plus this offset, the primary floor will be activated.</dd>
</dl><dl> 
<dt><b>Active Preset Profile Number</b></dt> 
<dd>The number of the active preset profile.</dd>
</dl> <h3>Admin Overrides</h3>
<p>Admin overrides allow users with sufficient permissions to preempt the values of the currently active preset profile. If an admin override is set for one of the fields, then this value will be used instead of any other configured value.</p>
<dl> 
<dt>**% TMP Floor**</dt> 
<dd>The admin override value for % TMP Floor. This value is in the range [Min % TMP Floor, Max % TMP Floor].</dd>
</dl><dl> 
<dt><b>Ramp Up Rate</b></dt> 
<dd>The admin override value for ramp up rate, measured in mW/s.</dd>
</dl><dl> 
<dt><b>Ramp Down Rate</b></dt> 
<dd>The admin override value for ramp down rate, measured in mW/s.</dd>
</dl><dl> 
<dt><b>Ramp Down Hysteresis</b></dt> 
<dd>The admin override value for ramp down hysteresis value, in ms.</dd>
</dl><dl> 
<dt><b>Secondary Power Floor</b></dt> 
<dd>The admin override value for secondary power floor, measured in watts. This is the power floor that will be applied during active workload periods on the GPU when primary floor activation window multiplier is set to a non-zero value.</dd>
</dl><dl> 
<dt><b>Primary Floor Activation Window Multiplier</b></dt> 
<dd>The admin override value for primary time multiplier for the activation moving average window size. This is the 'X' ms time multiplier for the activation moving average window size. The activation moving average is compared against the (secondary floor + primary floor activation offset value) to determine if the controller should switch from the secondary floor to the primary floor. Setting this to 0 will disable switching to the secondary floor.</dd>
</dl><dl> 
<dt><b>Primary Floor Target Window Multiplier</b></dt> 
<dd>The admin override value for primary time multiplier for the target moving average window size. This is the 'X' ms time multiplier for the target moving average window size. When set to non-zero value, the target moving average power determines the primary floor. When set to 0, driver will use the Floor percentage instead to derive the primary floor.</dd>
</dl><dl> 
<dt><b>Primary Floor Activation Offset</b></dt> 
<dd>The admin override value for primary Floor Activation Offset, measured in watts. If the target moving average falls below the secondary floor plus this offset, the primary floor will be activated.</dd>
</dl> <h3>Workload Power Profiles</h3>
<p>Pre-tuned GPU profiles help to provide immediate, optimized configurations for Datacenter use cases. This sections includes information about the currently requested on enfornced power profiles.</p>
<dl> 
<dt><b>Requested Profiles</b></dt> 
<dd>The list of user requested profiles.</dd>
</dl><dl> 
<dt><b>Enforced Profiles</b></dt> 
<dd>Since many of the profiles have conflicting goals, some configurations of requested profiles are incompatible. This is the list of the requested profiles which are currently enforced.</dd>
</dl> <h3>Clocks</h3>
<p>Current frequency at which parts of the GPU are running. All readings are in MHz. Note that it is possible for clocks to report a lower freqency than the lowest frequency that can be set by SW due to HW optimizations in certain scenarios.</p>
<dl> 
<dt><b>Graphics</b></dt> 
<dd>Current frequency of graphics (shader) clock.</dd>
</dl><dl> 
<dt><b>SM</b></dt> 
<dd>Current frequency of SM (Streaming Multiprocessor) clock.</dd>
</dl><dl> 
<dt><b>Memory</b></dt> 
<dd>Current frequency of memory clock.</dd>
</dl><dl> 
<dt><b>Video</b></dt> 
<dd>Current frequency of video (encoder + decoder) clocks.</dd>
</dl> <h3>Applications Clocks</h3>
<p>Applications Clocks will be removed in a future CUDA release. Please use -lmc/-lgc for locking memory/graphics clocks and -rmc/-rgc to reset memory/graphcis clocks. User specified frequency at which applications will be running at. Can be changed with [-ac \| --applications-clocks] switches.</p>
<dl> 
<dt><b>Graphics</b></dt> 
<dd>User specified frequency of graphics (shader) clock.</dd>
</dl><dl> 
<dt><b>Memory</b></dt> 
<dd>User specified frequency of memory clock.</dd>
</dl> <h3>Default Applications Clocks</h3>
<p>Default frequency at which applications will be running at. Application clocks can be changed with [-ac \| --applications-clocks] switches. Application clocks can be set to default using [-rac \| --reset-applications-clocks] switches.</p>
<dl> 
<dt><b>Graphics</b></dt> 
<dd>Default frequency of applications graphics (shader) clock.</dd>
</dl><dl> 
<dt><b>Memory</b></dt> 
<dd>Default frequency of applications memory clock.</dd>
</dl> <h3>Deferred Clocks</h3>
<dl> 
<dt>Deferred clocks are clocks that will be applied after the next driver load. <b>Memory</b></dt> 
<dd>The Memory Clock value in MHz that takes effect the next time the GPU is initialized. This can be guaranteed by unloading and reloading the kernel module.</dd>
</dl> <h3>Max Clocks</h3>
<p>Maximum frequency at which parts of the GPU are design to run. All readings are in MHz. Current P0 clocks (reported in Clocks section) can differ from max clocks by few MHz.</p>
<dl> 
<dt><b>Graphics</b></dt> 
<dd>Maximum frequency of graphics (shader) clock.</dd>
</dl><dl> 
<dt><b>SM</b></dt> 
<dd>Maximum frequency of SM (Streaming Multiprocessor) clock.</dd>
</dl><dl> 
<dt><b>Memory</b></dt> 
<dd>Maximum frequency of memory clock.</dd>
</dl><dl> 
<dt><b>Video</b></dt> 
<dd>Maximum frequency of video (encoder + decoder) clock.</dd>
</dl> <h3>Max Customer Boost Clocks</h3>
<p>Maximum customer boost frequency at which parts of the GPU are designed to run. All readings are in MHz.</p>
<dl> 
<dt><b>Graphics</b></dt> 
<dd>Maximum customer boost frequency of graphics (shader) clock.</dd>
</dl> <h3>Clock Policy</h3>
<p>User-specified settings for automated clocking changes such as auto boost.</p>
<dl> 
<dt><b>Auto Boost</b></dt> 
<dd>Indicates whether auto boost mode is currently enabled for this GPU (On) or disabled for this GPU (Off). Shows (N/A) if boost is not supported. Auto boost allows dynamic GPU clocking based on power, thermal and utilization. When auto boost is disabled the GPU will attempt to maintain clocks at precisely the Current Application Clocks settings (whenever a CUDA context is active). With auto boost enabled the GPU will still attempt to maintain this floor, but will opportunistically boost to higher clocks when power, thermal and utilization headroom allow. This setting persists for the life of the CUDA context for which it was requested. Apps can request a particular mode either via an NVML call (see NVML SDK) or by setting the CUDA environment variable CUDA_AUTO_BOOST. This feature is deprecated and will be removed in a future CUDA release.</dd>
</dl><dl> 
<dt><b>Auto Boost Default</b></dt> 
<dd>Indicates the default setting for auto boost mode, either enabled (On) or disabled (Off). Shows (N/A) if boost is not supported. Apps will run in the default mode if they have not explicitly requested a particular mode. Note: Auto Boost settings can only be modified if &quot;Persistence Mode&quot; is enabled, which is NOT by default. This feature is deprecated and will be removed in a future CUDA release.</dd>
</dl> <h3>Fabric</h3>
<p>GPU Fabric information</p>
<p><b>State</b></p>
<p>Indicates the state of the GPU's handshake with the nvidia-fabricmanager (a.k.a. GPU fabric probe) <br/> Possible values: Completed, In Progress, Not Started, Not supported</p>
<p><b>Status</b></p>
<p>Status of the GPU fabric probe response from the nvidia-fabricmanager. <br/> Possible values: NVML_SUCCESS or one of the failure codes.</p>
<p><b>Clique ID</b></p>
<p>A clique is a set of GPUs that can communicate to each other over NVLink. <br/> The GPUs belonging to the same clique share the same clique ID. <br/> Clique ID will only be valid for NVLink multi-node systems.</p>
<p><b>Cluster UUID</b></p>
<p>UUID of an NVLink multi-node cluster to which this GPU belongs. <br/> Cluster UUID will be zero for NVLink single-node systems.</p>
<p><b>Health</b></p>
<p>Summary - Summary of Fabric Health &lt;Healthy, Unhealthy, Limited Capacity&gt; <br/> Bandwidth - is the GPU NVLink bandwidth degraded or not &lt;True/False&gt; <br/> Route Recovery in progress - is NVLink route recovery in progress &lt;True/False&gt; <br/> Route Unhealthy - is NVLink route recovery failed or aborted &lt;True/False&gt; <br/> Access Timeout Recovery - is NVLink access timeout recovery in progress &lt;True/False&gt; <br/> Incorrect Configuration - Incorrect Configuration status &lt;Incorrect SystemGuid, Incorrect Chassis Serial Number, No Partition, Insufficient Nvlink Resources, Incompatible GPU Firmware, Invalid Location, GPU State Invalid, None&gt; <br/> Partition Assigned - is the GPU NVLink partition correctly assigned &lt;True/False&gt;</p> <h3>Processes</h3>
<p>List of processes having Compute or Graphics Context on the device. Compute processes are reported on all the fully supported products. Reporting for Graphics processes is limited to the supported products starting with Kepler architecture.</p>
<dl> 
<dt>Each Entry is of format &quot;&lt;GPU Index&gt; &lt;GI Index&gt; &lt;CI Index&gt; &lt;PID&gt; &lt;Type&gt; &lt;Process Name&gt; &lt;GPU Memory Usage&gt;&quot;</dt> 

</dl><dl> 
<dt><b>GPU Index</b></dt> 
<dd>Represents NVML Index of the device.</dd>
</dl><dl> 
<dt><b>GPU Instance Index</b></dt> 
<dd>Represents GPU Instance Index of the MIG device (if enabled).</dd>
</dl><dl> 
<dt><b>Compute Instance Index</b></dt> 
<dd>Represents Compute Instance Index of the MIG device (if enabled).</dd>
</dl><dl> 
<dt><b>PID</b></dt> 
<dd>Represents Process ID corresponding to the active Compute or Graphics context.</dd>
</dl><dl> 
<dt><b>Type</b></dt> 
<dd>Displayed as &quot;C&quot; for Compute Process, &quot;G&quot; for Graphics Process, &quot;M&quot; for MPS (&quot;Multi-Process Service&quot;) Compute Process, and &quot;C+G&quot; or &quot;M+C&quot; for the process having both Compute and Graphics or MPS Compute and Compute contexts.</dd>
</dl><dl> 
<dt><b>Process Name</b></dt> 
<dd>Represents process name for the Compute, MPS Compute, or Graphics process.</dd>
</dl><dl> 
<dt><b>GPU Memory Usage</b></dt> 
<dd>Amount of memory used by the GPU context, which represents FB memory usage for discrete GPUs or system memory usage for integrated GPUs. Not available on Windows when running in WDDM mode because Windows KMD manages all the memory not NVIDIA driver.</dd>
</dl> <h3>Device Monitoring</h3>
<p>The &quot;nvidia-smi dmon&quot; command-line is used to monitor one or more GPUs (up to 16 devices) plugged into the system. This tool allows the user to see one line of monitoring data per monitoring cycle. The output is in concise format and easy to interpret in interactive mode. The output data per line is limited by the terminal size. It is supported on Tesla, GRID, Quadro and limited GeForce products for Kepler or newer GPUs under bare metal 64 bits Linux. By default, the monitoring data includes Power Usage, Temperature, SM clocks, Memory clocks and Utilization values for SM, Memory, Encoder, Decoder, JPEG and OFA. It can also be configured to report other metrics such as frame buffer memory usage, bar1 memory usage, power/thermal violations and aggregate single/double bit ecc errors. If any of the metric is not supported on the device or any other error in fetching the metric is reported as &quot;-&quot; in the output data. The user can also configure monitoring frequency and the number of monitoring iterations for each run. There is also an option to include date and time at each line. All the supported options are exclusive and can be used together in any order. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Default with no arguments</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon</i></dt> 

</dl><dl> 
<dt>Monitors default metrics for up to 16 supported devices under natural enumeration (starting with GPU index 0) at a frequency of 1 sec. Runs until terminated with ^C.</dt> 

</dl><dl> 
<dt><b>2) Select one or more devices</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -i &lt;device1,device2, .. , deviceN&gt;</i></dt> 

</dl><dl> 
<dt>Reports default metrics for the devices selected by comma separated device list. The tool picks up to 16 supported devices from the list under natural enumeration (starting with GPU index 0).</dt> 

</dl><dl> 
<dt><b>3) Select metrics to be displayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -s &lt;metric_group&gt;</i></dt> 

</dl><dl> 
<dt>&lt;metric_group&gt; can be one or more from the following:</dt> 

</dl><dl> 
<dt>p - Power Usage (in Watts) and GPU/Memory Temperature (in C) if supported</dt> 

</dl><dl> 
<dt>u - Utilization (SM, Memory, Encoder, Decoder, JPEG and OFA Utilization in %)</dt> 

</dl><dl> 
<dt>c - Proc and Mem Clocks (in MHz)</dt> 

</dl><dl> 
<dt>v - Power Violations (in %) and Thermal Violations (as a boolean flag)</dt> 

</dl><dl> 
<dt>m - Frame Buffer, Bar1 and Confidential Compute protected memory usage (in MB)</dt> 

</dl><dl> 
<dt>e - ECC (Number of aggregated single bit, double bit ecc errors) and PCIe Replay errors</dt> 

</dl><dl> 
<dt>t - PCIe Rx and Tx Throughput in MB/s (Maxwell and above)</dt> 

</dl><dl> 
<dt><b>4) Configure monitoring iterations</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -c &lt;number of samples&gt;</i></dt> 

</dl><dl> 
<dt>Displays data for specified number of samples and exit.</dt> 

</dl><dl> 
<dt><b>5) Configure monitoring frequency</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -d &lt;time in secs&gt;</i></dt> 

</dl><dl> 
<dt>Collects and displays data at every specified monitoring interval until terminated with ^C.</dt> 

</dl><dl> 
<dt><b>6) Display date</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -o D</i></dt> 

</dl><dl> 
<dt>Prepends monitoring data with date in YYYYMMDD format.</dt> 

</dl><dl> 
<dt><b>7) Display time</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -o T</i></dt> 

</dl><dl> 
<dt>Prepends monitoring data with time in HH:MM:SS format.</dt> 

</dl><dl> 
<dt><b>8) Select GPM metrics to be displayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon --gpm-metrics &lt;gpmMetric1,gpmMetric2,...,gpmMetricN&gt;</i></dt> 

</dl><dl> 
<dt>&lt;gpmMetricX&gt; Refer to the documentation for nvmlGpmMetricId_t in the NVML header file</dt> 

</dl><dl> 
<dt><b>9) Select which level of GPM metrics to be displayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon --gpm-options &lt;gpmMode&gt;</i></dt> 

</dl><dl> 
<dt>&lt;gpmMode&gt; can be one of the following:</dt> 

</dl><dl> 
<dt>d - Display Device Level GPM metrics</dt> 

</dl><dl> 
<dt>m - Display MIG Level GPM metrics</dt> 

</dl><dl> 
<dt>dm - Display Device and MIG Level GPM metrics</dt> 

</dl><dl> 
<dt>md - Display Device and MIG Level GPM metrics, same as 'dm'</dt> 

</dl><dl> 
<dt><b>10) Modify output format</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon --format &lt;formatSpecifier&gt;</i></dt> 

</dl><dl> 
<dt>&lt;formatSpecifier&gt; can be any comma separated combination of the following:</dt> 

</dl><dl> 
<dt>csv - Format dmon output as CSV</dt> 

</dl><dl> 
<dt>nounit - Remove unit line from dmon output</dt> 

</dl><dl> 
<dt>noheader - Remove header line from dmon output</dt> 

</dl><dl> 
<dt><b>11) Help Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi dmon -h</i></dt> 

</dl><dl> 
<dt>Displays help information for using the command line.</dt> 

</dl> <h3>Daemon (EXPERIMENTAL)</h3>
<p>The &quot;nvidia-smi daemon&quot; starts a background process to monitor one or more GPUs plugged in to the system. It monitors the requested GPUs every monitoring cycle and logs the file in compressed format at the user provided path or the default location at /var/log/nvstats/. The log file is created with system's date appended to it and of the format nvstats-YYYYMMDD. The flush operation to the log file is done every alternate monitoring cycle. Daemon also logs it's own PID at /var/run/nvsmi.pid. By default, the monitoring data to persist includes Power Usage, Temperature, SM clocks, Memory clocks and Utilization values for SM, Memory, Encoder, Decoder, JPEG and OFA. The daemon tools can also be configured to record other metrics such as frame buffer memory usage, bar1 memory usage, power/thermal violations and aggregate single/double bit ecc errors.The default monitoring cycle is set to 10 secs and can be configured via command-line. It is supported on Tesla, GRID, Quadro and GeForce products for Kepler or newer GPUs under bare metal 64 bits Linux. The daemon requires root privileges to run, and only supports running a single instance on the system. All of the supported options are exclusive and can be used together in any order. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported. <b>Usage:</b></p>
<dl> 
<dt><b>1) Default with no arguments</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon</i></dt> 

</dl><dl> 
<dt>Runs in the background to monitor default metrics for up to 16 supported devices under natural enumeration (starting with GPU index 0) at a frequency of 10 sec. The date stamped log file is created at /var/log/nvstats/.</dt> 

</dl><dl> 
<dt><b>2) Select one or more devices</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -i &lt;device1,device2, .. , deviceN&gt;</i></dt> 

</dl><dl> 
<dt>Runs in the background to monitor default metrics for the devices selected by comma separated device list. The tool picks up to 16 supported devices from the list under natural enumeration (starting with GPU index 0).</dt> 

</dl><dl> 
<dt><b>3) Select metrics to be monitored</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -s &lt;metric_group&gt;</i></dt> 

</dl><dl> 
<dt>&lt;metric_group&gt; can be one or more from the following:</dt> 

</dl><dl> 
<dt>p - Power Usage (in Watts) and GPU/Memory Temperature (in C) if supported</dt> 

</dl><dl> 
<dt>u - Utilization (SM, Memory, Encoder, Decoder, JPEG and OFA Utilization in %)</dt> 

</dl><dl> 
<dt>c - Proc and Mem Clocks (in MHz)</dt> 

</dl><dl> 
<dt>v - Power Violations (in %) and Thermal Violations (as a boolean flag)</dt> 

</dl><dl> 
<dt>m - Frame Buffer, Bar1 and Confidential Compute protected memory usage (in MB)</dt> 

</dl><dl> 
<dt>e - ECC (Number of aggregated single bit, double bit ecc errors) and PCIe Replay errors</dt> 

</dl><dl> 
<dt>t - PCIe Rx and Tx Throughput in MB/s (Maxwell and above)</dt> 

</dl><dl> 
<dt><b>4) Configure monitoring frequency</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -d &lt;time in secs&gt;</i></dt> 

</dl><dl> 
<dt>Collects data at every specified monitoring interval until terminated.</dt> 

</dl><dl> 
<dt><b>5) Configure log directory</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -p &lt;path of directory&gt;</i></dt> 

</dl><dl> 
<dt>The log files are created at the specified directory.</dt> 

</dl><dl> 
<dt><b>6) Configure log file name</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -j &lt;string to append log file name&gt;</i></dt> 

</dl><dl> 
<dt>The command-line is used to append the log file name with the user provided string.</dt> 

</dl><dl> 
<dt><b>7) Terminate the daemon</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -t</i></dt> 

</dl><dl> 
<dt>This command-line uses the stored PID (at /var/run/nvsmi.pid) to terminate the daemon. It makes the best effort to stop the daemon and offers no guarantees for it's termination. In case the daemon is not terminated, then the user can manually terminate by sending kill signal to the daemon. Performing a GPU reset operation (via nvidia-smi) requires all GPU processes to be exited, including the daemon. Users who have the daemon open will see an error to the effect that the GPU is busy.</dt> 

</dl><dl> 
<dt><b>8) Help Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi daemon -h</i></dt> 

</dl><dl> 
<dt>Displays help information for using the command line.</dt> 

</dl> <h3>Replay Mode (EXPERIMENTAL)</h3>
<p>The &quot;nvidia-smi replay&quot; command-line is used to extract/replay all or parts of log file generated by the daemon. By default, the tool tries to pull the metrics such as Power Usage, Temperature, SM clocks, Memory clocks and Utilization values for SM, Memory, Encoder, Decoder, JPEG and OFA. The replay tool can also fetch other metrics such as frame buffer memory usage, bar1 memory usage, power/thermal violations and aggregate single/double bit ecc errors. There is an option to select a set of metrics to replay, If any of the requested metric is not maintained or logged as not-supported then it's shown as &quot;-&quot; in the output. The format of data produced by this mode is such that the user is running the device monitoring utility interactively. The command line requires mandatory option &quot;-f&quot; to specify complete path of the log filename, all the other supported options are exclusive and can be used together in any order. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported. <b>Usage:</b></p>
<dl> 
<dt><b>1) Specify log file to be replayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -f &lt;log file name&gt;</i></dt> 

</dl><dl> 
<dt>Fetches monitoring data from the compressed log file and allows the user to see one line of monitoring data (default metrics with time-stamp) for each monitoring iteration stored in the log file. A new line of monitoring data is replayed every other second irrespective of the actual monitoring frequency maintained at the time of collection. It is displayed till the end of file or until terminated by ^C.</dt> 

</dl><dl> 
<dt><b>2) Filter metrics to be replayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -f &lt;path to log file&gt; -s &lt;metric_group&gt;</i></dt> 

</dl><dl> 
<dt>&lt;metric_group&gt; can be one or more from the following:</dt> 

</dl><dl> 
<dt>p - Power Usage (in Watts) and GPU/Memory Temperature (in C) if supported</dt> 

</dl><dl> 
<dt>u - Utilization (SM, Memory, Encoder, Decoder, JPEG and OFA Utilization in %)</dt> 

</dl><dl> 
<dt>c - Proc and Mem Clocks (in MHz)</dt> 

</dl><dl> 
<dt>v - Power Violations (in %) and Thermal Violations (as a boolean flag)</dt> 

</dl><dl> 
<dt>m - Frame Buffer, Bar1 and Confidential Compute protected memory usage (in MB)</dt> 

</dl><dl> 
<dt>e - ECC (Number of aggregated single bit, double bit ecc errors) and PCIe Replay errors</dt> 

</dl><dl> 
<dt>t - PCIe Rx and Tx Throughput in MB/s (Maxwell and above)</dt> 

</dl><dl> 
<dt><b>3) Limit replay to one or more devices</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -f &lt;log file&gt; -i &lt;device1,device2, .. , deviceN&gt;</i></dt> 

</dl><dl> 
<dt>Limits reporting of the metrics to the set of devices selected by comma separated device list. The tool skips any of the devices not maintained in the log file.</dt> 

</dl><dl> 
<dt><b>4) Restrict the time frame between which data is reported</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -f &lt;log file&gt; -b &lt;start time in HH:MM:SS format&gt; -e &lt;end time in HH:MM:SS format&gt;</i></dt> 

</dl><dl> 
<dt>This option allows the data to be limited between the specified time range. Specifying time as 0 with -b or -e option implies start or end file respectively.</dt> 

</dl><dl> 
<dt><b>5) Redirect replay information to a log file</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -f &lt;log file&gt; -r &lt;output file name&gt;</i></dt> 

</dl><dl> 
<dt>This option takes log file as an input and extracts the information related to default metrics in the specified output file.</dt> 

</dl><dl> 
<dt><b>6) Help Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi replay -h</i></dt> 

</dl><dl> 
<dt>Displays help information for using the command line.</dt> 

</dl> <h3>Process Monitoring</h3>
<p>The &quot;nvidia-smi pmon&quot; command-line is used to monitor compute and graphics processes running on one or more GPUs (up to 16 devices) plugged into the system. This tool allows the user to see the statistics for all the running processes on each device at every monitoring cycle. The output is in concise format and easy to interpret in interactive mode. The output data per line is limited by the terminal size. It is supported on Tesla, GRID, Quadro and limited GeForce products for Kepler or newer GPUs under bare metal 64 bits Linux. By default, the monitoring data for each process includes the pid, command name and average utilization values for SM, Memory, Encoder and Decoder since the last monitoring cycle. It can also be configured to report frame buffer memory usage for each process. If there is no process running for the device, then all the metrics are reported as &quot;-&quot; for the device. If any of the metric is not supported on the device or any other error in fetching the metric is also reported as &quot;-&quot; in the output data. The user can also configure monitoring frequency and the number of monitoring iterations for each run. There is also an option to include date and time at each line. All the supported options are exclusive and can be used together in any order. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Default with no arguments</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon</i></dt> 

</dl><dl> 
<dt>Monitors all the processes running on each device for up to 16 supported devices under natural enumeration (starting with GPU index 0) at a frequency of 1 sec. Runs until terminated with ^C.</dt> 

</dl><dl> 
<dt><b>2) Select one or more devices</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -i &lt;device1,device2, .. , deviceN&gt;</i></dt> 

</dl><dl> 
<dt>Reports statistics for all the processes running on the devices selected by comma separated device list. The tool picks up to 16 supported devices from the list under natural enumeration (starting with GPU index 0).</dt> 

</dl><dl> 
<dt><b>3) Select metrics to be displayed</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -s &lt;metric_group&gt;</i></dt> 

</dl><dl> 
<dt>&lt;metric_group&gt; can be one or more from the following:</dt> 

</dl><dl> 
<dt>u - Utilization (SM, Memory, Encoder, Decoder, JPEG, and OFA Utilization for the process in %). Reports average utilization since last monitoring cycle.</dt> 

</dl><dl> 
<dt>m - Frame Buffer and Confidential Compute protected memory usage (in MB). Reports instantaneous value for memory usage.</dt> 

</dl><dl> 
<dt><b>4) Configure monitoring iterations</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -c &lt;number of samples&gt;</i></dt> 

</dl><dl> 
<dt>Displays data for specified number of samples and exit.</dt> 

</dl><dl> 
<dt><b>5) Configure monitoring frequency</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -d &lt;time in secs&gt;</i></dt> 

</dl><dl> 
<dt>Collects and displays data at every specified monitoring interval until terminated with ^C. The monitoring frequency must be between 1 to 10 secs.</dt> 

</dl><dl> 
<dt><b>6) Display date</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -o D</i></dt> 

</dl><dl> 
<dt>Prepends monitoring data with date in YYYYMMDD format.</dt> 

</dl><dl> 
<dt><b>7) Display time</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -o T</i></dt> 

</dl><dl> 
<dt>Prepends monitoring data with time in HH:MM:SS format.</dt> 

</dl><dl> 
<dt><b>8) Help Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pmon -h</i></dt> 

</dl><dl> 
<dt>Displays help information for using the command line.</dt> 

</dl> <h3>Topology</h3>
<p>List topology information about the system's GPUs, how they connect to each other, their CPU and memory affinities as well as qualified NICs capable of RDMA.</p>
<p>Note: On some systems, a NIC is used as a PCI bridge for the NVLINK switches and is not useful from a networking or RDMA point of view. The nvidia-smi topo command will filter the NIC's ports/PCIe sub-functions out of the topology matrix by examining the NIC's sysfs entries. On some kernel versions, nvidia-smi requires root privileges to read these sysfs entries.</p>
<dl> 
<dt><b>Usage:</b></dt> 

</dl><dl> 
<dt><b>Topology connections and affinities matrix between the GPUs and NICs in the system</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -m</i></dt> 

</dl><dl> 
<dt>Displays a matrix of connections between all GPUs and NICs in the system along with CPU/memory affinities for the GPUs with the following legend:</dt> 

</dl><p>Legend: <br/> X = Self <br/> SYS = Connection traversing PCIe as well as the SMP interconnect between NUMA nodes (e.g., QPI/UPI) <br/> NODE = Connection traversing PCIe as well as the interconnect between PCIe Host Bridges within a NUMA node <br/> PHB = Connection traversing PCIe as well as a PCIe Host Bridge (typically the CPU) <br/> PXB = Connection traversing multiple PCIe switches (without traversing the PCIe Host Bridge) <br/> PIX = Connection traversing a single PCIe switch NV# = Connection traversing a bonded set of # NVLinks <br/>
</p>
<dl> 
<dt>Note: This command may also display bonded NICs which may not be RDMA capable.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -mp</i></dt> 

</dl><dl> 
<dt>Displays a matrix of PCI-only connections between all GPUs and NICs in the system along with CPU/memory affinities for the GPUs with the same legend as the 'nvidia-smi topo -m' command. This command excludes NVLINK connections and shows PCI connections between GPUs.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -c &lt;CPU number&gt;</i></dt> 

</dl><dl> 
<dt>Shows all the GPUs with an affinity to the specified CPU number.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -n &lt;traversal_path&gt; -i &lt;deviceID&gt;</i></dt> 

</dl><p>Shows all the GPUs connected with the given GPU using the specified traversal path. The traversal path values are: <br/> 0 = A single PCIe switch on a dual GPU board <br/> 1 = A single PCIe switch <br/> 2 = Multiple PCIe switches <br/> 3 = A PCIe host bridge <br/> 4 = An on-CPU interconnect link between PCIe host bridges <br/> 5 = An SMP interconnect link between NUMA nodes <br/>
</p>

<dl> 
<dt><i>nvidia-smi topo -p -i &lt;deviceID1&gt;,&lt;deviceID2&gt;</i></dt> 

</dl><dl> 
<dt>Shows the most direct PCIe path traversal for a given pair of GPUs.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -p2p &lt;capability&gt;</i></dt> 

</dl><p>Shows the P2P status between all GPUs, given a capability. Capability values are: <br/> r - p2p read capability <br/> w - p2p write capability <br/> n - p2p nvlink capability <br/> a - p2p atomics capability <br/> p - p2p pcie capability <br/>
</p>

<dl> 
<dt><i>nvidia-smi topo -C -i &lt;deviceID&gt;</i></dt> 

</dl><dl> 
<dt>Shows the NUMA ID of the nearest CPU for a GPU represented by the device ID.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -M -i &lt;deviceID&gt;</i></dt> 

</dl><dl> 
<dt>Shows the NUMA ID of the nearest memory for a GPU represented by the device ID.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -gnid -i &lt;deviceID&gt;</i></dt> 

</dl><dl> 
<dt>Shows the NUMA ID of the GPU represented by the device ID, if applicable. Displays N/A otherwise.</dt> 

</dl><dl> 
<dt><i>nvidia-smi topo -nvme</i></dt> 

</dl><p>Displays a matrix of PCI connections between all GPUs and NVME devices in the system with the following legend:</p>
<p>Legend: <br/> X = Self <br/> SYS = Connection traversing PCIe as well as the SMP interconnect between NUMA nodes (e.g., QPI/UPI) <br/> NODE = Connection traversing PCIe as well as the interconnect between PCIe Host Bridges within a NUMA node <br/> PHB = Connection traversing PCIe as well as a PCIe Host Bridge (typically the CPU) <br/> PXB = Connection traversing multiple PCIe bridges (without traversing the PCIe Host Bridge) <br/> PIX = Connection traversing at most a single PCIe bridge <br/>
</p>

 <h3>Nvlink</h3>
<p>The &quot;nvidia-smi nvlink&quot; command-line is used to manage the GPU's Nvlinks. It provides options to set and query Nvlink information.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) Select a specific NvLink</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -l &lt;GPU Nvlink Id&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --list &lt;GPU Nvlink Id&gt;</i></dt> 

</dl><dl> 
<dt>Selects a specific Nvlink of the GPU for the given command, if valid. If not used, the given command-line option allies to all of the GPU's Nvlinks.</dt> 

</dl><dl> 
<dt><b>4) Query Nvlink Status</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -s</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --status</i></dt> 

</dl><dl> 
<dt>Get the status of the GPU's Nvlinks.</dt> 

</dl><dl> 
<dt>If Active, the Bandwidth of the links will be displayed.</dt> 

</dl><dl> 
<dt>If the link is present but Not Active, it will show the link as Inactive.</dt> 

</dl><dl> 
<dt>If the link is in Sleep state, it will show as Sleep.</dt> 

</dl><dl> 
<dt><b>5) Query Nvlink capabilities</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -c</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --capabilities</i></dt> 

</dl><dl> 
<dt>Get the GPU's Nvlink capabilities.</dt> 

</dl><dl> 
<dt><b>6) Query the Nvlink's remote node PCI bus</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -p</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -pcibusid</i></dt> 

</dl><dl> 
<dt>Get the Nvlink's remote node PCI bus ID.</dt> 

</dl><dl> 
<dt><b>7) Query the Nvlink's remote link info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -R</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -remotelinkinfo</i></dt> 

</dl><dl> 
<dt>Get the remote device PCI bus ID and NvLink ID for a link.</dt> 

</dl><dl> 
<dt><b>8) Set Nvlink Counter Control is DEPRECATED</b></dt> 

</dl><dl> 
<dt><b>9) Get Nvlink Counter Control is DEPRECATED</b></dt> 

</dl><dl> 
<dt><b>10) Get Nvlink Counters is DEPRECATED, -gt/--getthroughput should be used instead</b></dt> 

</dl><dl> 
<dt><b>11) Reset Nvlink counters is DEPRECATED</b></dt> 

</dl><dl> 
<dt><b>12) Query Nvlink Error Counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -e</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --errorcounters</i></dt> 

</dl><dl> 
<dt>Get the Nvlink error counters.</dt> 

</dl><dl> 
<dt>For NVLink 4</dt> 

</dl><dl> 
<dt>Replay Errors - count the number of replay 'events' that occurred</dt> 

</dl><dl> 
<dt>Recovery Errors - count the number of link recovery events</dt> 

</dl><dl> 
<dt>CRC Errors - count the number of CRC errors in received packets</dt> 

</dl><dl> 
<dt>For NVLink 5</dt> 

</dl><dl> 
<dt>Tx packets - Total Tx packets on the link</dt> 

</dl><dl> 
<dt>Tx bytes - Total Tx bytes on the link</dt> 

</dl><dl> 
<dt>Rx packets - Total Rx packets on the link</dt> 

</dl><dl> 
<dt>Rx bytes - Total Rx bytes on the link</dt> 

</dl><dl> 
<dt>Malformed packet Errors - Number of packets Rx on a link where packets are malformed</dt> 

</dl><dl> 
<dt>Buffer overrun Errors - Number of packets that were discarded on Rx due to buffer overrun</dt> 

</dl><dl> 
<dt>Rx Errors - Total number of packets with errors Rx on a link</dt> 

</dl><dl> 
<dt>Rx remote Errors - Total number of packets Rx - stomp/EBP marker</dt> 

</dl><dl> 
<dt>Rx General Errors - Total number of packets Rx with header mismatch</dt> 

</dl><dl> 
<dt>Local link integrity Errors - Total number of times that the count of local errors exceeded a threshold</dt> 

</dl><dl> 
<dt>Tx discards - Total number of tx error packets that were discarded</dt> 

</dl><dl> 
<dt>Link recovery successful events - Number of times link went from Up to recovery, succeeded and link came back up</dt> 

</dl><dl> 
<dt>Link recovery failed events - Number of times link went from Up to recovery, failed and link was declared down</dt> 

</dl><dl> 
<dt>Total link recovery events - Number of times link went from Up to recovery, irrespective of the result</dt> 

</dl><dl> 
<dt>Effective Errors - Sum of the number of errors in each Nvlink packet</dt> 

</dl><dl> 
<dt>Effective BER - BER for symbol errors</dt> 

</dl><dl> 
<dt>Symbol Errors - Number of errors in rx symbols</dt> 

</dl><dl> 
<dt>Symbol BER - BER for symbol errors</dt> 

</dl><dl> 
<dt>FEC Errors - [0-15] - count of symbol errors that are corrected</dt> 

</dl>

<dl> 
<dt>PLR Xmit Blocks - Number of PLR Xmit Blocks</dt> 

</dl><p>PLR Xmit Retry Blocks - Number of PLR Xmit Retry Blocks</p>
<dl> 
<dt><b>13) Query Nvlink CRC error counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -ec</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --crcerrorcounters</i></dt> 

</dl><dl> 
<dt>Get the Nvlink per-lane CRC/ECC error counters.</dt> 

</dl><dl> 
<dt>CRC - NVLink 4 and before - Total Rx CRC errors on an NVLink Lane</dt> 

</dl><dl> 
<dt>ECC - NVLink 4 - Total Rx ECC errors on an NVLink Lane</dt> 

</dl><dl> 
<dt>Deprecated NVLink 5 onwards</dt> 

</dl><dl> 
<dt><b>14) Reset Nvlink Error Counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -re</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --reseterrorcounters</i></dt> 

</dl><dl> 
<dt>Reset all Nvlink error counters to zero.</dt> 

</dl><dl> 
<dt>NvLink 5 NOT SUPPORTED</dt> 

</dl><dl> 
<dt><b>15) Query Nvlink throughput counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -gt &lt;Data Type&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --getthroughput &lt;Data Type&gt;</i></dt> 

</dl><dl> 
<dt>&lt;Data Type&gt; can be one of the following:</dt> 

</dl><dl> 
<dt>d - Tx and Rx data payload in KiB.</dt> 

</dl><dl> 
<dt>r - Tx and Rx raw payload and protocol overhead in KiB.</dt> 

</dl><dl> 
<dt><b>16) Set Nvlink Low Power thresholds</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -sLowPwrThres &lt;Threshold&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --setLowPowerThreshold &lt;Threshold&gt;</i></dt> 

</dl><dl> 
<dt>Set the Nvlink Low Power Threshold, before the links go into Low Power Mode.</dt> 

</dl><dl> 
<dt>Threshold ranges and units can be found using -gLowPwrInfo.</dt> 

</dl><dl> 
<dt><b>17) Get Nvlink Low Power Info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -gLowPwrInfo</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --getLowPowerInfo</i></dt> 

</dl><dl> 
<dt>Query the Nvlink's Low Power Info.</dt> 

</dl><dl> 
<dt><b>18) Set Nvlink Bandwidth mode</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -sBwMode &lt;Bandwidth Mode&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --setBandwidthMode &lt;Bandwidth Mode&gt;</i></dt> 

</dl><dl> 
<dt>Set the Nvlink Bandwidth mode for all GPUs. This is DEPRECATED for Blackwell+.</dt> 

</dl><dl> 
<dt>The options are:</dt> 

</dl><dl> 
<dt>FULL - All links are at max Bandwidth.</dt> 

</dl><dl> 
<dt>OFF - Bandwidth is not used. P2P is via PCIe bus.</dt> 

</dl><dl> 
<dt>MIN - Bandwidth is at minimum speed.</dt> 

</dl><dl> 
<dt>HALF - Bandwidth is at around half of FULL speed.</dt> 

</dl><dl> 
<dt>3QUARTER - Bandwidth is at around 75% of FULL speed.</dt> 

</dl><dl> 
<dt><b>19) Get Nvlink Bandwidth mode</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -gBwMode</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --getBandwidthMode</i></dt> 

</dl><dl> 
<dt>Get the Nvlink Bandwidth mode for all GPUs. THis is DEPRECATED for Blackwell+.</dt> 

</dl><dl> 
<dt><b>20) Query for Nvlink Bridge</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -cBridge</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --checkBridge</i></dt> 

</dl><dl> 
<dt>Query for Nvlink Bridge presence.</dt> 

</dl><dl> 
<dt><b>21) Set the GPU's Nvlink Width</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -sLWidth &lt;Link Width&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --setLinkWidth &lt;Link Width&gt;</i></dt> 

</dl><dl> 
<dt>Set the GPU's Nvlink width, which will be keep those number of links Active, and the rest to sleep.</dt> 

</dl><dl> 
<dt>&lt;Link Width&gt; can be one of the following:</dt> 

</dl><dl> 
<dt>values - List possible Link Widths to be set.</dt> 

</dl><dl> 
<dt>The numerical value from the above option.</dt> 

</dl><dl> 
<dt><b>22) Get the GPU's Nvlink Width</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -gLWidth</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --getLinkWidth</i></dt> 

</dl><dl> 
<dt>Query the GPU's Nvlink Width.</dt> 

</dl><dl> 
<dt><b>23) Get the GPU's Nvlink Device Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink -info</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi nvlink --info</i></dt> 

</dl><dl> 
<dt>Query the GPU's Nvlink device information.</dt> 

</dl> <h3>C2C</h3>
<p>The &quot;nvidia-smi c2c&quot; command-line is used to manage the GPU's C2C Links. It provides options to query C2C Link information.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) Select a specific C2C Link</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -l &lt;GPU C2C Id&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c --list &lt;GPU C2C Id&gt;</i></dt> 

</dl><dl> 
<dt>Selects a specific C2C Link of the GPU for the given command, if valid. If not used, the given command-line option allies to all of the GPU's C2C Links.</dt> 

</dl><dl> 
<dt><b>4) Query C2C Link Status</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -s</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c --status</i></dt> 

</dl><dl> 
<dt>Get the status of the GPU's C2C Links. If active, the Bandwidth of the links will be displayed.</dt> 

</dl><dl> 
<dt><b>5) Query C2C Link Error Counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -e</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -errorCounters</i></dt> 

</dl><dl> 
<dt>Display the C2C Link error counters.</dt> 

</dl><dl> 
<dt><b>6) Query C2C Link Power Info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -gLowPwrInfo</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi c2c -getLowPowerInfo</i></dt> 

</dl><dl> 
<dt>Display the C2C Link Power state.</dt> 

</dl> <h3>vGPU Management</h3>
<p>The &quot;nvidia-smi vgpu&quot; command reports on GRID vGPUs executing on supported GPUs and hypervisors (refer to driver release notes for supported platforms). Summary reporting provides basic information about vGPUs currently executing on the system. Additional options provide detailed reporting of vGPU properties, per-vGPU reporting of SM, Memory, Encoder, Decoder, Jpeg, and OFA utilization, and per-GPU reporting of supported and creatable vGPUs. Periodic reports can be automatically generated by specifying a configurable loop frequency to any command. Note: On MIG-enabled GPUs, querying the utilization of encoder, decoder, jpeg, ofa, gpu, and memory is not currently supported.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Help Information</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -h</i></dt> 

</dl><dl> 
<dt>Displays help information for using the command line.</dt> 

</dl><dl> 
<dt><b>2) Default with no arguments</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu</i></dt> 

</dl><dl> 
<dt>Reports summary of all the vGPUs currently active on each device.</dt> 

</dl><dl> 
<dt><b>3) Display detailed info on currently active vGPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -q</i></dt> 

</dl><dl> 
<dt>Collects and displays information on currently active vGPUs on each device, including driver version, utilization, and other information.</dt> 

</dl><dl> 
<dt><b>4) Select one or more devices</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -i &lt;device1,device2, .. , deviceN&gt;</i></dt> 

</dl><dl> 
<dt>Reports summary for all the vGPUs currently active on the devices selected by comma-separated device list.</dt> 

</dl><dl> 
<dt><b>5) Display supported vGPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -s</i></dt> 

</dl><dl> 
<dt>Displays vGPU types supported on each device. Use the -v / --verbose option to show detailed info on each vGPU type.</dt> 

</dl><dl> 
<dt><b>6) Display creatable vGPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -c</i></dt> 

</dl><dl> 
<dt>Displays vGPU types creatable on each device. This varies dynamically, depending on the vGPUs already active on the device. Use the -v / --verbose option to show detailed info on each vGPU type.</dt> 

</dl><dl> 
<dt><b>7) Report utilization for currently active vGPUs.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -u</i></dt> 

</dl><dl> 
<dt>Reports average utilization (SM, Memory, Encoder, Decoder, Jpeg, and OFA) for each active vGPU since last monitoring cycle. The default cycle time is 1 second, and the command runs until terminated with ^C. If a device has no active vGPUs, its metrics are reported as &quot;-&quot;.</dt> 

</dl><dl> 
<dt><b>8) Configure loop frequency</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu [-s -c -q -u] -l &lt;time in secs&gt;</i></dt> 

</dl><dl> 
<dt>Collects and displays data at a specified loop interval until terminated with ^C. The loop frequency must be between 1 and 10 secs. When no time is specified, the loop frequency defaults to 5 secs.</dt> 

</dl><dl> 
<dt><b>9) Display GPU engine usage</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -p</i></dt> 

</dl><dl> 
<dt>Display GPU engine usage of currently active processes running in the vGPU VMs.</dt> 

</dl><dl> 
<dt><b>10) Display migration capabitlities.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -m</i></dt> 

</dl><dl> 
<dt>Display pGPU's migration/suspend/resume capability.</dt> 

</dl><dl> 
<dt><b>11) Display the vGPU Software scheduler state.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -ss</i></dt> 

</dl><dl> 
<dt>Display the information about vGPU Software scheduler state.</dt> 

</dl><dl> 
<dt><b>12) Display the vGPU Software scheduler capabilities.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -sc</i></dt> 

</dl><dl> 
<dt>Display the list of supported vGPU scheduler policies returned along with the other capabilities values, if the engine is Graphics type. For other engine types, it is BEST EFFORT policy and other capabilities will be zero. If ARR is supported and enabled, scheduling frequency and averaging factor are applicable else timeSlice is applicable.</dt> 

</dl><dl> 
<dt><b>13) Display the vGPU Software scheduler logs.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -sl</i></dt> 

</dl><dl> 
<dt>Display the vGPU Software scheduler runlist logs.</dt> 

</dl><dl> 
<dt><i>nvidia-smi --query-vgpu-scheduler-logs=[input parameters]</i></dt> 

</dl><dl> 
<dt>Display the vGPU Software scheduler runlist logs in CSV format.</dt> 

</dl><dl> 
<dt><b>14) Set the vGPU Software scheduler state.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu --set-vgpu-scheduler-state [options]</i></dt> 

</dl><dl> 
<dt>Set the vGPU Software scheduler policy and states.</dt> 

</dl><dl> 
<dt><b>15) Display Nvidia Encoder session info.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -es</i></dt> 

</dl><dl> 
<dt>Display the information about encoder sessions for currently running vGPUs.</dt> 

</dl><dl> 
<dt><b>16) Display accounting statistics.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu --query-accounted-apps=[input parameters]</i></dt> 

</dl><dl> 
<dt>Display accounting stats for compute/graphics processes.</dt> 

</dl><dl> 
<dt>To find the list of properties which can be queried, run - 'nvidia-smi --help-query-accounted-apps'.</dt> 

</dl><dl> 
<dt><b>17) Display Nvidia Frame Buffer Capture session info.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -fs</i></dt> 

</dl><dl> 
<dt>Display the information about FBC sessions for currently running vGPUs.</dt> 

</dl><dl> 
<dt><i>Note : Horizontal resolution, vertical resolution, average FPS and average latency data for a FBC session may be zero if there are no new frames captured since the session started.</i></dt> 

</dl><dl> 
<dt><b>18) Set vGPU heterogeneous mode.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -shm</i></dt> 

</dl><dl> 
<dt>Set vGPU heterogeneous mode of the device for timesliced vGPUs with different framebuffer sizes.</dt> 

</dl><dl> 
<dt><b>19) Set vGPU MIG timeslice mode.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -smts</i></dt> 

</dl><dl> 
<dt>Set vGPU MIG timeslice mode of the device.</dt> 

</dl><dl> 
<dt><b>20) Display the currently creatable vGPU types on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -c -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -c --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><b>21) Display detailed information of the currently active vGPU instances on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -q -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -q --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><b>22) Display the vGPU scheduler state on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -ss -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -ss --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><b>23) Get the vGPU heterogeneous mode on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -ghm -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -ghm --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance. If not used, the given command-line option applies to all of the GPU instances.</dt> 

</dl><dl> 
<dt><b>24) Set the vGPU heterogeneous mode on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -shm -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -shm --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><b>25) Set the vGPU Software scheduler state on the user provided GPU Instance.</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu set-vgpu-scheduler-state [options] -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu set-vgpu-scheduler-state [options] --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><b>26) Display the vGPU scheduler logs on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -sl -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -sl --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu --query-gpu-instance-vgpu-scheduler-logs=[input parameters] -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Display the vGPU Software scheduler logs in CSV format on the user provided GPU Instance.</dt> 

</dl><dl> 
<dt><b>27) Display detailed information of the currently creatable vGPU types on the user provided GPU Instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -c -v -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi vgpu -c -v --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Provide comma separated values for more than one GPU instance. The target GPU index (MANDATORY) for the given GPU instance.</dt> 

</dl> <h3>MIG Management</h3>
<p>The privileged &quot;nvidia-smi mig&quot; command-line is used to manage MIG-enabled GPUs. It provides options to create, list and destroy GPU instances and compute instances.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) Select one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) Select one or more GPU instances</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -gi &lt;GPU instance IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --gpu-instance-id &lt;GPU instance IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPU instances using the given comma-separated GPU instance IDs. If not used, the given command-line option applies to all of the GPU instances.</dt> 

</dl><dl> 
<dt><b>4) Select one or more compute instances</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -ci &lt;compute instance IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --compute-instance-id &lt;compute instance IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more compute instances using the given comma-separated compute instance IDs. If not used, the given command-line option applies to all of the compute instances.</dt> 

</dl><dl> 
<dt><b>5) List GPU instance profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lgip -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-gpu-instance-profiles --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists GPU instance profiles, their availability and IDs. Profiles describe the supported types of GPU instances, including all of the GPU resources they exclusively control.</dt> 

</dl><dl> 
<dt><b>6) List GPU instance possible placements</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lgipp -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-gpu-instance-possible-placements --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists GPU instance possible placements. Possible placements describe the locations of the supported types of GPU instances within the GPU.</dt> 

</dl><dl> 
<dt><b>7) Create GPU instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -cgi &lt;GPU instance specifiers&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --create-gpu-instance &lt;GPU instance specifiers&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Creates GPU instances for the given GPU instance specifiers. A GPU instance specifier comprises a GPU instance profile name or ID and an optional placement specifier consisting of a colon and a placement start index. The command fails if the GPU resources required to allocate the requested GPU instances are not available, or if the placement index is not valid for the given profile.</dt> 

</dl><dl> 
<dt><b>8) Create a GPU instance along with the default compute instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -cgi &lt;GPU instance profile IDs or names&gt; -i &lt;GPU IDs&gt; -C</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --create-gpu-instance &lt;GPU instance profile IDs or names&gt; --id &lt;GPU IDs&gt; --default-compute-instance</i></dt> 

</dl><dl> 
<dt><b>9) List GPU instances</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lgi -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-gpu-instances --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists GPU instances and their IDs.</dt> 

</dl><dl> 
<dt><b>10) Destroy GPU instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -dgi -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --destroy-gpu-instances --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Destroys GPU instances. The command fails if the requested GPU instance is in use by an application.</dt> 

</dl><dl> 
<dt><b>11) List compute instance profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lcip -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-compute-instance-profiles --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists compute instance profiles, their availability and IDs. Profiles describe the supported types of compute instances, including all of the GPU resources they share or exclusively control.</dt> 

</dl><dl> 
<dt><b>12) List compute instance possible placements</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lcipp -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-compute-instance-possible-placements --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists compute instance possible placements. Possible placements describe the locations of the supported types of compute instances within the GPU instance.</dt> 

</dl><dl> 
<dt><b>13) Create compute instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -cci &lt;compute instance profile IDs or names&gt; -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --create-compute-instance &lt;compute instance profile IDs or names&gt; --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Creates compute instances for the given compute instance spcifiers. A compute instance specifier comprises a compute instance profile name or ID and an optional placement specifier consisting of a colon and a placement start index. The command fails if the GPU resources required to allocate the requested compute instances are not available, or if the placement index is not valid for the given profile.</dt> 

</dl><dl> 
<dt><b>14) List compute instances</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -lci -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --list-compute-instances --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Lists compute instances and their IDs.</dt> 

</dl><dl> 
<dt><b>15) Destroy compute instance</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig -dci -ci &lt;compute instance IDs&gt; -gi &lt;GPU instance IDs&gt; -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi mig --destroy-compute-instance --compute-instance-id &lt;compute instance IDs&gt; --gpu-instance-id &lt;GPU instance IDs&gt; --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Destroys compute instances. The command fails if the requested compute instance is in use by an application.</dt> 

</dl> <h3>Boost Slider</h3>
<p>The privileged &quot;nvidia-smi boost-slider&quot; command-line is used to manage boost slider on GPUs. It provides options to list and control boost sliders.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) List boost sliders</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -l</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --list</i></dt> 

</dl><dl> 
<dt>List all boost sliders for the selected devices.</dt> 

</dl><dl> 
<dt><b>4) Set video boost slider</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --vboost &lt;value&gt;</i></dt> 

</dl><dl> 
<dt>Set the video boost slider for the selected devices.</dt> 

</dl> <h3>Power Hint</h3>
<p>The privileged &quot;nvidia-smi power-hint&quot; command-line is used to query power hint on GPUs.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) List power hint info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -l</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --list-info</i></dt> 

</dl><dl> 
<dt>List all boost sliders for the selected devices.</dt> 

</dl><dl> 
<dt><b>4) Query power hint</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -gc &lt;value&gt; -t &lt;value&gt; -p &lt;profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --graphics-clock &lt;value&gt; --temperature &lt;value&gt; --profile &lt;profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Query power hint with graphics clock, temperature and profile id.</dt> 

</dl><dl> 
<dt><b>5) Query power hint</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider -gc &lt;value&gt; -mc &lt;value&gt; -t &lt;value&gt; -p &lt;profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi boost-slider --graphics-clock &lt;value&gt; --memory-clock &lt;value&gt; --temperature &lt;value&gt; --profile &lt;profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Query power hint with graphics clock, memory clock, temperature and profile id.</dt> 

</dl> <h3>Confidential Compute</h3>
<p>The &quot;nvidia-smi conf-compute&quot; command-line is used to manage confidential compute. It provides options to set and query confidential compute.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) Query confidential compute CPU capability</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -gc</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-cpu-caps</i></dt> 

</dl><dl> 
<dt>Get confidential compute CPU capability.</dt> 

</dl><dl> 
<dt><b>4) Query confidential compute GPUs capability</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -gg</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-gpus-caps</i></dt> 

</dl><dl> 
<dt>Get confidential compute GPUs capability.</dt> 

</dl><dl> 
<dt><b>5) Query confidential compute devtools mode</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -d</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-devtools-mode</i></dt> 

</dl><dl> 
<dt>Get confidential compute DevTools mode.</dt> 

</dl><dl> 
<dt><b>6) Query confidential compute environment</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -e</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-environment</i></dt> 

</dl><dl> 
<dt>Get confidential compute environment.</dt> 

</dl><dl> 
<dt><b>7) Query confidential compute feature status</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -f</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-cc-feature</i></dt> 

</dl><dl> 
<dt>Get confidential compute CC feature status.</dt> 

</dl><dl> 
<dt><b>8) Query confidential compute GPU protected/unprotected memory sizes</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -gm</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-mem-size-info</i></dt> 

</dl><dl> 
<dt>Get confidential compute GPU protected/unprotected memory sizes.</dt> 

</dl><dl> 
<dt><b>9) Set confidential compute GPU unprotected memory size</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -sm &lt;value&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --set-unprotected-mem-size &lt;value&gt;</i></dt> 

</dl><dl> 
<dt>Set confidential compute GPU unprotected memory size in KiB. Requires root.</dt> 

</dl><dl> 
<dt><b>10) Set confidential compute GPUs ready state</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -srs &lt;value&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --set-gpus-ready-state &lt;value&gt;</i></dt> 

</dl><dl> 
<dt>Set confidential compute GPUs ready state. The value must be 1 to set the ready state and 0 to unset it. Requires root.</dt> 

</dl><dl> 
<dt><b>11) Query confidential compute GPUs ready state</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -grs</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-gpus-ready-state</i></dt> 

</dl><dl> 
<dt>Get confidential compute GPUs ready state.</dt> 

</dl><dl> 
<dt><b>12) Set Confidential Compute Key Rotation Max Attacker Advantage</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -skr &lt;value&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --set-key-rotation-max-attacker-advantage</i></dt> 

</dl><dl> 
<dt>Set Confidential Compute Key Rotation Max Attacker Advantage.</dt> 

</dl><dl> 
<dt><b>13) Display Confidential Compute Key Rotation Threshold Info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -gkr</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-key-rotation-threshold-info</i></dt> 

</dl><dl> 
<dt>Display Confidential Compute Key Rotation Threshold Info.</dt> 

</dl><dl> 
<dt><b>14) Display Confidential Compute Multi-GPU Mode</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -mgm</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --get-multigpu-mode</i></dt> 

</dl><dl> 
<dt>Display Confidential Compute Multi-GPU Mode.</dt> 

</dl><dl> 
<dt><b>15) Display Confidential Compute Detailed Info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute -q</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi conf-compute --query-conf-compute</i></dt> 

</dl><dl> 
<dt>Display Confidential Compute Detailed Info.</dt> 

</dl> <h3>GPU Performance Monitoring(GPM) Stream State</h3>
<p>The &quot;nvidia-smi gpm&quot; command-line is used to manage GPU performance monitoring unit. It provides options to query and set the stream state.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) Query GPU performance monitoring stream state</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm -g</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm --get-stream-state</i></dt> 

</dl><dl> 
<dt>Get gpm stream state for the selected devices.</dt> 

</dl><dl> 
<dt><b>4) Set GPU performance monitoring stream state</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm -s &lt;value&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi gpm --set-stream-state &lt;value&gt;</i></dt> 

</dl><dl> 
<dt>Set gpm stream state for the selected devices.</dt> 

</dl> <h3>GPU PCI section</h3>
<p>The &quot;nvidia-smi pci&quot; command-line is used to manage GPU PCI counters. It provides options to query and clear PCI counters.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pci -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) Query PCI error counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pci -i &lt;GPU index&gt; -gErrCnt</i></dt> 

</dl><dl> 
<dt>Query PCI error counters of a GPU</dt> 

</dl><dl> 
<dt><b>3) Clear PCI error counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pci -i &lt;GPU index&gt; -cErrCnt</i></dt> 

</dl><dl> 
<dt>Clear PCI error counters of a GPU</dt> 

</dl><dl> 
<dt><b>4) Query PCI counters</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi pci -i &lt;GPU index&gt; -gCnt</i></dt> 

</dl><dl> 
<dt>Query PCI RX and TX counters of a GPU</dt> 

</dl> <h3>Power Smoothing</h3>
<p>The &quot;nvidia-smi power-smoothing&quot; command-line is used to manage Power Smoothing related data on the GPU. It provides options to set Power Smoothing related data and query the preset profile definitions.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>2) List one Preset Profile ID</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -p &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Selects a Preset Profile ID for which to update a value. This is required when updating a Preset Profile parameter and prohibited in all other cases.</dt> 

</dl><dl> 
<dt><b>2) Set Active Preset Profile ID</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -spp &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --set-preset-profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Activate the deisred Preset Profile ID. Requires root.</dt> 

</dl><dl> 
<dt><b>2) Update percentage Total Module Power (TMP) floor</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -ptf &lt;Percentage&gt; -p &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --percent-tmp-floor &lt;Percentage&gt; --profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Sets the percentage TMP floor to inputted value for a given Preset Profile ID. The desired percentage should be from 0 - 100, given in the form of &quot;AB.CD&quot;, with a maximum of two decimal places of precision. For example, to set value to 34.56%, user will input 34.56. Input can also contain zero or one decimal places of precision. This option requires a profile ID as an argument. Requires root.</dt> 

</dl><dl> 
<dt><b>2) Update Ramp-Up Rate</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -rur &lt;value&gt; -p &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --ramp-up-rate &lt;value&gt; --profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Sets the Ramp-Up Rate to the desired value for a given Preset Profile ID. The rate given must be in the units of mW/s. This option requires a profile ID as an argument. Requires root.</dt> 

</dl><dl> 
<dt><b>2) Update Ramp-Down Rate</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -rdr &lt;value&gt; -p &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --ramp-down-rate &lt;value&gt; --profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Sets the Ramp-Down Rate to the desired value for a given Preset Profile ID. The rate given must be in the units of mW/s. This option requires a profile ID as an argument. Requires root.</dt> 

</dl><dl> 
<dt><b>2) Update Ramp-Down Hysteresis</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -rdh &lt;value&gt; -p &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --ramp-down-hysteresis &lt;value&gt; --profile &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt>Sets the Ramp-Down Hysteresis to the desired value for a given Preset Profile ID. The rate given must be in the units of ms. This option requires a profile ID as an argument. Requires root.</dt> 

</dl><dl> 
<dt><b>2) Displays the Preset Profile definitions for all Profile IDs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -ppd</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --print-profile-definitions</i></dt> 

</dl><dl> 
<dt>Displays all values for each Preset Profile IDs.</dt> 

</dl><dl> 
<dt><b>2) Set Feature State</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing -s &lt;state&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-smoothing --state &lt;state&gt;</i></dt> 

</dl><dl> 
<dt>Sets the state of the feature to either 0/DISABLED or 1/ENABLED. Requires root.</dt> 

</dl> <h3>Power Profiles&quot;</h3>
<p>The &quot;nvidia-smi power-profiles&quot; command-line is used to manage Workload Power Profiles related data on the GPU. It provides options to update Power Profiles data and query the supported Power Profiles.</p>
<p><b>Usage:</b></p>
<dl> 
<dt><b>1) Display help menu</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -h</i></dt> 

</dl><dl> 
<dt>Displays help menu for using the command-line.</dt> 

</dl><dl> 
<dt><b>2) List one or more GPUs</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -i &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --id &lt;GPU IDs&gt;</i></dt> 

</dl><dl> 
<dt>Selects one or more GPUs using the given comma-separated GPU indexes, PCI bus IDs or UUIDs. If not used, the given command-line option applies to all of the supported GPUs.</dt> 

</dl><dl> 
<dt><b>3) List Power Profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -l</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --list</i></dt> 

</dl><dl> 
<dt>List all Workload Power Profiles supported by the device.</dt> 

</dl><dl> 
<dt><b>4) List Detailed Power Profiles info</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -ld</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --list-detailed</i></dt> 

</dl><dl> 
<dt>List all Workload Power Profiles supported by the device along with their metadata. This includes the Profile ID, the Priority (where a lower number indicates a higher priority), and Profiles that conflict with the given profile. If two or more conflicting profiles are requested, not all my be enforced.</dt> 

</dl><dl> 
<dt><b>5) Get Requested Profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -gr</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --get-requested</i></dt> 

</dl><dl> 
<dt>Get a list of all currently requested Power Profiles. Note that if any of the profiles conflict, then not all may be enforced.</dt> 

</dl><dl> 
<dt><b>6) Set Requested Profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -sr &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --set-requested &lt;Profile ID(s)&gt;</i></dt> 

</dl><dl> 
<dt>Adds the input profile(s) to the list of requested Power Profiles. The input is a comma separated list of profile IDs with no spaces. Requires root.</dt> 

</dl><dl> 
<dt><b>7) Clear Requested Profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -cr &lt;Profile ID&gt;</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --clear-requested &lt;Profile ID(s)&gt;</i></dt> 

</dl><dl> 
<dt>Removes the input profile(s) to the list of requested Power Profiles. The input is a comma separated list of profile IDs with no spaces. Requires root.</dt> 

</dl><dl> 
<dt><b>8) Get Enforced Profiles</b></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles -ge</i></dt> 

</dl><dl> 
<dt><i>nvidia-smi power-profiles --get-enforced</i></dt> 

</dl><dl> 
<dt>Get a list of all currently enforced Power Profiles. Note that this list may differ from the requested Profiles list if multiple conflicting profiles are selected.</dt> 

</dl> <h3>GPU PRM section</h3>
<p>The &quot;nvidia-smi prm&quot; command-line is used to read GPU PRM registers and counters. This option is only available on GPUs based on NVIDIA Blackwell or newer architectures.</p>
<p><b>Usage:</b></p>
<p><b>1) Display help menu</b></p>
<p><b>nvidia-smi prm -h</b></p>
<p>Displays the help menu for using the command-line. Example:</p>

<pre>nvidia-smi prm -h
    [-h | --help]: Display help information
    [-i | --index]: GPU index; mandatory if &quot;-n, --name&quot; is selected
    [-l | --list]: List all supported PRM registers and counters
    [-n | --name]: PRM Register name; mandatory if any of &quot;-f&quot; or &quot;-p&quot; are selected
    [-f | --info]: List all supported PRM parameters for the given register or counter
    [-p | --params]: PRM input parameters, if any; parameters are a comma-separated list of &lt;key&gt;=&lt;value&gt; pairs
</pre>
<p><b>2) List supported PRM registers</b></p>
<p><b>nvidia-smi prm --list</b></p>
<p>Displays the list of supported GPU PRM registers and counters. Example:</p>

<pre>nvidia-smi prm --list
Supported PRM registers:
            GHPKT
            MCAM
            MGIR
            MLPC
            MORD
            MPSCR
            MTCAP
            MTECR
            MTEIM
            MTEWE
            MTIE
            MTIM
            MTRC_CAP
            MTRC_CONF
            MTRC_CTRL
            MTSR
            PAOS
            PDDR
            PGUID
            PLIB
            PLTC
            PMAOS
            PMLP
            PMTU
            PPAOS
            PPCNT
            PPHCR
            PPLM
            PPLR
            PPRM
            PPRT
            PPSLC
            PPSLS
            PPTT
            PTYS
            SLRG
            SLTP
    Supported PRM counters:
            link_down_events
            oper_recovery
            plr_rcv_code_err
            plr_rcv_codes
            plr_rcv_uncorrectable_code
            plr_retry_codes
            plr_sync_events
            plr_xmit_codes
            plr_xmit_retry_events
            port_xmit_wait
            successful_recovery_events
            time_between_last_2_recoveries
            time_since_last_recovery
            total_successful_recovery_events
</pre>
<p><b>3) List supported input parameters for a given PRM register or counter</b></p>
<p><b>nvidia-smi prm -n &lt;register&gt; -f</b> or <b>nvidia-smi prm -c &lt;counter&gt; -f</b></p>
<p>Lists the supported input parameters (if any) for the given PRM register or counter. Example:</p>

<pre>nvidia-smi prm -n PPCNT -f
Supported PRM parameters for register PPCNT:
        grp
        port_type
        lp_msb
        pnat
        local_port
        swid
        prio_tc
        grp_profile
        plane_ind
        counters_cap
        lp_gl
        clr
</pre>
<p>Note that some registers do not take any input parameters; in this case the output of the above command will be <b>'[NONE]'</b>. Example:</p>

<pre>nvidia-smi prm -n MGIR -f
Supported PRM parameters for register MGIR:
        [NONE]
</pre>
<p><b>4) Read GPU PRM register</b></p>
<p><b>nvidia-smi prm -i &lt;GPU-index&gt; -n &lt;register&gt; -p &lt;Comma-separated list of key EQUALS value pairs&gt;</b></p>
<p>Reads the specified GPU PRM register with the given input parameters and outputs to the screen. Note that the output may not include all information in the register. Example:</p>

<pre>nvidia-smi prm -i 0 -n PPCNT -p=local_port=1,pnat=1,grp=35
PPCNT:
        grp = 35, port_type = 0, lp_msb = 0, pnat = 1, local_port = 1, swid = 0
        prio_tc = 0, grp_profile = 0, plane_ind = 0, counters_cap = 0, lp_gl = 0, clr = 0
</pre>
<p><b>5) Read GPU PRM counter</b></p>
<p><b>nvidia-smi prm -i &lt;GPU-index&gt; -c &lt;counter&gt; -p &lt;Comma-separated list of key EQUALS value pairs&gt;</b></p>
<p>Reads the specified GPU PRM counter with the given input parameters and outputs to the screen. Example:</p>

<pre>    nvidia-smi prm -i 0 -c plr_rcv_codes -p &quot;local_port=1&quot;
    plr_rcv_codes ==&gt; 0x64aace03ff
</pre> <h2>UNIT ATTRIBUTES</h2>
<p>The following list describes all possible data returned by the <b>-q -u</b> unit query option. Unless otherwise noted all numerical results are base 10 and unitless.</p> <h3>Timestamp</h3>
<p>The current system timestamp at the time nvidia-smi was invoked. Format is &quot;Day-of-week Month Day HH:MM:SS Year&quot;.</p> <h3>Driver Version</h3>
<p>The version of the installed NVIDIA display driver. Format is &quot;Major-Number.Minor-Number&quot;.</p> <h3>HIC Info</h3>
<p>Information about any Host Interface Cards (HIC) that are installed in the system.</p>
<dl> 
<dt><b>Firmware Version</b></dt> 
<dd>The version of the firmware running on the HIC.</dd>
</dl> <h3>Attached Units</h3>
<p>The number of attached Units in the system.</p> <h3>Product Name</h3>
<p>The official product name of the unit. This is an alphanumeric value. For all S-class products.</p> <h3>Product Id</h3>
<p>The product identifier for the unit. This is an alphanumeric value of the form &quot;part1-part2-part3&quot;. For all S-class products.</p> <h3>Product Serial</h3>
<p>The immutable globally unique identifier for the unit. This is an alphanumeric value. For all S-class products.</p> <h3>Firmware Version</h3>
<p>The version of the firmware running on the unit. Format is &quot;Major-Number.Minor-Number&quot;. For all S-class products.</p> <h3>LED State</h3>
<p>The LED indicator is used to flag systems with potential problems. An LED color of AMBER indicates an issue. For all S-class products.</p>
<dl> 
<dt><b>Color</b></dt> 
<dd>The color of the LED indicator. Either &quot;GREEN&quot; or &quot;AMBER&quot;.</dd>
</dl><dl> 
<dt><b>Cause</b></dt> 
<dd>The reason for the current LED color. The cause may be listed as any combination of &quot;Unknown&quot;, &quot;Set to AMBER by host system&quot;, &quot;Thermal sensor failure&quot;, &quot;Fan failure&quot; and &quot;Temperature exceeds critical limit&quot;.</dd>
</dl> <h3>Temperature</h3>
<p>Temperature readings for important components of the Unit. All readings are in degrees C. Not all readings may be available. For all S-class products.</p>
<dl> 
<dt><b>Intake</b></dt> 
<dd>Air temperature at the unit intake.</dd>
</dl><dl> 
<dt><b>Exhaust</b></dt> 
<dd>Air temperature at the unit exhaust point.</dd>
</dl><dl> 
<dt><b>Board</b></dt> 
<dd>Air temperature across the unit board.</dd>
</dl> <h3>PSU</h3>
<p>Readings for the unit power supply. For all S-class products.</p>
<dl> 
<dt><b>State</b></dt> 
<dd>Operating state of the PSU. The power supply state can be any of the following: &quot;Normal&quot;, &quot;Abnormal&quot;, &quot;High voltage&quot;, &quot;Fan failure&quot;, &quot;Heatsink temperature&quot;, &quot;Current limit&quot;, &quot;Voltage below UV alarm threshold&quot;, &quot;Low-voltage&quot;, &quot;I2C remote off command&quot;, &quot;MOD_DISABLE input&quot; or &quot;Short pin transition&quot;.</dd>
</dl><dl> 
<dt><b>Voltage</b></dt> 
<dd>PSU voltage setting, in volts.</dd>
</dl><dl> 
<dt><b>Current</b></dt> 
<dd>PSU current draw, in amps.</dd>
</dl> <h3>Fan Info</h3>
<p>Fan readings for the unit. A reading is provided for each fan, of which there can be many. For all S-class products.</p>
<dl> 
<dt><b>State</b></dt> 
<dd>The state of the fan, either &quot;NORMAL&quot; or &quot;FAILED&quot;.</dd>
</dl><dl> 
<dt><b>Speed</b></dt> 
<dd>For a healthy fan, the fan's speed in RPM.</dd>
</dl> <h3>Attached GPUs</h3>
<p>A list of PCI bus ids that correspond to each of the GPUs attached to the unit. The bus ids have the form &quot;domain:bus:device.function&quot;, in hex. For all S-class products.</p> <h2>NOTES</h2>
<p>On Linux, NVIDIA device files may be modified by nvidia-smi if run as root. Please see the relevant section of the driver README file.</p>
<p>The <b>-a</b> and <b>-g</b> arguments are now deprecated in favor of <b>-q</b> and <b>-i</b>, respectively. However, the old arguments still work for this release.</p> <h2>EXAMPLES</h2> <h3>nvidia-smi -q</h3>
<p>Query attributes for all GPUs once, and display in plain text to stdout.</p> <h3>nvidia-smi --format=csv,noheader --query-gpu=uuid,persistence_mode</h3>
<p>Query UUID and persistence mode of all GPUs in the system.</p> <h3>nvidia-smi -q -d ECC,POWER -i 0 -l 10 -f out.log</h3>
<p>Query ECC errors and power consumption for GPU 0 at a frequency of 10 seconds, indefinitely, and record to the file out.log.</p> <h3>nvidia-smi -c 1 -i GPU-b2f5f1b745e3d23d-65a3a26d-097db358-7303e0b6-149642ff3d219f8587cde3a8&quot;&quot;</h3>
<p>Set the compute mode to &quot;PROHIBITED&quot; for GPU with UUID &quot;GPU-b2f5f1b745e3d23d-65a3a26d-097db358-7303e0b6-149642ff3d219f8587cde3a8&quot;.</p> <h3>nvidia-smi -q -u -x --dtd</h3>
<p>Query attributes for all Units once, and display in XML format with embedded DTD to stdout.</p> <h3>nvidia-smi --dtd -u -f nvsmi_unit.dtd</h3>
<p>Write the Unit DTD to nvsmi_unit.dtd.</p> <h3>nvidia-smi -q -d SUPPORTED_CLOCKS</h3>
<p>Display supported clocks of all GPUs.</p> <h3>nvidia-smi -i 0 --applications-clocks 2500,745</h3>
<p>Set applications clocks to 2500 MHz memory, and 745 MHz graphics.</p> <h3>nvidia-smi mig -cgi 19</h3>
<p>Create a MIG GPU instance on profile ID 19.</p> <h3>nvidia-smi mig -cgi 19:2</h3>
<p>Create a MIG GPU instance on profile ID 19 at placement start index 2.</p> <h3>nvidia-smi boost-slider -l</h3>
<p>List all boost sliders for all GPUs.</p> <h3>nvidia-smi boost-slider --vboost 1</h3>
<p>Set vboost to value 1 for all GPUs.</p> <h3>nvidia-smi power-hint -l</h3>
<p>List clock range, temperature range and supported profiles of power hint.</p> <h3>nvidia-smi boost-slider -gc 1350 -t 60 -p 0</h3>
<p>Query power hint with graphics clock at 1350MHz, temperature at 60C and profile ID at 0.</p> <h3>nvidia-smi boost-slider -gc 1350 -mc 1215 -t n5 -p 1</h3>
<p>Query power hint with graphics clock at 1350MHz, memory clock at 1216MHz, temperature at -5C and profile ID at 1.</p> <h2>DEPRECATON AND REMOVAL NOTICES</h2> <h3>Features deprecated and/or removed between nvidia-smi v580 Update and v575</h3> <h3></h3>
<ul> <li>Removed deprecated graphics voltage value from Voltage section of 'nvidia-smi -q'</li> <li>Removed deprecated GPU Reset Status from 'nvidia-smi -q' output</li> <li>Deprecated GPU Fabric State and Status from 'nvidia-smi -q'</li>
</ul> <h2>CHANGE LOG</h2> <h3>Known Issues</h3> <h3></h3>
<ul> <li>On systems where GPUs are NUMA nodes, the accuracy of FB memory utilization provided by nvidia-smi depends on the memory accounting of the operating system. This is because FB memory is managed by the operating system instead of the NVIDIA GPU driver. Typically, pages allocated from FB memory are not released even after the process terminates to enhance performance. In scenarios where the operating system is under memory pressure, it may resort to utilizing FB memory. Such actions can result in discrepancies in the accuracy of memory reporting.</li> <li>On Linux GPU Reset can't be triggered when there is pending GOM change.</li> <li>On Linux GPU Reset may not successfully change pending ECC mode. A full reboot may be required to enable the mode change.</li> <li>On Linux platforms that configure NVIDIA GPUs as NUMA nodes, enabling persistence mode or resetting GPUs may print 'Warning: persistence mode is disabled on device' if nvidia-persistenced is not running, or if nvidia-persistenced cannot access files in the NVIDIA driver's procfs directory for the device (/proc/driver/nvidia/gpus/&lt;PCI config='' address&gt;=''&gt;/). During GPU reset and driver reload, this directory will be deleted and recreated, and outstanding references to the deleted directory, such as mounts or shells, can prevent processes from accessing files in the new directory.</li> <li>There might be a slight discrepency between volatile/aggregate ECC counters if recovery action was not taken</li> <li>The GPU hostname commands are currently only supported on compatible GB200 platforms.</li>
</ul> <h3>Changes between nvidia-smi v580 Update and v575</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Added new '--query-gpu' options for Delayed Power Smoothing:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>power_smoothing.supported</dd> 
<dt> •</dt> 
<dd>power_smoothing.primary_power_floor</dd> 
<dt> •</dt> 
<dd>power_smoothing.secondary_power_floor</dd> 
<dt> •</dt> 
<dd>power_smoothing.min_primary_floor_activation_offset</dd> 
<dt> •</dt> 
<dd>power_smoothing.min_primary_floor_activation_point</dd> 
<dt> •</dt> 
<dd>power_smoothing.window_multiplier</dd> 
<dt> •</dt> 
<dd>power_smoothing.curr_profile.secondary_power_floor</dd> 
<dt> •</dt> 
<dd>power_smoothing.curr_profile.primary_floor_act_window_multiplier</dd> 
<dt> •</dt> 
<dd>power_smoothing.curr_profile.primary_floor_tar_window_multiplier</dd> 
<dt> •</dt> 
<dd>power_smoothing.curr_profile.primary_floor_act_offset</dd> 
<dt> •</dt> 
<dd>power_smoothing.admin_override.secondary_power_floor</dd> 
<dt> •</dt> 
<dd>power_smoothing.admin_override.primary_floor_act_window_multiplier</dd> 
<dt> •</dt> 
<dd>power_smoothing.admin_override.primary_floor_tar_window_multiplier</dd> 
<dt> •</dt> 
<dd>power_smoothing.admin_override.primary_floor_act_offset</dd>
</dl>
<ul> <li>Added 4 new configurable profile fields in 'nvidia-smi power-smoothing'.</li> <li>Added Device NVLINK Encryption status in the new nvlink info command 'nvidia-smi nvlink -info'</li> <li>Added Muti-GPU mode NVLINK Encryption (NVLE) in 'nvidia-smi conf-compute -mgm' and 'nvidia-smi conf-compute -q'</li> <li>Added Nvlink Firmware Version info to the nvlink info command 'nvidia-smi nvlink -info'</li> <li>Added Channel/TPC repair pending flags to ECC field: 'nvidia-smi -q -d ECC'</li> <li>Removed deprecated graphics voltage value from Voltage section of 'nvidia-smi -q'</li> <li>Removed deprecated GPU Reset Status from 'nvidia-smi -q' output</li> <li>Added a new option to read GPU PRM registers: <b>'nvidia-smi prm'</b></li> <li>Added a new 'Bus' reset option to the existing reset command: <b>'nvidia-smi -r bus'</b></li> <li>Added a new output field called 'GPU PDI' to the 'nvidia-smi -q' output</li> <li>Added a new cmdline option '--columns' or '-col' to display the summary in multi-column format.</li> <li>Modified the 'Memory-Usage', 'BAR1-Usage' headers in the MIG device table to 'Shared Memory-Usage', 'Shared BAR1-Usage' respectively to indicate they are shared among the MIG devices associated with the same GPU instance.</li> <li>Updated GPU Fabric output from 'nvidia-smi -q' output:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>Added Incorrect Configuration and Summary fields to Fabric Health output</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Added support for NVIDIA Jetson Thor platform</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Note that the following features are currently not supported on Jetson Thor:</dd> 
<dt> •</dt> 
<dd>Clock queries and commands</dd> 
<dt> •</dt> 
<dd>Power queries and commands</dd> 
<dt> •</dt> 
<dd>Thermal and temperature queries</dd> 
<dt> •</dt> 
<dd>Per-process utilization via 'nvidia-smi pmon'</dd> 
<dt> •</dt> 
<dd>SOC memory utilization</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Added new Incorrect Configuration Strings to Fabric Health output</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Incompatible Gpu Firmware</dd> 
<dt> •</dt> 
<dd>Invalid Location</dd>
</dl>
<ul> <li>Added new command line options '--get-hostname' and '--set-hostname' to get and set GPU hostnames, respectively.</li> <li>Added a new command to read GPU PRM counters: <b>'nvidia-smi prm -c'</b></li> <li>Added new Incorrect Configuration Strings to Fabric Health output</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>GPU State Invalid</dd>
</dl>
<ul> <li>Added new Partition Assigned field to Fabric Health output</li> <li>Added new fields to nvidia-smi nvlink -e</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>PLR Xmit Blocks</dd> 
<dt> •</dt> 
<dd>PLR Xmit Retry Blocks</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Added Unrepairable memory status to ECC field: 'nvidia-smi -q -d ECC'</dd>
</dl> <h3>Changes between nvidia-smi v575 Update and v570</h3> <h3></h3>
<ul> <li>Added new --query-gpu option inforom.checksum_validation to check the inforom checksum validation (nvidia-smi --query-gpu inforom.checksum_validation)</li> <li>Updated 'nvidia-smi -q' to print both 'Instantaneous Power Draw' and 'Average Power Draw' in all cases where 'Power Draw' used to be printed.</li> <li>Added support to nvidia-smi c2c -e to display C2C Link Errors</li> <li>Added support to nvidia-smi c2c -gLowPwrInfo to display C2C Link Power state</li> <li>Added new fields for Clock Event Reason Counters which can be queries with 'nvidia-smi -q' or with the 'nvidia-smi -q -d PERFORMANCE' display flag.</li> <li>Added new query GPU options for Clock Event Reason Counters: 'nvidia-smi --query-gpu=clocks_event_reasons_counters.{sw_power_cap,sw_thermal_slowdown,sync_boost,hw_thermal_slowdown,hw_power_brake_slowdown}'</li> <li>Added new fields for MIG timeslicing which can be queried with 'nvidia-smi -q'</li> <li>Added a new cmdline option '-smts' to 'nvidia-smi vgpu' to set vGPU MIG timeslice mode</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -c' to query the currently creatable vGPU types on the user provided GPU Instance</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -q' to query detailed information of the currently active vGPU instances on the user provided GPU Instance</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -ss' to query the vGPU software scheduler state on the user provided GPU Instance</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -sl' to query the vGPU software scheduler logs on the user provided GPU Instance</li> <li>Added a new cmdline option '-ghm' to 'nvidia-smi vgpu' to get vGPU heterogeneous mode on the user provided GPU Instance</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -shm' to set the vGPU heterogeneous mode on the user provided GPU Instance</li> <li>Added new field for max instances per GPU Instance which can be queried with 'nvidia-smi vgpu -s -v'</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu set-scheduler-state' to set the vGPU software scheduler state on the user provided GPU Instance.</li> <li>Added a new sub-option '-gi' to 'nvidia-smi vgpu -c -v' to query detailed information of the creatable vGPU types on the user provided GPU Instance</li> <li>Added a new cmdlin option '--query-gpu-instance-vgpu-scheduler-logs' to 'nvidia-smi vgpu' to get the vGPU software scheduler logs on the user provided GPU Instance in CSV format. See nvidia-smi vgpu --help-gpu-instance-vgpu-query-scheduler-logs for details.</li>
</ul> <h3>Changes between nvidia-smi v570 Update and v565</h3> <h3></h3>
<ul> <li>Added new cmdline option '-\sLWidth' and '-\gLWidth' to 'nvidia-smi nvlink'</li> <li>Added new ability to display Nvlink sleep state with 'nvidia-smi nvlink -\s for Blackwell and onward generations'</li> <li>Added new query GPU options for average/instant module power draw: 'nvidia-smi --query-gpu=module.power.draw.{average,instant}'</li> <li>Added new query GPU options for default/max/min module power limits: 'nvidia-smi --query-gpu=module.power.{default_limit,max_limit,min_limit}'</li> <li>Added new query GPU options for module power limits: 'nvidia-smi --query-gpu=module.power.limit'</li> <li>Added new query GPU options for enforced module power limits: 'nvidia-smi --query-gpu=module.enforced.power.limit'</li> <li>Added new query GPU aliases for GPU Power options</li> <li>Added a new command to get confidential compute info: 'nvidia-smi conf-compute -q'</li> <li>Added new Power Profiles section in nvidia-smi -q and corresponding -d display flag POWER_PROFILES</li> <li>Added new Power Profiles option 'nvidia-smi power-profiles' to get/set power profiles related information.</li> <li>Added the platform information query to 'nvidia-smi -q'</li> <li>Added the platform information query to 'nvidia-smi --query-gpu platform'</li> <li>Added new Power Smoothing option 'nvidia-smi power-smoothing' to set power smoothing related values.</li> <li>Added new Power Smoothing section in nvidia-smi -q and corresponding -d display flag POWER_SMOOTHING</li> <li>Deprecated graphics voltage value from Voltage section of nvidia-smi -q. Voltage now always displays as 'N/A' and will be removed in a future release.</li> <li>Added new topo option nvidia-smi topo -nvme to display GPUs vs NVMes connecting path.</li> <li>Changed help string for the command 'nvidia-smi topo -p2p -p' from 'prop' to 'pcie' to better describe the p2p capability.</li> <li>Added new command 'nvidia-smi pci -gCnt' to query PCIe RX/TX Bytes.</li> <li>Added EGM capability display under new Capabilities section in nvidia-smi -q command.</li> <li>Add multiGpuMode dipsplay via nvidia-smi via 'nvidia-smi conf-compute --get-multigpu-mode' or 'nvidia-smi conf-compute -mgm'</li> <li>GPU Reset Status in nvidia-smi -q has been deprecated. GPU Recovery action provides all the necessary actions</li> <li>nvidia-smi -q will now display Dram encryption state</li> <li>nvidia-smi -den/--dram-encryption 0/1 to disable/enable dram encryption</li> <li>Added new status to nvidia fabric health. nvidia-smi -q will display 3 new fields in Fabric Health - Route Recovery in progress, Route Unhealthy and Access Timeout Recovery</li> <li>In nvidia-smi -q Platform Info - RACK GUID is changed to Platform Info - RACK Serial Number</li> <li>In nvidia-smi --query-gpu new option for gpu_recovery_action is added</li> <li>Added new counters for Nvlink5 in nvidia-smi nvlink -e:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>Effective Errors to get sum of the number of errors in each Nvlink packet</dd> 
<dt> •</dt> 
<dd>Effective BER to get Effective BER for effective errors</dd> 
<dt> •</dt> 
<dd>FEC Errors - 0 to 15 to get count of symbol errors that are corrected</dd>
</dl>
<ul> <li>Added a new output field called 'GPU Fabric GUID' to the 'nvidia-smi -q' output</li> <li>Added a new property called 'platform.gpu_fabric_guid' to 'nvidia-smi --query-gpu'</li> <li>Updated 'nvidia-smi nvlink -gLowPwrInfo' command to display the Power Threshold Range and Units</li>
</ul> <h3>Changes between nvidia-smi v565 Update and v560</h3> <h3></h3>
<ul> <li>Added the reporting of vGPU homogeneous mode to 'nvidia-smi -q'.</li> <li>Added the reporting of homogeneous vGPU placements to 'nvidia-smi vgpu -s -v', complementing the existing reporting of heterogeneous vGPU placements.</li>
</ul> <h3>Changes between nvidia-smi v560 Update and v555</h3> <h3></h3>
<ul> <li>Added 'Atomic Caps Inbound' in the PCI section of 'nvidia-smi -q'.</li> <li>Updated ECC and row remapper output for options '--query-gpu' and '--query-remapped-rows'.</li> <li>Added support for events including ECC single-bit error storm, DRAM retirement, DRAM retirement failure, contained/nonfatal poison and uncontained/fatal poison.</li> <li>Added support in 'nvidia-smi nvlink -e' to display NVLink5 error counters</li>
</ul> <h3>Changes between nvidia-smi v550 Update and v545</h3> <h3></h3>
<ul> <li>Added a new cmdline option to print out version information: --version</li> <li>Added ability to print out only the GSP firmware version with'nvidia-smi -q -d'. Example commandline: nvidia-smi -q -d GSP_FIRMWARE_VERSION</li> <li>Added support to query pci.baseClass and pci.subClass. See nvidia-smi --help-query-gpu for details.</li> <li>Added PCI base and sub classcodes to 'nvidia-smi -q' output.</li> <li>Added new cmdline option '--format' to 'nvidia-smi dmon' to support 'csv', 'nounit' and 'noheader' format specifiers</li> <li>Added a new cmdline option '--gpm-options' to 'nvidia-smi dmon' to support GPM metrics report in MIG mode</li> <li>Added the NVJPG and NVOFA utilization report to 'nvidia-smi pmon'</li> <li>Added the NVJPG and NVOFA utilization report to 'nvidia-smi -q -d utilization'</li> <li>Added the NVJPG and NVOFA utilization report to 'nvidia-smi vgpu -q' to report NVJPG/NVOFA utilization on active vgpus</li> <li>Added the NVJPG and NVOFA utilization report to 'nvidia-smi vgpu -u' to periodically report NVJPG/NVOFA utilization on active vgpus</li> <li>Added the NVJPG and NVOFA utilization report to 'nvidia-smi vgpu -p' to periodically report NVJPG/NVOFA utilization on running processs of active vgpus</li> <li>Added a new cmdline option '-shm' to 'nvidia-smi vgpu' to set vGPU heterogeneous mode</li> <li>Added the reporting of vGPU heterogeneous mode in 'nvidia-smi -q'</li> <li>Added ability to call 'nvidia-smi mig -lgip' and 'nvidia-smi mig -lgipp' to work without requiring MIG being enabled</li> <li>Added support to query confidential compute key rotation threshold info.</li> <li>Added support to set confidential compute key rotation max attacker advantage.</li> <li>Added a new cmdline option '--sparse-operation-mode' to 'nvidia-smi clocks' to set the sparse operation mode</li> <li>Added the reporting of sparse operation mode to 'nvidia-smi -q -d PERFORMANCE'</li>
</ul> <h3>Changes between nvidia-smi v535 Update and v545</h3> <h3></h3>
<ul> <li>Added support to query the timestamp and duration of the latest flush of the BBX object to the inforom storage.</li> <li>Added support for reporting out GPU Memory power usage.</li>
</ul> <h3>Changes between nvidia-smi v535 Update and v530</h3> <h3></h3>
<ul> <li>Updated the SRAM error status reported in the ECC query 'nvidia-smi -q -d ECC'</li> <li>Added support to query and report the GPU JPEG and OFA (Optical Flow Accelerator) utilizations.</li> <li>Removed deprecated 'stats' command.</li> <li>Added support to set the vGPU software scheduler state.</li> <li>Renamed counter collection unit to gpu performance monitoring.</li> <li>Added new C2C Mode reporting to device query.</li> <li>Added back clock_throttle_reasons to --query-gpu to not break backwards compatibility</li> <li>Added support to get confidential compute CPU capability and GPUs capability.</li> <li>Added support to set confidential compute unprotected memory and GPU ready state.</li> <li>Added support to get confidential compute memory info and GPU ready state.</li> <li>Added support to display confidential compute devtools mode, environment and feature status.</li>
</ul> <h3>Changes between nvidia-smi v525 Update and v530</h3> <h3></h3>
<ul> <li>Added support to query power.draw.average and power.draw.instant. See nvidia-smi --help-query-gpu for details.</li> <li>Added support to get the vGPU software scheduler state.</li> <li>Added support to get the vGPU software scheduler logs.</li> <li>Added support to get the vGPU software scheduler capabilities.</li> <li>Renamed Clock Throttle Reasons to Clock Event Reasons.</li>
</ul> <h3>Changes between nvidia-smi v520 Update and v525</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Added support to query and set counter collection unit stream state.</dd>
</dl> <h3>Changes between nvidia-smi v470 Update and v510</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Add new 'Reserved' memory reporting to the FB memory output</dd>
</dl> <h3>Changes between nvidia-smi v465 Update and v470</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Added support to query power hint</dd>
</dl> <h3>Changes between nvidia-smi v460 Update and v465</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Removed support for -acp,--application-clock-permissions option</dd>
</dl> <h3>Changes between nvidia-smi v450 Update and v460</h3> <h3></h3>
<ul> <li>Add option to specify placement when creating a MIG GPU instance.</li> <li>Added support to query and control boost slider</li>
</ul> <h3>Changes between nvidia-smi v445 Update and v450</h3> <h3></h3>
<ul> <li>Added --lock-memory-clock and --reset-memory-clock command to lock to closest min/max Memory clock provided and ability to reset Memory clock</li> <li>Allow fan speeds greater than 100% to be reported</li> <li>Added topo support to display NUMA node affinity for GPU devices</li> <li>Added support to create MIG instances using profile names</li> <li>Added support to create the default compute instance while creating a GPU instance</li> <li>Added support to query and disable MIG mode on Windows</li> <li>Removed support of GPU reset(-r) command on MIG enabled vGPU guests</li>
</ul> <h3>Changes between nvidia-smi v418 Update and v445</h3> <h3></h3>
<ul> <li>Added support for Multi Instance GPU (MIG)</li> <li>Added support to individually reset NVLink-capable GPUs based on the NVIDIA Ampere architecture</li>
</ul> <h3>Changes between nvidia-smi v361 Update and v418</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Support for Volta and Turing architectures, bug fixes, performance improvements, and new features</dd>
</dl> <h3>Changes between nvidia-smi v352 Update and v361</h3> <h3></h3>
<ul> <li>Added nvlink support to expose the publicly available NVLINK NVML APIs</li> <li>Added clocks sub-command with synchronized boost support</li> <li>Updated nvidia-smi stats to report GPU temperature metric</li> <li>Updated nvidia-smi dmon to support PCIe throughput</li> <li>Updated nvidia-smi daemon/replay to support PCIe throughput</li> <li>Updated nvidia-smi dmon, daemon and replay to support PCIe Replay Errors</li> <li>Added GPU part numbers in nvidia-smi -q</li> <li>Removed support for exclusive thread compute mode</li> <li>Added Video (encoder/decode) clocks to the Clocks and Max Clocks display of nvidia-smi -q</li> <li>Added memory temperature output to nvidia-smi dmon</li> <li>Added --lock-gpu-clock and --reset-gpu-clock command to lock to closest min/max GPU clock provided and reset clock</li> <li>Added --cuda-clocks to override or restore default CUDA clocks</li>
</ul> <h3>Changes between nvidia-smi v346 Update and v352</h3> <h3></h3>
<ul> <li>Added topo support to display affinities per GPU</li> <li>Added topo support to display neighboring GPUs for a given level</li> <li>Added topo support to show pathway between two given GPUs</li> <li>Added 'nvidia-smi pmon' command-line for process monitoring in scrolling format</li> <li>Added '--debug' option to produce an encrypted debug log for use in submission of bugs back to NVIDIA</li> <li>Fixed reporting of Used/Free memory under Windows WDDM mode</li> <li>The accounting stats is updated to include both running and terminated processes. The execution time of running process is reported as 0 and updated to actual value when the process is terminated.</li>
</ul> <h3>Changes between nvidia-smi v340 Update and v346</h3> <h3></h3>
<ul> <li>Added reporting of PCIe replay counters</li> <li>Added support for reporting Graphics processes via nvidia-smi</li> <li>Added reporting of PCIe utilization</li> <li>Added dmon command-line for device monitoring in scrolling format</li> <li>Added daemon command-line to run in background and monitor devices as a daemon process. Generates dated log files at /var/log/nvstats/</li> <li>Added replay command-line to replay/extract the stat files generated by the daemon tool</li>
</ul> <h3>Changes between nvidia-smi v331 Update and v340</h3> <h3></h3>
<ul> <li>Added reporting of temperature threshold information.</li> <li>Added reporting of brand information (e.g. Tesla, Quadro, etc.)</li> <li>Added support for K40d and K80.</li> <li>Added reporting of max, min and avg for samples (power, utilization, clock changes). Example commandline: nvidia-smi -q -d power,utilization, clock</li> <li>Added nvidia-smi stats interface to collect statistics such as power, utilization, clock changes, xid events and perf capping counters with a notion of time attached to each sample. Example commandline: nvidia-smi stats</li> <li>Added support for collectively reporting metrics on more than one GPU. Used with comma separated with '-i' option. Example: nvidia-smi -i 0,1,2</li> <li>Added support for displaying the GPU encoder and decoder utilizations</li> <li>Added nvidia-smi topo interface to display the GPUDirect communication matrix (EXPERIMENTAL)</li> <li>Added support for displayed the GPU board ID and whether or not it is a multiGPU board</li> <li>Removed user-defined throttle reason from XML output</li>
</ul> <h3>Changes between nvidia-smi v5.319 Update and v331</h3> <h3></h3>
<ul> <li>Added reporting of minor number.</li> <li>Added reporting BAR1 memory size.</li> <li>Added reporting of bridge chip firmware.</li>
</ul> <h3>Changes between nvidia-smi v4.319 Production and v4.319 Update</h3> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Added new --applications-clocks-permission switch to change permission requirements for setting and resetting applications clocks.</dd>
</dl> <h3>Changes between nvidia-smi v4.304 and v4.319 Production</h3> <h3></h3>
<ul> <li>Added reporting of Display Active state and updated documentation to clarify how it differs from Display Mode and Display Active state</li> <li>For consistency on multi-GPU boards nvidia-smi -L always displays UUID instead of serial number</li> <li>Added machine readable selective reporting. See SELECTIVE QUERY OPTIONS section of nvidia-smi -h</li> <li>Added queries for page retirement information. See --help-query-retired-pages and -d PAGE_RETIREMENT</li> <li>Renamed Clock Throttle Reason User Defined Clocks to Applications Clocks Setting</li> <li>On error, return codes have distinct non zero values for each error class. See RETURN VALUE section</li> <li>nvidia-smi -i can now query information from healthy GPU when there is a problem with other GPU in the system</li> <li>All messages that point to a problem with a GPU print pci bus id of a GPU at fault</li> <li>New flag --loop-ms for querying information at higher rates than once a second (can have negative impact on system performance)</li> <li>Added queries for accounting procsses. See --help-query-accounted-apps and -d ACCOUNTING</li> <li>Added the enforced power limit to the query output</li>
</ul> <h3>Changes between nvidia-smi v4.304 RC and v4.304 Production</h3> <h3></h3>
<ul> <li>Added reporting of GPU Operation Mode (GOM)</li> <li>Added new --gom switch to set GPU Operation Mode</li>
</ul> <h3>Changes between nvidia-smi v3.295 and v4.304 RC</h3> <h3></h3>
<ul> <li>Reformatted non-verbose output due to user feedback. Removed pending information from table.</li> <li>Print out helpful message if initialization fails due to kernel module not receiving interrupts</li> <li>Better error handling when NVML shared library is not present in the system</li> <li>Added new --applications-clocks switch</li> <li>Added new filter to --display switch. Run with -d SUPPORTED_CLOCKS to list possible clocks on a GPU</li> <li>When reporting free memory, calculate it from the rounded total and used memory so that values add up</li> <li>Added reporting of power management limit constraints and default limit</li> <li>Added new --power-limit switch</li> <li>Added reporting of texture memory ECC errors</li> <li>Added reporting of Clock Throttle Reasons</li>
</ul> <h3>Changes between nvidia-smi v2.285 and v3.295</h3> <h3></h3>
<ul> <li>Clearer error reporting for running commands (like changing compute mode)</li> <li>When running commands on multiple GPUs at once N/A errors are treated as warnings.</li> <li>nvidia-smi -i now also supports UUID</li> <li>UUID format changed to match UUID standard and will report a different value.</li>
</ul> <h3>Changes between nvidia-smi v2.0 and v2.285</h3> <h3></h3>
<ul> <li>Report VBIOS version.</li> <li>Added -d/--display flag to filter parts of data</li> <li>Added reporting of PCI Sub System ID</li> <li>Updated docs to indicate we support M2075 and C2075</li> <li>Report HIC HWBC firmware version with -u switch</li> <li>Report max(P0) clocks next to current clocks</li> <li>Added --dtd flag to print the device or unit DTD</li> <li>Added message when NVIDIA driver is not running</li> <li>Added reporting of PCIe link generation (max and current), and link width (max and current).</li> <li>Getting pending driver model works on non-admin</li> <li>Added support for running nvidia-smi on Windows Guest accounts</li> <li>Running nvidia-smi without -q command will output non verbose version of -q instead of help</li> <li>Fixed parsing of -l/--loop= argument (default value, 0, to big value)</li> <li>Changed format of pciBusId (to XXXX:XX:XX.X - this change was visible in 280)</li> <li>Parsing of busId for -i command is less restrictive. You can pass 0:2:0.0 or 0000:02:00 and other variations</li> <li>Changed versioning scheme to also include 'driver version'</li> <li>XML format always conforms to DTD, even when error conditions occur</li> <li>Added support for single and double bit ECC events and XID errors (enabled by default with -l flag disabled for -x flag)</li> <li>Added device reset -r --gpu-reset flags</li> <li>Added listing of compute running processes</li> <li>Renamed power state to performance state. Deprecated support exists in XML output only.</li> <li>Updated DTD version number to 2.0 to match the updated XML output</li>
</ul> <h2>SEE ALSO</h2>
<p>On Linux, the driver README is installed as /usr/share/doc/NVIDIA_GLX-1.0/README.txt</p> <h2>AUTHOR</h2>
<p>NVIDIA Corporation</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2026 NVIDIA Corporation</p>
