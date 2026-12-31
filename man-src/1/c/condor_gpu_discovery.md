---

title: "condor_gpu_discovery(1)"
name: "condor_gpu_discovery"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_gpu_discovery/"
description: "Display detected GPU related information in ClassAd format."
---

<p>condor_gpu_discovery – HTCondor Manual</p>
<p>Display detected GPU related information in ClassAd format.</p>

 <h2>SYNOPSIS</h2>
<p>condor_gpu_discovery -help</p><p>condor_gpu_discovery [-properties] [-extra] [-dynamic] [-not-nested | -nested] [-prefix string] [-tag string] [-mixed] [-short-uuid | -uuid] [-by-index] [-cuda] [-hip] [-opencl] [-simulate:D[,N[,D2,N2,...]]] [-config] [-repeat [N]] [-divide [N]] [-packed] [-cron] [-verbose] [-diagnostic] [-nvcuda] [-cudart] [-dirty-environment]</p><h2>DESCRIPTION</h2>
<p>Display capabilities of GPU's discovered on the host machine in ClassAd format. This tool currently can discover <b>CUDA</b>, <b>HIP</b>, and <b>OpenCL</b> devices depending on which libraries the tool locates during execution. The detected GPU devices reflect what GPU's HTCondor jobs will find on the host machine for execution.</p>
<p>The <i>condor_startd</i> runs this tool automatically at startup to detect GPUs. If the startd is not advertising GPUs as expected, an administrator can run this tool manually to help debug the problem -- if a manual run of <i>condor_gpu_discovery</i> does not show the expected GPUs, then the startd will probably not show them either.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-properties</b></dt> 
<dd>Display GPU property information in addition to <b>DetectedGPUs</b> either as nested ClassAds or prefixed with the <i>prefix string</i>. See table 1.1.</dd> 
<dt><b>-nested</b></dt> 
<dd>Display properties common to all GPUs in a <b>Common</b> nested ClassAd. All properties unique to a GPU device will be put in a nested ClassAd whose attribute name is the GPUid. This is the default behavior.</dd> 
<dt><b>-not-nested</b></dt> 
<dd>Display properties that are common to all GPUs as an attribute prefixed with <b>CUDA</b> or <b>OCL</b>. All properties unique to a GPU device will be an attribute prefixed with the GPUid.</dd> 
<dt><b>-extra</b></dt> 
<dd>Display extra attributes about the GPUs either as nested ClassAds or prefixed with the <i>prefix string</i>. See table 1.2.</dd> 
<dt><b>-dynamic</b></dt> 
<dd>Display attributes of NVIDIA devices that change values as the GPU is working either as nested ClassAds or prefixed by the <i>prefix string</i>. See table 1.3.</dd> 
<dt><b>-mixed</b></dt> 
<dd>When displaying attribute values, assume that the machine has a heterogeneous set of GPUs, so always include the integer value in the <i>prefix string</i>.</dd> 
<dt><b>-device</b> <i>&lt;N&gt;</i></dt> 
<dd>Display properties only for GPU device <i>&lt;N&gt;</i>, where <i>&lt;N&gt;</i> is the integer value defined for the <i>prefix string</i>. Multiple devices can be specified by using this option more than once. This option adds to the devices(s) specified by the environment variables <b>CUDA_VISIBLE_DEVICES</b> and <b>GPU_DEVICE_ORDINAL</b>, if any.</dd> 
<dt><b>-tag</b> <i>string</i></dt> 
<dd>Redefine <b>DetectedGPUs</b> attribute name to use the specified <i>string</i> instead of <b>&quot;GPUs&quot;</b> resulting in <b>Detected&lt;ResourceTag&gt;</b>.</dd> 
<dt><b>-prefix</b> <i>string</i></dt> 
<dd>Specify <i>prefix string</i> to use as prefix for attribute naming.</dd> 
<dt><b>-by-index</b></dt> 
<dd>Use the prefix and device index as the device identifier.</dd> 
<dt><b>-short-uuid</b></dt> 
<dd>Use the first 8 characters of the NVIDIA uuid as the device identifier. When this option is used, devices will be shown as <b>GPU-&lt;xxxxxxxx&gt;</b> where &lt;xxxxxxxx&gt; is the first 8 hex digits of the NVIDIA device uuid. Unlike device indices, the uuid of a device will not change of other devices are taken offline or drained.</dd> 
<dt><b>-uuid</b></dt> 
<dd>Use the full NVIDIA uuid as the device identifier rather than the device index.</dd> 
<dt><b>-simulate:D[,N[,D2,N2,...]]</b></dt> 
<dd>For testing purposes, assume that N devices of type D were detected, No discovery software is invoked. See table 2.1 for available GPU devices to simulate.</dd> 
<dt><b>-cuda</b></dt> 
<dd>Use CUDA detection and do not use OpenCL for detection even if no GPUs detected.</dd> 
<dt><b>-hip</b></dt> 
<dd>Use HIP 6 for detection and do not use OpenCL even if no GPUs detected.</dd> 
<dt><b>-opencl</b></dt> 
<dd>Detection via OpenCL rather than CUDA or HIP.</dd> 
<dt><b>-config</b></dt> 
<dd>Output in the syntax of HTCondor configuration, instead of ClassAd language. An additional attribute is produced <b>NUM_DETECTED_GPUs</b> which is set to the number of GPUs detected.</dd> 
<dt><b>-repeat</b> <i>[N]</i></dt> 
<dd>Repeat listed GPUs <i>N</i> (default 2) times. This results in a list that looks like <b>CUDA0, CUDA1, CUDA0, CUDA1</b>. <p>If used with <b>-divide</b>, the last one on the command-line wins, but you must specify <b>2</b> if you want it; the default value only applies to the first flag.</p> </dd> 
<dt><b>-divide</b> <i>[N]</i></dt> 
<dd>Like <b>-repeat</b>, except also divide the attribute <b>GlobalMemoryMb</b> by <i>N</i>. This may help you avoid overcommitting your GPU's memory. <p>If used with <b>-repeat</b>, the last one on the command-line wins, but you must specify <b>2</b> if you want it; the default value only applies to the first flag.</p> </dd> 
<dt><b>-packed</b></dt> 
<dd>When repeating GPUs, repeat each GPU <i>N</i> times, not the whole list. This results in a list that looks like <b>CUDA0, CUDA0, CUDA1, CUDA1</b>.</dd> 
<dt><b>-cron</b></dt> 
<dd>This option suppresses the <b>DetectedGpus</b> attribute so that the output is suitable for use with <i>condor_startd</i> cron. Combine this option with the <b>-dynamic</b> option to periodically refresh the dynamic GPU information such as temperature. For example, to refresh GPU temperatures every 5 minutes</dd>
</dl> 
<pre>use FEATURE : StartdCronPeriodic(DYNGPUS, 5*60, $(LIBEXEC)/condor_gpu_discovery, -dynamic -cron)
</pre>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>For interactive use of the tool, output extra information to show detection while in progress.</dd> 
<dt><b>-diagnostic</b></dt> 
<dd>For interactive use of the tool. Show diagnostic information, to aid in tool development.</dd> 
<dt><b>-nvcuda</b></dt> 
<dd>For diagnostic only, use CUDA driver library rather than the CUDA run time.</dd> 
<dt><b>-cudart</b></dt> 
<dd>For diagnostic only, use CUDA runtime rather than the CUDA driver library.</dd> 
<dt><b>-dirty-environment</b></dt> 
<dd>Don't cleanse environment of library specific environment variables that effect GPU discovery (<b>CUDA_VISIBLE_DEVICES</b>, <b>HIP_VISIBLE_DEVICES</b>, etc.).</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>By default this tool will detect GPU devices by using the supported libraries in the following order:</p> <dl> 
<dt>1.</dt> 
<dd>NVidia driver library</dd> 
<dt>2.</dt> 
<dd>HIP 6 library</dd> 
<dt>3.</dt> 
<dd>OpenCL library</dd>
</dl>
<p>If specified via the command line, this tool will only detect GPU devices of specified supported libraries (<b>-cuda</b>, <b>-hip</b>, and <b>-opencl</b>).</p>
<p><b>Note:</b></p> <p>Because OpenCL devices do not have unique identifiers, if the <b>-opencl</b> argument is used along with either <b>-hip</b> or <b>-cuda</b>, OpenCL devices will be reported only if they are the only type of device reported.</p><p>The list of detected GPU devices will only be contain devices present in library specific environment variables is set and the tool is called with <b>-dirty-environment</b>:</p> <ul> <li>NVidia: <b>CUDA_VISIBLE_DEVICES</b> or <b>GPU_DEVICE_ORDINAL</b></li> <li>HIP: <b>HIP_VISIBLE_DEVICES</b> or <b>ROCR_VISIBLE_DEVICES</b></li>
</ul>
<h3>Multi-Instance GPU (MIG)</h3>
<p>This tool will report each MIG instance as a distinct device if the following conditions are met:</p> <dl> 
<dt>1.</dt> 
<dd>The NVML library is available.</dd> 
<dt>2.</dt> 
<dd>A MIG capable device is present.</dd> 
<dt>3.</dt> 
<dd>MIG is enabled.</dd> 
<dt>4.</dt> 
<dd>Compute instances have been created.</dd>
</dl>
<p>If <b>-short-uuid</b> flag is not used then the MIG device name will be in the long UUID form. This is because the devices can not be enumerated via CUDA.</p>
<p>Properties reported by the <b>-properties</b>, <b>-extra</b>, and <b>-dynamic</b> options that are not present in MIG instances will be omitted from the output.</p>
<p>If MIG is enabled on any GPU in the system, some properties become unavailable for every GPU in the system; <i>condor_gpu_discovery</i> will report what it can.</p> <h3>ClassAd Output</h3>
<p>This command will always produce the <b>DetectedGPUs</b> attribute. If no GPUs were detected, the value is <b>0</b>. Otherwise, the value will be comma separated list of discovered GPU's. These names will be used as prefixes for other ClassAd attributes associated with the respective GPU device.</p>
<p>By default the GPU device name will be the short uuid (first 8 characters). This is highly likely to provide unique device names. In the event this is not true, using <b>-uuid</b> for the full unique UUID value will provided fully stable device identifiers.</p>
<p>Any NVIDIA runtime library later than 9.0 will accept the above identifiers in the <b>CUDA_VISIBLE_DEVICES</b> environment variable.</p>
<p>Example default DetectedGPUs</p> 
<pre>DetectedGPUs=&quot;GPU-ddc1c098, GPU-9dc7c6d6&quot;
</pre>
<h3>Tables</h3> <h3>Table 1.1 Property Attributes (<b>-properties</b>)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CUDA</td> <td style="border-right-style: solid;">OpenCL</td> <td>Rocm</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DeviceName</td> <td style="border-right-style: solid;">DeviceName</td> <td>DeviceName</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ECCEnabled</td> <td style="border-right-style: solid;">ECCEnabled</td> <td>ECCEnabled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">GlobalMemoryMb</td> <td style="border-right-style: solid;">GlobalMemoryMb</td> <td>GlobalMemoryMb</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DriverVersion</td> <td style="border-right-style: solid;">OpenCLVersion</td> <td>AmdDriverVersion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RuntimeVersion</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Capability</td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Table 1.2 Extra Attributes (<b>-extra</b>)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CUDA</td> <td>OpenCL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ClockMhz</td> <td>ClockMhz</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ComputeUnits</td> <td>ComputeUnits</td> </tr> <tr> <td style="border-right-style: solid;">CoresPerCU</td> <td></td> </tr>
</table> <h3>Table 1.3 Dynamic Attributes (<b>-dynamic</b>)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BoardTempC</td> <td>DieTempC</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">EccErrorSingleBit</td> <td>EccErrorDoubleBit</td> </tr> <tr> <td style="border-right-style: solid;">FanSpeedPct</td> <td></td> </tr>
</table> <h3>Table 2.1 Simulated GPUs</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>D</b></td> <td style="border-right-style: solid;">DeviceName</td> <td style="border-right-style: solid;">Capability</td> <td>GlobalMemoryMB</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">GeForce GT 330</td> <td style="border-right-style: solid;">1.2</td> <td>1024</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">GeForce GTX 480</td> <td style="border-right-style: solid;">2.0</td> <td>1536</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">Tesla V100-PCIE-16GB</td> <td style="border-right-style: solid;">7.0</td> <td>24220</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;">TITAN RTX</td> <td style="border-right-style: solid;">7.5</td> <td>24220</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td style="border-right-style: solid;">A100-SXM4-40GB</td> <td style="border-right-style: solid;">8.0</td> <td>40536</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td style="border-right-style: solid;">NVIDIA A100-SXM4-40GB MIG 3g.20gb</td> <td style="border-right-style: solid;">8.0</td> <td>20096</td> </tr> <tr> <td style="border-right-style: solid;">6</td> <td style="border-right-style: solid;">NVIDIA A100-SXM4-40GB MIG 1g.5gb</td> <td style="border-right-style: solid;">8.0</td> <td>4864</td> </tr>
</table> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>Detect available GPUs</p> 
<pre>$ condor_gpu_discovery
</pre>
<p>Display properties about detected GPUs</p> 
<pre>$ condor_gpu_discovery -properties
</pre>
<p>Display dynamic attributes of detected GPUs</p> 
<pre>$ condor_gpu_discovery -dynamic
</pre>
<p>Display non-nested properties about detected GPUs</p> 
<pre>$ condor_gpu_discovery -not-nested -properties
</pre>
<p>Rename detected GPU attribute name with tag <b>TestGPUs</b></p> 
<pre>$ condor_gpu_discovery -tag TestGPUs
</pre>
<p>Use custom name prefix for non-nested properties of detected GPUs</p> 
<pre>$ condor_gpu_discovery -extra -not-nested -prefix Discovered
</pre>
<p>Discover GPU devices using only the CUDA library</p> 
<pre>$ condor_gpu_discovery -cuda
</pre>
<p>Report each detected GPU device five times</p> 
<pre>$ condor_gpu_discovery -repeat 5
</pre>
<p>Report each detected GPU device five times while splitting the original memory equally between each repeated device</p> 
<pre>$ condor_gpu_discovery -divide 5
</pre>
<p>Use long UUID for all detected GPU devices.</p> 
<pre>$ condor_gpu_discovery -uuid
</pre>
<p>Simulate discovery of one <b>GeForce GT 330</b>, three <b>GeForce GTX 480</b>, and one <b>TITAN RTX</b> device</p> 
<pre>$ condor_gpu_discovery -simulate:0,1,1,3,3,1
</pre>
<h2>SEE ALSO</h2>
<p>None.</p> <h2>AVAILABILITY</h2>
<p>Linux, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
